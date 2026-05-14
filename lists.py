studentlist="ali" , "ahmed" , "omer" , "mohamed" , "khaled" , "sara" , "fatma"
print(studentlist)
print(studentlist[3])
print(studentlist[1:5])
print(studentlist[::2])

studentlist=["ali" , "ahmed" , "omer" , "mohamed" , "khaled" , "sara" , "fatma"]
studentlist.append("asser")
print(studentlist)

a=[1,2,3,4,5]
b=[6,7,8,9,10]
a.extend(b)
print(a)
a.remove(3)
print(a)

x=[10,9,4,3,5,2,0]
x.sort()
print(x)
x.reverse()
print(x)
y=x.copy()
print(x)
print(y)

g=[1,2,5,1,5,1,8,3,5]
print(g.count(5))
print(g.index(2))
g.insert(2,9)
print(g)
print(g.pop(5))
print(g)