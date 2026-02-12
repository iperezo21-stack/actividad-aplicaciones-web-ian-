def convertir_temperatura(celsius):
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin


  
c = float(input("Ingrese la temperatura en grados Celsius: "))

f, k = convertir_temperatura(c)

print("Temperatura en Fahrenheit:", f)
print("Temperatura en Kelvin:", k)