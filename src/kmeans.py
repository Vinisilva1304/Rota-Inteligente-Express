
import random, math

def distance(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def initialize_centroids(points, k):
    # choose k distinct random points as initial centroids
    pts = points[:]
    random.shuffle(pts)
    return pts[:k]

def assign_clusters(points, centroids):
    clusters = [[] for _ in centroids]
    for p in points:
        dists = [distance(p, c) for c in centroids]
        idx = min(range(len(dists)), key=lambda i: dists[i])
        clusters[idx].append(p)
    return clusters

def recompute_centroids(clusters):
    new = []
    for cluster in clusters:
        if not cluster:
            new.append((0,0))
            continue
        sx = sum(p[0] for p in cluster)
        sy = sum(p[1] for p in cluster)
        new.append((sx/len(cluster), sy/len(cluster)))
    return new

def kmeans(points, k=2, max_iters=100):
    centroids = initialize_centroids(points, k)
    for _ in range(max_iters):
        clusters = assign_clusters(points, centroids)
        new_centroids = recompute_centroids(clusters)
        if all(math.isclose(new_centroids[i][0], centroids[i][0]) and math.isclose(new_centroids[i][1], centroids[i][1]) for i in range(k)):
            break
        centroids = new_centroids
    return centroids, clusters
