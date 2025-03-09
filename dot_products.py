import numpy as np
import pandas as pd
import os

# make a new folder for all dot-product matrix csv files to be stored in
save_folder = "genres_csv"
dot_products_folder = "dot_product_matrices"
os.makedirs(dot_products_folder, exist_ok=True)


# specifying the NUMERICAL columns used for similarity calculations
numerical_cols = ["danceability", "energy", "speechiness",
                  "acousticness", "instrumentalness", "liveness", "valence", "tempo"]


def dot_product(genre: str):
    ''' create a new file within "dot_product_matrices" folder
    the file contains the dot-product matrix for the songs in genre '''

    # get the csv file path of the genre
    folder = 'genres_csv'
    file_name = f'{genre}.csv'
    file_path = os.path.join(folder, file_name)

    # read said csv file
    genre_data = pd.read_csv(file_path)

    # make the similarity score marix
    song_vectors = genre_data[numerical_cols].to_numpy()
    dot_product_matrix = np.dot(song_vectors, song_vectors.T)

    # Save the matrix as a CSV file for later use
    dot_product_filename = f'{genre}_matrix.csv'
    dot_product_path = os.path.join(dot_products_folder, dot_product_filename)

    # Save the dot product matrix to the specified path
    np.savetxt(dot_product_path, dot_product_matrix, delimiter=",")

genre = 'hip-hop'
dot_product(genre)

# TO DO: Make a version of this function which returns a dictionary of { (SongA: SongB): similarityscore } rather than
# creating a file

# See if making a dictionary would cause too high runtime

# but do not delete this version because I want to compare them to see which works better

