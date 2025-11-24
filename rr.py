import mysql.connector
from mysql.connector import Error

# Preliminary setup menu to check and create database and tables
def setup_database():
    try:
        # Connect without specifying a database to check if it exists
        connection = mysql.connector.connect(host="localhost", user="Yash", passwd="mysql@123")
        cursor = connection.cursor()

        # Check if database exists
        cursor.execute("SHOW DATABASES")
        databases = [db[0] for db in cursor.fetchall()]
        
        if "musicmanager" in databases:
            print("The 'musicmanager' database already exists.")
            proceed = input("Would you like to skip database creation and continue? (yes/no): ").strip().lower()
            if proceed == 'yes':
                cursor.close()
                connection.close()
                return True
            else:
                cursor.execute("DROP DATABASE musicmanager")
                print("Existing database dropped.")

        # Create database and tables
        cursor.execute("CREATE DATABASE musicmanager")
        cursor.execute("USE musicmanager")
        print("Database 'musicmanager' created successfully!")

        # Create songs table
        create_songs_table = """
        CREATE TABLE IF NOT EXISTS songs (
            title VARCHAR(255) NOT NULL,
            singer VARCHAR(255) NOT NULL,
            year INT NOT NULL,
            genre VARCHAR(100),
            composer VARCHAR(255),
            album VARCHAR(255),
            PRIMARY KEY (title, singer, year)
        );
        """
        cursor.execute(create_songs_table)
        print("Songs table created successfully.")

        # Create playlists table
        create_playlists_table = """
        CREATE TABLE IF NOT EXISTS playlists (
            playlist_name VARCHAR(255) NOT NULL,
            song_title VARCHAR(255) NOT NULL,
            singer VARCHAR(255),
            year INT,
            genre VARCHAR(100),
            PRIMARY KEY (playlist_name, song_title)
        );
        """
        cursor.execute(create_playlists_table)
        print("Playlists table created successfully.")

        # Prompt to add initial songs
        add_songs = input("Would you like to add songs to the database now? (yes/no): ").strip().lower()
        if add_songs == "yes":
            choice = input("Choose an option to add songs:\n1. Add one by one\n2. Add in bulk\nEnter (1/2): ").strip()
            if choice == '1':
                add_songs_manually(cursor, connection)
            elif choice == '2':
                add_songs_bulk(cursor, connection)
            else:
                print("Invalid choice. Skipping song entry.")

        cursor.close()
        connection.close()
        return True

    except Error as e:
        print(f"Database setup error: {e}")
        return False


def add_songs_manually(cursor, connection):
    while True:
        try:
            title = input("Enter song title: ").strip()
            singer = input("Enter singer name: ").strip()
            year = int(input("Enter release year: ").strip())
            genre = input("Enter genre: ").strip() or None
            composer = input("Enter composer name: ").strip() or None
            album = input("Enter album name: ").strip() or None

            cursor.execute("""
                INSERT INTO songs (title, singer, year, genre, composer, album)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (title, singer, year, genre, composer, album))
            connection.commit()
            print(f"Song '{title}' added successfully.")
        except ValueError:
            print("Invalid year. Please enter a number.")
            continue
        except Error as e:
            print(f"Error adding song: {e}")

        another = input("Add another song? (yes/no): ").strip().lower()
        if another != 'yes':
            break


def add_songs_bulk(cursor, connection):
    songs_data = [
        ("Bulleeya", "Pritam", 2016, "Rock", "Pritam", "Ae Dil Hai Mushkil"),
        ("Ae Dil Hai Mushkil", "Arijit Singh", 2016, "Romance", "Pritam", "Ae Dil Hai Mushkil"),
        ("Sunn Raha Hai (Male)", "Ankit Tiwari", 2013, "Romance", "Ankit Tiwari", "Aashiqui 2"),
        ("Kabhi Jo Baadal Barse", "Arijit Singh", 2013, "Romance", "Sharib-Toshi", "Jackpot"),
        ("Tum Hi Ho", "Arijit Singh", 2013, "Romance", "Mithoon", "Aashiqui 2"),
        ("Chahun Main Ya Naa", "Palak Muchhal", 2013, "Romance", "Jeet Gannguli", "Aashiqui 2"),
        ("Galliyan", "Ankit Tiwari", 2014, "Romance", "Ankit Tiwari", "Ek Villain"),
        ("Tum Hi Ho Bandhu", "Neeraj Shridhar", 2012, "Pop", "Pritam", "Cocktail"),
        ("I'll Be Waiting (Kabhi Jo Baadal)", "Arjun", 2013, "Fusion", "Arjun", "Single"),
        ("Kun Faya Kun", "A.R. Rahman", 2011, "Sufi", "A.R. Rahman", "Rockstar"),
        ("Kar Har Maidaan Fateh", "Sukhwinder Singh", 2018, "Motivational", "Vikram Montrose", "Sanju"),
        ("Bhaag D.K. Bose", "Ram Sampath", 2011, "Rock", "Ram Sampath", "Delhi Belly"),
        ("Gulabi Aankhen", "Sanam", 2015, "Romantic Pop", "Sanam", "Sanam Singles"),
        ("Channa Mereya", "Arijit Singh", 2016, "Romance", "Pritam", "Ae Dil Hai Mushkil"),
        ("Agar Tum Saath Ho", "Alka Yagnik", 2015, "Romance", "A.R. Rahman", "Tamasha"),
        ("Hawayein", "Arijit Singh", 2017, "Romance", "Pritam", "Jab Harry Met Sejal"),
        ("Kabira", "Tochi Raina", 2013, "Romance", "Pritam", "Yeh Jawaani Hai Deewani"),
        ("Ek Vaari Aa", "Arijit Singh", 2017, "Romance", "Pritam", "Raabta"),
        ("Ilahi", "Arijit Singh", 2013, "Adventure", "Pritam", "Yeh Jawaani Hai Deewani"),
        ("Subhanallah", "Sreerama Chandra", 2013, "Romance", "Vishal-Shekhar", "Yeh Jawaani Hai Deewani"),
        ("Mataragashti", "Mohit Chauhan", 2015, "Romantic Pop", "A.R. Rahman", "Tamasha"),
        ("Sooraj Dooba Hain", "Arijit Singh", 2015, "Party", "Amaal Mallik", "Roy"),
        ("Dil Dhadakne Do", "Joi Barua", 2015, "Pop", "Shankar-Ehsaan-Loy", "Zindagi Na Milegi Dobara"),
        ("Tum Se Hi", "Mohit Chauhan", 2007, "Romance", "Pritam", "Jab We Met"),
        ("Tera Hone Laga Hoon", "Atif Aslam", 2009, "Romance", "Pritam", "Ajab Prem Ki Ghazab Kahani"),
        ("Pehli Nazar Mein", "Atif Aslam", 2008, "Romance", "Pritam", "Race"),
        ("Khairiyat", "Arijit Singh", 2019, "Romance", "Pritam", "Chhichhore"),
        ("Hamari Adhuri Kahani", "Jeet Gannguli", 2015, "Romance", "Jeet Gannguli", "Hamari Adhuri Kahani"),
        ("Main Agar Kahoon", "Sonu Nigam", 2007, "Romance", "Vishal-Shekhar", "Om Shanti Om"),
        ("Main Hoon Na", "Sonu Nigam", 2004, "Romance", "Anu Malik", "Main Hoon Na"),  # Removed duplicate
        ("Hasi (Male Version)", "Ami Mishra", 2015, "Romance", "Ami Mishra", "Hamari Adhuri Kahani"),
        ("Tujhe Bhula Diya", "Mohit Chauhan", 2010, "Romance", "Vishal-Shekhar", "Anjaana Anjaani"),
        ("Bekhayali", "Arijit Singh", 2019, "Romance", "Sachet-Parampara", "Kabir Singh"),
        ("Sanam Re", "Arijit Singh", 2016, "Romance", "Mithoon", "Sanam Re"),
        ("Jab Tak", "Armaan Malik", 2016, "Romance", "Amaal Malik", "M.S. Dhoni: The Untold Story"),
        ("Ishq Wala Love", "Vishal-Shekhar", 2012, "Romance", "Vishal-Shekhar", "Student of the Year"),
        ("Tu Jaane Na", "Atif Aslam", 2009, "Romance", "Pritam", "Ajab Prem Ki Ghazab Kahani"),
        ("Mann Mera", "Gajendra Verma", 2012, "Pop", "Gajendra Verma", "Table No. 21"),
        ("Shayad", "Pritam", 2020, "Romance", "Pritam", "Love Aaj Kal"),
        ("Tum Jo Aaye", "Tulsi Kumar", 2010, "Romance", "Pritam", "Once Upon A Time In Mumbaai"),
        ("Ye Tune Kya Kiya", "Javed Bashir", 2014, "Romance", "Pritam", "Once Upon A Time In Mumbaai Dobara"),
        ("Pee Loon", "Mohan Kanan", 2010, "Romance", "Pritam", "Once Upon A Time In Mumbaai"),
        ("Zara Sa", "Javed Ali", 2008, "Romance", "Pritam", "Jannat"),
        ("Chhod Diya", "Arijit Singh", 2019, "Romance", "Amaal Mallik", "Baazaar"),
        ("Pal", "Arijit Singh", 2018, "Romance", "Javed-Mohsin", "Jalebi"),
        ("Jeene Ke Hain Chaar Din", "Sonu Nigam", 2004, "Comedy", "Sajid-Wajid", "Mujhse Shaadi Karogi"),
        ("Jeene Laga Hoon", "Atif Aslam", 2013, "Romance", "Sachin-Jigar", "Ramaiya Vastavaiya"),
        ("Dil Ibaadat", "KK", 2009, "Romance", "Pritam", "Tum Mile"),
        ("Mere Rashke Qamar", "Rahat Fateh Ali Khan", 2017, "Sufi", "Nusrat Fateh Ali Khan", "Baadshaho"),
        ("Allah Waariyan", "Shafqat Amanat Ali", 2014, "Romance", "Raju Singh", "Yaariyan"),
        ("Hasi Ban Gaye", "Ami Mishra", 2015, "Romance", "Ami Mishra", "Hamari Adhuri Kahani"),
        ("Gerua", "Arijit Singh", 2015, "Romance", "Pritam", "Dilwale"),
        ("Ghunghroo", "Arijit Singh", 2019, "Party", "Vishal-Shekhar", "War"),
        ("Phir Bhi Tumko Chaahunga", "Arijit Singh", 2017, "Romance", "Mithoon", "Half Girlfriend"),
        ("Paniyon Sa", "Atif Aslam", 2018, "Romance", "Rochak Kohli", "Satyameva Jayate"),
        ("Kamli", "Sunidhi Chauhan", 2013, "Dance", "Pritam", "Dhoom 3"),
        ("Aankh Marey", "Neha Kakkar", 2018, "Party", "Tanishk Bagchi", "Simmba"),
        ("Tera Ban Jaunga", "Tulsi Kumar", 2019, "Romance", "Gulshan Kumar", "Kabir Singh"),
        ("Dil Diyan Gallan", "Atif Aslam", 2017, "Romance", "Rahat Fateh Ali Khan", "Tiger Zinda Hai"),
        ("Jaane Tu Ya Jaane Na", "Rashid Ali", 2008, "Pop", "A.R. Rahman", "Jaane Tu Ya Jaane Na"),
        ("Tujhe Kitna Chahne Lage", "Arijit Singh", 2019, "Romance", "Mithoon", "Kabir Singh"),
        ("Kesariya", "Arijit Singh", 2022, "Romance", "Pritam", "Brahmastra: Part One – Shiva"),
        ("Naata Naatu", "Rahul Sipligunj", 2021, "Dance", "M.M. Keeravani", "RRR"),
        ("Apna Bana Le", "Arijit Singh", 2022, "Romance", "Sachin-Jigar", "Bhediya"),
        ("Jhoome Jo Pathaan", "Arijit Singh", 2023, "Party", "Vishal-Shekhar", "Pathaan"),
        ("Tere Sang Yaara", "Atif Aslam", 2016, "Romance", "Arko", "Rustom"),
        ("Kalank Title Track", "Arijit Singh", 2019, "Romance", "Pritam", "Kalank"),
        ("Banjara", "Mohammed Irfan", 2014, "Romance", "Mithoon", "Ek Villain"),
        ("Dil Chahta Hai", "Shankar Mahadevan", 2001, "Pop", "Shankar-Ehsaan-Loy", "Dil Chahta Hai"),
        ("Makhna", "Asees Kaur", 2018, "Party", "Tanishk Bagchi", "Drive"),
        ("Lehra Do", "Arijit Singh", 2021, "Motivational", "Pritam", "83"),
        ("Qaafirana", "Arijit Singh", 2018, "Romance", "A.R. Rahman", "Kedarnath"),
        ("Mast Magan", "Arijit Singh", 2014, "Romance", "Shankar-Ehsaan-Loy", "2 States"),
        ("Gallan Goodiyan", "Shankar Mahadevan", 2015, "Party", "Shankar-Ehsaan-Loy", "Dil Dhadakne Do"),
        ("Mehram", "Darshan Raval", 2020, "Romance", "Pritam", "Love Aaj Kal"),
        ("Desi Girl", "Shankar Mahadevan", 2008, "Pop", "Vishal-Shekhar", "Dostana"),
        ("Shubhaarambh", "Shruti Pathak", 2013, "Folk", "Amit Trivedi", "Kai Po Che"),
        ("Phir Se Ud Chala", "Mohit Chauhan", 2011, "Adventure", "A.R. Rahman", "Rockstar"),
        ("Tera Yaar Hoon Main", "Arijit Singh", 2018, "Friendship", "Amaal Mallik", "Sonu Ke Titu Ki Sweety"),
        ("Sun Saathiya", "Priya Saraiya", 2015, "Dance", "Sachin-Jigar", "ABCD 2"),
        ("Lungi Dance", "Yo Yo Honey Singh", 2013, "Party", "Yo Yo Honey Singh", "Chennai Express"),
        ("Badri Ki Dulhania", "Neha Kakkar", 2017, "Party", "Tanishk Bagchi", "Badrinath Ki Dulhania"),
        ("Kal Ho Naa Ho", "Sonu Nigam", 2003, "Romance", "Shankar-Ehsaan-Loy", "Kal Ho Naa Ho"),
        ("Bolna", "Arijit Singh", 2016, "Romance", "Tanishk Bagchi", "Kapoor & Sons"),
        ("Samjhawan", "Arijit Singh", 2014, "Romance", "Sharib-Toshi", "Humpty Sharma Ki Dulhania"),
        ("Nazm Nazm", "Arko", 2017, "Romance", "Arko", "Bareilly Ki Barfi"),
        ("Saiyaara", "Mohit Chauhan", 2012, "Romance", "Vishal-Shekhar", "Ek Tha Tiger"),
        ("Badtameez Dil", "Benny Dayal", 2013, "Party", "Pritam", "Yeh Jawaani Hai Deewani"),
        ("Deewani Mastani", "Shreya Ghoshal", 2015, "Classical", "Sanjay Leela Bhansali", "Bajirao Mastani"),
        ("Ajeeb Dastan Hai Yeh", "Lata Mangeshkar", 1960, "Romance", "Shankar-Jaikishan", "Dil Apna Aur Preet Parai"),
        ("Ye Shaam Mastani", "Kishore Kumar", 1971, "Romantic Pop", "R.D. Burman", "Kati Patang")
    ]

    insert_query = """
    INSERT IGNORE INTO songs (title, singer, year, genre, composer, album)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    try:
        cursor.executemany(insert_query, songs_data)
        connection.commit()
        print(f"{cursor.rowcount} songs inserted successfully (duplicates skipped).")
    except Error as e:
        print(f"Bulk insert error: {e}")
        connection.rollback()


# Menu
def show_menu():
    print("\n" + "="*50)
    print("     MUSIC MANAGER MENU")
    print("="*50)
    print("1. Create playlist by singer")
    print("2. Create playlist by year and genre")
    print("3. Open and modify playlist")
    print("4. Search songs")
    print("5. Exit")
    print("="*50)


# 1. Create playlist by singer
def create_playlist_by_singer(cursor, connection):
    singer = input("Enter singer name: ").strip()
    cursor.execute("SELECT title, singer, year, genre, album FROM songs WHERE singer = %s", (singer,))
    songs = cursor.fetchall()
    
    if not songs:
        print(f"No songs found for singer: {singer}")
        return
    
    print(f"\nFound {len(songs)} song(s) by {singer}:")
    for i, song in enumerate(songs, 1):
        print(f"  {i}. {song[0]} ({song[2]}) - {song[3] or 'Unknown'}")

    save = input("\nSave as playlist? (yes/no): ").strip().lower()
    if save == 'yes':
        name = input("Playlist name: ").strip()
        if not name:
            print("Invalid name.")
            return
        try:
            cursor.executemany(
                "INSERT IGNORE INTO playlists (playlist_name, song_title, singer) VALUES (%s, %s, %s)",
                [(name, s[0], singer) for s in songs]
            )
            connection.commit()
            print(f"Playlist '{name}' saved!")
        except Error as e:
            print(f"Error saving playlist: {e}")


# 2. Create playlist by year and genre
def create_playlist_by_year_genre(cursor, connection):
    try:
        year = int(input("Enter release year: ").strip())
        genre = input("Enter genre: ").strip()
    except ValueError:
        print("Invalid year.")
        return

    cursor.execute("""
        SELECT title, singer, year, genre, album 
        FROM songs 
        WHERE year = %s AND (genre = %s OR %s IS NULL)
    """, (year, genre, genre))
    songs = cursor.fetchall()

    if not songs:
        print(f"No songs found for year {year} and genre '{genre}'")
        return

    print(f"\nFound {len(songs)} matching song(s):")
    for i, song in enumerate(songs, 1):
        print(f"  {i}. {song[0]} by {song[1]} ({song[2]})")

    save = input("\nSave as playlist? (yes/no): ").strip().lower()
    if save == 'yes':
        name = input("Playlist name: ").strip()
        if not name:
            print("Invalid name.")
            return
        try:
            cursor.executemany(
                "INSERT IGNORE INTO playlists (playlist_name, song_title, year, genre) VALUES (%s, %s, %s, %s)",
                [(name, s[0], year, genre) for s in songs]
            )
            connection.commit()
            print(f"Playlist '{name}' saved!")
        except Error as e:
            print(f"Error: {e}")


# 3. Open and modify playlist
def open_modify_playlist(cursor, connection):
    cursor.execute("SELECT DISTINCT playlist_name FROM playlists")
    playlists = cursor.fetchall()
    if not playlists:
        print("No playlists found.")
        return

    print("\nAvailable Playlists:")
    for p in playlists:
        print(f"  • {p[0]}")

    name = input("\nEnter playlist name: ").strip()
    cursor.execute("SELECT song_title, singer FROM playlists WHERE playlist_name = %s", (name,))
    songs = cursor.fetchall()

    if not songs:
        print(f"Playlist '{name}' is empty or doesn't exist.")
        return

    print(f"\nSongs in '{name}':")
    for i, (title, singer) in enumerate(songs, 1):
        print(f"  {i}. {title} {f'by {singer}' if singer else ''}")

    action = input("\nAction (add/delete/none): ").strip().lower()
    if action == 'add':
        title = input("Song title to add: ").strip()
        cursor.execute("INSERT IGNORE INTO playlists (playlist_name, song_title) VALUES (%s, %s)", (name, title))
        connection.commit()
        print("Added!" if cursor.rowcount else "Song already in playlist.")
    elif action == 'delete':
        title = input("Song title to remove: ").strip()
        cursor.execute("DELETE FROM playlists WHERE playlist_name = %s AND song_title = %s", (name, title))
        connection.commit()
        print("Removed!" if cursor.rowcount else "Song not found.")
    else:
        print("No changes made.")


# 4. Search songs
def search_songs_by_attributes(cursor):
    print("\nSearch by:")
    print("1. Title   2. Singer   3. Year   4. Genre   5. Composer")
    try:
        choice = int(input("Choose (1-5): ").strip())
    except:
        print("Invalid choice.")
        return

    value = input("Enter value: ").strip()
    fields = {1: 'title', 2: 'singer', 3: 'year', 4: 'genre', 5: 'composer'}
    if choice not in fields:
        print("Invalid option.")
        return

    col = fields[choice]
    query = f"SELECT title, singer, year, genre, album FROM songs WHERE {col} LIKE %s"
    cursor.execute(query, (f"%{value}%",))
    results = cursor.fetchall()

    if not results:
        print("No results found.")
        return

    print(f"\n{len(results)} result(s):")
    for r in results:
        print(f"  • {r[0]} by {r[1]} ({r[2]}) - {r[3] or 'Unknown'} | {r[4] or 'Single'}")


# Main
def main():
    if not setup_database():
        print("Failed to set up database. Exiting.")
        return

    try:
        connection = mysql.connector.connect(
            host="localhost", user="Yash", passwd="mysql@123", database="musicmanager"
        )
        cursor = connection.cursor()

        print("\n" + "🎵" * 20)
        print("   WELCOME TO MUSIC MANAGER! 🎵")
        print("🎵" * 20)
        print("Organize, search, and enjoy your music collection!\n")

        while True:
            show_menu()
            choice = input("Enter choice (1-5): ").strip()

            if choice == '1':
                create_playlist_by_singer(cursor, connection)
            elif choice == '2':
                create_playlist_by_year_genre(cursor, connection)
            elif choice == '3':
                open_modify_playlist(cursor, connection)
            elif choice == '4':
                search_songs_by_attributes(cursor)
            elif choice == '5':
                print("Thank you for using Music Manager! Goodbye! 🎶")
                break
            else:
                print("Invalid choice. Try again.")

    except Error as e:
        print(f"Connection error: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()
