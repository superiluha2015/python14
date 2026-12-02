import requests
import pathlib
import os
import shutil


def download_picture(picture_link, folder, file_name):
    file_path = os.path.join(folder, file_name)
    response = requests.get(picture_link)
    response.raise_for_status()
    with open(file_path, "wb") as file:
        file.write(response.content)


def main():
    folder = "dogs"
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    if not os.path.isdir(folder):
        os.mkdir(folder)
    for number in range(50):
        url = "https://random.dog/woof.json"
        params = {
            "filter" : "mp4,webm"
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        dog = response.json()
        picture_link = dog["url"]
        picture_extension = pathlib.Path(picture_link).suffix
        file_name = f"dog{number}{picture_extension}"
        download_picture(picture_link, folder, file_name)


if __name__ == "__main__":
    main()