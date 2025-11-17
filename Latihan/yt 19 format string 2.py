# { } ini di sebut paceholder
#   

# data

data_nama = 'figo' # string harus ada kutip
data_umur = 29
data_tinggi = 155
data_sepatu = 40

#string 
data_string = f'nama = {data_nama} umur = {data_umur} tinggi = {data_tinggi} sepatu = {data_sepatu}'
print(5*'='+'DATA STRING'+5*'=')
print(data_string)


# String multiline ( dengan menggunakan newline, enter (\n)) sebenear nya hanya ini pembedanya
data_string = f'nama = {data_nama} \numur = {data_umur} \ntinggi = {data_tinggi} \nsepatu = {data_sepatu}'
print('\n'+5*'='+'DATA MULTILINE'+5*'=')
print(data_string)


# String multiline (kutip 3)
data_string = f'''nama : {data_nama}
sepatu : {data_sepatu}
umur : {data_umur}
tinggi : {data_tinggi}
'''
print('\n'+5*'='+'MENGGUNAKAN KUTIP 3'+5*'=')
print(data_string)

# diatas ini hampir sama seperti yang kita pejalari sebelum nya

# mengatur lebar
data_string = f'''
nama   : {data_nama}
sepatu : {data_sepatu}
umur   : {data_umur}
tinggi : {data_tinggi:>5} 
''' # ini untuk rata kanan jadi konsep nya lebih dari 5 ini total yang akan di tampilkan
# bisa berfungsi untuk menampilkan inputan dari user
print('\n'+5*'='+'MENGGUNAKAN KUTIP 3'+5*'=')
print(data_string)

