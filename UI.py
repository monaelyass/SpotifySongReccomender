import tkinter as tk
from tkinter import ttk
import threading
import time
from main import MusicRecommender

class MusicRecommenderApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Music Recommender")
        self.geometry("500x400")
        self.configure(bg="gray15")

        self.song_name = None
        self.artist_name = None
        self.recommender = MusicRecommender("dataset.csv")

        self.show_front_page()

    def show_front_page(self):
        self.clear_screen()

        title = tk.Label(self, text="Music Recommender", font=("Arial", 24), fg="#1DB954", bg="gray15")
        title.pack(pady=20)

        start_button = tk.Button(self, text="Click to Start!", command=self.show_song_input_page, font=("Arial", 14), bg="gray", fg="#1DB954")
        start_button.pack(pady=40)

    def show_song_input_page(self):
        self.clear_screen()

        label = tk.Label(self, text="Input Your Song", font=("Arial", 18), fg="#1DB954", bg="gray15")
        label.pack(pady=20)

        self.song_entry = tk.Entry(self, font=("Arial", 14), bg="gray20", fg="white", relief="solid", bd=2, insertbackground="white")
        self.song_entry.pack(pady=10)
        self.song_entry.focus_set()

        submit_button = tk.Button(self, text="Next", command=self.show_artist_input_page, font=("Arial", 14), bg="gray", fg="#1DB954")
        submit_button.pack(pady=20)

    def show_artist_input_page(self):
        self.song_name = self.song_entry.get()
        self.clear_screen()

        label = tk.Label(self, text="Input Your Artist", font=("Arial", 18), fg="#1DB954", bg="gray15")
        label.pack(pady=20)

        self.artist_entry = tk.Entry(self, font=("Arial", 14), bg="gray20", fg="white", relief="solid", bd=2, insertbackground="white")
        self.artist_entry.pack(pady=10)
        self.artist_entry.focus_set()

        submit_button = tk.Button(self, text="Generate", command=self.show_loading_page, font=("Arial", 14), bg="gray", fg="#1DB954")
        submit_button.pack(pady=20)

    def show_loading_page(self):
        self.artist_name = self.artist_entry.get()
        self.clear_screen()

        label = tk.Label(self, text="Generating...", font=("Arial", 18), fg="#1DB954", bg="gray15")
        label.pack(pady=20)

        progress_bar = ttk.Progressbar(self, orient="horizontal", length=300, mode="indeterminate")
        progress_bar.pack(pady=30)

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
            label = tk.Label(self, text="Invalid Song Input. Please try again.", font=("Arial", 14), fg="red", bg="gray15")
            label.pack(pady=20)

            retry_button = tk.Button(self, text="Try Again", command=self.show_song_input_page, font=("Arial", 14), bg="gray", fg="#1DB954")
            retry_button.pack(pady=20)
            return

        label = tk.Label(self, text="TOP 5 SONGS", font=("Arial", 18), fg="#1DB954", bg="gray15")
        label.pack(pady=20)

        for i, song in enumerate(recommendations, start=1):
            song_label = tk.Label(self, text=f"{i}. {song}", font=("Arial", 14), fg="#1DB954", bg="gray15")
            song_label.pack(pady=5)

    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    app = MusicRecommenderApp()
    app.mainloop()
