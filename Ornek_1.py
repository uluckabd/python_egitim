arabalar={
    "bmw":{
    "yil":"2013",
    "model":" 5",
    "paket":"exclusive",
    "stok":"15",
    "fiyat":"500"
    },
    "audi":{
    "yil":"2015",
    "model":" A8",
    "paket":"advanced",
    "stok":"20",
    "fiyat":"800"
    },
}

araba=input("hangi aractan istiyosunuz: ")
istek=input(f"kac adet {araba} istiyosunuz:")
sayi=int(istek)
top_fiyat=int(arabalar[araba]["fiyat"])
print(f"sectiginiz {araba} marka otomobilden {istek} adet aldnız.toplam borcunuz {sayi*top_fiyat}")

