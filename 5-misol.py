def kvadrat(n):
    return n**2
def kub(n):
    return n**3


sonlar=[]
for son in range(1,6):
    son= int(input(f"{son}-son: "))
    sonlar.append(son)
print("Son | Kvadrat | Kub ")
print("----|---------|-----")
for i in sonlar:
    print(f"{i}   | {kvadrat(i)}       | {kub(i)}   ")
    