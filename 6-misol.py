parol = input("Parol kiriting: ")
count = 0
for i in parol:
    if i.isdigit():
        count+=1

if len(parol)>=8 and count>=1:
    print("Parol qabul qilindi!")
else:
    print("Parol qabul qilinmadi!")
