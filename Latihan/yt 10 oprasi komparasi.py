#oprasi komparasi, atau oprasi perbandingan
#menggunakan tanda baca <,>,<=,>=,==,!=, is, is not

print('======kurang dari(<)')
a=4
b=2

hasil = a < 3
print(a,'<',3, '=', hasil)
hasil = a < 5
print(a,'<',5, '=', hasil)
hasil = b < 2
print(b,'<',2, '=', hasil)

print('======lebih besar dari(>)')
hasil = a > 3
print(a,'>',3, '=', hasil)
hasil = a > 5
print(a,'>',5, '=', hasil)
hasil = b > 2
print(b,'>',2, '=', hasil)

print('======kurang dari sama dengan(<=)')
hasil = a <= 3
print(a,'<=',3, '=', hasil)
hasil = a <= 5
print(a,'<=',5, '=', hasil)
hasil = b <= 2
print(b,'<=',2, '=', hasil)

print('======lebih besar dari sama dengan(>=)')
hasil = a >= 3
print(a,'>=',3, '=', hasil)
hasil = a >= 5
print(a,'>=',5, '=', hasil)
hasil = b >= 2
print(b,'>=',2, '=', hasil)

print('======sama dengna sama dengan(==)')
hasil = a == 3
print(a,'==',3, '=', hasil)
hasil = a == 5
print(a,'==',5, '=', hasil)
hasil = b == 2
print(b,'==',2, '=', hasil)

print('======tidak sama dengan(!=)')
hasil = a != 3
print(a,'!=',3, '=', hasil)
hasil = a != 5
print(a,'!=',5, '=', hasil)
hasil = b != 2
print(b,'!=',2, '=', hasil)


print('======penggunaan is(is)')
# is sebegai komparasi object indentity
x = 5 #ini adalah assigment membuat object 
y = 5
print('nilai x =',x,', id =',hex(id(x)))
print('nilai y =',y,', id =',hex(id(y)))
hasil = x is y
print( x,'is',y, hasil)

x = 5 #ini adalah assigment membuat object 
y = 6
print('nilai x =',x,', id =',hex(id(x)))
print('nilai y =',y,', id =',hex(id(y)))
hasil = x is y
print( x,'is',y, hasil)

print('======penggunaan is not(is not)')
# is sebegai komparasi object indentity
x = 5 #ini adalah assigment membuat object 
y = 5
print('nilai x =',x,', id =',hex(id(x)))
print('nilai y =',y,', id =',hex(id(y)))
hasil = x is not y
print( x,'is not',y, hasil)

x = 5 #ini adalah assigment membuat object 
y = 6
print('nilai x =',x,', id =',hex(id(x)))
print('nilai y =',y,', id =',hex(id(y)))
hasil = x is not y
print( x,'is not',y, hasil)