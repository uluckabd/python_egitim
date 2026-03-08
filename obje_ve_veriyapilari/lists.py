# message="merhaba benim adım abdullah"
# print(message[0])

# my_list=[1,2,3,4]
# my_list2=["bir",2,True,4]

# total=my_list+my_list2
# kullanici1=["ali",22]
# kullanici2=["veli",2]

# topkul=[kullanici1,kullanici2] #liste icinde listeyi boyle yapariz

# print(topkul)

arac_List=["bmw","mercedes","opel","mazda"]
print(len(arac_List))
print(arac_List[0])
arac_List[-1]="toyota" # -1 indexine toyota ile guncelle 
print(arac_List)
print("mercedes" in arac_List) #araclistesinde mercedes var mi
print(arac_List[0:3]) # ilk üc elemanı ver
arac_List[-2:]=["toyota","reno"] #guncelle
yeni_arac=arac_List+["audi","nissan"]
print(yeni_arac)
del arac_List[-1]# son elemani sil
print(yeni_arac[::-1])

ogrenci1=["ali","kaya",12,[80,90,70]]
ogrenci2=["memet","deniz",18,[10,90,50]]
ogrenci3=["ibo","mert",15,[0,90,70]]

print(ogrenci1[0]),
print(ogrenci2[3][2])

ort=f"{ogrenci1[0] } {ogrenci1[1]} {ogrenci1[2]} yasinde ve not ortalamasi{((ogrenci1[3][0])+(ogrenci1[3][1])+(ogrenci1[3][2]))/3})"
print(ort)

