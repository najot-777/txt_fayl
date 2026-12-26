def nusxa(manba: str, nishon: str) -> bool:
    try:
        with open(manba, encoding="utf-8") as f:    
            qatorlar = f.read().splitlines()
    except FileNotFoundError:                       
        return False

    with open(nishon, "w", encoding="utf-8") as f:
        for qator in reversed(qatorlar):
            f.write(qator + "\n")
    return True


result = nusxa("files.txt", "natija.txt")
if result:
    print("Manba muvaffaqiyatli ko'chirildi")
else:
    print("Manba muvaffaqiyatsiz ko'chirildi!")