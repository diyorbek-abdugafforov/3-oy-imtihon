from datetime import datetime
try:
    yil =  input("Tug'ilgan yilingizni kiriting: ")
    uzunlik = len(yil)
    yil=int(yil)
    today = datetime.now()
    hozr=int(today.strftime("%Y"))

    if uzunlik==4 and 1900<yil<2026:
        print(f"{hozr-yil} yoshdasiz!")
    else:
        raise ValueError ("Aldamang brat🤣, bu yilda tug'ilmagansiz😂🕵️")

except ValueError as f:
    print(f)
