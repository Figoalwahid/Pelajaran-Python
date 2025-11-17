#oprasi,aritmatika,
a = 11
b = 3

#oprasi tambah
hasil = a + b
print(a, '+', b, '=', hasil)
#oprasi kurang
hasil = a - b
print(a, '-', b, '=', hasil)
#oprasi bagi
hasil = a / b
print(a, '/', b, '=', hasil)
#oprasi kali
hasil = a * b
print(a, '*', b, '=', hasil)
#oprasi eksponen (pangkat) **
hasil = a **b
print(a, '**', b, '=', hasil)
#oprasi modulus / sisa dari pembagian bilangan
hasil = a % b
print(a, '%', b, '=', hasil)
#oprasi flor division // pembulatan dari hasil pembagian di bulatkan ke bawah 
hasil = a // b
print(a, '//', b, '=', hasil)

#prioritas oprasi, oprational precedence
'''
1. ()
2. exponen **
3. perkalian * / % //
4. penjumlahan dan pengurangan + -
'''
x = 38
y = 5
z = 2

hasil = x * (y + z) / z ** x % y - z // y
print(x,'*','(',y,'+',z,')','/',z,'**',x,'%',y,'-',z,'//',y, "=",hasil)