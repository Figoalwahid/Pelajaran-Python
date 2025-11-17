# oprasi memanipulasi string 

# 1. menyambung string (concatenante)

nama_pertama = "wahid" # ingat ini assigment
nama_tengah = 'a'
nama_belakang = 'manan'

nama_lengkap = nama_pertama +' ' + nama_tengah + "'"+ nama_belakang # opration
print(nama_lengkap)

# 2. menghitung panjang string
panjang = len(nama_lengkap)
print('panjang dari nama lengkap '+ nama_lengkap + ' = '+ str(panjang)) # cek lagi bagian print nya bisa memanggil dengan tanda +

# 3. oprator untuk string
# mengecek apakah ada komponen char atau string di string 

d = 'd'
cari = d in nama_lengkap
print(d + ' ada di ' + nama_lengkap +' = '+ str(cari ))

d = '1'
cari = d not in nama_lengkap
print(d + ' tidak ada di ' + nama_lengkap +' = '+ str(cari )) # type str ini yg berlaku karena d = w

# 4. mengulang string
print('ah'*10)
print(15*'ah') # oprasi nya bisa di balik

# indexing 
print('index ke 0 : ' + nama_lengkap[0]) # index di mulai dari 0 sperti yang di buku, arti nya 0 sudah punya nilai
print('index ke 17 : ' + nama_lengkap[7]) # index tidak bisa melebihi total len
print('index ke -1 : ' + nama_lengkap[-1]) # index di awali - (mines) arti nya mengambil dari sisi sebalik nya  
print('index ke -4 : ' + nama_lengkap[-4]) # index dari kanan ke kiri 
print('index ke [0:3] : ' + nama_lengkap[0:4]) # index 4 terakhir tidak ikut di bawah jadi seolah -1
print('index ke [3:8] : ' + nama_lengkap[3:8])
print('index ke [0,2,4,6,8,10] : ' + nama_lengkap[0:10:2]) # arti nya 1-10 di lompat setiap 2 kali

# item paling kecil
print('paling kecil : ' + min(nama_lengkap))
# item paling besar
print('paling besar : ' + max(nama_lengkap))


ascii_code = ord (" ")
print('ascii code untuk Nilai spasi : '+ str(ascii_code))
ascii_code = ord ("w")
print('ascii code untuk Nilai w : '+ str(ascii_code)) # string huruf besar kecil memiliki nilai yang berbeda

ascii_code = 553
print('char untuk ASCII 553 : '+ chr(ascii_code)) # chr ini berpengaruh jika data di atas berubah menjadi angka atau huruf

# 5. oprator dalam bentuk method
data = 'otong surotong mararotong'
jumlah = data.count('o')
print('jumlah o pada ' + data + ' = ' + str(jumlah))