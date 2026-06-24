# ---
# jupyter:
#   jupytext:
#     formats: py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.3
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %%
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

df = pd.read_excel('../data/Telco_customer_churn.xlsx')
print(df.shape)

# Total Charges has blank strings for brand-new customers — coerce to numeric
df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce').fillna(0)
y = df['Churn Value']

# %%
import os
print("Notebook is running from:", os.getcwd())
print("Files here:", os.listdir('.'))

# %%
import glob
print(glob.glob('**/Telco*.xlsx', recursive=True))
print(glob.glob('../**/Telco*.xlsx', recursive=True))

# %%
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

df = pd.read_excel('../data/Telco_customer_churn.xlsx')
print(df.shape)

# Total Charges has blank strings for brand-new customers — coerce to numeric
df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce').fillna(0)
y = df['Churn Value']

# %%
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

df = pd.read_excel('data/Telco_customer_churn.xlsx')
print(df.shape)

df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce').fillna(0)
y = df['Churn Value']

# %%
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

df = pd.read_excel('data/Telco_customer_churn.xlsx')
print(df.shape)

df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce').fillna(0)
y = df['Churn Value']

# %%
# !pip install openpyxl

# %%
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

df = pd.read_excel('data/Telco_customer_churn.xlsx')
print(df.shape)

df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce').fillna(0)
y = df['Churn Value']

# %%
# Pick the features that actually matter for churn
features = ['Tenure Months', 'Monthly Charges', 'Total Charges',
            'Contract', 'Payment Method', 'Internet Service',
            'Senior Citizen', 'Partner', 'Dependents', 'Paperless Billing',
            'Tech Support', 'Online Security']

X = df[features].copy()
# One-hot encode the categoricals so the models can use them
X = pd.get_dummies(X, drop_first=True)
print('Feature matrix:', X.shape)

# %%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)
print('Train churn rate:', round(y_train.mean(),3), '| Test churn rate:', round(y_test.mean(),3))

# %%
logit = LogisticRegression(max_iter=2000, class_weight='balanced')
logit.fit(X_train, y_train)

rf = RandomForestClassifier(n_estimators=300, class_weight='balanced', random_state=42)
rf.fit(X_train, y_train)

for name, model in [('Logistic Regression', logit), ('Random Forest', rf)]:
    pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:,1]
    print(f'\n=== {name} ===')
    print('ROC-AUC:', round(roc_auc_score(y_test, proba),3))
    print(classification_report(y_test, pred, digits=3))

# %%
imp = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False).head(10)
plt.figure(figsize=(8,5))
imp.sort_values().plot(kind='barh', color='#4C72B0')
plt.title('Top 10 churn drivers (Random Forest)')
plt.tight_layout()
plt.savefig('images/churn-drivers.png', dpi=150)
plt.show()
print(imp)

# %%
proba = rf.predict_proba(X_test)[:,1]
res = pd.DataFrame({'y': y_test.values, 'p': proba}).sort_values('p', ascending=False)
res['decile'] = pd.qcut(res['p'].rank(method='first'), 10, labels=False)
lift = res.groupby('decile')['y'].mean()[::-1] / y_test.mean()
plt.figure(figsize=(8,5))
lift.plot(kind='bar', color='#4C72B0')
plt.axhline(1, color='red', ls='--')
plt.title('Lift by risk decile — top decile finds the most churners')
plt.ylabel('Lift vs base rate')
plt.tight_layout()
plt.savefig('images/lift-chart.png', dpi=150)
plt.show()
print('Top-decile lift:', round(lift.iloc[0],2), 'x base rate')

# %%
df.to_csv('data/telco_churn.csv', index=False)
print('Saved')

# %%
