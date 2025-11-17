data = 'ini adalah string' # semua yang kita ketik di sini adalah object
print(data)
print(type(data))

# 1. cara membuat string
'''
    1. dengan menggunakan single quots '...'
    2. dengan menggunakan double quots "..."
'''

data = 'menggunakan single quots'
print(data)

data = "menggunakan double quots"
print(data)

# fungsi utama adalah untuk bisa digunakan salah satu nya agar tidak semua tanda baca dapat digunakan
print('halo apa kabar ?')
print("mari solat jum'at")

# 2. menggunakan tanda \
# membuat tanda baca ' menjadi string
print('mari solat jum\'at')
print('g\'day, is in\'t it')

# backlash
print("C:\\user\\Ucup")

# tab \t
print('membuat \ttab')

# backspace \b di belakang tanda ini
print('ucup \bbertarung ')

# new line
print('baris pertama.\nbaris ke dua.') # LF -> line feed -> untuk os unix, mac, linux
print('baris pertama.\rbaris ke dua.') # CR -> carriage return -> untuk os lama 
print('baris pertama.\r\nbaris ke dua.') # CRLF -> carriage return line feed -> os windows

# string literal atau raw
# hati-hati
print(r'C:\new folder') # semua yang ada tanda r, maka akan berubah menjadi string OP parah 

# multiline literal string
print(r"""
Nama : Bale
Kelas : 3 SD
Website : www.bale.com\newID
""") # maka semua yang kita ketik dengan tanda baca ini akan di print sama seperti yg di ketik 