print ("Hola, soy tu calculadora de confianza\nDejame los datos que quieres calcular")
a= float( input ("dame tu primer número: "))
b= input ("Qué tipo de operación quieres hacer? Ejemplo: +,-,*,/: ")
c= float (input ("dame tu segundo número: "))
if b== "+":
    print("Solicitaste una suma\nEl resultado es: ", a+c)
elif  b== "-":
    print("Solicitaste una resta\nEl resultado es: ", a-c)
elif  b== "*":
    print("Solicitaste una multiplicación\nEl resultado es: ", a*c)
elif  b== "/":
        while c == 0:
            print("No se puede dividir entre cero")
            c= float (input ("dame tu segundo número nuevamente: "))
            if c != 0: 
                print("Solicitaste una división\nEl resultado es: ", a/c)
            else :  
                print("No se puede dividir entre cero")
                c= float (input ("Ingresa nuevamente un número distinto de cero: "))
        if c != 0: 
            print("Solicitaste una división\nEl resultado es: ", a/c)
else: print (b,"  No es un signo valido")