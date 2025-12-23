from datetime import datetime
from typing import Optional


def create_evaluation_record(
    user_input: str,
    content_type: str,
    brand_tone: str,
    model_name: str,
    generated_output: str,
    latency_ms: int,
    tokens_in: Optional[int] = None,
    tokens_out: Optional[int] = None,
    estimated_cost: Optional[float] = None,
    user_rating: Optional[int] = None,
    feedback_text: Optional[str] = None
) -> dict:
    """
    Creates a single evaluation record for one LLM interaction.
    This function defines the telemetry contract for the system.
    """

    return {
        "timestamp": datetime.utcnow().isoformat(),

        "request_info": {
            "user_input": user_input,
            "content_type": content_type,
            "brand_tone": brand_tone,
        },

        "generation_info": {
            "model_name": model_name,
            "generated_output": generated_output,
        },

        "performance_metrics": {
            "latency_ms": latency_ms,
        },

        # Length metrics
        "length_metrics": {
            "input_length": len(user_input),
            "output_length": len(generated_output),
        },

        # Token metrics
        "token_metrics": {
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            "estimated_cost": estimated_cost,
        },

        # Human feedback metrics
        "feedback": {
            "user_rating": user_rating,
            "feedback_text": feedback_text,
        }
    }
