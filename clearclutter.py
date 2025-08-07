import os

class cleanclutter:
    def __init__(self,folderpath):
        self.folderpath= folderpath
        os.chdir(folderpath)

    def get_files_by_type(self):
        files=[f for f in os.listdir() if os.path.isfile(f)]

        filesbytype={}

        for file in files:
            name,ext= os.path.splitext(file)
            ext=ext.lower()
        
            filesbytype.setdefault(ext,[]).append(file)

        return filesbytype
    
    def rename(self):
        filestype= self.get_files_by_type()

        for ext,filelist in filestype.items():
            filelist.sort()

            for i,oldname in enumerate(filelist,1):
                newname= f"{i}{ext}"
                os.rename(oldname,newname)
                print(f"{oldname} → {newname}")

folderpath= input("Enter folder path: ")
cleaner= cleanclutter(folderpath)
cleaner.rename()










        