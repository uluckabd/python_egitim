message=" merhaba. benim adim abdullah.yas 22"

message=message.upper() # upper() methodu butun harfleri buyuk harfe cevirir
message=message.lower() # hepsi kucuk kucuk harf olur
message=message.title() # bas harfler buyuk olur
message=message.capitalize() #sadece ilk harf buyuk olur
message=message.strip() # bastaki boslugu yok eder
message=message.split(".") #her kelimeyi ayırır parcalar icine ne yazarsak oralardan parcalar
message=" xx ".join(message) #kelimeleri birleştirir ve aralarına ne koymamızı burada ekleyebiliriz xx
index=message.find("abdullah") #kelime aramamızı sağlar arama kelimesinin indexini bize döner eğer yoksa -1 döner
varmi=message.startswith("M") # message M ile mi basliyor
varmi=message.endswith("s") # message s ile mi bitiyor
message=message.replace("abdullah","mehmet") # abdullahı bul mehmet ile degistir ilk yer degisecek 2 yer yeni yazilacak
message=message.center(50) #100 karakterlik alan olustur yaziyi ortala
message=message.count("a") #kac tane bundan var ya da var mi sorusunun cevabı

print(message)

# string method python diye google arat orda daha cok var
