import os
import shutil
img_files = []
txt_files = []
pro_files = []
sub_folders = []
class Fileorgfea:
    def file_org(self,name,files):
        if not os.path.exists(name):
            os.mkdir(name)
        for i in files:
            if os.path.exists(name) and os.path.exists(i):
                shutil.move(i,name)
            else:
                print(f"{i} file not found")
        sub_folders.append(name)

    def sorting(self,user_files):
        for i in user_files:
            loc = i.rsplit('.',1)
            if loc[1] == "png":
                img_files.append(i)
            elif loc[1] == "txt":
                txt_files.append(i)
            else:
                pro_files.append(i)

user_files = input("Enter the path: ").split(",")
Filefe = Fileorgfea()
Filefe.sorting(user_files)

name = input("Enter your folder name (image): ")
Filefe.file_org(name,img_files)
name = input("Enter your folder name (text): ")
Filefe.file_org(name,txt_files)
name = input("Enter your folder name (programs): ")
Filefe.file_org(name,pro_files)
name = input("Enter your master folder name: ")
Filefe.file_org(name,sub_folders)

        

        
