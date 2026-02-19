# app.py (Full Updated File - auto-retrain added at end)
import streamlit as st
import pandas as pd
from groq import Groq
import io, zipfile, os, joblib, re, time
import plotly.express as px
from tiksom_industry_engine import classify_dataframe, generate_campaign_text, normalize, get_content_strategy
from train_model import retrain_model

# ============================================================
# 1. UI SETUP & ASSET LOADING
# ============================================================
st.set_page_config(page_title="Tiksom Engine Ultimate", layout="wide")
st.title("Tiksom: Outbound Engine")

@st.cache_resource
def load_assets():
    clf, tfidf = None, None
    if os.path.exists("models/industry_ml_model.joblib"):
        clf = joblib.load("models/industry_ml_model.joblib")
        tfidf = joblib.load("models/industry_tfidf.joblib")
    
    memory_dict = {}
    if os.path.exists("data/training_master.xlsx"):
        try:
            m_df = pd.read_excel("data/training_master.xlsx")
            m_df['text_clean'] = m_df['text'].apply(normalize)
            memory_dict = dict(zip(m_df['text_clean'], m_df['industry']))
        except: pass
    return clf, tfidf, memory_dict

clf, tfidf, memory_dict = load_assets()

def get_source_type(source_text):
    s = str(source_text)
    if any(x in s for x in ["Memory", "Priority", "Keyword", "ML_Brain", "Web_Strict"]):
        return "Local (Free)"
    if "AI" in s: return "API Call (Paid)"
    return "General (Failed)"

# ============================================================
# 2. SETTINGS & INPUTS
# ============================================================
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input("Groq API Key (Optional)", type="password")
    uploaded_files = st.file_uploader("Upload Leads (CSV/XLSX)", type=["csv", "xlsx"], accept_multiple_files=True)
    st.divider()
    if clf: st.success("🧠 Local Brain: Active")
    else: st.warning("⚠️ Local Brain: Missing")

# ============================================================
# 3. MAIN ENGINE LOGIC
# ============================================================
if uploaded_files and st.button("🚀 Start Intelligent Analysis"):
    client = Groq(api_key=api_key) if api_key else None
    
    dfs = []
    for f in uploaded_files:
        try:
            temp_df = pd.read_csv(f, encoding='latin1') if f.name.endswith('.csv') else pd.read_excel(f)
            dfs.append(temp_df)
        except Exception as e:
            st.error(f"Error loading {f.name}: {e}")

    df = pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()
    if df.empty:
        st.error("No data loaded!")
    else:
        # Column detection - improved for flexibility
        col_comp = next((c for c in df.columns if any(k in c.lower() for k in ["company", "business", "name", "firm"])), df.columns[0])
        col_ind = next((c for c in df.columns if "industry" in c.lower()), None)
        col_head = next((c for c in df.columns if any(k in c.lower() for k in ["size", "head", "staff", "employee", "count"])), None)
        col_title = next((c for c in df.columns if "title" in c.lower()), None)
        
        df['TK_CONTEXT'] = df[col_comp]
        if col_ind: df['TK_CONTEXT'] += " " + df[col_ind].fillna("")
        if col_title: df['TK_CONTEXT'] += " " + df[col_title].fillna("")
        df['TK_CONTEXT'] = df['TK_CONTEXT'].str.strip()
        
        start_time = time.time()
        prog = st.progress(0)
        status_msg = st.empty()
        chart_area = st.empty()
        
        # FIXED: Placeholders for metrics to prevent repetition
        m1, m2, m3, m4 = st.columns(4)
        p_tot = m1.empty()
        p_api = m2.empty()
        p_sav = m3.empty()
        p_vel = m4.empty()
        
        batch_size = 20
        all_batches = []
        
        for i in range(0, len(df), batch_size):
            batch = df.iloc[i : i + batch_size]
            status_msg.info(f"Processing Batch {i//batch_size + 1}...")
            
            proc = classify_dataframe(batch, clf, tfidf, client, 'TK_CONTEXT', col_head, col_comp, memory_dict)
            all_batches.append(proc)
            
            curr = pd.concat(all_batches, ignore_index=True)
            total_done = len(curr)
            
            elapsed = time.time() - start_time
            velocity = round((total_done / elapsed) * 60) if elapsed > 0 else 0
            curr['cost_type'] = curr['source'].apply(get_source_type)
            cnt = curr['cost_type'].value_counts()
            
            # UPDATING FIXED PLACEHOLDERS
            p_tot.metric("Processed Leads", f"{total_done}/{len(df)}")
            p_api.metric("🌐 API (Paid)", cnt.get("API Call (Paid)", 0))
            p_sav.metric("⚡ Local (Free)", cnt.get("Local (Free)", 0))
            p_vel.metric("🚀 Velocity", f"{velocity} LPM")
            
            if total_done % 40 == 0 or total_done == len(df):
                with chart_area.container():
                    fig = px.pie(curr, names='final_industry', title='Industry Distribution', hole=0.4)
                    st.plotly_chart(fig, width='stretch')
            
            prog.progress(total_done / len(df))

        final_df = pd.concat(all_batches, ignore_index=True)
        status_msg.success("✅ Analysis Complete!")

        # --- AUTO-RETRAIN BLOCK (NEW) ---
        if api_key and 'final_industry' in final_df.columns and 'source' in final_df.columns:
            ai_labeled = final_df[final_df['source'].str.contains('AI_Forced', case=False, na=False)]
            
            if not ai_labeled.empty:
                new_training_data = ai_labeled[['TK_CONTEXT', 'final_industry']].copy()
                new_training_data = new_training_data.rename(columns={
                    'TK_CONTEXT': 'text',
                    'final_industry': 'industry'
                }).dropna(subset=['industry', 'text'])
                
                if not new_training_data.empty:
                    with st.spinner("Updating Local Brain with API labels..."):
                        success, added = retrain_model(new_training_data)
                        if success:
                            st.success(f"Local Brain improved! Added {added} rows from Groq.")
                            # Reload assets
                            clf, tfidf, memory_dict = load_assets()
                        else:
                            st.warning("Model update failed — training data too small?")
            else:
                st.info("No AI labels this time — Local Brain unchanged.")

        # --- DOWNLOAD SECTION ---
        ready = final_df.copy()
        def add_strat(row):
            s = get_content_strategy(row['final_industry'], row['headcount_bucket'])
            return pd.Series([s['pain'], s['sol'], s['val']])
        ready[['Pain_Point', 'Solution_Suggested', 'Value_Proposed']] = ready.apply(add_strat, axis=1)

        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("full_report.csv", final_df.to_csv(index=False).encode('utf-8'))
            zf.writestr("UPLOAD_READY.csv", ready.to_csv(index=False).encode('utf-8'))
            for (ind, hc), group in final_df.groupby(['final_industry', 'headcount_bucket']):
                folder = re.sub(r'[^a-zA-Z0-9]', '_', ind)
                zf.writestr(f"{folder}/{hc}_leads.csv", group.to_csv(index=False).encode('utf-8'))
                zf.writestr(f"{folder}/{hc}_campaign.txt", generate_campaign_text(ind, hc).encode('utf-8'))
                
        st.download_button("📦 Download Results ZIP", buf.getvalue(), "Tiksom_Final_Pack.zip", "primary")