"""Orchestrator for Alpha Hypothesis Generator.

Run after populating `data/raw/` and installing requirements.
"""

from pathlib import Path
import json
import os
from src.llm.prompt_builder import build_prompt_from_summary
from src.llm.llm_client import call_llm
from src.llm.parse_llm_output import parse_hypotheses

OUT_DIR = Path("outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    # Minimal run: summarize placeholder inputs and call LLM
    summary = {
        "price_summary": "Recent returns: mixed; volatility rising",
        "volume_trends": "Volume spiking on down days",
        "sentiment": "Overall neutral; spikes in negative news",
        "macro_events": "FOMC in 3 days"
    }

    prompt = build_prompt_from_summary(summary)
    resp = call_llm(prompt)
    
    # Save raw response for debugging
    with open('/tmp/llm_response.txt', 'w') as f:
        f.write(resp)
    
    hypotheses = parse_hypotheses(resp)
    
    print("\n" + "="*80)
    print("ALPHA HYPOTHESES GENERATED")
    print("="*80 + "\n")
    
    if not hypotheses.get('hypotheses'):
        print("No hypotheses parsed. Raw response saved to /tmp/llm_response.txt")
        print("\nRaw response (first 500 chars):")
        print(resp[:500])
        return
    
    for hyp in hypotheses.get('hypotheses', []):
        print(f"ID: {hyp.get('id', 'N/A')}")
        print(f"Title: {hyp.get('title', 'N/A')}")
        print(f"Description: {hyp.get('description', 'N/A')}")
        if 'tags' in hyp:
            print(f"Tags: {', '.join(hyp['tags'])}")
        if 'sample_rule' in hyp:
            print(f"Sample Rule: {hyp['sample_rule']}")
        if 'expected_failures' in hyp:
            print(f"Expected Failures: {', '.join(hyp['expected_failures'])}")
        print("-" * 80 + "\n")


if __name__ == '__main__':
    main()
