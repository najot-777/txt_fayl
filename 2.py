data = []
with open("ballar.txt", encoding="utf-8") as f:
    for raqam, qator in enumerate(f, start=1):
        qator = qator.strip()
        qismlar = qator.rsplit(",", 1)
        if len(qismlar) != 2 or not qismlar[0].strip():
            raise ValueError(
                f"ballar.txt faylining {raqam}-qatori 'ism,ball' formatida emas: {qator!r}"
            )
        try:
            ball = int(qismlar[1].strip())
        except ValueError as xato:
            raise ValueError(
                f"ballar.txt faylining {raqam}-qatorida ball butun son emas: {qator!r}"
            ) from xato
        data.append((qator, ball))

print([qator for qator, _ in data])

with open("otganlar.txt", "w", encoding="utf-8") as f:
    for qator, ball in data:
        if ball >= 70:
            f.write(qator + "\n")

with open("qolganlar.txt", "w", encoding="utf-8") as f:
    for qator, ball in data:
        if ball < 70:
            f.write(qator + "\n")