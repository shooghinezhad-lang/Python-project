# import modules global variable
from pathlib import Path
import shutil

base_dir = Path("/home")    # write your name directories
target_dir = base_dir / "sorted"


# delare categories and extentions
FILE_CATEGORIES ={
    "images" :[".png"],
    "documents" :[".pdf"],
    "videos" :["mp4"],
    "audio" :[".mp3"],
    "archives" :[".zip"]
}


# create directories base on categories
def create_categoroy_directories():
    for category,_ in FILE_CATEGORIES.items():
        (target_dir / category).mkdir(parents=True, exist_ok=True)

#searching and categorizing files
def searching_and_categorize_file():
    for file in base_dir.rglob("*"):
        for category,exceptions in FILE_CATEGORIES.items():
            if file.suffix in exceptions:
                try:
                    shutil.copy(file, target_dir / category)
                except shutil.SameFileError:
                    pass




# run the application
create_categoroy_directories()
searching_and_categorize_file()