import matplotlib.pyplot as plt, seaborn as sns, pandas as pd
def plot_revenue_over_time(df_m: pd.DataFrame, show=True, save_path=None, title='Revenue Over Time'):
    plt.figure(figsize=(10,5)); sns.lineplot(data=df_m, x=df_m.columns[0], y=df_m.columns[1], marker='o');
    plt.title(title); plt.xlabel(df_m.columns[0]); plt.ylabel('Revenue'); plt.tight_layout();
    plt.savefig(save_path,bbox_inches='tight') if save_path else None
    plt.show() if show else None
def plot_top_products(df_top: pd.DataFrame, show=True, save_path=None, title='Top Products'):
    plt.figure(figsize=(10,6)); sns.barplot(data=df_top, x='revenue', y='product', orient='h');
    plt.title(title); plt.xlabel('Revenue'); plt.ylabel('Product'); plt.tight_layout();
    plt.savefig(save_path,bbox_inches='tight') if save_path else None
    plt.show() if show else None
def plot_category_share(df_cat: pd.DataFrame, show=True, save_path=None, title='Category Share'):
    if df_cat.empty: return
    plt.figure(figsize=(6,6)); plt.pie(df_cat['revenue'], labels=df_cat['category'], autopct='%1.1f%%'); plt.title(title); plt.tight_layout();
    plt.savefig(save_path,bbox_inches='tight') if save_path else None
    plt.show() if show else None
