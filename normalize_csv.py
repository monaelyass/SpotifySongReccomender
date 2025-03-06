import pandas as pd

#Open datset with pandas and store it in the df (dataframe) variable
df = pd.read_csv("dataset.csv")

#Extract relevent columns
columns = ["artists", "track_name", "danceability", "energy", "speechiness",
           "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

#Create a new dataframe only with chosen columns
df_selected = df[columns].copy()


numerical_cols = ["danceability", "energy", "speechiness",
                  "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

#Using min-max scaling normalize numerical varibles to range from 0-1
df_selected[numerical_cols] = (df_selected[numerical_cols] - df_selected[numerical_cols].min()) / \
                              (df_selected[numerical_cols].max() - df_selected[numerical_cols].min())

#Remove any missing values
df_selected = df_selected.dropna()

#Print first 5 ovservations
print(df_selected.head())







