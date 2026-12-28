import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import numpy as np

# Load customer clustering results
df = pd.read_csv("reports/customer_ml_clusters.csv")

# Prepare RFM features
X = df[["Recency", "Frequency", "Monetary"]].copy()

X["Frequency"] = np.log1p(X["Frequency"])
X["Monetary"] = np.log1p(X["Monetary"])

# Standardise features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create 2D PCA projection for visualisation
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

df["PCA1"] = X_pca[:, 0]
df["PCA2"] = X_pca[:, 1]

Path("dashboards").mkdir(exist_ok=True)

# Chart 1: Customer distribution
cluster_counts = df["ML_Cluster"].value_counts().sort_index()

plt.figure(figsize=(9, 6))
cluster_counts.plot(kind="bar")
plt.title("Customer Distribution by ML Cluster")
plt.xlabel("ML Cluster")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("dashboards/ml_cluster_distribution.png", dpi=300)
plt.close()

# Chart 2: PCA cluster visualisation
plt.figure(figsize=(10, 7))

for cluster in sorted(df["ML_Cluster"].unique()):
    subset = df[df["ML_Cluster"] == cluster]

    plt.scatter(
        subset["PCA1"],
        subset["PCA2"],
        label=f"Cluster {cluster}",
        alpha=0.55,
        s=18
    )

plt.title("Customer Segmentation - K-Means Clusters (PCA)")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.tight_layout()
plt.savefig("dashboards/ml_customer_clusters_pca.png", dpi=300)
plt.close()

print("ML visualisations created successfully!")
print("PCA explained variance:",
      round(pca.explained_variance_ratio_.sum() * 100, 2), "%")
print("\nSaved files:")
print("dashboards/ml_cluster_distribution.png")
print("dashboards/ml_customer_clusters_pca.png")
