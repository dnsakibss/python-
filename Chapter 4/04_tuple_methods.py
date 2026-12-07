a=(1,3,67,91,99, False, "AZHAR")
print(a)

no = a.count(99)#sting immutable so new sting returns 
# a is a tuple and cannot count because a is an immutable datatype 
print(no)

i = a.index(3)
j = a.index(99)
j = a.index(False)
k= a.index("AZHAR")
print(i)
print(j)
print(k)
print(len(a))

sliced= a[1:4]
print(sliced)

a,b,c,d,e,f,g = a #unpacking, Tuples can be unpacked into individual varibales 
print(a,b,c,d,e,f,g)