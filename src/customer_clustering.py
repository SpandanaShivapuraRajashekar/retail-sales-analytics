import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Load existing RFM customer data
df = pd.read_csv("reports/customer_rfm_segments.csv")

# Select RFM features
features = ["Recency", "Frequency", "Monetary"]
X = df[features].copy()

# Reduce skewness in Frequency and Monetary
X["Frequency"] = np.log1p(X["Frequency"])
X["Monetary"] = np.log1p(X["Monetary"])

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Test different numbers of clusters
results = []

for k in range(2, 7):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)

    results.append((k, score))
    print(f"Clusters: {k}, Silhouette Score: {score:.4f}")

# Select the best cluster count
best_k = max(results, key=lambda item: item[1])[0]

# Train final model
final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["ML_Cluster"] = final_model.fit_predict(X_scaled)

# Save customer clustering results
Path("reports").mkdir(exist_ok=True)
df.to_csv("reports/customer_ml_clusters.csv", index=False)

# Create cluster summary
summary = df.groupby("ML_Cluster").agg(
    Customers=("CustomerID", "count"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Average_Monetary=("Monetary", "mean")
).round(2)

summary.to_csv("reports/ml_cluster_summary.csv")

print("\n" + "=" * 55)
print("K-MEANS CUSTOMER CLUSTERING")
print("=" * 55)
print("Best number of clusters:", best_k)
print("\nCluster summary:")
print(summary.to_string())
print("\nML clustering completed successfully!")
