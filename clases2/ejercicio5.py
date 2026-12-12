print ("Hola, soy tu calculadora de confianza\nEntiendo quieres saber cual número es mayor que otro\nTe ayudaré a resolverlo")
a= int ( input ("Dame tú primer número: "))
b= int ( input ("Dame tú segundo número: "))
if a>b: 
    print("El número ", a," es mayor")
elif b>a:
    print("El número ", b," es mayor")
else: print("Tus dos números son iguales.")