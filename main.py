import argparse, os, pandas as pd
from src.data_loader import load_orders
from src.preprocess import normalize_columns
from src.features import add_revenue, rfm_scores
from src.analysis import daily_revenue, monthly_revenue, kpi_summary, top_products, category_share, city_revenue
from src.visualization import plot_revenue_over_time, plot_top_products, plot_category_share
def parse_args():
    ap=argparse.ArgumentParser(description='E‑Commerce Sales Analytics Pipeline')
    ap.add_argument('--data',default='data/sample_orders.csv'); ap.add_argument('--topk',type=int,default=10)
    ap.add_argument('--no-show',action='store_true'); ap.add_argument('--save-images',action='store_true'); ap.add_argument('--save-reports',action='store_true')
    return ap.parse_args()
def maybe(p):
    if not p: return None
    os.makedirs(os.path.dirname(p), exist_ok=True); return p
def main():
    args=parse_args(); raw=load_orders(args.data); norm=normalize_columns(raw); df=add_revenue(norm)
    kpis=kpi_summary(df); d=daily_revenue(df); m=monthly_revenue(df); topk=top_products(df,k=args.topk); cat=category_share(df); city=city_revenue(df); rfm=rfm_scores(df)
    rev_img=maybe('images/revenue_over_time.png') if args.save_images else None
    top_img=maybe('images/top_products.png') if args.save_images else None
    cat_img=maybe('images/category_share.png') if args.save_images else None
    plot_revenue_over_time(m, show=not args.no_show, save_path=rev_img, title='Monthly Revenue')
    plot_top_products(topk, show=not args.no_show, save_path=top_img)
    plot_category_share(cat, show=not args.no_show, save_path=cat_img)
    if args.save_reports:
        os.makedirs('reports', exist_ok=True)
        pd.DataFrame([kpis]).to_csv('reports/kpi_summary.csv', index=False)
        d.to_csv('reports/daily_revenue.csv', index=False)
        m.to_csv('reports/monthly_revenue.csv', index=False)
        topk.to_csv('reports/top_products.csv', index=False)
        cat.to_csv('reports/category_share.csv', index=False)
        city.to_csv('reports/city_revenue.csv', index=False)
        rfm.to_csv('reports/rfm_scores.csv', index=False)
if __name__=='__main__': main()
