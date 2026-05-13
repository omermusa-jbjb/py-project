#-----string format1-----
#  %S==string
#  %d==number
#  %f==float

name= "omer"
age= 40
rank= 55
print(" my name is: %s and my age is: %d and my rank is: %f" %(name,age,rank))

mylongstring= ("this is a very long string that i want to split it into multiple lines")
print("message is: %s" %mylongstring)
print("message is: %.10s" %mylongstring)

# {:s}==string
# {:d}==number
# {:f}==float
print(" my name is: {:s} and my age is: {:d} and my rank is: {:f}".format(name,age,rank))


mylongstring= ("this is a very long string that i want to split it into multiple lines")
print("message is: {}" .format(mylongstring))
print("message is: {:.10s}" .format(mylongstring))
mycash=2598366
print("my cash in the bank is:{:_d}".format(mycash))
print("my cash in the bank is:{:,d}".format(mycash))
print("my cash in the bank is:{:_}".format(mycash))

a, b, c =10,20,30
print("hello {} {} {}".format(a,b,c))
print("hello {2} {0} {1}".format(a,b,c))
print("hello {1:f} {0:f} {2:F}".format(a,b,c))
print("hello {1:.5f} {0:.1f} {2:.2F}".format(a,b,c))

