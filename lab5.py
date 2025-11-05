from sklearn.linear_model import LogisticRegression

# tiny dataset: (url, label)  label: 1=phish, 0=legit
data = [
  ("https://example.com", 0),
  ("http://google.com", 1),
  ("https://bank.com", 0),
  ("http://verify@evil.com", 1),
  ("http://login-secure.com", 1),
  ("http://long-suspicious-url.example.com/path", 1)
]

# simple features
feat = lambda u: [len(u), u.count('.'), ('@' in u)*1, ('https' in u)*1, ('-' in u)*1]
X = [feat(u) for u,_ in data]
y = [label for _,label in data]

# train a tiny model (Logistic Regression)
model = LogisticRegression(solver='liblinear').fit(X[:4], y[:4])  # train on first 4 examples

# predictions (uses the trained model)
for u,_ in data:
    print(u, "->", ["LEGIT","PHISH"][model.predict([feat(u)])[0]])
