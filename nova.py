from pathlib import Path
import memory
import file_tools
import github_tools

def main():
    return f"Nova is awake"

# memory ka path return karta hai
def find_memory():
    file_path=Path(__file__).resolve()
    folder_path=file_path.parent
    memory_file=Path(f"{folder_path}/memory.json")
    return memory_file


if __name__=="__main__":
    print(main())
    find_memory()
    while True:
        try:
            command=input().strip()
            if command.lower()=="kaam close":
                print("nova is deactivate")
                break

            if command.lower().startswith("open "):
                app_open=file_tools.open_command(command)
                print(app_open)

            elif command.lower().startswith("yaad rakho ") or command.lower()=="kya yaad hai":
                info_save=memory.store_memory(command)
                print(info_save)

            elif command.lower()=="git status":
                print(github_tools.git_run(github_tools.git_commands["status"]))

            elif command.lower()=="git push":
                print(github_tools.git_push(command))

            else:
                print("samajh nhi aya")

        except (KeyboardInterrupt,EOFError) as e:
            print("nova is deactivated",e)
            break


            
