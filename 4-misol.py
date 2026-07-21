shaharlar = {
    "TOS": "Toshkent",
    "SAM": "Samarqand",
    "BUX": "Buxoro",
    "NAM": "Namangan",
    "AND": "Andijon"
}

shahar_kodi =  input("Shahar kodini kiriting: ")
shahar_kodi = shahar_kodi.upper()
for kod, nomi in shaharlar.items():
    if shahar_kodi==kod:
        print(f"Shahar nomi: {nomi}")
        break
else:
    print("Bunday shahar kodi yo'q")
        