import json
from pathlib import Path 
import logging

logger=logging.getLogger(__name__)
memory_path=Path(__file__).parent/"memory.json"
temp_path=Path(__file__).parent/"temprory.json"

def load_memeory():
    try:
        with open(memory_path,"r") as f:
            content=f.read()
            if not content.strip():
                    print("file khali hai")
                    return {}
            return json.loads(content)
    except FileNotFoundError as e:
        print("file nhi mili",e)
        logger.error(e)
        return {}
    except ValueError:
        print("file kharab hai")
        return None

def dump_memory(data):
    with open(temp_path,"w") as f:
        json.dump(data,f,indent=2)
    temp_path.replace(memory_path)
    logger.warning("memory was updated")
        

def store_memory(order):
    check=order.lower()
    
    if check.startswith("yaad rakho"):
        new_str=order[len("yaad rakho"):]
        if new_str.find(":")>new_str.find("=") or ":" not in new_str:
            new_str="general:"+new_str

        if "=" not in new_str:
            return(f"give correct format:yaad rakho catagory:key=value")

        catagory,text=new_str.split(":",1)
        key,value=text.split("=",1)
        catagory,key,value=catagory.strip(),key.strip(),value.strip()
        data=load_memeory()

        if not catagory or not key or not value:
            return("catagory,key,value kabhi khali nhi hoo sakte")

        if data is None:
            return("memory file kharab hai kuch save nhi kiya")

        else:
            if catagory in data:
                data[catagory][key]=value
                dump_memory(data)
                logger.info("memory updated")
                return("kaam hoo gaya sir!!!")
                
            else:
                sub_dic={}
                sub_dic[key]=value
                data[catagory]=sub_dic
                dump_memory(data)
                logger.info("memory updated")
                return("kaam hoo gaya sir!!!")

    elif check.startswith("kya yaad hai"):
        file_data=load_memeory()
        if file_data is None:
            return("file kharab hai nhi padh sakta")
        else:
            return(file_data)

    else:
        return("samajh nhi aya")



if __name__=="__main__":
    print("nova is awake")
    while True:
        try:
            order=input().strip()
        except (KeyboardInterrupt, EOFError):
            print("\nnova is deactivated")
            break

        if order.lower()=="kaam close":
            print("nova is deactivated")
            break

        print(store_memory(order))
    