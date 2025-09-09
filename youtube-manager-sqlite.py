import sqlite3
conn=sqlite3.connect('youtube_videos.db')
cursor=conn.cursor()
cursor.execute('''
            CREATE TABLE IF NOT EXISTS videos(
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NOT NULL
               )
               
               ''')

def list_videos():
     cursor.execute("SELECT * FROM videos")
     for row in cursor.fetchall():
          print(row)


def update_video(video_id,name,time):
     cursor.execute("UPDATE videos SET name=? , time =? where id=? ",(name , time,video_id))
     conn.commit()



def add_video(name,time):
    cursor.execute("INSERT INTO videos(name ,time ) VALUES (?,?) ",(name,time))
    conn.commit()



def delete_video(video_id):
     cursor.execute("DELETE FROM videos WHERE id = ?",(video_id,))
     conn.commit()



def main():
    while True:
            print("\n Welcome to youtube manager")
            print("1. List all youtube videos")
            print("2. Add a youtube video ")
            print("3. Update a youtube video details")
            print("4. Delete a youtube video ")
            print("5. Exit the app")
            choice=input("Enter you choice ")
            if choice=='1':
                 list_videos()
            elif choice == '2':
                 name=input("enter video name : ")
                 time=input("enter video duration: ")
                 add_video(name,time)
            elif choice == '3':
                 video_id=input("Enter video id to update ")
                 name= input("Enter video name")
                 time= input("Enter video duration")
                 update_video(video_id,name,time)
            elif choice == '4':
                 video_id=input("Enter video id to delete ")
                 delete_video(video_id)
            elif choice=='5':
                 break
            else:
                 print("invalid choice ")
    conn.close()


if __name__=="__main__":
    main()