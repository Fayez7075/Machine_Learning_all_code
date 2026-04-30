# use dicsanary data structure
#nested data structure
data = {
    "user" : {
        "name":"alice",
        "id" : 123 ,
        "contact": {
        "email"  : "fayez@gmail.com",
        "phonr"  : "01938874"
        }
    },
    "items" : [
        {"name":"laptop","price":50000},
        {"name":"mouse","price":1000}
        
    ]
}
print("user name:",data["user"]["name"])
print("first item price:",data["items"][0]["price"])
print("usear email:",data["user"]["contact"]["email"])
