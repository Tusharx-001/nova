from pathlib import Path

def main():
    return f"Nova is awake"

def find_memory():
    file_path=Path(__file__).resolve()
    folder_path=file_path.parent
    memory_file=Path(f"{folder_path}/memory.json")
    return memory_file

if __name__=="__main__":
    print(main())
    find_memory()