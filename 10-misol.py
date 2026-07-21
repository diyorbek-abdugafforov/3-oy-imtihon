filename = "mevalar.txt"
with open(filename, "w") as f:
    n = int(input("Nechta meva kiritmoqchisiz: "))
    for i in range(1, n+1):
        meva=input(f"{i}-meva: ")
        f.write(meva+"\n")
qidiruv =  input("Qidirilayotgan meva bosh harfini kiriting: ")
count=0
with open(filename, "r") as f:
    for i in f.read().split():
        if i[0].upper()==qidiruv.upper():
            print(i)
            count+=1
if count>0:
    print(f"{count} ta meva topildi! ")
else:
    print("Bunday  harf bilan boshlanuvchi meva yo'q!")



