import tiktoken

# OpenAI
# MODEL_NAME = "gpt-4o-mini"

# Claude
MODEL_NAME = "claude-haiku-4-5-20251001"

# Approx pricing — update if pricing changes
INPUT_COST_PER_1M = 0.15
OUTPUT_COST_PER_1M = 0.60


def get_encoder():
    try:
        return tiktoken.encoding_for_model(MODEL_NAME)
    except Exception:
        return tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    encoder = get_encoder()
    return len(encoder.encode(text))


def estimate_cost(
    input_tokens: int,
    output_tokens: int
):
    input_cost = (
        input_tokens / 1_000_000
    ) * INPUT_COST_PER_1M

    output_cost = (
        output_tokens / 1_000_000
    ) * OUTPUT_COST_PER_1M

    total_cost = input_cost + output_cost

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "input_cost_usd": round(input_cost, 6),
        "output_cost_usd": round(output_cost, 6),
        "total_cost_usd": round(total_cost, 6),
    }