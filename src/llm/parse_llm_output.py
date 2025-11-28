"""Parse LLM outputs into structured hypotheses.

This contains a forgiving parser that tries to parse JSON first, else falls back to line-based extraction.
"""
import json
import re
from typing import Dict


def parse_hypotheses(raw_text: str) -> Dict:
    text = raw_text.strip()
    
    # Try to extract JSON from markdown code blocks
    json_match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', text)
    if json_match:
        text = json_match.group(1).strip()
    
    # Try JSON parsing
    try:
        doc = json.loads(text)
        return doc
    except json.JSONDecodeError:
        pass

    # Fallback: extract numbered hypotheses
    hyps = []
    lines = raw_text.splitlines()
    current = None
    for ln in lines:
        m = re.match(r"^\s*(\d+)\.?\s*-?\s*(.+)$", ln)
        if m:
            if current:
                hyps.append(current)
            current = {"id": m.group(1), "title": m.group(2), "description": ""}
        else:
            if current:
                current['description'] += ln + '\n'
    if current:
        hyps.append(current)

    return {"hypotheses": hyps}
