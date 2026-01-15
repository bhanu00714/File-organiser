import os
import shutil
img_files = []
txt_files = []
pro_files = []
sub_folders = []
user_files = input("Enter the path: ").split(",")
def file_org(name,files):
    if not os.path.exists(name):
        os.mkdir(name)
    for i in files:
        if os.path.exists(name) and os.path.exists(i):
            shutil.move(i,name)
        else:
            print("file not found")
    sub_folders.append(name)
for i in user_files:
    name,loc = i.rsplit('.',1)
    if loc == "png":
        img_files.append(i)
    elif loc == "txt":
        txt_files.append(i)
    else:
        pro_files.append(i)
name = input("Enter your folder name (image): ")
file_org(name,img_files)
name = input("Enter your folder name (text): ")
file_org(name,txt_files)
name = input("Enter your folder name (programs): ")
file_org(name,pro_files)
name = input("Enter your master folder name: ")
file_org(name,sub_folders)

        

        
