def nusxa(manba: list, nishon: list) -> bool:
    if not manba:
        return False

    nishon[:] = reversed(manba)
    print(nishon)
    return True

with open("files.txt", encoding="utf-8") as f:
    manba = f.readlines()
    print(manba)

    nishon = []   
    result = nusxa(manba, nishon)
    if result == True:
        print("Manba muvofaqiyatli kuchirildi")
    else:
        print("Manba muvofaqiyatsiz kuchirildi!")
#10