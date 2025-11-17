#latihan conversi temperatur
'''
    1. celcius
    2. reamur 4/5 * celcius
    3. fahrenheit ((9/5) * celcius) +32
    4. kelvin 

'''
celcius = float(input('masukan Celcius : '))
print('Suhu dalam Celcius adalah :', celcius,'Celcius')

reamur = (4/5) * celcius
print('Suhu dalam Reamur adalah :', reamur, 'Reamur')

fahrenheit = ((9/5) *celcius) + 32
print('Suhu dalam Fahrenheit adalah :',fahrenheit,'Fahrenheit')

Kelvin = celcius + 273
print('Suhu dalam Kelvin adalah :',Kelvin,'Kelvin')


print("=====Fahrenheit ke kelvin=====")
fahrenheit = float(input("Masukan Suhu Fahrenheit : "))
celcius    = (5/9) * (fahrenheit - 32)
kelvin     = (celcius + 273)
print("Suhu dalam Kelvin : ", kelvin)

print('=== Kelvin ke Fahrenheit===')
kelvin = float(input('masukan Suhu dalam Kelvin :'))
celcius = kelvin - 273
fahrenheit = ((9/5) * celcius) + 32
print('Suhu Kelvin ke Fahrenheit adalah :', fahrenheit, 'Fahrenheit')