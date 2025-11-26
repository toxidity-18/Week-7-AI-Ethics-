

# -----------------------------
# Step 1: Import Libraries
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from aif360.datasets import BinaryLabelDataset
from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
from aif360.algorithms.preprocessing import Reweighing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# -----------------------------
# Step 2: Load COMPAS Dataset
# -----------------------------
data = pd.read_csv('data/compas-scores-two-years.csv')

# -----------------------------
# Step 3: Encode Categorical Variables
# -----------------------------
# Encode race: Privileged = Caucasian (1), Unprivileged = African-American (0)
data['race'] = data['race'].apply(lambda x: 1 if x == 'Caucasian' else 0)

# Encode charge degree: Felony = 1, Misdemeanor = 0
data['c_charge_degree'] = data['c_charge_degree'].apply(lambda x: 1 if x == 'F' else 0)

# Ensure target label is numeric (0/1)
data['two_year_recid'] = data['two_year_recid'].astype(int)

# -----------------------------
# Step 4: Select Features & Split Data
# -----------------------------
features = ['age', 'priors_count', 'c_charge_degree']
X = data[features]
y = data['two_year_recid']
protected_attr = 'race'

X_train, X_test, y_train, y_test, protected_train, protected_test = train_test_split(
    X, y, data[protected_attr], test_size=0.3, random_state=42
)

# -----------------------------
# Step 5: Create BinaryLabelDataset
# -----------------------------
train_bld = BinaryLabelDataset(
    df=pd.concat([X_train, y_train, protected_train], axis=1),
    label_names=['two_year_recid'],
    protected_attribute_names=['race']
)

test_bld = BinaryLabelDataset(
    df=pd.concat([X_test, y_test, protected_test], axis=1),
    label_names=['two_year_recid'],
    protected_attribute_names=['race']
)

# -----------------------------
# Step 6: Examine Bias in Training Data
# -----------------------------
metric_train = BinaryLabelDatasetMetric(
    train_bld,
    privileged_groups=[{'race':1}],
    unprivileged_groups=[{'race':0}]
)

print("=== Training Data Bias ===")
print("Disparate Impact:", metric_train.disparate_impact())
print("Mean Difference:", metric_train.mean_difference())

# -----------------------------
# Step 7: Apply Reweighing Bias Mitigation
# -----------------------------
rw = Reweighing(
    unprivileged_groups=[{'race':0}],
    privileged_groups=[{'race':1}]
)
train_bld_rw = rw.fit_transform(train_bld)

# -----------------------------
# Step 8: Train Logistic Regression
# -----------------------------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

lr = LogisticRegression(solver='liblinear')
lr.fit(X_train_scaled, y_train, sample_weight=train_bld_rw.instance_weights)

# -----------------------------
# Step 9: Predict on Test Set
# -----------------------------
y_pred = lr.predict(X_test_scaled)

# -----------------------------
# Step 10: Evaluate Fairness Metrics
# -----------------------------
test_bld_pred = test_bld.copy()
test_bld_pred.labels = y_pred.reshape(-1,1)

metric_test = ClassificationMetric(
    test_bld,
    test_bld_pred,
    unprivileged_groups=[{'race':0}],
    privileged_groups=[{'race':1}]
)

print("\n=== Test Data Fairness Metrics ===")
print("Disparate Impact:", metric_test.disparate_impact())
print("Equal Opportunity Difference:", metric_test.equal_opportunity_difference())
print("False Positive Rate Difference:", metric_test.false_positive_rate_difference())

# -----------------------------
# Step 11: Visualize Disparities
# -----------------------------
labels = ['Disparate Impact', 'Equal Opportunity Diff', 'FPR Difference']
values = [
    metric_test.disparate_impact(),
    metric_test.equal_opportunity_difference(),
    metric_test.false_positive_rate_difference()
]

plt.figure(figsize=(8,5))
plt.bar(labels, values, color=['blue', 'green', 'red'])
plt.title("Fairness Metrics After Reweighing")
plt.ylabel("Metric Value")
plt.savefig('figures/fairness_metrics.png')
plt.show()

print("\nAudit complete! Figures saved in 'figures/' folder.")
