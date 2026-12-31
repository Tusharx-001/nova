from pathlib import Path
import os
import memory

# search wale 5 folder
home_folder = Path.home()
folders = [
    Path(os.environ["PROGRAMDATA"]) / "Microsoft/Windows/Start Menu/Programs",
    Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs",
    home_folder / "Documents",
    home_folder / "Desktop",
    home_folder / "Downloads",
]


def file_path(file_name):
    # memory mein path hai toh wahi do
    data = memory.load_memeory()
    name = file_name.strip().lower()
    if not name:
        return None

    if data is not None:
        paths = data.get("paths", {})
        if file_name in paths:
            path = paths[file_name]
            if Path(path).exists():
                print(f"{file_name} mil gayi hai")
                return Path(path)

    # folder mein search karo
    related_file = []
    for folder in folders:
        print(f"{folder.name} scan ho raha hai...")
        for file in folder.rglob("*"):
            stem = file.stem.lower()
            if "uninstall" in stem:
                continue
            if file.is_file() and (name in stem or name == file.name.lower()):
                related_file.append(file)

    # result ke hisaab se jawab do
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
                print(f"number should be between{0} to {len(related_file)-1}")
            else:
                return related_file[int(user_need)]
        else:
            print("input should be number")


if __name__ == "__main__":
    print("nova is awake")

    # safe type ki list, baaki par sawaal
    safe_files = [
        ".txt", ".md", ".log", ".csv",
        ".pdf", ".docx", ".xlsx", ".pptx",
        ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp",
        ".mp3", ".wav",
        ".mp4", ".mkv", ".avi", ".mov",
    ]

    # command loop
    while True:
        data = memory.load_memeory()
        try:
            command = input().strip()
            if "kaam close" == command.lower():
                print("nova is diactivate")
                break

            elif command.lower().startswith("open "):
                opened = False
                new_str = command[len("open "):]
                file_name = new_str.strip().lower()
                result = file_path(file_name)
                try:
                    if result is None:
                        print("file nhi mili ya chuni nhi gayi sir")

                    # file kholo, safe nahi hai toh pehle poochho
                    else:
                        print("mil gayi:", result)
                        if result.suffix.lower() not in safe_files and not (result.suffix.lower() == ".lnk" and (result.is_relative_to(folders[0]) or result.is_relative_to(folders[1]))):
                            confirm = input("kya file kholni hai (y/n):")
                            if confirm.strip().lower() not in ("y", "yes"):
                                print("ok,file nhi kholi")
                            else:
                                print("file khol raha hu")
                                os.startfile(result)
                                print("file khol di")
                                opened = True
                        else:
                            os.startfile(result)
                            print("file khol di")
                            opened = True

                except OSError as e:
                    print("file nhi khol paya", e)

                # path yaad rakhna hai ya nahi
                else:
                    if result is None or data is None or data.get("paths", {}).get(file_name) == str(result):
                        continue
                    else:
                        if opened is False:
                            continue
                        else:
                            save = input("sir,kya path yaad rakha hai?(y/n):")
                            if save.strip().lower() == "y" or save.strip().lower() == "yes":
                                path_store = f"yaad rakho paths:{file_name.lower()}={str(result)}"
                                print(memory.store_memory(path_store))
                            else:
                                print("kaam ho gaya, path save nhi kiya")

        except (KeyboardInterrupt, EOFError):
            print("\nnova is deactivated")
            break
