import pandas as pd

#Open datset with pandas and store it in the df (dataframe) variable
df = pd.read_csv("dataset.csv")

#Extract relevent columns
columns = ["artists", "track_name", "danceability", "energy", "speechiness",
           "acousticness", "instrumentalness", "liveness", "valence", "tempo"]

#Create a new dataframe only with chosen columns
df_selected = df[columns].copy()

#Normalize tempo
df_selected["tempo"] = df_selected["tempo"] / 243

#Remove any missing values
df_selected = df_selected.dropna()

#Print first 5 ovservations
print(df_selected.head())







