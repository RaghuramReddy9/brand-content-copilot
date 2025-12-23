import os
import time
from dotenv import load_dotenv
from google import genai

from app.evaluation.record import create_evaluation_record
from app.evaluation.logger import log_interaction


# Load environment variables
load_dotenv()

# Create Gemini client with API key
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-2.5-flash"


def generate_content(user_input: str,
                     content_type: str,
                     brand_tone: str
    ) -> str:
    """
    Generates brand content using Gemini.
    This function is the ONLY place that talks to the LLM.
    """

    start_time = time.time()

    # Generate content using Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user_input,  
    )

    latency_ms = int((time.time() - start_time) * 1000)
    output = response.text

    # Build evaluation record
    record = create_evaluation_record(
        user_input=user_input,
        content_type=content_type,
        brand_tone=brand_tone,
        model_name=MODEL_NAME,
        generated_output=output,
        latency_ms=latency_ms
    )

    # Log the interaction
    log_interaction(record)

    return output
