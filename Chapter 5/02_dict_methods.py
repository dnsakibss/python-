marks ={
    "Bushra": 99,
    "Sakib": 91,
    "Ikra": "80",
    0 :"Harry"
}

print(marks.items()) 
print(marks.keys()) #left hand values 
print(marks.values()) #right hand values 
marks.update({"Sakib":100, "Cho": 99})
print(marks)

print(marks.get("Sakib"))
print(marks.get("Sakib2"))#prints none
print(marks["Sakib2"])#Error