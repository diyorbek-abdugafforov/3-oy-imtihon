sonlar = [-15, 8, -3, 22, -11, 5, 17, -9]
modul = list(map(lambda x: x*(-1) if x<0 else x, sonlar))
print(f"Absolut qiymati: {modul}")
katta10 = list(filter(lambda x: x>10,modul))
print(f"10 dan katta sonlar: {katta10}")