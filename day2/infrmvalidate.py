from re import match

pattern = {
    "name" : r"^[A-Za-z]{3,}$",
    "password" : r"^(?=.*[@#$!*])[A-Za-z0-9?=.@#$!*]{8,}$",
    "aadhar" : r"^[0-9]{12}$",
    "pan" : r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$",
    "email" : r"^[a-z0-9-_]{2,}@[a-z]{3,}\.[a-z]{2,}$"
}

def validateKYC(userData):
    flag = False
    for field, value in userData.items():
        if not match 

print(validateKYC({
    "name" : "Vikram",
    "password" : "44541sd5d45d",
    "aadhar" : 123456789123,
    "pan" : "CCCCC4444C",
    "email" : "gdqeghdfeg@gmail.com"
}))