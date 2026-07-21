son = int(input("Son kiriting: "))
yigindi=0
for i in range(1,son+1):
    if i%2!=0:
        print(i)
        yigindi+=i
print(f"1 dan {son} gacha toq sonlar yig'indisi: {yigindi}")