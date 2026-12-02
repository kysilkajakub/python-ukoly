def prumerna_hodnota(s):
    pocet_teplot=len(s)
    soucet=0
    i=0
    while i<pocet_teplot:
        soucet+=s[i]
        i+=1
    return soucet/pocet_teplot

teploty= [2.1, 3.8,5.4,6.7,5.2,3.9,-5 ]
teploty.append(-15)
teploty.sort()
teploty.reverse()
print(f"průměrná teplota: {teploty}:  {prumerna_hodnota(teploty)}")
teploty_dalsi_tyden=[1,-2.5,-5.4]
print(f"prumerna teplota{teploty_dalsi_tyden}:{prumerna_hodnota(teploty_dalsi_tyden)}")