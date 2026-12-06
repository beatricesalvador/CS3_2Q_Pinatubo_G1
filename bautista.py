class Song:
    def __init__(self, name, artist, album, duration, release):
        self.name = name
        self.artist = artist
        self.album = album
        self.duration = duration
        self.release = release

    def __str__(self):
            return (
        f"{self.title} - {self.artist} "
        f"| Duration: {self.duration} "
        f"| Release: {self.release}"
     )
