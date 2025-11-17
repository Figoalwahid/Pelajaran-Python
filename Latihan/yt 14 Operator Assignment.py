#oprasi yang dapat di lakukan dengan penyingkatan 
#oprasi di tambah dengan assigment

a = 5 # ini assigment
print('nilai a :', a)

a += 1 # di sebut oprator. arti nya a = a + 1
print('nilai a += 1, maka nilai a menjadi :', a)

a -= 2 # di sebut oprator a = a - 2
print('nilai a -= 2, maka nilai a menjadi :', a)

a *= 5 # di sebut oprator a = a * 5
print('nilai a *= 5, maka nilai a menjadi :', a)

a /= 2 # di sebut oprator a = a / 2
print('nilai a /= 2, maka nilai a menjadi :', a)

b = 10
print('\nNilai b adalah :', b)
b %= 3
print('nilai b %= 3, maka nilai b menjadi :', b)

b = 10
print('\nNilai b adalah :', b)
b //= 3
print('nilai b //= 3, maka nilai b menjadi :', b)

a = 5 # ini assigment
print('nilai a :', a)
a **= 3
print('nilai a **= 3 :',a)

# OPRATOR BOOLEAN
# AND
c = True # di sebut assigment
print('\nNilai c adalah :',c)
c &= True # di sebut oprasi
print('Nilai c &= True, Menjadi :',c)
c = True # di sebut assigment
print('Nilai c adalah :',c)
c &= False # di sebut oprasi
print('Nilai c &= False, Menjadi :',c)

# OR
c = True
print('\nNilai c adalah :',c)
c |= True # di sebut oprasi
print('Nilai c |= True, Menjadi :',c)
c = True # di sebut assigment
print('Nilai c adalah :',c)
c |= False # di sebut oprasi
print('Nilai c |= False, Menjadi :',c)

# XOR
c = True
print('\nNilai c adalah :',c)
c ^= True # di sebut oprasi
print('Nilai c ^= True, Menjadi :',c)
c = True # di sebut assigment
print('Nilai c adalah :',c)
c ^= False # di sebut oprasi
print('Nilai c ^= False, Menjadi :',c)

# geser 
d = 0b0100
print('nilai d :',d,'biner',format(d,'08b'))
d >>= 2
print('nilai d >>= 2, menjadi',d,format(d,'08b'))
d <<= 3
print('nilai d <<= 3, menjadi',d,format(d,'08b'))