
print("hello world") # ini string
print("halo dunia")
print("inilah kita sekarang penuh perjuangan")
a = 10
print(a)

#tipe integer : tipe data satuan (integer)
#contoh 1-1juta
data_int = 110
print("data :", data_int)
print("- data ini bertype :", type(data_int))#saya rubah di data_int
#tidak menjadi masalah, dan akan tetap menampilkan data int (bisa dirubah kemana pun)

#tipe data : angka dengan koma disebut (float)
#contoh 1.5,  10.7
data_float = 110.7
print("data :", data_float)
print("- data ini bertype :", type(data_float))

#tipe data : semua jenis karakter/huruf (string)
#contoh adalah abjad
data_string = "aku sayang kamu"
print("data :", data_string)
print("- data ini bertype :", type(data_string))

#tipe data : biner true/flase (boolean)
data_bool = True
print("data :", data_bool)
print("-bertipe :", type(data_bool))

#type data khusus

#bilangan kompleks
data_complex = complex(5,10)
print("data :", data_complex)
print("-bertipe :", type(data_complex))

#type data dari data C
from ctypes import c_double # ini import dari data c++

data_c_double = c_double(10.5)
print("data :", data_c_double)
print("-bertipe :", type(data_c_double))