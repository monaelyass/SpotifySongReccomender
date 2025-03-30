import tkinter as tk
from tkinter import ttk
import threading
import time
from main import MusicRecommender

class MusicRecommenderApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Music Recommender")
        self.geometry("1600x1000")
        self.configure(bg="black")

        self.song_name = None
        self.artist_name = None
        self.recommender = MusicRecommender("dataset.csv")

        self.show_front_page()

    def show_front_page(self):

        self.clear_screen()
        frame = tk.Frame(self, width=99999, height=10, background='#62c21f', pady = 10)
        frame.pack(pady=(10, 10))

        title = tk.Label(self, text="Spotify Music Recommender", font=("Impact", 80, 'bold'), fg="#62c21f", bg='black', anchor=tk.CENTER)
        title.pack(pady=(250,0))

        start_button = tk.Button(self, text="Click to Start!", command=self.show_song_input_page, font=("Arial", 40, 'bold'))
        start_button.pack(pady=(100,0))

        frame = tk.Frame(self, width=99999, height=10, background='#62c21f', pady = 10)
        frame.pack(padx=10, pady=190)




    def show_song_input_page(self):
        self.clear_screen()

        frame = tk.Frame(self, width=99999, height=10, background='#62c21f', pady = 10)
        frame.pack(padx=10, pady=10)

        label = tk.Label(self, text="Input Your Song", font=("Arial", 40), fg="white", bg="black", borderwidth=10)
        label.pack(pady=(300,0))

        self.song_entry = tk.Entry(self, font=("Arial", 30), bg="gray20", fg="white", relief="solid", bd=2, insertbackground="white")
        self.song_entry.pack(pady=10)
        self.song_entry.focus_set()

        submit_button = tk.Button(self, text="Next", command=self.show_artist_input_page, font=("Arial", 20), bg="gray", fg="#1DB954")
        submit_button.pack(pady=20)


    def show_artist_input_page(self):

        self.song_name = self.song_entry.get()
        self.clear_screen()

        frame = tk.Frame(self, width=99999, height=10, background='#62c21f', pady = 10)
        frame.pack(padx=10, pady=10)

        label = tk.Label(self, text="Input Your Artist", font=("Arial", 40), fg="white", bg="black", borderwidth=10)
        label.pack(pady=(300,0))

        self.artist_entry = tk.Entry(self, font=("Arial", 30), bg="gray20", fg="white", relief="solid", bd=2, insertbackground="white")
        self.artist_entry.pack(pady=10)
        self.artist_entry.focus_set()

        submit_button = tk.Button(self, text="Generate", command=self.show_loading_page, font=("Arial", 20), bg="gray", fg="#1DB954")
        submit_button.pack(pady=20)

    def show_loading_page(self):
        self.artist_name = self.artist_entry.get()
        self.clear_screen()

        progress_bar = ttk.Progressbar(self, orient="horizontal", length=500, mode="indeterminate")
        progress_bar.pack(pady=(350, 20))

        label = tk.Label(self, text="Generating...", font=("Arial", 40), fg="#1DB954", bg="black")
        label.pack(pady=10)

        progress_bar.start()

        threading.Thread(target=self.generate_recommendations, args=(progress_bar,)).start()

    def generate_recommendations(self, progress_bar):
        time.sleep(2)

        recommendations = self.recommender.get_recommendations(self.song_name, self.artist_name)

        progress_bar.stop()
        self.show_recommendations_page(recommendations)

    def show_recommendations_page(self, recommendations):
        self.clear_screen()

        if recommendations == "Invalid Song Input":
            label = tk.Label(self, text="Invalid Song Input. Please try again.", font=("Arial", 40), fg="red", bg="black")
            label.pack(pady=(300,0))

            retry_button = tk.Button(self, text="Try Again", command=self.show_song_input_page, font=("Arial", 30), bg="gray", fg="black")
            retry_button.pack(pady=40)
            return

        self.show_top_songs_frame(recommendations)
        self.show_similarity_graph()


    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_top_songs_frame(self, recommendations):
        self.configure(bg="#62c21f")
        frame1 = tk.Frame(self, background='black', height=950, width=1600/2-40, borderwidth=10, border= 6)
        frame1.pack(side='left', padx=(25,12))
        frame1.pack_propagate(False)

        label = tk.Label(frame1, text="TOP 5 SONGS", font=("Impact", 60), fg="#62c21f", bg="black")
        label.pack(pady=(90,30))

        for i, song in enumerate(recommendations, start=1):
            song_label = tk.Label(frame1, text=f"{i}. {song}", font=("Arial", 30), fg="white", bg="black")
            song_label.pack(pady=(20,0))



# in progress - frame to display graph to user
    def show_similarity_graph(self):
        # TODO: finish this and make it generate the similariy graph of the song

        frame2 = tk.Frame(self, background='black', height=950, width=1600/2-40, borderwidth=10, border= 6)
        frame2.pack(side='right', padx=(12,25))
        frame2.pack_propagate(False)

        label = tk.Label(frame2, text="SONG SIMILARITY GRAPH", font=("Impact", 60), fg="#62c21f", bg="black")
        label.pack(pady=(90, 30))

        self.recommender.music_graph.show_graph()


if __name__ == "__main__":
    app = MusicRecommenderApp()
    app.mainloop()
