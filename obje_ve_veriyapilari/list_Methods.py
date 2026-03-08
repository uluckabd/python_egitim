# numbers=[1,2,6,3,85,96,321,5988,]
# letters=["a","f","y","p"]

# print(min(numbers)) #en kucuk elemani bul
# print(max(numbers))
# print(max(letters)) #alfabetik olarak

# print(numbers[3:6]) # 3 ve 6 arasını al
# numbers[4]=40
# print(numbers)
# numbers.append(49) # listeye sayı eklmemeizi sağlatr
# numbers.insert(3,78) #3. indexe 88 ekle 
# numbers.pop(4) #  parantes bossa en sondaki elemani sil doluysa o indexi sil
# numbers.remove(40) # silinmek istenen degeri gir
# numbers.sort() # sayisal degere gore sirala
# letters.sort()
# print(letters)
# letters.reverse()
# print(letters)
# print(len(letters))
# print(numbers.count(6)) #listede kac tane 3 var
# numbers.clear()
# print(numbers)

# listmehod in python 3dschol dan bakabalirisin

#ornek 

isimler=["ali","veli","ahmet","mehmet"]
yil=[1998,2000,1995,1695]

isimler.append("cenk") # liste sonuna cenk ekle
isimler.insert(0,"zehra") #0. indexten önce sena ekle
isimler.insert(len(isimler),"dodo")
isimler.remove("ali")
isimler.pop(1)
indeks=isimler.index("ahmet")
print(indeks)
isimler.pop(indeks)
sonuc="ali" in isimler
print(sonuc)
print(isimler[::-1])
isimler.reverse
isimler.sort()
yil.sort()
print(yil)
print(isimler)
str="audi , merso"
somuc=str.split(",")
print(somuc)

min=min(yil)
max=max(yil)
print(min,max)

markalar=[]
giris=input("marka giriniz:")
markalar.append(giris)
print(markalar)
