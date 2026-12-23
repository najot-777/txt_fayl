with open("sonlar.txt", "r") as f:
    sonlar = []
    for raqam, qator in enumerate(f, start=1):
        try:
            sonlar.append(int(qator.strip()))
        except ValueError as xato:
            raise ValueError(
                f"sonlar.txt faylining {raqam}-qatorida butun son yo'q: {qator.strip()!r}"
            ) from xato

if not sonlar:
    raise ValueError("sonlar.txt bo'sh: kamida bitta son kiriting.")

yigindi = sum(sonlar)
eng_katta = max(sonlar)
ortacha = yigindi / len(sonlar)

print("Yig'indi:", yigindi)
print("Eng katta:", eng_katta)
print("O'rtacha:", ortacha) #6