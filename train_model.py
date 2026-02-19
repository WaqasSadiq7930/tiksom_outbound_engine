import pandas as pd
import os, joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from tiksom_industry_engine import normalize

DATA_DIR = "data"
MASTER_FILE = "data/training_master.xlsx"
MODEL_DIR = "models"

def retrain_model(new_data_df=None):
    if not os.path.exists(DATA_DIR): os.makedirs(DATA_DIR)
    
    master_df = pd.read_excel(MASTER_FILE) if os.path.exists(MASTER_FILE) else pd.DataFrame(columns=['text', 'industry'])

    if new_data_df is not None and not new_data_df.empty:
        master_df = pd.concat([master_df, new_data_df], ignore_index=True)

    # 1. CLEANING: Use the centralized normalize function
    master_df['text_clean'] = master_df['text'].apply(normalize)
    
    # 2. DEDUPLICATION: Remove duplicates based on the CLEAN text
    master_df = master_df.drop_duplicates(subset=['text_clean'])
    master_df = master_df.dropna(subset=['industry'])
    
    # Save Master
    master_df[['text', 'industry']].to_excel(MASTER_FILE, index=False)

    if len(master_df) < 5: return False, len(master_df)

    # 3. TRAINING
    tfidf = TfidfVectorizer(max_features=50000, ngram_range=(1, 2), stop_words="english")
    X_vec = tfidf.fit_transform(master_df['text_clean'])
    y = master_df['industry']
    
    clf = LogisticRegression(n_jobs=-1, max_iter=2000, C=1.5)
    clf.fit(X_vec, y)
    
    if not os.path.exists(MODEL_DIR): os.makedirs(MODEL_DIR)
    joblib.dump(clf, f"{MODEL_DIR}/industry_ml_model.joblib")
    joblib.dump(tfidf, f"{MODEL_DIR}/industry_tfidf.joblib")
    
    return True, len(master_df)