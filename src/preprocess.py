import pandas as pd
COLMAP={'order_id':'order_id','orderid':'order_id','order id':'order_id','order_date':'order_date','date':'order_date','order_date_time':'order_date','product':'product','product_name':'product','category':'category','sub_category':'category','unit_price':'unit_price','price':'unit_price','qty':'quantity','quantity':'quantity','city':'city','state':'state','country':'country','customer_id':'customer_id','customer':'customer_id'}
def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    out=df.copy(); lower={c.lower():c for c in out.columns}
    for k,t in COLMAP.items():
        if k in lower: out.rename(columns={lower[k]:t}, inplace=True)
    for col in ['order_id','order_date','product','unit_price','quantity']:
        if col not in out.columns: out[col]=None
    out['order_date']=pd.to_datetime(out['order_date'], errors='coerce')
    out['unit_price']=pd.to_numeric(out['unit_price'], errors='coerce')
    out['quantity']=pd.to_numeric(out['quantity'], errors='coerce')
    return out.dropna(subset=['order_date']).reset_index(drop=True)
