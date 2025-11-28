"""Convert simple textual hypothesis into a rule structure.

This is a heuristic starter - convert "long when sentiment rising + price above 20-day MA" into a dict rule.
"""
import re


def simple_parse(hypothesis_text: str) -> dict:
    # Very small heuristic parser - returns a rule dict that the backtester can attempt to use
    rule = {
        "raw": hypothesis_text,
        "conditions": [],
        "actions": ["long"]
    }
    if 'ma' in hypothesis_text.lower() or 'moving average' in hypothesis_text.lower():
        rule['conditions'].append('price_above_ma_20')
    if 'sentiment' in hypothesis_text.lower():
        rule['conditions'].append('sentiment_rising')
    return rule
