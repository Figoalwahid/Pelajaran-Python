# Date time


'''
Class 
datetime.date
datetime.datetime
datetime. timedelta
datetime.tzinfo
datetime.timezone
'''
import datetime as dt # Bisa juga hanya datetime jadi as dt itu hasil dari datetime

hari_ini = dt.date.today()
print (hari_ini)
print(f'Tanggal ini adalah hari = {hari_ini:%A}') # a kecil dan A besar berpengaruh dengan hasil
#ini hasil yang gagal 
# ternyata gagal karena default nya harus tahun-bulan-tanggal untuk dt.date nya 
'''tanggal = int(input('Masukan Tanggal lahir : '))
bulan = int(input('Masukan Bulan lahir : '))
tahun = int(input('Masukan Tahun lahir : '))
hasil = dt.date(tahun,bulan,tanggal)  # format ini yg harus benar
print(f'Tanggal lahir anda : {hasil}')
print(f"Tanggal ini adalah hari = {hasil:%A}")'''


print('Silahkan input tanggal, bulan, tahun')
tanggal =  int(input('Tanggal : '))
bulan = int(input('Bulan  : '))
tahun = int(input('Tahun: '))
tanggal_lahir = dt.date(tahun,bulan,tanggal) # format ini yg harus benar
print(f'Tanggal lahir anda : {tanggal_lahir}')
print(f'Hari lahir anda : {tanggal_lahir:%A}')

hari_ini=dt.date.today()
print(f'Hari ini tanggal : {hari_ini}')
umur_hari = hari_ini-tanggal_lahir
umur_tahun = umur_hari.days // 365 # kalau tanpa .days hasilnya : 80 days, 6:46:21.369863
umur_bulan_sisa = (umur_tahun % 365) // 30
print(f'Umur anda adalah : {umur_tahun} tahun {umur_bulan_sisa} bulan' )