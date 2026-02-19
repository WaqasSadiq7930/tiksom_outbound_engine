# test_engine.py
import pandas as pd
from tiksom_industry_engine import classify_row, normalize, INDUSTRY_MAP

print("🚀 Starting Diagnostics...")

# 1. Test Normalizer
raw_text = "Tiksom Limited - Email Marketing Agency"
clean = normalize(raw_text)
print(f"\n[TEST 1] Normalizer:\nRaw: '{raw_text}'\nClean: '{clean}'")

# 2. Test Keywords
print("\n[TEST 2] Keyword Matching:")
# Let's test a known case
test_case = "finom inc financial services"
matched_kw = "None"
for ind, kws in INDUSTRY_MAP.items():
    for k in kws:
        if k in test_case:
            matched_kw = k
            break
print(f"Test Text: '{test_case}'")
print(f"Matched Keyword: '{matched_kw}' (Should be 'financial' or 'services')")

# 3. Test Full Classification
print("\n[TEST 3] Engine Classification:")
res, src, conf = classify_row(test_case, None, None, None, {})
print(f"Result: {res} | Source: {src} | Conf: {conf}")

print("\n-----------------------------")
if src == "Keyword":
    print("✅ GREAT! Keywords are working.")
else:
    print("❌ CRITICAL FAIL: Keywords not detected.")