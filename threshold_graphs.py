# Testing the creation of user graph
# Testing the best possible threshold value

# Threshold Testing
# value = 0.5 (763 nodes and edges - good runtime)
# value = 0.7 (758 nodes and edges)
# value = 0.9 (722 nodes and edges)
# value = 1.5 (170 nodes)
# value = 1.6 (85 nodes)

# must improve so user doesn't need to add genre (check Janice file)

import os
import numpy as np
import networkx as nx
import pandas as pd

dot_products_folder = "dot_products_csv"
save_folder = "genres_csv"

# I used chatGPT to do functions load.... bcz I had no idea how to use os.path.join :(
def load_dot_product_matrix(genre):
    """Load the dot product matrix from a CSV file."""
    matrix_filename = os.path.join(dot_products_folder, f"{genre}_dot_product.csv")
    return np.loadtxt(matrix_filename, delimiter=",")

# chatGPT
def load_track_names(genre):
    """Load song names from the original genre CSV file."""
    file_path = os.path.join(save_folder, f"{genre}.csv")
    df_genre = pd.read_csv(file_path)
    return df_genre["track_name"].tolist()

def create_user_song_graph(genre, user_song, threshold=1.6):
    """Create a graph where the user song is Node 1, connected to similar songs."""

    G = nx.Graph()

    # Loading the data
    similarity_matrix = load_dot_product_matrix(genre)
    track_names = load_track_names(genre)

    if user_song not in track_names: # this can be our precondition that song must exist in the csv
        raise ValueError(f"User song '{user_song}' not found in the genre '{genre}'.")

    # Find the index of the user song
    user_index = track_names.index(user_song)

    # Find genre from

    # Add the user song as a node
    G.add_node(user_song)

    # Connect the user song to similar songs
    num_songs = len(track_names)
    for i in range(num_songs):
        if i != user_index:  # Avoid self-looping??? I had to ask chatGPT since I kept getting error
            similarity_score = similarity_matrix[user_index, i]
            if similarity_score > threshold:
                G.add_edge(user_song, track_names[i], weight=similarity_score)

    return G

# Example usage:
genre = "pop"  # Choose a genre
user_song = "Blinding Lights"  # Example user-selected song

graph = create_user_song_graph(genre, user_song)

# Print graph info / you can't use info function anymore networkX no longer supports
print(f"Number of nodes: {graph.number_of_nodes()}")

print(f"Number of edges: {graph.number_of_edges()}")

print("Connected songs:", list(graph.neighbors(user_song)))
