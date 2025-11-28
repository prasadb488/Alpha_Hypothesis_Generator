"""Simple feature engineering: returns, rolling stats, sentiment aggregation."""
from pathlib import Path
import pandas as pd
import numpy as np


def build_features(price_df: pd.DataFrame, sentiment_df: pd.DataFrame=None) -> pd.DataFrame:
    df = price_df.copy()
    df['return'] = df['close'].pct_change()
    df['log_return'] = np.log(df['close'] / df['close'].shift(1))
    df['ma_20'] = df['close'].rolling(20).mean()
    df['vol_20'] = df['return'].rolling(20).std()
    df['momentum_10'] = df['close'] / df['close'].shift(10) - 1

    if sentiment_df is not None and 'publishedAt' in sentiment_df.columns:
        # Convert sentiment publishedAt to datetime and aggregate daily
        sentiment_df['publishedAt'] = pd.to_datetime(sentiment_df['publishedAt'])
        sentiment_df['date'] = sentiment_df['publishedAt'].dt.normalize()
        
        # Create a simple sentiment score (1 for positive keywords, -1 for negative, 0 for neutral)
        def score_text(text):
            text = str(text).lower()
            if any(word in text for word in ['rise', 'gain', 'bull', 'up', 'positive', 'buy', 'strong', 'bullish']):
                return 1
            elif any(word in text for word in ['fall', 'drop', 'bear', 'down', 'negative', 'sell', 'weak', 'pressure']):
                return -1
            return 0
        
        sentiment_df['sentiment_score'] = sentiment_df['title'].apply(score_text) + sentiment_df['description'].apply(score_text) / 2
        daily_sentiment = sentiment_df.groupby('date')['sentiment_score'].mean().reset_index()
        daily_sentiment.columns = ['date', 'sentiment_score']
        daily_sentiment['date'] = pd.to_datetime(daily_sentiment['date']).dt.normalize()
        
        # Merge with price data
        df.index = pd.to_datetime(df.index).normalize()
        df = df.reset_index()
        df.columns = ['date'] if df.columns[0].startswith('Unnamed') else ['date'] + list(df.columns[1:])
        if 'date' not in df.columns and len(df.columns) > 0:
            df = df.rename(columns={df.columns[0]: 'date'})
        
        df = df.merge(daily_sentiment, left_on='date', right_on='date', how='left')
        df['sentiment_score'].fillna(0, inplace=True)
        df = df.set_index('date')

    return df


if __name__ == '__main__':
    # Minimal CLI to run on local CSVs
    import sys
    from src.data_ingestion.load_data import load_price, load_sentiment
    out_dir = Path('data/processed')
    out_dir.mkdir(parents=True, exist_ok=True)

    price_path = sys.argv[1] if len(sys.argv) > 1 else 'data/raw/price.csv'
    sentiment_path = sys.argv[2] if len(sys.argv) > 2 else 'data/raw/sentiment.csv'

    price = load_price(price_path)
    try:
        sentiment = load_sentiment(sentiment_path)
    except Exception:
        sentiment = None

    features = build_features(price, sentiment)
    features.to_parquet(out_dir / 'features.parquet')
    print('Saved features to', out_dir / 'features.parquet')
