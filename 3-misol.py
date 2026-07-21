sonlar = []
for i in range(1,6):
    son= int(input(f"{i}-son: "))
    sonlar.append(son)
uzunlik = len(sonlar)
topdim = False
while not topdim:
    topdim = True
    for i in range(uzunlik-1):
        if sonlar[i]>sonlar[i+1]:
            sonlar[i], sonlar[i+1]=sonlar[i+1], sonlar[i]
            topdim=False
print("Sonlar o'sish tartibida:")
print(*sonlar)
print(f"Eng kichik son: {sonlar[0]}")
print(f"Eng katta son: {sonlar[uzunlik-1]}")

