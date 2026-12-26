with open("sonlar.txt", encoding="utf-8") as f:
    sonlar = [int(qator) for qator in f if qator.strip()]






if sonlar:
    print("yigind:", sum(sonlar))
    print("max:", max(sonlar))
    print("orta:", sum(sonlar) / len(sonlar))


else:
    print("faylda son yoq")