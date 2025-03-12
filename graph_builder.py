"""
Graph Builder for Music Recommendation System (FINAL FIX WITH PICKLE)

- Reads genre-separated CSV files.
- Loads precomputed dot product matrices.
- Builds graphs of songs based on similarity.
- Saves graphs using pickle for later use.
"""

import os
import pandas as pd
import numpy as np
import networkx as nx
import pickle  # ✅ Correct way to save/load graphs
from music_graph import MusicGraph  # Your existing graph class

# ----------- Folder Setup -----------

genre_folder = "genres_csv"
dot_products_folder = "dot_products_csv"
graphs_folder = "graphs"

os.makedirs(graphs_folder, exist_ok=True)  # Ensure output folder exists

THRESHOLD = 0.5  # Similarity threshold to create edges


# ----------- Graph Building Process -----------

for genre_file in os.listdir(genre_folder):
    if genre_file.endswith(".csv"):
        genre_name = genre_file.replace(".csv", "")
        print(f"\n🔹 Processing genre: {genre_name}")

        # Step 1: Load songs in the genre
        genre_csv_path = os.path.join(genre_folder, genre_file)
        df_genre = pd.read_csv(genre_csv_path)
        songs = df_genre['track_name'].tolist()  # Make sure this matches your CSV column

        # Step 2: Load corresponding dot product matrix
        dot_file = os.path.join(dot_products_folder, f"{genre_name}_dot_product.csv")
        if not os.path.exists(dot_file):
            print(f"❌ Dot product for {genre_name} not found. Skipping.")
            continue

        matrix = np.loadtxt(dot_file, delimiter=',')
        print(f"✅ Loaded {len(songs)} songs and dot product matrix for {genre_name}.")

        # Step 3: Initialize MusicGraph
        G = MusicGraph()

        # Step 4: Add songs as vertices
        for song in songs:
            G.add_vertex(song)

        # Step 5: Add edges based on similarity threshold
        for i in range(len(songs)):
            for j in range(i + 1, len(songs)):
                similarity = matrix[i][j]
                if similarity > THRESHOLD:
                    G.add_edge(songs[i], songs[j], similarity)

        # Step 6: Convert to NetworkX graph and save using pickle
        nx_graph = G.to_networkx()
        save_path = os.path.join(graphs_folder, f"{genre_name}_graph.pkl")
        with open(save_path, 'wb') as f:
            pickle.dump(nx_graph, f)  # ✅ Saving graph with pickle
        print(f"✅ Graph for '{genre_name}' saved to {save_path}.")

print("\n🎉 All graphs built and saved successfully!")
