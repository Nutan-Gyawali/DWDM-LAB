from sklearn.datasets import load_iris
import numpy as np
import matplotlib.pyplot as plt
from pyclustering.cluster.kmedoids import kmedoids
from sklearn.preprocessing import StandardScaler
from sklearn import metrics
iris_data = load_iris()
x = iris_data.data
y = iris_data.target
print(*x)
print("Actual Group:", *y)
sc = StandardScaler()
sc.fit(x)
sx = sc.transform(x)
initial_medoids = [0, 5, 10]

# Iris dataset has 150 samples, so these are valid indices
km = kmedoids(sx.tolist(), initial_medoids)
km.process()
py = km.get_clusters()
print("Predicted Groups:", py)
labels = np.zeros(len(sx), dtype=int)
for i, cluster in enumerate(py):
    for idx in cluster:
        labels[idx] = i
fig = plt.figure(figsize=(12, 5))
ax = fig.add_subplot(111, projection='3d')
21
colors = ["g", "r", "b"]
markers = ["+", "x", "*"]
for i in range(len(sx)):
    ax.scatter(sx[i][0], sx[i][1], sx[i][2], color=colors[labels[i]], marker=markers[labels[i]])
plt.show()
hs = metrics.homogeneity_score(y, labels)
print("Homogeneity Score:", hs)
sc = metrics.silhouette_score(sx, labels, metric='euclidean')
print("Silhouette Coefficient:", sc)
print("\nNutan Gyawali \n Symbol No: 28387")