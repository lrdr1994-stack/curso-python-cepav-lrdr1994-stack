print ("Hola,\nEntiendo quieres saber  si tu año es bisiesto\nTe ayudaré a resolverlo")
a= int ( input ("Dame el año (ejemplo: 1994):  "))
if (a % 4 == 0 and a % 100 != 0)or a % 400 == 0:
    print ("El año ", a," es bisiesto")
else: print ("El año ", a," no es bisiesto")