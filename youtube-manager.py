import json


def load_data():
    pass
def list_all_videos(video):
    pass


def add_video(video):
    pass


def update_videos(videos):
    pass

def delete_video(videos):
    pass




def main():
        videos=load_data()
        while True:
            print("\n Welcome to youtube manager")
            print("1. List all youtube videos")
            print("2. Add a youtube video ")
            print("3. Update a youtube video details")
            print("4. Delete a youtube video ")
            print("5. Exit the app")
            choice=input("Enter you choice")
            match choice:
                case '1':
                    list_all_videos(videos)
                case '2':
                    add_video(videos)
                case '3':
                    update_videos(videos)
                case '4':
                    delete_video(videos)
                case '5':
                    break
                case _:
                    print("Invalid Choice")


if __name__=="main_":
    main()