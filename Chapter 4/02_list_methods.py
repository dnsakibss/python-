friends = ["Sakib","Mazharul",5,6.89, False,"Akash","Hamid"]


friends.append("Harry")
print(friends)
#list changes itselff 
#list mutable

l1= [2,5,6,1,9,0,1,2]
l1.sort()
print(l1)
l1.reverse()
print(l1)

l1.insert(3,3.33)
print(l1) 
# Insert 3.333 such that its index in the list is 3

l1.pop(3)
print(l1.pop(3))
print(l1)

#remove method 
l1.remove(2)
print(l1)