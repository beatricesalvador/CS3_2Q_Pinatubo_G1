class Song:
    def __init__(self, title, artist, album, duration, release):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.release = release

    def __str__(self):
            return (
        f"{self.title} - {self.artist} "
        f"| Album: {self.album}"
        f"| Duration: {self.duration} "
        f"| Release: {self.release}"
     )
