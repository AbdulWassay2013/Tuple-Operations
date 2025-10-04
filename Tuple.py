tuple1 = ("Abdul", False, 1, 3.2)
print("Required Tuple", tuple1)
tuple2 = (1,2,3,4,5,6,7)
print("Required Tuple", tuple2)
tuple2 = tuple2 + (10,)
print("Required Tuple", tuple2)
tuple3 = (45,45,45,45,6,7,8,9)
print(tuple3.count(45))
x = tuple3[0:3]
print(x)
y = tuple3[:4]
print(y)
z = tuple3[0:]
print(z)
print("The Length Of The Tuple", len(tuple3))