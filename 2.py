with open("files.txt", encoding="utf-8") as f:
    data = f.readlines()
    data = list(map(lambda x: x.strip(), data))
    print(data)

with open("otganlar.txt", "w", encoding="utf-8") as f:
    otganlar = list(filter(lambda x: int( x.split(",")[1] ) >= 70, data))   
    for i in otganlar:
        f.write(i + "\n")

with open("qolganlar.txt", "w", encoding="utf-8") as f:
    qaytganlar = list(filter(lambda x: int( x.split(",")[1] ) < 70, data))
    for i in qaytganlar:
        f.write(i + "\n")
