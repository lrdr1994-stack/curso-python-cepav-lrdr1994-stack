print ("Hola, soy tu calculadora de confianza\nEntiendo quieres saber si tú número es par o Impar\nTe ayudaré a resolverlo")
a= int ( input ("Dame tu número y te lo resuelvo: "))
b= a % 2
if b ==0: 
    print ("El número ",a ," es par.")
else: print ("El número ",a ," es Impar.")
print (":)")