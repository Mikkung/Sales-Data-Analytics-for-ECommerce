import pandas as pd
import numpy as np
def add_revenue(df: pd.DataFrame) -> pd.DataFrame:
    out=df.copy(); out['revenue']=out['unit_price'].fillna(0)*out['quantity'].fillna(0); return out
def rfm_scores(df: pd.DataFrame, now=None) -> pd.DataFrame:
    out=add_revenue(df); import pandas as pd
    now=pd.Timestamp.now() if now is None else pd.to_datetime(now)
    g=out.groupby('customer_id').agg(last_purchase=('order_date','max'),frequency=('order_id','nunique'),monetary=('revenue','sum'))
    g['recency_days']=(now-g['last_purchase']).dt.days
    def qscore(s,rev=False):
        q=pd.qcut(s.rank(method='first'),5,labels=[1,2,3,4,5]).astype(int); return 6-q if rev else q
    g['R']=qscore(g['recency_days'],rev=True); g['F']=qscore(g['frequency']); g['M']=qscore(g['monetary']); g['RFM']=g[['R','F','M']].sum(axis=1)
    return g.reset_index()
