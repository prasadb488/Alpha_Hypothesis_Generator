"""Simple ranking of hypotheses based on placeholder metrics.
"""


def rank_by_metrics(results: list) -> list:
    # results: list of dicts that include 'sharpe' and 'max_drawdown'
    for r in results:
        r['score'] = r.get('sharpe', 0) - 0.1 * abs(r.get('max_drawdown', 0))
    return sorted(results, key=lambda x: x['score'], reverse=True)
