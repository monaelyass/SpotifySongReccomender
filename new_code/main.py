import pandas as pd
import numpy as np
from music_graph import MusicGraph
import music_graph


class MusicRecommender:
    """
    A class to manage music recommendations based on genre and song similarity.

    Instance Attributes:
        - df: The original dataset of songs
        - normalized_df: Normalized version of the dataset
    """

    def __init__(self, dataset: str):
        """
        Initialize the music recommender with a dataset.

        Args:
            dataset_path (str): Path to the CSV file containing music data
        """
        self.df = pd.read_csv(dataset)

        columns = ["artists", "track_name", "danceability", "energy", "speechiness",
                   "acousticness", "instrumentalness", "liveness", "valence", "tempo", "track_genre"]

        self.normalized_df = self.df[columns].copy()

        numerical_cols = ["danceability", "energy", "speechiness",
                          "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

        self.normalized_df[numerical_cols] = (self.normalized_df[numerical_cols] - self.normalized_df[
            numerical_cols].min()) / \
                                             (self.normalized_df[numerical_cols].max() - self.normalized_df[
                                                 numerical_cols].min())

        self.normalized_df = self.normalized_df.dropna()

    def find_song_genre(self, song_name: str, song_artist: str) -> str:
        """
        Find the genre of a given song.

        Precondition:
        - Song must be in self.df
        """
        for index, row in self.df.iterrows():
            if row["track_name"] == song_name and row["artists"] == song_artist:
                print(row["track_genre"])
                return row["track_genre"]
        return None



    def create_genre_graph(self, genre: str) -> MusicGraph:
        """
        Create a music graph with songs of a specific genre.
        """
        genre_songs = self.normalized_df[self.normalized_df["track_genre"] == genre]

        g = MusicGraph()

        for index, row in genre_songs.iterrows():
            v = row[["danceability", "energy", "speechiness",
                     "acousticness", "instrumentalness",
                     "liveness", "valence", "tempo"]].values

            g.add_vertex(row["track_name"], v)

        songs = genre_songs["track_name"].tolist()

        for i in range(len(songs)):
            for j in range(i + 1, len(songs)):
                song1_title = songs[i]
                song2_title = songs[j]

                similarity = g.get_similarity_score(song1_title, song2_title)

                if similarity > 0.7:
                    g.add_edge(song1_title, song2_title, similarity)

        return g
    def get_recommendations(self, song_name: str, song_artist: str, limit: int = 5) -> list[str]:
        """
        Get song recommendations based on a given song and artist
        """
        genre = self.find_song_genre(song_name, song_artist)
        if genre == None:
            return "Invalid Song Input"

        genre_graph = self.create_genre_graph(genre)

        recommendations = genre_graph.recommend_songs(song_name, limit)

        return recommendations


if __name__ == "__main__":
    recommender = MusicRecommender("dataset.csv")

    user_song = input("Enter your song: ")
    user_artist = input("Enter the artist: ")
    print(recommender.get_recommendations(user_song, user_artist))

    # How to visualize genre graphs with the last 2 functions 
    genre = recommender.find_song_genre(user_song, user_artist)
    if genre is not None:
        genre_graph = recommender.create_genre_graph(genre)

        # Step 1: Convert to NetworkX and print nodes/edges
        nx_graph = genre_graph.to_networkx()
        print("Nodes:", list(nx_graph.nodes))
        print("Edges:", list(nx_graph.edges))

        # Step 2: Show the graph visualization
        genre_graph.show_graph()


