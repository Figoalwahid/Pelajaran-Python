# format string
# multiline
# contoh generik
# f adalah format string di barengi dengan f'
nama = "merlin" # di sebut variabel
format_str = f"hello {nama}"
print(format_str)

# boolean
bolean = True
format_str = f'bolean = {bolean}' # ini menggunakan format string
print(format_str)

# angka
angka = 2006.6
format_str = 'angka = ' + str(angka) # ini cara lama tidak menggunakan format string
print(format_str)
# angka
format_str = f'angka {angka}' # ini menggunakan format string
print(format_str)

# bilangan bulat
bulat = 15
format_str = f'bilangan bulat = {bulat:d}' # ini info nya tidak penting, kita akan tahu apa yang terjadi ke depan 
print(format_str)

# bilangan ribuan cara menambahakan koma di setiap 000
ribuan = 20000000
format_str = f'jumlah = {ribuan:,}' # penambahan :, ini trik nya
print(format_str)

# bilangan desimal
angka = 2006.63213
format_str = f'angka nya = {angka:.2f}' # . ini pemisah desimal 2 ini jumlah angka yg di ambil di belakang koma f ini adalah float nya karena data menggunakan float 
print(format_str)

# menampilkan leading zero
angka = 2006.63213
format_str = f'angka nya = {angka:010.2f}' # 010 0 paling depan arti nya angka yang akan di sisipakan 10 total jumlah angka yang harus di tampilkan jika tidak di isi 0 maka akan zero / spasi
print(format_str)

# menampilkan tanda + dan -
angka_minus = -11
angka_plus = 12.98394
format_minus = f'angka minus =  {angka_minus:+d}' # + fungsi menampilkan tanda desimal d fungsi object nya harus float
format_plus = f'angka plus = {angka_plus:+.3f}'
print(format_minus + '\n' + format_plus )

# memformat persentas
persentase = 0.045
format_persentase = f'persentase = {persentase:%}' # ini default menampilkan di belakang persen
print(format_persentase)
format_persentase = f'persentase = {persentase:.2%}' # ini sudah di format 2 angka di belakang titik
print(format_persentase)

# melakukan oprasi aritmatika di dalam placeholder
harga = 10000
jumlah = 5000
total = f'harga total = Rp. {harga*jumlah:,}' # , untuk menjadikan format 000
print(total)

# format angka lain (binary, octal, hexadecimal)

angka = 255
format_binary = f'binary = {bin(angka)}'
format_octal = f'octal = {oct(angka)}'
format_hexadecimal = f'hexadecimal = {hex(angka)}'
print(format_binary)
print(format_octal)
print(format_hexadecimal)
