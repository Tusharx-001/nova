def bazaar():
    print("bazaar gaya")
    return input("kya laya: ")

if bazaar() is None:
    print("kuch nahi laya")
else:
    print("laya:", bazaar())