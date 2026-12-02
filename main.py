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
song = {
    "title":[],
    "artist":[],
    "album":[],
    "music genre":[],
    "duration":[],
    "rating":[],
    "listening status":[],
    "favorite song":[],
    "tags":[]
}

playlist = {
    "name":[],
    "song_index":[]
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
    if len(song["rating"]) == 0:
        print("No songs in library")
        input("Press ENTER to continue")
        return
    while True:
        pass
        # Need Help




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
                pass
            elif select == 2:
                pass
            elif select == 3:
                pass
            elif select == 4:
                pass
            elif select == 5:
                pass
            elif select == 6:
                pass
            elif select == 0:
                return
        except ValueError:
            print("Insert a numeric value")
            continue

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
        6. Show statistics
        
        0. Cancel
        """)
        try:
            select = int(input("Select an option: "))
            if select == 1:
                pass
            elif select == 2:
                pass
            elif select == 3:
                pass
            elif select == 4:
                pass
            elif select == 5:
                pass
            elif select == 6:
                pass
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
                pass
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
                pass
            elif select == 2:
                pass
            elif select == 3:
                pass
            elif select == 4:
                pass
            elif select == 0:
                sys.exit("See you soon")
        except ValueError:
            print("Insert a numeric value")
            continue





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
