website="http://www.google.com"
course="python kursu:bastan sona python egitimi"

uzunluk=len(course)
uzunluk2=len(website)
print(uzunluk)
print(website[7:10])
print(website[uzunluk2-3:uzunluk2])
sonuc=course[::-1] #tersten yazdırma
print(sonuc)
name="bora"
surname="yılmaz"
yas=22
meslek="muhendis"
print(f"benim adım {name} soyadım {surname} {yas} yasindayim ve meslegim {meslek}")

message="hello world"
message=message[0:6]+"W"+message[-4:]
print(message)

x="abc"
print(x*3)