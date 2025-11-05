import re
import pandas as pd

# ===== (a) Identify PII =====
data = {
    "Name": ["Alice", "Bob", "Charlie", "Alice"],
    "Email": ["alice@mail.com", "bob@mail.com", "charlie@mail.com", "alice@mail.com"],
    "Phone": ["9876543210", "8765432109", "7654321098", "9876543210"],
    "Age": [25, 26, 25, 26],
    "Disease": ["Flu", "Cold", "Flu", "Cold"]
}
df = pd.DataFrame(data)
print("\nOriginal Data:\n", df)

# Highlight PII using regex
def detect_pii(val):
    if re.match(r"[^@]+@[^@]+\.[^@]+", str(val)): return "Email"
    if re.match(r"\d{10}$", str(val)): return "Phone"
    return None

print("\nDetected PII elements:")
for col in df.columns:
    for v in df[col]:
        t = detect_pii(v)
        if t: print(f"{col}: {v} -> {t}")

# ===== (b) Apply k-Anonymity =====
# Mask names & phones to make groups
df["Name"] = df["Name"].apply(lambda x: x[0] + "***")   # generalize name
df["Phone"] = df["Phone"].apply(lambda x: str(x)[:3] + "*******")  # mask phone
df["Age"] = df["Age"].apply(lambda x: "20-30")          # generalize range

print("\nAfter k-Anonymity:\n", df)

# Simple re-identification risk (unique rows before vs after)
risk_before = len(df.drop_duplicates()) / len(df)
risk_after = len(df.drop_duplicates(subset=["Age","Disease"])) / len(df)
print(f"\nRe-identification Risk before: {risk_before:.2f}, after: {risk_after:.2f}")


