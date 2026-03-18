import google.generativeai as genai
import asyncio
import logging
from app.core.config import GEMINI_API_KEY

logger = logging.getLogger(__name__)

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Use a valid model
model = genai.GenerativeModel("gemini-2.5-flash")


def _build_prompt(sector: str, search_data: str) -> str:
    """
    Optimized prompt: aggressively trims input data to reduce token usage.
    Output is not limited; Gemini can generate full report.
    """

    # Keep only first 1500 characters of search data
    trimmed = search_data[:1500]

    return f"""
Analyze the {sector} sector in India using the data below.

DATA:
{trimmed}

TASK:
Return a detailed markdown report with these sections:

1. Summary
2. Market Overview
3. Export Opportunities
4. Import Opportunities
5. Key Trends & Drivers
6. Risks & Challenges
7. Recommendations
8. Useful Resources & Links

Rules:
- Be factual and concise
- Use bullet points where possible
- Provide full report; do not truncate
"""


async def analyze_with_gemini(sector: str, search_data: str) -> str:
    prompt = _build_prompt(sector, search_data)

    try:
        logger.info(f"Calling Gemini for sector: {sector}")

        # Generate without max_output_tokens
        response = model.generate_content(
            prompt,
            generation_config={"temperature": 0.4}  # focused output
        )

        if not response or not response.text:
            raise Exception("Empty response from Gemini")

        return response.text

    except Exception as e:
        error_str = str(e)

        # Handle rate limits
        if "429" in error_str or "Too Many Requests" in error_str:
            logger.warning("Rate limited. Retrying in 8s...")
            await asyncio.sleep(8)

            response = model.generate_content(
                prompt,
                generation_config={"temperature": 0.4}
            )
            return response.text

        # Model not found
        elif "404" in error_str or "not found" in error_str:
            logger.error("Invalid model. Change to a supported Gemini model.")
            raise Exception("Invalid model used. Update to a supported name.")

        else:
            logger.error(f"Gemini API error: {error_str}")
            raise Exception(f"AI analysis failed: {error_str}")