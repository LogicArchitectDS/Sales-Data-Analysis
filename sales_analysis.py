import pandas as pd

def perform_analysis(file_path):
    try:
        df = pd.read_csv(file_path)
        df_clean = df.dropna(subset=['Total_Sales', 'Quantity']).copy()
        if 'Product' in df_clean.columns:
            df_clean['Product'] = df_clean['Product'].fillna('Unknown Product')
        total_revenue = df_clean['Total_Sales'].sum()
        total_units = df_clean['Quantity'].sum()
        avg_sale = df_clean['Total_Sales'].mean()
        median_sale = df_clean['Total_Sales'].median()
        best_product_revenue = df_clean.groupby('Product')['Total_Sales'].sum().idxmax()
        best_product_volume = df_clean.groupby('Product')['Quantity'].sum().idxmax()
        print("="*40)
        print("PROFESSIONAL SALES ANALYSIS")
        print("="*40)
        
        print(f"{'Total Revenue:':<25} ₹{total_revenue:,.2f}")
        print(f"{'Total Units Sold:':<25} {total_units:,} units")
        print("-" * 40)
        
        print(f"{'Average Sale Value:':<25} ₹{avg_sale:,.2f}")
        print(f"{'Median Sale Value:':<25} ₹{median_sale:,.2f}")
        print("-" * 40)
        
        print(f"{'Top Product (Revenue):':<25} {best_product_revenue}")
        print(f"{'Top Product (Volume):':<25} {best_product_volume}")
        
        print("="*40)
        print("Analysis Complete: No critical errors found.")

    except FileNotFoundError:
        print(f"Error: '{file_path}' not found. Please ensure the CSV is in this folder.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    perform_analysis('sales_data.csv')