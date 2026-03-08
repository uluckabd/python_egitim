meyve={"portakal","elma","muz"}
#print(meyve[0])

for i in meyve:
    print(i)

meyve.add("kiraz")
meyve.update(["armut","domates"])
meyve.add("kiraz")

mylist=[1,2,2,3,3,3,5,6,8,71]
print(set(mylist)) # set ile tekrarlanan elamnlar listeden çıkarılır

meyve.remove("armut")
meyve.pop() #sondaki meyveyi siler

print(meyve)