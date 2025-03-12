from music_graph import MusicGraph
import pandas as pd
import numpy as np
import os

genre_folder = "genres_csv"
dot_products_folder = "dot_products_csv"
graphs_folder = "graphs"
os.makedirs(graphs_folder, exist_ok=True)

THRESHOLD = 0.5 #we can discuss this

for genre_file in os.listdir(genre_folder):
    if genre_file.endswith(".csv"):
        genre_name = genre_file.replace(".csv", "")
        print(f" Processing genre: {genre_name}")

        # Load the genre CSV to get song names
        df_genre = pd.read_csv(os.path.join(genre_folder, genre_file))
        songs = df_genre['track_name'].tolist()  # You can replace 'track_name' with 'id' if you prefer

        # Load the corresponding dot product matrix
        dot_product_file = os.path.join(dot_products_folder, f"{genre_name}_dot_product.csv")
        if not os.path.exists(dot_product_file):
            print(f" The dot product file for {genre_name} is not found. Skipping this genre.")
            continue
        matrix = np.loadtxt(dot_product_file, delimiter=',')

        # Initialize graph
        G = MusicGraph()

        # Add songs as vertices
        for song in songs:
            G.add_vertex(song)

        # Add edges based on similarity threshold
        for i in range(len(songs)):
            for j in range(i + 1, len(songs)):
                similarity = matrix[i][j]
                if similarity > THRESHOLD:
                    G.add_edge(songs[i], songs[j], similarity)

        # Save graph as NetworkX graph for visualization and reuse
        nx_graph = G.to_networkx()
        nx.write_gpickle(nx_graph, os.path.join(graphs_folder, f"{genre_name}_graph.gpickle"))
        print(f" Graph for '{genre_name}' created and saved.")

print("All genre graphs processed successfully.")
