from pathlib import Path
import os
import memory
import logging

logger=logging.getLogger(__name__)

# search wale 5 folder
home_folder = Path.home()
folders = [
    Path(os.environ["PROGRAMDATA"]) / "Microsoft/Windows/Start Menu/Programs",
    Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs",
    home_folder / "Documents",
    home_folder / "Desktop",
    home_folder / "Downloads",
]

# apps ke path jo 5 folder se bahar hai
apps= {
    "notepad": r"C:\Windows\System32\notepad.exe",
    "calculator": r"C:\Windows\System32\calc.exe",
    "paint": r"C:\Windows\System32\mspaint.exe",
    "cmd": r"C:\Windows\System32\cmd.exe",
    "powershell": r"C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe",
    "explorer": r"C:\Windows\explorer.exe",
    "task manager": r"C:\Windows\System32\Taskmgr.exe",
    "snipping tool": r"C:\Windows\System32\SnippingTool.exe",
    "wordpad": r"C:\Windows\System32\write.exe",
    "control panel": r"C:\Windows\System32\control.exe",
}

# file jo bina permisson ke khulengi
safe_files = [
        ".txt", ".md", ".log", ".csv",
        ".pdf", ".docx", ".xlsx", ".pptx",
        ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp",
        ".mp3", ".wav",
        ".mp4", ".mkv", ".avi", ".mov",
    ]

# path memory ke andar check
def file_memory_path(file_name):
    data = memory.load_memeory()
    name = file_name.strip().lower()
    if not name:
        return None

    if data is not None:
        paths = data.get("paths", {})
        if name in paths:
            path = paths[name]
            if Path(path).exists():
                print(f"{name} mil gayi hai")
                return Path(path)

# folder ke bahar wale apps ka path
def apps_path(file_name):
    name=file_name.strip().lower()
    if name in apps:
        path=Path(apps[name])
        if path.exists():
            return path

# folder mein search karo
def folder_search(file_name):
    name=file_name.strip().lower()
    related_file = []
    if not name:
        return None
    for folder in folders:
        print(f"{folder.name} scan ho raha hai...")
        for file in folder.rglob("*"):
            stem = file.stem.lower()
            if "uninstall" in stem:
                continue
            if file.is_file() and (name in stem or name == file.name.lower()):
                related_file.append(file)

    # 1 se jya file mile toh dikhaye saare path konsa chalana hai
    if not related_file:
        return None

    if len(related_file) == 1:
        return related_file[0]

    if len(related_file) > 1:
        print("konsi file chaiye,sir:")
        for i, path in enumerate(related_file):
            print(i, path)
        user_need = input(f"type(0-{len(related_file)-1}):")
        if user_need.isdigit():
            if int(user_need) >= len(related_file) or int(user_need) < 0:
                print(f"number should be between 0 to {len(related_file)-1}")
            else:
                return related_file[int(user_need)]
        else:
            print("input should be number")

#file app kholne ke liye
def app_run(path):
    opeaned=False
    try:
        print("file khol raha hu")
        os.startfile(path)
        logger.info(f"{path.stem} was opeaned")
        opeaned=True
    except OSError as e:
        print(f"file nhi khol paya{e}")
        logger.error(e)
    return opeaned

#permission
def permission(question):
    print(question)
    allow=input("enter (y/n)")
    if allow.strip().lower() in ("y","yes","haan"):
        logger.warning(f"{question} permission granted")
        return "y"
    else:
        return "n"

#upar ke teeno mei se exist path return kare
def path_confirm(command):
    new_str=command[len("open"):].strip()
    file_name=new_str.lower()
    path=file_memory_path(file_name)
    if path is  not None:
        return path
    
    path=apps_path(file_name)

    if path is not None:
        return path

    path=folder_search(file_name)

    if path is not None:
        return path

    else:
        return None

 #path ko memory mei save
def save_path(file_name,path):
    data=memory.load_memeory()
    if data is not None:
        logger.warning("memory was updated")
        path_store = f"yaad rakho paths:{file_name.lower()}={str(path)}"
        return memory.store_memory(path_store)


# bina pooche khul sakti hai ya nahi
def is_safe(path):
    if path.suffix.lower() in safe_files:
        return True
    if path.suffix.lower() == ".lnk":
        return path.is_relative_to(folders[0]) or path.is_relative_to(folders[1])
    return False

def open_command(command):
    if not command.lower().startswith("open "):
        return None

    new_str = command[len("open "):].strip()
    file_name = new_str.lower()

    path = path_confirm(command)
    if path is None:
        return "file nhi mili"

    if not is_safe(path):
        question1 = permission("sir,kya file kholni hai?")
        if question1 == "n":
            return "file nhi kholi"

    run = app_run(path)
    if run is False:
        return "file nhi khol paya"

    data = memory.load_memeory()
    if data is None:
        return "file khol di, par memory read nhi hui"

    paths = data.get("paths", {})
    if str(path) == paths.get(file_name):
        return "kaam hoo gaya sir"

    question2 = permission("sir,kya path yaad rakhna hai?")
    if question2 == "y":
        return save_path(file_name, path)
    return "ok sir,path yaad nhi kiya"
                
if __name__ == "__main__":
    print("nova is awake")
    command=input()
    print(open_command(command))

                            

                

        



        

        

    
        

        




