#latihan comparasi dan logika (comparative & logic)
#membuat angka gabungan area rentang dari angka

#++++++++3--------10+++++++++
#ini kurang dari 3
inputUser = float(input("masukan angka kurang dari 3\natau\nlebih dari 10\n:"))
iskurangdari = (inputUser < 3)
print('kurang dari 3 :',iskurangdari)
#ini lebih dari 10
islebihdari = inputUser > 10
print('lebih dari 10 :',islebihdari)

#penggabungan mencari logika
iscorrect = iskurangdari or islebihdari
print('hasil penggabungan :',iscorrect)

#--------3++++++++10----------
#mencari logika antara 3 sampai 10
#lebih dari 3
print('\n',20*'=')
inputUser = float(input('masukan angka lebih dari 3\ndan\nkurang dari 10\n:'))
islebihdari = inputUser > 3
print('lebih dari 3 :',islebihdari)

#kurang dari 10
iskurangdari = inputUser < 10
print('kurang dari 10 :',iskurangdari)

#hasil gabungan
iscorrect = islebihdari and iskurangdari
print('hasil penggabungan :',iscorrect)


