import pandas as pd
import os

# 1. CLEANING DATA
#Open datset with pandas and store it in the df (dataframe) variable
df = pd.read_csv("dataset.csv")

#Extract relevent columns
columns = ["artists", "track_name", "danceability", "energy", "speechiness",
           "acousticness", "instrumentalness", "liveness", "valence", "tempo", "track_genre"]

#Create a new dataframe only with chosen columns
df_selected = df[columns].copy()


numerical_cols = ["danceability", "energy", "speechiness",
                  "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

#Using min-max scaling (based on a formula) normalize numerical varibles to range from 0-1
df_selected[numerical_cols] = (df_selected[numerical_cols] - df_selected[numerical_cols].min()) / \
                              (df_selected[numerical_cols].max() - df_selected[numerical_cols].min())

#Remove any missing values
df_selected = df_selected.dropna()

#Print first 5 ovservations
print(df_selected.head())


#2. SORT BY GENRE
#Create a dictionary where the keys are  genres and the values store a dataframe only containing tracks from that genre
genre_dfs = {genre: df_selected[df_selected["track_genre"] == genre] for genre in df_selected["track_genre"].unique()}

#Create a new folder to store csv files sorted by genre
save_folder = "genres_csv"
os.makedirs(save_folder, exist_ok=True)

#Save each genre into a seperate csv file
for genre, df_genre in genre_dfs.items():
    filename = os.path.join(save_folder, f"{genre.replace(' ', '_').lower()}.csv")
    df_genre.to_csv(filename, index=False)







