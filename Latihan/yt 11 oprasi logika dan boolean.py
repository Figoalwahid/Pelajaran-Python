#oprasi LOGIKA atau boolean (ya dan tidak)

#not, or, and, xor

#NOT
print('====not====')
a = False
c = not a
print('data a =', a)
print('---------NOT')
print('data c =',c)

#OR(jika slah satu true, maka hasil nya true)
print('====OR====')
a = True
b = True
c = a or b
print(a, 'or' ,b,'=',c)
a = False
b = True
c = a or b
print(a, 'or' ,b,'=',c)
a = True
b = False
c = a or b
print(a, 'or' ,b,'=',c)
a = False
b = False
c = a or b
print(a, 'or' ,b,'=',c)

#and(jika kedua nya true maka menjadi true, jika tidak maka tetap false)
print('====AND====')
a = True
b = True
c = a and b
print(a, 'and' ,b,'=',c)
a = False
b = True
c = a and b
print(a, 'and' ,b,'=',c)
a = True
b = False
c = a and b
print(a, 'and' ,b,'=',c)
a = False
b = False
c = a and b
print(a, 'and' ,b,'=',c)

#xor(akan menjadi true jika salah satu true )
print('====XOR====')
a = True
b = True
c = a ^ b
print(a, 'xor' ,b,'=',c)
a = False
b = True
c = a ^ b
print(a, 'xor' ,b,'=',c)
a = True
b = False
c = a ^ b
print(a, 'xor' ,b,'=',c)
a = False
b = False
c = a ^ b
print(a, 'xor' ,b,'=',c)