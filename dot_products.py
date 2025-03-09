import numpy as np
import pandas as pd
import os

# Make a new folder for storing the similarity scores
save_folder = "genres_csv"
dot_products_folder = "dot_products_csv"

os.makedirs(dot_products_folder, exist_ok=True)

# specifying the NUMERICAL columns used for similarity calculations
numerical_cols = ["danceability", "energy", "speechiness",
                  "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

# Iterate through each genre CSV file
for filename in os.listdir(save_folder): # os.listdir(save_folder) Gets all the files in genres.csv
    if filename.endswith(".csv"): # so that we only provess csv files
        # Extract genre name from filename
        genre = filename.replace(".csv", "").replace("_", " ").lower()
        # These replacements turned something like "hip_hop.csv" into "hip hop".

        # Load the genre dataset
        file_path = os.path.join(save_folder, filename) # contstruct the path
        df_genre = pd.read_csv(file_path) # load the genre's dataset into a Pandas dataframe

        # Check if there are at least two songs for comparison since dot product requires pairs
        if df_genre.shape[0] > 1:
            # Convert numerical features into an array
            song_vectors = df_genre[numerical_cols].to_numpy() # convert into a numPy array to make calculations easier

            # Make the dot product similarity matrix
            dot_product_matrix = np.dot(song_vectors, song_vectors.T) # compute dot product between all song pairs

        # for example:

        # SONG      Song1       Song2       Song3

        # Song1     1.0          0.8         0.2

        # Song2     0.1         0.3          0.9

        # Song3     0.9         1.0          0.6

            # saving the dot product matric in a csv file
            matrix_filename = os.path.join(dot_products_folder, f"{genre}_dot_product.csv")
            np.savetxt(matrix_filename, dot_product_matrix, delimiter=",")

            print(f"Saved dot product matrix for {genre} in '{dot_products_folder}'")
        else: # when there is only one song in the genre

            print(f"Skipping {genre}, not enough songs to compute similarity.")


# to run : run normalize_csv.py first THEN vectors.py - should i just add this to
# normalize csv.py file for simplicity?
