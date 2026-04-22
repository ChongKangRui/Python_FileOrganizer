# This is a sample Python script.
import pathlib
from pathlib import Path
import shutil

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
pathCategory = {
    ".jpg" : "Image",
    ".png" : "Image",
    ".pdf" : "File",
    ".wav" : "Music",
    ".mp4" : "Video",
    ".mp3" : "Music",
    ".txt" : "Text",
    ".csv" : "File"
    }

def moveFile(fileString, targetSourceFolder):
    targetPath = targetSourceFolder / fileString.name

    if not targetPath.exists():
        shutil.move(str(fileString), str(targetSourceFolder))
    else:
        counter = 1
        while True:
            newName =  f"{fileString.stem}_{counter}{fileString.suffix.lower()}"
            finalPath = targetSourceFolder / newName
            if not finalPath.exists():
                print(finalPath)
                shutil.move(str(fileString), str(finalPath))
                break
            counter+=1


def organizeFolder():
    currentFolder = Path.cwd()

    fileItems = Path.iterdir(currentFolder)

    for fileType, folder in pathCategory.items():
        folder_path = currentFolder / folder
        if not folder_path.exists():
            Path.mkdir(folder_path)


    for item in fileItems:
        if  item.is_file():
            extension = item.suffix.lower()
            if extension in pathCategory.keys():
                #print(extension)
                print(item.name)
                targetPath = currentFolder/str(pathCategory.get(extension))
                moveFile(item, targetPath)
                #shutil.move(str(item), str(pathCategory.get(extension)))


    #for item in fileItems:
    #    if item.is_dir():
    #        if item.name in pathCategory.values():
    #            print(item, "is a related directory")
    #    else:
    #        print(item, "is a file")




# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    organizeFolder()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
