import pandas as pd
def daily_revenue(df: pd.DataFrame)->pd.DataFrame:
    g=df.groupby(df['order_date'].dt.date)['revenue'].sum().reset_index(name='revenue'); g.rename(columns={'order_date':'date'},inplace=True); return g
def monthly_revenue(df: pd.DataFrame)->pd.DataFrame:
    m=df.set_index('order_date').resample('M')['revenue'].sum().reset_index(); m.rename(columns={'order_date':'month'},inplace=True); return m
def kpi_summary(df: pd.DataFrame)->dict:
    return {'orders':int(df['order_id'].nunique()),'customers':int(df['customer_id'].nunique()) if 'customer_id' in df.columns else None,
            'items':int(df['quantity'].sum()),'revenue':float(df['revenue'].sum()),'aov':float(df.groupby('order_id')['revenue'].sum().mean())}
def top_products(df: pd.DataFrame,k=10)->pd.DataFrame:
    return df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(k).reset_index()
def category_share(df: pd.DataFrame)->pd.DataFrame:
    if 'category' not in df.columns: return pd.DataFrame(columns=['category','revenue'])
    return df.groupby('category')['revenue'].sum().sort_values(ascending=False).reset_index()
def city_revenue(df: pd.DataFrame)->pd.DataFrame:
    if 'city' not in df.columns: return pd.DataFrame(columns=['city','revenue'])
    return df.groupby('city')['revenue'].sum().sort_values(ascending=False).reset_index()
