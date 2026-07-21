def sonlar_yigindisi(royxat):
    if len(royxat)==0:
        return 0
    return royxat[0]+sonlar_yigindisi(royxat[1:])

print(f"Sonlar yig'indisi: {sonlar_yigindisi([10,20,30])}")