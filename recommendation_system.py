"""
Music Recommendation System (FINAL VERSION with pickle support)

Features:
- Find most similar song based on graph edge weights.
- Generate a playlist using random walk through graph.
- Automatic song search across genres.
- Ready for visualization or GUI in future.
"""

import os
import pickle
import networkx as nx
import random

# ----------- Folder Setup -----------

graphs_folder = "graphs"  # Graphs saved as .pkl


# ----------- Load Graphs Function -----------

def load_graphs():
    """Load graphs saved as .pkl files."""
    loaded_graphs = {}
    for file in os.listdir(graphs_folder):
        if file.endswith("_graph.pkl"):
            genre = file.replace("_graph.pkl", "")
            with open(os.path.join(graphs_folder, file), 'rb') as f:
                graph = pickle.load(f)
            loaded_graphs[genre] = graph
    print(f"✅ {len(loaded_graphs)} graphs loaded successfully.\n")
    return loaded_graphs


# ----------- Find Genre of Song -----------

def find_genre_of_song(song_name, graphs):
    """Find which genre graph contains the song (case-insensitive)."""
    song_name = song_name.strip().lower()
    for genre, graph in graphs.items():
        for song in graph.nodes:
            if song.strip().lower() == song_name:
                return genre
    return None


# ----------- Find Most Similar Song -----------

def find_most_similar_song(graph, song_name):
    """Return the most similar song based on edge weight (dot product similarity)."""
    if song_name not in graph:
        return None
    neighbors = graph[song_name]
    if not neighbors:
        return None
    # Return neighbor with highest edge weight
    most_similar = max(neighbors.items(), key=lambda x: x[1]['weight'])[0]
    return most_similar


# ----------- Random Walk Playlist -----------

def random_walk_playlist(graph, start_song, length=10):
    """Generate playlist using random walk from start_song."""
    current_song = start_song
    playlist = [current_song]

    for _ in range(length - 1):
        neighbors = list(graph.neighbors(current_song))
        if not neighbors:
            print(f"⚠️ No more neighbors from '{current_song}'. Ending playlist early.")
            break
        current_song = random.choice(neighbors)
        playlist.append(current_song)

    return playlist


# ----------- User Interface -----------

def user_interface(graphs):
    """Interactive prompt for song recommendation and playlist generation."""
    print("🎵 Welcome to the Music Recommendation System 🎵")
    song_input = input("Enter a song name to get recommendations: ").strip()

    # Step 1: Find genre
    genre = find_genre_of_song(song_input, graphs)
    if not genre:
        print("❌ Song not found in any genre. Please check spelling or try another song.")
        return

    print(f"✅ Found song in genre: {genre}")

    graph = graphs[genre]

    # Step 2: Find most similar song
    similar_song = find_most_similar_song(graph, song_input)
    if similar_song:
        print(f"\n🎧 Most similar song to '{song_input}': {similar_song}")
    else:
        print("\n⚠️ No similar songs found.")

    # Step 3: Generate playlist using random walk
    playlist = random_walk_playlist(graph, song_input, length=10)
    print("\n🎶 Recommended Playlist:")
    for idx, song in enumerate(playlist, 1):
        print(f"{idx}. {song}")

    print("\n✨ Enjoy your personalized playlist! ✨")


# ----------- Main Runner -----------

if __name__ == "__main__":
    genre_graphs = load_graphs()
    user_interface(genre_graphs)
