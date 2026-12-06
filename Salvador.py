# (29) Beatrice D. Salvador
class Playlist:
    songs = [] #holds all songs in the playlist
    def add(self,song):
        self.songs.append(song) 

    def getAll(self):
        return self.songs
    
    def count(self):
        number = len(self.songs) 
        return number

#get functions for artist and title
    def getByArtist(self, artist):
        artist_songs = [] #temporary list for songs by the same artist
        for song in self.songs:
            if song.artist.lower() == artist.lower():
                artist_songs.append(song)

        if not artist_songs: #returns error if there are no songs by the artist
            return "There are no songs by this artist in the playlist"
        return artist_songs
    
    def getByTitle(self, title):
        title_songs = []
        for song in self.songs: 
            if song.title.lower() == title.lower(): #adds the song to the temporary list if the title matches the one in the playlist
                title_songs.append(song)

        if not title_songs:
            return "There are no songs with this title in th playlist"
        return title_songs

#remove functions for artist and title
    def removeByTitle(self, title):
        original_count = len(self.songs) #store the original count of songs in the playlist
        keep_Titlesongs = [] #temporary list for songs that dont match the title to be removed
        for song in self.songs: #keeps the songs that dont match the title to be removed
            if song.title.lower() != title.lower():
                keep_Titlesongs.append(song)
        self.songs = keep_Titlesongs

        if len(self.songs) == original_count: #returns error if there are no songs with the title to be removed
            return "There are no songs with this title in the playlist"

    def removeByArtist(self, artist):
        original_count = len(self.songs) #same concept as removeByTitle
        keep_Artistsongs = []
        for song in self.songs:
            if song.artist.lower() != artist.lower():
                keep_Artistsongs.append(song)
        self.songs = keep_Artistsongs

        if len(self.songs) == original_count:
            return "There are no songs with this artist in the playlist"

