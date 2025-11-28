"""Build prompts for the LLM summarizing data and asking for hypotheses."""


def build_prompt_from_summary(summary: dict) -> str:
    """Construct a detailed prompt from a summary dict.

    Expected keys: price_summary, volume_trends, sentiment, macro_events
    """
    parts = [
        "You are an expert quant researcher. Given the following market summaries, propose at least 10 distinct alpha hypotheses, suggested engineered features to build them, and expected failure modes for each hypothesis.",
        "\n---\nMarket summary:\n"
    ]

    for k in ['price_summary', 'volume_trends', 'sentiment', 'macro_events']:
        v = summary.get(k, '')
        parts.append(f"{k.replace('_',' ').title()}: {v}\n")

    parts.append("\nPlease return output as JSON with fields: hypotheses (list), feature_ideas (list), risks (list). Each hypothesis item should include: id, title, description, tags, sample_rule, expected_failures.")

    return "\n".join(parts)
