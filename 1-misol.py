ism =  input("Ism kiriting: ")
yosh = int(input("Yosh kiriting: "))
if yosh>0:
    if yosh>=18:
        print(f"Salom, {ism}. Siz voyaga yetgansiz!")
    else:
        print(f"Salom, {ism}. Siz {18-yosh}  yildan keyin voyaga yetasiz!")
else:
    print("Manfiy son kiritmang!")