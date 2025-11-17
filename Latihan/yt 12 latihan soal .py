
#------0++true+++5---false----8++true+++11---false----
angka = float(input('Masukan angka lebih dari 0\ndan kurang dari 5 atau\nlebih dari 8\ndan kurang dari 11\n:'))
angka1 = angka >0
angka2 = angka <5
angka3 = angka >8
angka4 = angka <11

ApaHasil = angka1 and angka2 or angka3 and angka4 
print('Jadi hasil nya :', ApaHasil)


#+++++0----5+++++8-----11+++++
print(25*'=')
angka = float(input('Masukan angka kurang dari 0\natau lebih dari 5 dan\nkurang dari 8\natau lebih dari 11\n:'))
angka1 = angka <0
angka2 = angka >5
angka3 = angka <8
angka4 = angka >11

ApaHasil = angka1 or angka2 and angka3 or angka4 
print('Jadi hasil nya :', ApaHasil)