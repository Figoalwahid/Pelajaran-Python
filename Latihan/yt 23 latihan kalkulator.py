# kalkulator sederhana

print(20*'=')
print('KALKULATOR SEDERHANA')
print(20*'='+'\n')

angka_1 = float(input('Masukan angka : '))
oprator = input('Masukan oprator (+,-,x,/) : ')
angka_2 = float(input("Masukan angka 2 : "))

# percabangannya menggunakan elif

if oprator=='+':
    hasil = angka_1 + angka_2
    print(f'Hasil nya adalah : {hasil}')
elif oprator=='-':
    hasil = angka_1 - angka_2
    print(f'Hasil nya adalah : {hasil}')
elif oprator=='x'or oprator=='*': # menggunakan oprator or 
    hasil = angka_1 * angka_2
    print(f'Hasil nya adalah : {hasil}')
elif oprator=='/':
    hasil = angka_1 / angka_2
    print(f'Hasil nya adalah : {hasil}')
else: # else ini akhir jika tidak ingin menggunakan kondisi 
    print("Masukan angka yang bener dong")

print("Terima kasih sudah belajar")
