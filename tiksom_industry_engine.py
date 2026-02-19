# tiksom_industry_engine.py (Full Updated File - classify_row updated, rest same)
import pandas as pd
import numpy as np
import re, requests, time
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from groq import Groq
from industry_keywords import PRIORITY_PHRASES, INDUSTRY_MAP, CONTENT_DB
from fuzzywuzzy import fuzz  # new import

# ============================================================
# 1. CORE UTILITIES
# ============================================================
def normalize(text):
    if pd.isna(text): return ""
    text = str(text).lower()
    text = re.sub(r'http\S+|www\.\S+', '', text)
    text = re.sub(r'\.(com|org|net|io|co|store|shop|tech|uk|pk)\b', '', text)
    text = re.sub(r'\b(inc|ltd|llc|corp|company|co|limited|group|holdings|gmbh|plc|pvt|private)\b', '', text)
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def bucket_headcount(val):
    if pd.isna(val) or str(val).strip() == "": return "1-10"
    try:
        val_str = str(val).lower().replace(",", "").replace("+", "")
        nums = re.findall(r'\d+', val_str)
        if not nums: return "1-10"
        num = int(nums[0])
        if num <= 10: return "1-10"
        elif num <= 50: return "11-50"
        else: return "51+"
    except: return "1-10"

# ============================================================
# 2. THE SNIPER CLASSIFICATION (Anchor Logic)
# ============================================================
def get_strict_industry(text):
    clean_txt = normalize(text)
    for ind, phrases in PRIORITY_PHRASES.items():
        for phrase in phrases:
            if re.search(r"\b" + re.escape(phrase) + r"\b", clean_txt):
                return ind, f"Priority_Anchor: {phrase}"
    # Fuzzy added
    for ind, phrases in PRIORITY_PHRASES.items():
        for phrase in phrases:
            if fuzz.partial_ratio(phrase, clean_txt) >= 82:
                return ind, f"Priority_Fuzzy: {phrase}"
    for ind, keywords in INDUSTRY_MAP.items():
        for kw in keywords:
            if re.search(r"\b" + re.escape(kw) + r"\b", clean_txt):
                if ind == "Media" and kw == "marketing": continue 
                return ind, f"Keyword: {kw}"
    return None, None

def match_ai_response(ai_text):
    if not ai_text: return None
    ai_clean = ai_text.lower().replace("_", " ")
    for key in INDUSTRY_MAP.keys():
        if key.lower().replace("_", " ") in ai_clean: return key
    return None

# ============================================================
# 3. THE WATERFALL
# ============================================================
def classify_row(text, clf, tfidf, client, memory_dict):
    clean_txt = normalize(text)
    if clean_txt in memory_dict: return memory_dict[clean_txt], "Memory_Cache", 1.0
    ind, reason = get_strict_industry(text)
    if ind: return ind, reason, 1.0
    if clf and tfidf:
        try:
            X_vec = tfidf.transform([clean_txt])
            probs = clf.predict_proba(X_vec)[0]
            max_prob = np.max(probs)
            if max_prob >= 0.62: return clf.classes_[np.argmax(probs)], "ML_Brain", max_prob
        except: pass
    if client:
        try:
            allowed = ", ".join(INDUSTRY_MAP.keys())
            prompt = f"Assign ONE: {allowed}. Text: {text}"
            resp = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}], temperature=0.0, max_tokens=20)
            ai_text = resp.choices[0].message.content.strip()
            mapped = match_ai_response(ai_text)
            if mapped: return mapped, "AI_Forced", 1.0
        except: pass
    return "General", "General_Fallback", 0.0

def classify_dataframe(df, clf, tfidf, client, text_col, head_col, comp_col, memory_dict):
    df[text_col] = df.apply(lambda row: f"{row[comp_col]} {row[text_col] if text_col != comp_col else ''}".strip(), axis=1)
    df['headcount_bucket'] = df[head_col].apply(bucket_headcount)
    results = []
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {i: executor.submit(classify_row, row[text_col], clf, tfidf, client, memory_dict) for i, row in df.iterrows()}
        for future in as_completed(futures.values()):
            results.append(future.result())
    df['final_industry'] = [r[0] for r in results]
    df['source'] = [r[1] for r in results]
    df['confidence'] = [r[2] for r in results]
    return df

# ============================================================
# 4. 2026 4-EMAIL GENERATOR (Waqas Signature)
# ============================================================
def get_content_strategy(industry, headcount):
    ind_key = industry if industry in CONTENT_DB else "General"
    hc_key = headcount if headcount in ["1-10", "11-50", "51+"] else "11-50"
    return CONTENT_DB[ind_key][hc_key]

def generate_campaign_text(industry, headcount):
    c = get_content_strategy(industry, headcount)
    portfolio = "https://www.tiksom.co.uk/portfolio"
    
    return f"""
[INITIAL OUTREACH]
Subject: Solving {c['pain']} at {{Company Name}}?

Hi {{First Name}},

I noticed many {industry} teams are currently facing challenges with {c['pain']} due to the 2026 market shifts.

At Tiksom, we help forward-thinking leaders implement {c['sol']} to {c['val']}.

Are you open to a brief chat about how this could work for {{Company Name}}?

Best,
Waqas
Tiksom | {portfolio}

-------------------------------------------------------

[FOLLOW UP 1 - THE VALUE ADD]
Subject: {c['sol']} for {{Company Name}}?

Hi {{First Name}},

Just bubbling this to the top of your inbox. 

We found that for companies in the {industry} sector, manual processes often create bottlenecks. Our {c['sol']} allows you to {c['val']} without hiring more staff.

Worth a 5-minute look?

Best,
Waqas

-------------------------------------------------------

[FOLLOW UP 2 - CASE STUDY/PROOF]
Subject: Real results in {industry}

Hi {{First Name}},

I wanted to share a quick win. We recently helped a similar {industry} client who was struggling with {c['pain']}. 

By deploying our {c['sol']}, they were able to {c['val']} in under 30 days.

I'd love to share the breakdown of how we did it.

Best,
Waqas

-------------------------------------------------------

[FOLLOW UP 3 - THE BREAKUP]
Subject: Permission to close file?

Hi {{First Name}},

I haven't heard back, so I'll assume solving {c['pain']} isn't a priority right now.

I'll close my file for now. Feel free to reach out if you ever need to {c['val']} in the future.

Best,
Waqas
"""