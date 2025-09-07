import pandas as pd
from src.preprocess import normalize_columns
from src.features import add_revenue, rfm_scores
from src.analysis import kpi_summary, top_products, monthly_revenue
def _df():
    return pd.DataFrame({'order_id':[1,1,2,3,3,3],'order_date':pd.date_range('2025-01-01',periods=6),'product':['A','B','A','C','A','B'],'unit_price':[10,20,10,15,10,20],'quantity':[1,2,3,1,2,1],'customer_id':[101,101,102,103,103,103],'category':['Cat1','Cat2','Cat1','Cat3','Cat1','Cat2'],'city':['BKK','BKK','NYC','BKK','BKK','NYC']})
def test_all():
    df=add_revenue(normalize_columns(_df()))
    assert kpi_summary(df)['orders']==3
    assert top_products(df,2).shape[0]==2
    assert monthly_revenue(df).shape[0]>=1
    rfm=rfm_scores(df, now='2025-02-01')
    assert {'R','F','M','RFM'}.issubset(rfm.columns)
