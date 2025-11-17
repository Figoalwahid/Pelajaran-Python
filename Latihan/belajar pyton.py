# halaman 58

a = 0
while a < 10: # 1
    a = a + 1 #2
    print(a) # ini juga harus tetap di spasi 

'''
2. Aturan menggunakan titik dua (:) dan indentasi (spasi di depan baris) 
tidak hanya berlaku untuk while, tapi berlaku untuk semua struktur blok di Python, misalnya:
if, elif, else
def (fungsi)
class
Penjelasan kenapa begitu:
Python tidak menggunakan tanda kurung kurawal { } seperti bahasa lain (misalnya C, Java, atau JavaScript).
Sebagai gantinya, Python memakai:
1. Titik dua (:) → menandakan awal dari sebuah blok kode
Indentasi (spasi/tab) → menunjukkan isi dari blok itu
“Oke, ini blok perulangan while, semua baris yang menjorok ke dalam (indentasi) adalah bagian dari perulangan.”
Kalau indentasinya hilang, Python bingung mana yang termasuk ke dalam while dan mana yang tidak — maka 
muncul error IndentationError atau SyntaxError.
'''

#halaman 59
a = 1
s = 0

print('masukan angka untuk di tambahkan')
print('masukan 0 untuk keluar')

while a !=0:
    print('jumlah', s)
    a = float(input('Total jarak tempuh per struk ? '))
    s= s + a

print('Jumlah total = ', a)

'''
| Baris                   | Fungsi          | Keterangan                                     |
| ----------------------- | --------------- | ---------------------------------------------- |
| `a = 1`                 | Nilai awal      | Supaya loop `while a != 0` bisa mulai berjalan |
| `while a != 0:`         | Kondisi loop    | Akan terus jalan selama `a` bukan 0            |
| `a = float(input(...))` | Input baru      | Mengganti nilai `a` setiap putaran             |
| Input `0`               | Sinyal berhenti | Mengakhiri loop                                |

Di awal, kamu butuh nilai awal untuk variabel a agar bisa dibandingkan dengan kondisi while a != 0.
Kalau kamu langsung menulis while a != 0: tanpa pernah mendefinisikan a sebelumnya, Python akan error:
Kondisi while a != 0 benar (True) pada pertama kali dijalankan,
sehingga loop bisa mulai berjalan.
Nilai a = 1 hanya dipakai sebagai pemicu awal, supaya loop bisa dimulai.
Setelah itu, nilai a akan terus diganti dengan input dari pengguna.
'''

# ini dari chatgpt, jika di atas menampilkan dulu data jumlah sementara
a = 1
s = 0

print('Masukkan angka untuk dijumlahkan')
print('Masukkan 0 untuk keluar')

while a != 0:
    a = float(input('Total jarak tempuh per struk ? '))
    s = s + a
    print('Jumlah sementara:', s)  # sekarang cetaknya setelah penjumlahan

print('Jumlah total =', s)

# halaman 62

password = str()

while password != 'samadengan':
    password = input('password : ')
print ('silahkan masuk') # jika bagian ini kita tab ikut yang di atas, maka akan ikut pengulangan while terus terprint

