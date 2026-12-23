while True:
    try:
        gap = input("Gap kiriting: ")
    except EOFError:
        print("\nKiritish tugadi.")
        break
    if gap == "chiqish":
        break
    with open("files.txt", "a", encoding="utf-8") as f:
        f.write(gap + "\n")

with open("files.txt", "r", encoding="utf-8") as f:
    print(len(f.readlines()), " ta qator")
#9