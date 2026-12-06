#Samantha Rose S. Deocampo

from Salvador import Playlist
from Bautista import Song

playlist = Playlist()

while True:
    print("\n===== MUSIC PLAYLIST =====")
    print("1. Add a Song")
    print("2. Get a Song")
    print("3. Get All Songs")
    print("4. Remove a Song")
    print("5. Count Songs")
    print("6. Exit")

    choice = input("\nWhat would you like to do? ")

    if choice == "1":
        print("\n--- Add a Song ---")

        title = input("Enter song title: ")
        artist = input("Enter artist: ")
        album = input("Enter album: ")
        duration = input("Enter duration: ")
        language = input("Enter language: ")

        song = Song(title, artist, album, duration, language)
        playlist.add(song)

        print("\nSong successfully added!")

    elif choice == "2":
        print("\n--- Get a Song ---")
        print("1. Search by Title")
        print("2. Search by Artist")

        search = input("Choose a search method: ")

        if search == "1":
            title = input("Enter song title: ")
            result = playlist.getByTitle(title)

            if isinstance(result, str):
                print(result)
            else:
                for song in result:
                    print(song)

        elif search == "2":
            artist = input("Enter artist: ")
            result = playlist.getByArtist(artist)

            if isinstance(result, str):
                print(result)
            else:
                for song in result:
                    print(song)

        else:
            print("Invalid choice!")

    elif choice == "3":
        print("\n--- All Songs ---")

        songs = playlist.getAll()

        if not songs:
            print("Your playlist is empty!")
        else:
            for song in songs:
                print(song)

    elif choice == "4":
        print("\n--- Remove a Song ---")
        print("1. Remove by Title")
        print("2. Remove by Artist")

        remove = input("Choose a removal method: ")

        if remove == "1":
            title = input("Enter song title: ")
            result = playlist.removeByTitle(title)

            if result:
                print(result)
            else:
                print("Song successfully removed!")

        elif remove == "2":
            artist = input("Enter artist: ")
            result = playlist.removeByArtist(artist)

            if result:
                print(result)
            else:
                print("Songs by this artist successfully removed!")

        else:
            print("Invalid choice!")

    elif choice == "5":
        print("\nNumber of songs in playlist:", playlist.count())

    elif choice == "6":
        print("\nThank you for using Music Playlist!")
        break

    else:
        print("\nInvalid choice! Please try again.")
