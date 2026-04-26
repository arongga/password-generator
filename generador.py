import random   #LIBRERIAS
import string   #LIBRERIAS  

#VALIDA QUE EL USUARIO INGRESE s O n
def pregunta(mensaje):  
    while True:
        respuesta = input(mensaje)
        if respuesta == "s" or respuesta == "n":
            return respuesta
        print("Por favor ingrese s o n")

#VALIDA QUE EL USUARIO INGRESE UNA OPCION VALIDA
def preguntaLargo(mensaje):
    while True:
        respuesta = int(input(mensaje))
        if respuesta ==1 or respuesta == 2 or respuesta == 3 or respuesta == 4:
            return respuesta
        print("¡Seleccione una opcion valida!")

#MENU BASICO
print("Seleccione un largo de contraseña")
print("1 - Debil (8)")
print("2 - Media (12)")
print("3 - Fuerte (20)")
print("4 - Tamaño personalizado (Min 8 - Max 50)")
dificultad = preguntaLargo("Seleccione una opcion: ")

#ASIGNA EL LARGO SEGUN LA DIFICULTAD ELEGIDA
largo = 0
if dificultad == 1:
    largo = 8
elif dificultad == 2:
    largo = 12
elif dificultad == 3:
    largo = 20
elif dificultad == 4:
    while True:     #BUCLE PARA QUE REINTENTE ELEGIR EL LARGO PERSONALIZADO
        largo = int(input("Digite su largo deseado (Min 8): "))
        if largo < 8 or largo > 50:     #SI EL LARGO DADO ES MENOR QUE 8 O MAYOR QUE 50 SALTA EL ERROR
            print("El largo debe ser mayor que 8 y menor que 50") #MENSAJE DEL ERROR
        else:
            break

while True:     #BUCLE PARA LA SELECCION DE CARACTERES Y EVITAR CIERRE AL ELEGIR FALSO EN TODAS
    mayu = pregunta("¿Incluir mayusculas? s/n ")
    minu = pregunta("¿Incluir minusuculas s/n ")
    simb = pregunta("¿Incluir simbolos? s/n ")
    num = pregunta("¿Incluir numeros? s/n ")            

    caracteres = "" #ARMA LA LISTA DE CARACTERES SEGUN LAS OPCIONES ELEGIDAS
    caracteres += string.ascii_uppercase if mayu == "s" else ""     #AGREGAR LETRAS MAYUSCULAS SI EL USUARIO ELIGIO LA OPCION MARCADA, SINO QUEDA VACIA
    caracteres += string.ascii_lowercase if minu == "s" else ""     #AGREGAR LETRAS MINUSCULAS SI EL USUARIO ELIGIO LA OPCION MARCADA, SINO QUEDA VACIA
    caracteres += string.punctuation if simb == "s" else ""         #AGREGAR SIMBOLOS SI EL USUARIO ELIGIO LA OPCION MARCADA, SINO QUEDA VACIA
    caracteres += string.digits if num == "s" else ""               #AGREGAR NUMEROS SI EL USUARIO ELIGIO LA OPCION MARCADA, SINO QUEDA VACIA

    if caracteres == "":
        print("Debes seleccionar al menos un tipo de caracter")
        continue
    else:
        contraseña = "" 
        for i in range(largo):  #GENERA LA CONTRASEÑA
            contraseña += random.choice(caracteres)     #SUMA CARACTERES RANDOM A LA VARIABLE CONTRASEÑA
        print("Tu contraseña es: " + contraseña)
        break