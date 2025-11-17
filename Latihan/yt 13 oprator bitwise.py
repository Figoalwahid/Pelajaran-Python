#episode oprator bitwise, oprasi binary, binary

a = 9
b = 3
c = a+b

#BITWISE OR (|)
print('=========OR==========')#sama seperti tambah - + = - 
print('Nilai a :',a,', binary :', format(a,'08b'))
print('Nilai a :',b,', binary :', format(b,'08b'))
print('-------------------------------- (|)')
print("Hasil c :",c," binary :", format(c,'08b'))#08 (ini untuk simbol binary 0 nya 8 x dan b : binary)

#BITWISE AND (&)
c =  a & b
print('=========AND==========')
print('Nilai a :',a,', binary :', format(a,'08b'))
print('Nilai a :',b,', binary :', format(b,'08b'))
print('-------------------------------- (&)')
print("Hasil c :",c," binary :", format(c,'08b'))#08 (ini untuk simbol binary 0 nya 8 x dan b : binary)

#BITWISE XOR (^)
c =  a ^ b
print('=========XOR==========')
print('Nilai a :',a,', binary :', format(a,'08b'))
print('Nilai a :',b,', binary :', format(b,'08b'))
print('-------------------------------- (^)')
print("Hasil c :",c," binary :", format(c,'08b'))#08 (ini untuk simbol binary 0 nya 8 x dan b : binary)

#BITWISE NOT (~)
c =  ~9
print('=========NOT==========')
print('Nilai a :',c,', binary :', format(c,'08b'))
print('-------------------------------- (~)')
print("Hasil c :",c," binary :", format(c,'08b'))#08 (ini untuk simbol binary 0 nya 8 x dan b : binary)
# contoh konversi not agar tidak menjadi mines 
# karena bilangan binner jika menggunakan fungsi not akan mirror 
print('===mirror NOT====')
d= 0b0000000001
e= 0b1111111111
print("Hasil :",d^e," binary :", format(d^e,'08b'))#08 (ini untuk simbol binary 0 nya 8 x dan b : binary)

#operator shifting 
#shifting right
print('======OPERASI SHIFT RIGHT=======')
c = a >> 1
print('nilai : ',a,' binary :' ,format(a,'08b'))
print('hasil :', c, 'binary :', format(c,'08b'))
print('======OPERASI SHIFT LEFT=======')
c = a << 3
print('nilai : ',a,' binary :' ,format(a,'08b'))
print('hasil :', c, 'binary :', format(c,'08b'))