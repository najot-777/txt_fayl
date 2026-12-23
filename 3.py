with open("matn.txt", "r", encoding="utf-8") as file:
    matn = file.read()

qatorlar = len(matn.splitlines())
sozlar = len(matn.split())
belgilar = len(matn)

print("Qatorlar soni:", qatorlar)
print("So'zlar soni:", sozlar)
print("Belgilar soni:", belgilar) #8