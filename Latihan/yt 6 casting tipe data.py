#kita belajar casting
#merubah dari satu data ke data lain 
#tipe data = string, int, float, boolean

#data awal
#integer
print("====integer/satuan====")
data_int = 10;
print("data awal :",data_int, "type data :", type(data_int))

angka_berkoma = float(data_int)
huruf = str(data_int)
data_Ya_tidak = bool(data_int)
print("data berubah :",angka_berkoma, "type data :", type(angka_berkoma))
print("data berubah :",huruf, "type data :", type(huruf))
print("data berubah :",data_Ya_tidak, "type data :", type(data_Ya_tidak))#untuk nenjadi data false maka harus tetap 0 

#float
print("====float/bilangan angka====")
data_float = 9.9;
print("data awal :",data_float, "type data :", type(data_float))

satuan = int(data_float)
huruf = str(data_float)
data_Ya_tidak = bool(data_float)
print("data berubah :",satuan, "type data :", type(satuan))#dibulatkan kebawah
print("data berubah :",huruf, "type data :", type(huruf))
print("data berubah :",data_Ya_tidak, "type data :", type(data_Ya_tidak))

#boolean
print("====bolean/bool====")
boolean_nih = False
print("data awal:",boolean_nih, "type nya :", type(boolean_nih))

angka = int(boolean_nih)
satuan = float(boolean_nih)
data_YN = str(boolean_nih)
print("data angka:",angka, "type nya :", type(angka))
print("data satuan:",satuan, "type nya :", type(satuan))
print("data data_YN:",data_YN, "type nya :", type(data_YN))

#string
print("====string/str====")
huruf = "10";
print("data awal:",huruf, "type nya :", type(huruf))

angka = int(huruf)#harus angka, tidak bisa langsung berubah menjadi str
satuan = float(huruf)#harus angka, tidak bisa langsung berubah menjadi str
data_YN = bool(huruf)#untuk false jangan kasih angka di str
print("data angka:",angka, "type nya :", type(angka))
print("data satuan:",satuan, "type nya :", type(satuan))
print("data data_YN:",data_YN, "type nya :", type(data_YN))


