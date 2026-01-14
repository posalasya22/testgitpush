import pymongo
client = pymongo.MongoClient("mongodb+srv://posalasya:lasya24@cluster0.qefljkv.mongodb.net/?appName=Cluster0")
db = client.test
print(db)

d = {
    "name" : "lasya",
    "email" : "posalasya22@gmail.com",
    "surname" : "posa"
}
d = {
    "name" : "lasya",
    "email" : "posalasya22@gmail.com",
    "surname" : "posa"
}
d = {
    "name" : "lasya",
    "email" : "posalasya22@gmail.com",
    "surname" : "posa"
}
db1 = client['mongotest']
coll = db1['test']
coll.insert_one(d)
ajojsljjcj
jhdsihi