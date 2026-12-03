# Project: SoundShelf — Your Personal Music Library
# Create a console program that helps you keep track of your music. Aim for approximately 400–700 meaningful lines of code. Don’t add blank lines just to reach the target.
# What the program must do
# For each song, keep track of:
# - title;
# - artist;
# - album;
# - music genre;
# - duration in minutes;
# - your rating, from 0 to 10;
# - listening status: “To Listen” or “Listened”;
# - whether it is a favorite;
# - one or more tags of your choice.

import sys

SYMBOLS = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
SYMBOLS2 = "!\"#$%&'()*+-./:;<=>?@[\\]^_`{|}~"
SYMBOLS3 = "$|"
ALPHABET = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"
playlist = {
    "name":[],
    "songs":[]
}
# MANAGE SONGS
def add_song():
    invalid_symbol = "|"
    global song
    tag = []
    while True:
        title = input("Enter song's title: ").title().strip()
        if title in song["title"]:
            print("Song already exists")
            continue
        elif title == "":
            print("invalid song title")
            continue
        else:
            break
    while True:
        artist = input("Enter song's artist: ").title().strip()
        if artist == "":
            print("invalid artist name")
            continue
        else:
            break
    while True:
        album = input("Enter song's album: ").title().strip()
        if album == "":
            print("invalid album name")
            continue
        else:
            break
    while True:
        song_genre = input("Enter song's genre: ").title().strip()
        if song_genre == "":
            print("invalid genre name")
            continue
        else:
            break
    while True:
        try:
            duration = float(input("Enter song's duration: "))
            if duration <= 0:
                print("Invalid duration")
                continue
            elif duration > 1000:
                print("Invalid duration")
                continue
            else:
                break
        except ValueError:
            print("Invalid duration")
            continue
    while True:
        try:
            rating = float(input("Enter song's rating: "))
            if rating < 0 or rating > 10:
                print("Invalid rating")
                continue
            else:
                break
        except ValueError:
            print("Invalid rating: insert a numeric value")
            continue
    while True:
        print("1. To Listen\n2. Listened")
        try:
            listening_status = int(input("Select an option: "))
            if listening_status == 1:
                listening_status = "To listen"
                break
            elif listening_status == 2:
                listening_status = "Listened"
                break
            else:
                print("Invalid listening status")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue
    while True:
        is_favorite = input("Y / n").upper().strip()
        if is_favorite == "Y" or is_favorite == "YES":
            is_favorite = True
            break
        elif is_favorite == "N" or is_favorite == "NO":
            is_favorite = False
            break
        else:
            print("Invalid favorite status")
            continue
    while True:
        temp_tag = input("Enter song's tag: ").title().strip()
        if temp_tag == "":
            print("invalid tag name")
            continue
        elif "$" in temp_tag or "|" in temp_tag:
            print("Invalid tag name")
            continue
        elif invalid_symbol in temp_tag:
            print("invalid tag name")
            continue
        else:
            tag.append(temp_tag)
            add_another = input(f"Tag {tag} added, do you want to add another: Y / n").upper().strip()
            if add_another == "Y" or add_another == "YES":
                continue
            elif add_another == "N" or add_another == "NO":
                final_tag = "|".join(tag)
                break
            else:
                print("Invalid answer")
                continue
    song["title"].append(title)
    song["artist"].append(artist)
    song["album"].append(album)
    song["music genre"].append(song_genre)
    song["duration"].append(duration)
    song["rating"].append(rating)
    song["listening status"].append(listening_status)
    song["favorite song"].append(is_favorite)
    song["tags"].append(final_tag)
    return
# MANAGE SONGS
def change_song_information():
    global song
    if len(song["title"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        select = input("Insert song: ").strip().upper()
        if select == "":
            print("invalid song name")
            continue
        else:
            song_found = False
            for i, songx in enumerate(song["title"]):
                if select == songx.upper():
                    found = i
                    song_found = True
                    break
            if song_found == False:
                print("The song is not in library")
                input("Press ENTER to continue")
                return
            elif song_found == True:
                print(f"Song found {song["title"][found]}")
                print("""
                            What would you like to modify ? 
                            1. Artist
                            2. Album
                            3. Music Genre
                            4. Duration
                            5. Rating
                            6. Listening status
                            7. Is favorite ?
                            8. Tags

                            0. CANCEL""")
                try:
                    choice = int(input("Select an option: "))
                    if choice == 1:
                        artist = input("Artist: ").strip()
                        if artist == "":
                            print("invalid artist")
                            continue
                        else:
                            song["artist"][found] = artist
                            print("Changes were made")
                            input("Press ENTER to continue")
                            return
                    elif choice == 2:
                        album = input("Album: ").strip().title()
                        if album == "":
                            print("invalid album")
                            continue
                        else:
                            song["album"][found] = album
                            print("Changes were made")
                            input("Press ENTER to continue")
                            return
                    elif choice == 3:
                        music_genre = input("Music Genre: ").strip().title()
                        if music_genre == "":
                            print("Invalid Music Genre")
                            continue
                        else:
                            song["music genre"][found] = music_genre
                            print("Changes were made")
                            input("Press ENTER to continue")
                            return
                    elif choice == 4:
                        try:
                            duration = float(input("Duration: "))
                            if duration <= 0 or duration > 1000:
                                print("Invalid duration")
                                continue
                            else:
                                song["duration"][found] = duration
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                        except ValueError:
                            print("Insert a numeric value")
                            continue
                    elif choice == 5:
                        try:
                            rating = float(input("Rating: "))
                            if rating < 0 or rating > 10:
                                print("Invalid rating")
                                continue
                            else:
                                song["rating"][found] = rating
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                        except ValueError:
                            print("Insert a numeric value")
                            continue
                    elif choice == 6:
                        print("""
                                    1. To Listen
                                    2. Listened
                                    """)
                        try:
                            to_listen = int(input("Select an option: "))
                            if to_listen == 1:
                                song["listening status"][found] = "To Listen"
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                            elif to_listen == 2:
                                song["listening status"][found] = "Listened"
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                            else:
                                print("Invalid option")
                                continue
                        except ValueError:
                            print("Insert a numeric value")
                            continue
                    elif choice == 7:
                        print("""
                                    1. Yes
                                    2. No
                                    """)
                        try:
                            is_favorite = int(input("Select an option: "))
                            if is_favorite == 1:
                                song["favorite song"][found] = True
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                            elif is_favorite == 2:
                                song["favorite song"][found] = False
                                print("Changes were made")
                                input("Press ENTER to continue")
                                return
                            else:
                                print("Invalid option")
                                continue
                        except ValueError:
                            print("Insert a numeric value")
                            continue
                    elif choice == 8:
                        temp_tag = []
                        while True:
                            ILLEGAL_SYMBOL = "|"
                            tag = input("Tag: ").strip().title()
                            if tag == "":
                                print('Invalid tag')
                                continue
                            elif "$" in tag or "|" in tag:
                                print("Invalid tag name")
                                continue
                            elif ILLEGAL_SYMBOL in tag:
                                print("Invalid tag")
                                continue
                            else:
                                temp_tag.append(tag)
                                print("Do you want to add another tag: Y / n ")
                                choice = input(" Y / n").upper().strip()
                                if choice == "Y" or choice == "YES":
                                    continue
                                elif choice == "N" or choice == "NO":
                                    song["tags"][found] = "|".join(temp_tag)
                                    print("Changes were made")
                                    input("Press ENTER to continue")
                                    return
                                else:
                                    print("Invalid option")
                                    continue
                    elif choice == 0:
                        return
                    else:
                        print("Invalid choice")
                        continue
                except ValueError:
                    print("Insert a numeric value")
                    continue
# MANAGE SONGS
def delete_song():
    global song
    if len(song["title"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        delete_song = input("Insert song title").upper().strip()
        for i, song_title in enumerate(song["title"]):
            if delete_song == song_title.upper():
                print("Are you sure you want to delete this song?")
                confirm = input("Y / n").upper().strip()
                if confirm == "Y" or confirm == "YES":
                    del song["title"][i]
                    del song["artist"][i]
                    del song["album"][i]
                    del song["music genre"][i]
                    del song["duration"][i]
                    del song["rating"][i]
                    del song["listening status"][i]
                    del song["favorite song"][i]
                    del song["tags"][i]
                    print("Song was removed from collection")
                    input("Press ENTER to continue")
                    return
                elif confirm == "N" or confirm == "NO":
                    print("The song was not removed from the collection")
                    input("Press ENTER to continue")
                    return
                else:
                    print("Invalid option")
                    continue
        print("Song not found")
        input("Press ENTER to continue")
        return
# MANAGE SONGS
def show_all_songs():
    global song
    while True:
        if len(song["title"]) == 0:
            print("No songs in library")
            input("Press ENTER to continue")
            return
        for i, songs in enumerate(song["title"], start=1):
            print(f"{i}. {songs}")
            print("")
        try:
            select = int(input("Select an option: "))
            if select == 0:
                print("Canceled")
                input("Press ENTER to continue")
                return
            elif select > len(song["title"]):
                print("Invalid option")
                continue
            elif select < 0:
                print("Invalid option")
                continue
            else:
                select = select - 1
                print(
                    f"{song['title'][select]} - {song['artist'][select]} - {song['album'][select]} \n {song['music genre'][select]} - {song['duration'][select]} - {song['rating'][select]} \n {song['listening status'][select]} \n {song['favorite song'][select]}")
                print(song["tags"][select].split("|"))
                input("Press ENTER to continue")
                return
        except ValueError:
            print("Insert a numeric value")
            continue
# Manage songs
# - Let the user add a new song.
# - Do not allow two songs to have the same title.
# - Let the user change a song’s information.
# - Let the user delete a song after confirming the deletion.
# - Show all songs in a numbered list.
# - Show the details of a selected song.
def manage_songs():
    while True:
        print("""
        1. Add new song
        2. Change song information
        3. Delete a song
        4. Show all songs & See song details
        
        0. Cancel""")
        try:
            select = int(input("Select an option: "))
            if select == 1:
                add_song()
            elif select == 2:
                change_song_information()
            elif select == 3:
                delete_song()
            elif select == 4:
                show_all_songs()
            elif select == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue


#SEARCH AND FILTER
def search_song():
    if len(song["title"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        print("Search Song")
        print("""
        1. Search by title
        2. Search by artist
        3. Search by album
        4. Search by tag
        
        0. Cancel
        """)
        try:
            choice = int(input("Select an option: "))
            if choice == 1:
                search_song = input("Search by title").upper().strip()
                if search_song == "":
                    print("Invalid option")
                    continue
                for i,songs in enumerate(song["title"]):
                    if search_song in songs.upper():
                        print("Song found")
                        print(f"{song['title'][i]} - by {song['artist'][i]} \n Album : {song['album'][i]} - Genre:  {song['music genre'][i]} \nDuration: {song["duration"][i]} \n Rating : {song["rating"][i]} \n Status :{song['listening status'][i]}\n Is favorite : {song["favorite song"][i]} \n Tags: {song["tags"][i]} ")
                        input("Press ENTER to continue")
                        return
                print("Song not found")
                input("Press ENTER to continue")
                return
            if choice == 2:
                found = False
                search_song = input("Search by artist : ").upper().strip()
                if search_song == "":
                    print("Invalid option")
                    continue
                for i, artists in enumerate(song["artist"]):
                    if search_song == artists.upper():
                        found = True
                        print(
                            f"{i} - {song['title'][i]} - by {song['artist'][i]} \n Album : {song['album'][i]} - Genre:  {song['music genre'][i]} \nDuration: {song["duration"][i]} \n Rating : {song["rating"][i]} \n Status :{song['listening status'][i]}\n Is favorite : {song["favorite song"][i]} \n Tags: {song["tags"][i]} ")
                if found == False:
                    print("No songs by artist", search_song)
                    input("Press ENTER to continue")
                    return
                input("Press ENTER to continue")
                return

            if choice == 3:
                found = False
                search_song = input("Search by Album : ").upper().strip()
                if search_song == "":
                    print("Invalid option")
                    continue
                for i, albums in enumerate(song["album"]):
                    if search_song == albums.upper():
                        found = True
                        print(
                            f"{i} - {song['title'][i]} - by {song['artist'][i]} \n Album : {song['album'][i]} - Genre:  {song['music genre'][i]} \nDuration: {song["duration"][i]} \n Rating : {song["rating"][i]} \n Status :{song['listening status'][i]}\n Is favorite : {song["favorite song"][i]} \n Tags: {song["tags"][i]} ")
                if found == False:
                    print("No songs by this album")
                    input("Press ENTER to continue")
                    return
                input("Press ENTER to continue")
                return
            if choice == 4:
                found = False
                search_song = input("Search by tag : ").upper().strip()
                if search_song == "":
                    print("Invalid option")
                    continue
                for i, tags in enumerate(song["tags"]):
                    if search_song in tags.upper():
                        found = True
                        print(
                            f"{i} - {song['title'][i]} - by {song['artist'][i]} \n Album : {song['album'][i]} - Genre:  {song['music genre'][i]} \nDuration: {song["duration"][i]} \n Rating : {song["rating"][i]} \n Status :{song['listening status'][i]}\n Is favorite : {song["favorite song"][i]} \n Tags: {song["tags"][i]} ")
                if found == False:
                    print("No songs with this tag")
                    input("Press ENTER to continue")
                    return
                input("Press ENTER to continue")
                return
            if choice == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue
#SEARCH AND FILTER
def show_songs_by_genre():
    if len(song["title"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        sorted_genre = sorted(set(song["music genre"]))
        print([(f"{i}. {genre}") for i, genre in enumerate(sorted_genre)])
        try:
            select = int(input("Select an option: "))
            if select < 0 or select > len(sorted_genre) - 1:
                print("Invalid option")
                continue
            else:
                for i, genre in enumerate(sorted_genre):
                    if select == i:
                        select = genre
                        break
                for i, genre in enumerate(song["music genre"]):
                    if genre == select:
                        print(f"{i} - {song['title'][i]} - by {song['artist'][i]} \n Album : {song['album'][i]} - Genre:  {song['music genre'][i]} \nDuration: {song["duration"][i]} \n Rating : {song["rating"][i]} \n Status :{song['listening status'][i]}\n Is favorite : {song["favorite song"][i]} \n Tags: {song["tags"][i]} ")
                input("Press ENTER to continue")
                return
        except ValueError:
            print("Insert a numeric value")
            continue
#SEARCH AND FILTER
def show_songs_by_status():
    if len(song["listening status"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        print("1. Show songs you listened to\n2.Show songs you want to listen to\n\n0. CANCEL")
        try:
            select = int(input("Select an option: "))
            if select == 0:
                return
            elif select == 2:
                if "To Listen" not in song["listening status"]:
                    print("No songs with this status in library")
                    input("Press ENTER to continue")
                    return
                x = 0
                for i, status in enumerate(song["listening status"]):
                    if status == "To Listen":
                        x = x +1
                        print(f"{x}. {song['title'][i]} - by {song['artist'][i]}")
                        input("Press ENTER to continue")
                        return
            elif select == 1:
                if "Listened" not in song["listening status"]:
                    print("No songs with this status in library")
                    input("Press ENTER to continue")
                    return
                x = 0
                for i, status in enumerate(song["listening status"]):
                    if status == "Listened":
                        x = x +1
                        print(f"{x}. {song['title'][i]} - by {song['artist'][i]}")
                        input("Press ENTER to continue")
                        return
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue
#SEARCH AND FILTER
def show_only_favorite_songs():
    found = False
    if len(song["favorite song"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    for i, favorite in enumerate(song["favorite song"]):
        if favorite == True:
            found = True
            print(f"{i}. {song['title'][i]}")
    if found == False:
        print("No favorite songs found")
        input("Press ENTER to continue")
        return
    input("Press ENTER to continue")
    return
#SEARCH AND FILTER
def filter_by_rating():
    if len(song["rating"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        found = False
        try:
            rating = float(input("Filter by rating: "))
            if rating < 0 or rating > 10:
                print("Invalid value")
                continue
            else:
                for i, song_rating in enumerate(song["rating"]):
                    if rating <= song_rating:
                        found = True
                        print(f"{i}. {song['title'][i]}")
                if found == False:
                    print("No songs with this rating or above")
                    input("Press ENTER to continue")
                    return
                input("Press ENTER to continue")
                return
        except ValueError:
            print("Insert a numeric value")
#SEARCH AND FILTER
def combine_filters():
    global song
    if len(song["rating"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        to_filter = True
        print("Filter by :")
        print("""
        1. Filter by rating
        2. Filter by genre
        3. Filter by status
        4. Filter by favorite songs""")
        filter_by = input("Please select, to select multiple options\n use , EX. 1,4").strip()
        if filter_by == "":
            print("Invalid option")
            continue
        elif len(filter_by) > 12:
            print("Invalid option")
            continue
        filtering = True
        while filtering:
            if filter_by.find(" ") != -1:
                filter_by = filter_by.replace(" ", "")
            elif filter_by.find(" ") == -1:
                filtering = False
        filter_split = filter_by.split(",")
        filter_rating = False
        filter_genre = False
        filter_status = False
        filter_favorite = False
        for i in filter_split:
            if i == "1":
                filter_rating = True
            if i == "2":
                filter_genre = True
            if i == "3":
                filter_status = True
            if i == "4":
                filter_favorite = True
        if filter_rating:
            while True:
                try:
                    rating = float(input("Filter by rating: "))
                    if rating < 0 or rating > 10:
                        print("Invalid rating")
                        continue
                    else:
                        filtered_rating = set()
                        songs_found_rating = False
                        for songs, ratingsong in zip(song["title"], song["rating"]):
                            if ratingsong >= rating:
                                songs_found_rating = True
                                filtered_rating.add(songs)
                        if songs_found_rating == False:
                            print("No songs with this rating or above")
                            break
                        elif songs_found_rating == True:
                            print("Filtered by rating")
                            break
                except ValueError:
                    print("Insert a numeric value")
                    continue
        if filter_genre:
            while True:
                genre = input("Filter by genre: ").upper().strip()
                if genre == "":
                    print("Invalid genre")
                    continue
                genre_check = False
                for i in song["music genre"]:
                    if i.upper() == genre:
                        genre_check = True
                if genre_check == False:
                    print("Genre not found")
                    continue
                else:
                    filtered_genre = set()
                    songs_found_genre = False
                    for songs, genres in zip(song["title"], song["music genre"]):
                        if genres.upper() == genre:
                            songs_found_genre = True
                            filtered_genre.add(songs)
                    if songs_found_genre == False:
                        print("No songs with this genre")
                        break
                    elif songs_found_genre == True:
                        print(f"Filtered by genre")
                        break
        if filter_status:
            while True:
                songs_found_status = False
                filtered_by_status = set()
                print("""
                1. To Listen
                2. Listened""")
                try:
                    select = int(input("Select an option: "))
                    if select == 1:
                        for songs, status in zip(song["title"], song["listening status"]):
                            if status == "To Listen":
                                songs_found_status = True
                                filtered_by_status.add(songs)
                        if songs_found_status == False:
                            print("No songs with this status")
                            break
                        if songs_found_status == True:
                            print("Filtered by status")
                            break
                    elif select == 2:
                        for songs, status in zip(song["title"], song["listening status"]):
                            if status == "Listened":
                                songs_found_status = True
                                filtered_by_status.add(songs)
                        if songs_found_status == False:
                            print("No songs with this status")
                            break
                        if songs_found_status == True:
                            print("Filtered by status")
                            break
                    else:
                        print("Invalid option")
                        continue
                except ValueError:
                    print("Insert a numeric value")
                    continue
        if filter_favorite:
            while True:
                songs_found_favorite = False
                filtered_by_favorite = set()
                for songs, favorites in zip(song["title"], song["favorite song"]):
                    if favorites == True:
                        songs_found_favorite = True
                        filtered_by_favorite.add(songs)
                if songs_found_favorite == False:
                    print("No Favorite songs yet")
                    break
                if songs_found_favorite == True:
                    print("Filtered by favorite songs")
                    break
        all_songs = set(song["title"])
        if filter_rating:
            all_songs = all_songs & filtered_rating
        if filter_genre:
            all_songs = all_songs & filtered_genre
        if filter_status:
            all_songs = all_songs & filtered_by_status
        if filter_favorite:
            all_songs = all_songs & filtered_by_favorite
        if len(all_songs) == 0:
            print("No songs match these filters")
            input("Press ENTER to continue...")
            return
        else:
            print("Filtered songs:")
            for i, songs in enumerate(all_songs, start=1):
                print(f"{i}. {songs}")
            input("Press ENTER to continue")
            return
# Search and filter
# - Let the user search by title, artist, album, or tag.
# - Search should accept part of a word and ignore uppercase and lowercase differences.
# - Show only songs from a selected genre.
# - Show only songs with the “Listened” or “To Listen” status.
# - Show only favorite songs.
# - Filter songs by a minimum rating.
# - Allow the user to combine at least two filter criteria.
def search_and_filter():
    while True:
        print("""
        1. Search song
        2. Show songs by genre
        3. Show songs with status
        4. Show favorite songs
        5. Filter songs by rating
        6. Combine filters
        
        0. Cancel""")
        try:
            select = int(input("Select an option: "))
            if select == 1:
                search_song()
            elif select == 2:
                show_songs_by_genre()
            elif select == 3:
                show_songs_by_status()
            elif select == 4:
                show_only_favorite_songs()
            elif select == 5:
                filter_by_rating()
            elif select == 6:
                combine_filters()
            elif select == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue


#ORGANIZE SONGS AND SHOW STATISTICS
def show_songs_alphabetically():
    if len(song["rating"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        print("""
        1. Show songs alphabetically by Title
        2. Show songs alphabetically by Artist
        
        0. CANCEL
        """)
        try:
            select = int(input("Select an option: "))
            if select == 1:
                for song_title, song_artist in sorted(zip(song["title"], song["artist"])):
                    print(f"{song_title} - {song_artist}")
                input("Press ENTER to continue...")
                return
            elif select == 2:
                for song_artist, song_title in sorted(zip(song["artist"], song["title"])):
                    print(f"{song_title} - {song_artist}")
                input("Press ENTER to continue...")
                return
            elif select == 0:
                return
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue
#ORGANIZE SONGS AND SHOW STATISTICS
def show_songs_by_rating_or_duration():
    while True:
        if len(song["rating"]) == 0:
            print("No songs in library")
            return
        else:
            print("""
            1. Show songs by Rating
            2. Show songs by Duration
            
            0. CANCEL""")
            try:
                select = int(input("Select an option: "))
                if select == 1:
                    while True:
                        print("""
                        1. Ascending
                        2. Descending
                        """)
                        try:
                            select = int(input("Select an option: "))
                            if select == 1:
                                z = 0
                                for song_rating, song_title in sorted(zip(song["rating"], song["title"])):
                                    z = z + 1
                                    print(f"{z} - Rating : {song_rating} - Title : {song_title}")
                                input("Press ENTER to continue...")
                                return
                            elif select == 2:
                                z = 0
                                for song_rating, song_title in sorted(zip(song["rating"], song["title"]), reverse=True):
                                    z = z + 1
                                    print(f"{z} - Rating : {song_rating} - Title : {song_title}")
                                input("Press ENTER to continue...")
                                return
                            else:
                                print("Invalid option")
                                continue
                        except ValueError:
                            print("Insert a numeric value")
                            continue

                elif select == 2:
                    while True:
                        print("""
                        1. Ascending
                        2. Descending""")
                        try:
                            select = int(input("Select an option: "))
                            if select == 1:
                                z = 0
                                for song_duration, song_title in sorted(zip(song["duration"], song["title"])):
                                    z = z + 1
                                    print(f"{z} - Duration: {song_duration} - Title : {song_title}")
                                input("Press ENTER to continue...")
                                return
                            elif select == 2:
                                z = 0
                                for song_duration, song_title in sorted(zip(song["duration"], song["title"]), reverse=True):
                                    z = z + 1
                                    print(f"{z} - Duration: {song_duration} - Title : {song_title}")
                                input("Press ENTER to continue...")
                                return
                            else:
                                print("Invalid option")
                                continue
                        except ValueError:
                            print("Insert a numeric value")
                            continue
                elif select == 0:
                    return
            except ValueError:
                print("Insert a numeric value")
                continue
#ORGANIZE SONGS AND SHOW STATISTICS
def create_playlist():
    if len(song["rating"]) == 0:
        print("No songs in library")
        return
    while True:
        playlist_name = input("Enter playlist name: ").strip().title()
        if playlist_name == "":
            print("Invalid playlist name")
            continue
        elif playlist_name in playlist['name']:
            print("Playlist already exists")
            continue
        elif len(playlist_name) < 4:
            print("Invalid playlist name")
            continue
        else:
            break

    while True:
        for i, songs in enumerate(song["title"]):
            print(f"{i}. {songs}")
        select = input("Which songs would you like to add to the playlist ?\n you can add multiple songs separated by a comma\n EX. 0,3,4,7\n --->> : ").strip()
        filtering = True
        songs_to_add = []
        while filtering:
            select = select.replace(" ", "")
            if select.find(" ") == -1:
                filtering = False
        temp_songs = select.split(",")
        temp_songs_1 = [i for i in temp_songs if i.isdigit()]
        selected_songs = [int(i) for i in temp_songs_1 if int(i) >= 0 and int(i) < len(song["title"])]
        selected_songs = set(selected_songs)
        for i in selected_songs:
            songs_to_add.append(song["title"][i])
        playlist["name"].append(playlist_name)
        playlist["songs"].append(songs_to_add)
        print("Playlist created")
        input("Press ENTER to continue...")
        return
#ORGANIZE SONGS AND SHOW STATISTICS
def add_songs_to_playlist():
    if len(song["rating"]) == 0:
        print("No songs in library")
        return
    while True:
        playlist_name = input("Enter playlist name: ").strip().upper()
        if playlist_name == "":
            print("Invalid playlist name")
            continue
        found = False
        for i in playlist["name"]:
            if i.upper() == playlist_name:
                print("Playlist Found")
                x = playlist["name"].index(i)
                found = True
                break
        if found == False:
            print("Playlist not found")
            input("Press ENTER to continue...")
            return
        break
    while True:
        for i, songs in enumerate(song["title"]):
            print(f"{i}. {songs}")
        select = input(
            "Which songs would you like to add to the playlist ?\n you can add multiple songs separated by a comma\n EX. 0,3,4,7\n --->> : ").strip()
        filtering = True
        songs_to_add = []
        while filtering:
            select = select.replace(" ", "")
            if select.find(" ") == -1:
                filtering = False
        temp_songs = select.split(",")
        temp_songs_1 = [i for i in temp_songs if i.isdigit()]
        selected_songs = [int(i) for i in temp_songs_1 if int(i) >= 0 and int(i) < len(song["title"])]
        selected_songs = set(selected_songs)
        for i in selected_songs:
            songs_to_add.append(song["title"][i])
        new_songs_added = False
        for i in songs_to_add:
            if i not in playlist["songs"][x]:
                new_songs_added = True
                playlist["songs"][x].append(i)
        if new_songs_added:
            print("Songs added to playlist")
            input("Press ENTER to continue...")
            return
        if new_songs_added == False:
            print("No new songs added")
            input("Press ENTER to continue...")
            return
#ORGANIZE SONGS AND SHOW STATISTICS
def remove_from_playlist():
    if len(playlist["songs"]) == 0:
        print("No playlists found")
        return
    while True:
        for i, titles in enumerate(playlist["name"]):
            print(f"{i}. Playlist name {titles}")
        try:
            select = int(input("Select an option: "))
            if select >= len(playlist["name"]) or select < 0:
                print("Invalid option")
                continue
            else:
                break
        except ValueError:
            print("Insert a numeric value")
            continue
    while True:
        print([f"{i}. {titles}" for i, titles in enumerate(playlist["songs"][select])])
        try:
            choice = int(input("Which song do you want to remove ?: "))
            if choice >= len(playlist["songs"][select]) or choice < 0:
                print("Invalid option")
                continue
            else:
                del playlist["songs"][select][choice]
                print("Song removed")
                input("Press ENTER to continue...")
                return
        except ValueError:
            print("Insert a numeric value")
            continue
#ORGANIZE SONGS AND SHOW STATISTICS
def show_playlist():
    if len(playlist["songs"]) == 0:
        print("No playlists found")
        return
    while True:
        print([f"{i}. {title}" for i, title in enumerate(playlist["name"])])
        try:
            choice = int(input("Which Playlist do you want to see ?: "))
            if choice >= len(playlist["name"]) or choice < 0:
                print("Invalid option")
                continue
            else:
                for i, songs in enumerate(playlist["songs"][choice]):
                    print(f"{i}. {songs}")
                input("Press ENTER to continue...")
                return
        except ValueError:
            print("Insert a numeric value")
            continue
#ORGANIZE SONGS AND SHOW STATISTICS
def show_statistics():
    print("Total number of songs in library : ", end="")
    print(len(song["title"]))
    x = 0
    for i in song["listening status"]:
        if i == "Listened":
            x = x + 1
    print("Number of songs you listened to :",x)
    z = 0
    for i in song["favorite song"]:
        if i == True:
            z = z +1
    print("You have", z, "favorite songs")
    print("Total duration of the collections is :", sum(song["duration"]))
    input("Press ENTER to continue...")
    return
# Organize songs and show statistics
# - Show songs alphabetically by title or artist.
# - Show songs by rating or duration, in ascending or descending order.
# - Let the user create playlists with names of their choice.
# - Let the user add songs from the library to a playlist.
# - Let the user remove a song from a playlist and view the playlist’s contents.
# - Do not allow the same song to appear more than once in a playlist.
# - Show statistics: total number of songs, number listened to, number of favorites, and total duration of the collection.
def organize_and_show_statistics():
    while True:
        print("""
        1. Show songs alphabetically by title or artist
        2. show songs by rating or duration
        3. Create playlist
        4. Add songs to playlist
        5. Remove songs from playlist
        6. Show Playlist
        7. Show statistics
        
        0. Cancel
        """)
        # You have the option to add songs when you create the playlist
        try:
            select = int(input("Select an option: "))
            if select == 1:
                show_songs_alphabetically()
            elif select == 2:
                show_songs_by_rating_or_duration()
            elif select == 3:
                create_playlist()
            elif select == 4:
                add_songs_to_playlist()
            elif select == 5:
                remove_from_playlist()
            elif select == 6:
                show_playlist()
            elif select == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue

# Save and use the program
# - Save the library and playlists to a file so they are available after the program closes.
# - Load the saved information when the program starts.
# - The program should not close unexpectedly if the file is missing or contains incomplete data.
# - Reject invalid entries, such as a rating outside the allowed range or a negative duration, and show a clear message.
# - Menus should offer a way to go back and an option to exit.
# - Save any changes when the program exits.
def save_program():
    while True:
        print("""
        1. Save the library and playlists
        
        0. Cancel""")
        try:
            select = int(input("Select an option: "))
            if select == 1:
                with open("song.txt", "w",encoding="utf-8") as f:
                    f.write("|".join(song["title"]))
                    f.write("\n")
                    f.write("|".join(song["artist"]))
                    f.write("\n")
                    f.write("|".join(song["album"]))
                    f.write("\n")
                    f.write("|".join(song["music genre"]))
                    f.write("\n")


                    x = [str(i) for i in song["duration"]]
                    f.write("|".join(x))
                    f.write("\n")
                    y = [str(i) for i in song["rating"]]
                    f.write("|".join(y))
                    f.write("\n")


                    f.write("|".join(song["listening status"]))
                    f.write("\n")


                    z = [str(i) for i in song["favorite song"]]
                    f.write("|".join(z))
                    f.write("\n")


                    f.write("$".join(song["tags"]))
                    f.write("\n")
                    print("Songs saved")
                with open("playlist.txt", "w",encoding="utf-8") as f:
                    f.write("|".join(playlist["name"]))
                    f.write("\n")
                    temp = ["|".join(i) for i in playlist["songs"]]
                    result = "$".join(temp)
                    f.write(result)
                    f.write("\n")
                    print("Playlist saved")
                    input("Press ENTER to continue...")
                    return
            elif select == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue



def main_menu():
    while True:
        print("""
            1. Manage songs
            2. Search and filter
            3. Organize songs and show statistics
            4. Save and use the program

            0. Quit
            """)
        try:
            select = int(input("Select an option: "))
            if select == 1:
                manage_songs()
            elif select == 2:
                search_and_filter()
            elif select == 3:
                organize_and_show_statistics()
            elif select == 4:
                save_program()
            elif select == 0:
                sys.exit("See you soon")
        except ValueError:
            print("Insert a numeric value")
            continue


def initialization():
    global song
    global playlist
    while True:
        try:
            with open("song.txt", "r", encoding="utf-8") as f:
                everything = f.readlines()
                if len(everything) >= 8:
                    everything = [i.strip() for i in everything]
                if len(everything) != 9:
                    song = {
                        "title": [],
                        "artist": [],
                        "album": [],
                        "music genre": [],
                        "duration": [],
                        "rating": [],
                        "listening status": [],
                        "favorite song": [],
                        "tags": []
                    }
                    break
                else:
                    for i in everything:
                        if len(everything) == 9:
                            song["title"] = everything[0].split("|")
                            song["artist"] = everything[1].split("|")
                            song["album"] = everything[2].split("|")
                            song["music genre"] = everything[3].split("|")
                            song["duration"] = [float(i) for i in everything[4].split("|")]
                            song["rating"] = [float(i) for i in everything[5].split("|")]
                            song["listening status"] = everything[6].split("|")
                            song["favorite song"] = [i == "True" for i in everything[7].split("|")]
                            song["tags"] = everything[8].split("$")
                        break
                    break
        except FileNotFoundError:
            with open("song.txt", "w", encoding="utf-8") as f:
                f.close()
                break
    while True:
        try:
            with open("playlist.txt", "r", encoding="utf-8") as f:
                everything = f.readlines()
                if len(everything) > 2 or len(everything) < 2 :
                    playlist = {
                        "name":[],
                        "songs":[]
                    }
                    break
                else:
                    playlist["name"] = everything[0].strip().split("|")
                    temp = everything[1].strip().split("$")
                    playlist["songs"] = [i.split("|") for i in temp]
                    break
        except FileNotFoundError:
            with open("playlist.txt", "w", encoding="utf-8") as f:
                f.close()
                return
    return


initialization()
main_menu()
# How I will grade the project
# The project will be scored out of 100 points:
# - Correct song management — 20 points
# - Data validation and handling invalid entries — 15 points
# - Search and filters — 15 points
# - Sorting — 10 points
# - Playlists — 15 points
# - Accurate statistics — 10 points
# - Saving and loading — 10 points
# - Clear, easy-to-use menus — 5 points
