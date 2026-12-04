znamky=[5,2,1,3,5,4,3,1,2]

print(znamky)

#znamky.remove(5)
while 5 in znamky:
    znamky.remove(5)
print(znamky)
print()

znamky=[5,2,3,4,2,5,1]

pocet_prvku=len(znamky)
i=1
while i<=pocet_prvku:
    vybrany_prvek=znamky.pop(0)
    if vybrany_prvek !=5:
        znamky.append(vybrany_prvek)
    i+=1
print(znamky)
print()

znamky=[5,2,4,2,3,5,4,1,2]
i=0
while i<len(znamky):
    if znamky[i]==5:
        znamky.pop(i)
    i+=1
print(znamky)