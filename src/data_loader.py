import pandas as pd
from pathlib import Path

def load_orders(path_or_dir: str) -> pd.DataFrame:
    p = Path(path_or_dir)
    if p.is_dir():
        frames = [pd.read_csv(f) for f in sorted(p.glob('*.csv'))]
        return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    return pd.read_csv(p)
