#episode input user 

#jika hanya seperti ini semua data akan jadi string
data = input("masukan pesanan: ")
print("pesanan anda :",data, type(data))

#jika ingin mengambil data int dan float 
angka = int(input("masukan jumlah :"))
print("jumlah pesanan anda :",angka, type(angka))
angka = float(input("masukan angka :"))
print("jumlah pesanan anda :",angka, type(angka))

#bagaimana dengan bolean
biner = bool(int(input("masukan nilai bolean :")))
print("hasil data :",biner,"tipe datanya : ",type(biner))