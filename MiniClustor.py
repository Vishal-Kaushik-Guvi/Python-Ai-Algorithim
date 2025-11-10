import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Generate random data points (2D)
np.random.seed(0)
X = np.random.rand(20, 2)  # 20 samples with 2 features (x, y)

# Apply K-Means Clustering (3 clusters)
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(X)

# Get predicted cluster labels
labels = kmeans.labels_

# Get cluster centers
centers = kmeans.cluster_centers_

# Plot the clusters
plt.figure(figsize=(7,5))
plt.scatter(X[:,0], X[:,1], c=labels, cmap='viridis', s=80)
plt.scatter(centers[:,0], centers[:,1], c='red', s=200, marker='X', label='Centroids')

plt.title("Simple K-Means Clustering Example")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
