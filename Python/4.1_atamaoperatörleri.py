# x = 5
# y = 10
# z = 20
#x,y,z =5,10,20
#print(x,y,z)

#x,y = y,x # değerleri değişti x=>y,y=>x oldu
#print(x,y,z)

# x = x + 5 #  x += 5
# x = x - 5 #  x -= 5
# x = x * 5 #  x *= 5
# x = x / 5 #  x /= 5
# x = x % 5 #  x %= 5
# x = x // 5 #  x //= 5
# x = x ** 5 #  x **= 5     x üzeri 5

values = (1,2,3,4,5)
#x,y,z = values # cok değer olduğundan çalışmaz az olsada çalışmaz
x,y,*z = values # x ve y, 1 ve 2 yi alır  *z kalan 3 sayıyı alır


print(values)
print(type(values))
print(x,y,z)
