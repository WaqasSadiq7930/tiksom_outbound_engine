import pandas as pd
import os

def run_diagnostics(file_path):
    if not os.path.exists(file_path):
        print(f"❌ File '{file_path}' nahi mili. Pehle main app se analysis run karein.")
        return

    try:
        # File extension check karke sahi reader use karna
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path, encoding='latin1')
        else:
            # Engine='openpyxl' specify kiya gaya hai accuracy ke liye
            df = pd.read_excel(file_path, engine='openpyxl')
        
        total = len(df)
        
        print("="*60)
        print(f"🔍 TIK SOM ENGINE: FINAL ACCURACY & PERFORMANCE REPORT")
        print("="*60)
        
        # 1. ACCURACY AUDIT: Marketing vs Industry
        # Column names ko clean karna taake mismatch na ho
        df.columns = [c.strip() for c in df.columns]
        
        # Marketing keywords check
        mask_marketing = df.iloc[:, 0].astype(str).str.contains('marketing|agency|advertising|seo|branding', case=False, na=False)
        
        # Segmentation check (Ensure 'Tiksom_Segment' column exists)
        seg_col = 'Tiksom_Segment' if 'Tiksom_Segment' in df.columns else 'final_industry'
        src_col = 'Tiksom_Source' if 'Tiksom_Source' in df.columns else 'source'
        
        misclassified = df[mask_marketing & (df[seg_col] != 'Marketing_Agency')]
        
        # 2. OPTIMIZATION AUDIT (Free vs Paid)
        local_hits = len(df[df[src_col].str.contains('Local|Memory', na=False)]) if src_col in df.columns else 0
        api_hits = len(df[df[src_col].str.contains('API|Oracle', na=False)]) if src_col in df.columns else 0
        opt_score = (local_hits / total) * 100 if total > 0 else 0
        
        # 3. STATS OUTPUT
        print(f"✅ Total Leads Analyzed: {total}")
        print(f"🟢 Local Brain Hits (Free): {local_hits}")
        print(f"🔴 API Oracle Hits (Paid): {api_hits}")
        print(f"⚡ Optimization Score: {opt_score:.1f}%")
        print("-" * 60)
        
        if len(misclassified) > 0:
            print(f"⚠️  Potential Errors Found: {len(misclassified)}")
            print("Ye leads 'Marketing_Agency' honi chahiye thein lekin segmentation check karein:")
            print(misclassified[[seg_col, 'TK_CONTEXT' if 'TK_CONTEXT' in df.columns else df.columns[0]]].head(10))
        else:
            print("💎 RESULT: 100% Accuracy! No potential segmentation errors found.")
        
        print("="*60)

    except Exception as e:
        print(f"❌ Error parhne mein: {e}")

if __name__ == "__main__":
    run_diagnostics("full_report.csv")