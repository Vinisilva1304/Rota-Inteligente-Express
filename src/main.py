
import csv, os, math
import sys, os
sys.path.append(os.path.dirname(__file__))
from src import graph, kmeans

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'outputs')

def read_coords(csv_path):
    coords = {}
    with open(csv_path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            coords[row['point']] = (float(row['lat']), float(row['lon']))
    return coords

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    base_path = os.path.join(DATA_DIR, 'base_graph.csv')
    ext_path = os.path.join(DATA_DIR, 'extended_graph.csv')
    deliveries_path = os.path.join(DATA_DIR, 'deliveries.csv')

    # 1) Base graph
    G_base = graph.read_graph_from_csv(base_path)
    # run A* from Centro to Bairro C
    coords = read_coords(deliveries_path)
    path, cost = graph.a_star(G_base, 'Centro', 'Bairro C', coords=coords)
    with open(os.path.join(OUT_DIR, 'routes.txt'), 'w', encoding='utf-8') as f:
        f.write('--- Base Graph: Centro -> Bairro C ---\\n')
        f.write(f'Path: {path}\\nCost (minutes): {cost}\\n\\n')

    # plot base graph and path
    graph.plot_graph(G_base, path=path, output_path=os.path.join(OUT_DIR, 'graph_base.png'))

    # 2) Extended graph
    G_ext = graph.read_graph_from_csv(ext_path)
    path2, cost2 = graph.a_star(G_ext, 'Centro', 'Bairro D', coords=coords)
    with open(os.path.join(OUT_DIR, 'routes.txt'), 'a', encoding='utf-8') as f:
        f.write('--- Extended Graph: Centro -> Bairro D ---\\n')
        f.write(f'Path: {path2}\\nCost (minutes): {cost2}\\n\\n')
    graph.plot_graph(G_ext, path=path2, output_path=os.path.join(OUT_DIR, 'graph_extended.png'))

    # 3) K-Means on deliveries (use lat/lon)
    pts = []
    with open(deliveries_path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            pts.append((float(row['lat']), float(row['lon'])))

    centroids, clusters = kmeans.kmeans(pts, k=3)
    # save clusters image
    try:
        import matplotlib.pyplot as plt
        plt.figure(figsize=(5,5))
        for i, cluster in enumerate(clusters):
            xs = [p[1] for p in cluster]  # lon
            ys = [p[0] for p in cluster]  # lat
            plt.scatter(xs, ys)
        # plot centroids
        cx = [c[1] for c in centroids]
        cy = [c[0] for c in centroids]
        plt.scatter(cx, cy, marker='x')
        plt.title('Clusters de Entregas (lon/lat)')
        plt.xlabel('Longitude')
        plt.ylabel('Latitude')
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, 'clusters.png'))
        plt.close()
    except Exception as e:
        print('Não foi possível gerar figura de clusters:', e)

    print('Execução finalizada. Verifique a pasta outputs para imagens e routes.txt')

if __name__ == '__main__':
    main()