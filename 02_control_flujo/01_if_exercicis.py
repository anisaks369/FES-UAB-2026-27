###
# EXERCICIS
###

# Exercici 1: Determinar el més gran de dos nombres
# Demana a l'usuari que introdueixi dos nombres i mostra un missatge
# que indiqui quin és més gran o si són iguals.
"""
num1=float(input("intro un num:"))
num2=float(input("intro un altre num"))

if num1<num2:
    print("num2 es mes gran")
elif num2<num1:
    print("num1 es mes gran")
else : print("son iguals")
###
"""
# Exercici 2: Calculadora senzilla
# Demana a l'usuari dos nombres i una operació (+, -, *, /).
# Fes l'operació i mostra'n el resultat (gestiona la divisió per zero).

"""
num1=float(input("intro un num:"))
num2=float(input("intro un altre num"))

operacio=(input("intro una operacio:"))

if operacio== "+":
    resultat= num1+num2
    print(resultat)

elif operacio== "-":
    resultat= num1-num2
    print(resultat)

elif operacio== "*":
    resultat= num1*num2
    print(resultat)

elif operacio== "/":
    if num2==0:
        print("error, el divisor es 0")
    else:
        resultat= num1/num2
        print(resultat)

"""


# Exercici 3: Any de traspàs
# Demana a l'usuari que introdueixi un any i determina si és de traspàs.
# Un any és de traspàs si és divisible per 4, excepte si és divisible per 100
# però no per 400.

"""
any=int(input("intro un any:"))

if any%4==0:
    print("es un any de trespas")

elif any%100==0 and any%400!=0 :
    print("NO es un any de trespas")

"""
# Exercici 4: Classificar edats
# Demana a l'usuari que introdueixi una edat i classifica-la en:
# - Nadó (0-2 anys)
# - Infant (3-12 anys)
# - Adolescent (13-17 anys)
# - Adult (18-64 anys)
# - Persona gran (65 anys o més)
"""
edat=int(input("into edat:"))

if edat>=0 and edat<=2 :
    print("nado")
elif edat>=3 and edat<=12:
    print("infant")
  
elif edat>=13 and edat<=17:
    print("adolescent")
   
elif edat>=18 and edat<=64:
    print("adult")
else:
    print("edat no valida")
"""
# Exercici 5: Qualitat del senyal Wi-Fi
# Demana el nivell de senyal rebut (RSSI) en dBm i classifica la cobertura:
# - -50 dBm o superior: excel·lent
# - Entre -67 dBm i menys de -50 dBm: bona
# - Entre -75 dBm i menys de -67 dBm: feble
# - Inferior a -75 dBm: molt feble
"""
nivell=float(input("intro xifra; "))

if nivell >= -50:
    print(" exelent"
    )
elif nivell< -50 and nivell> -67:
    print( "bona")
elif nivell< -67 and nivell> -75:
    print("feble")
elif nivell< -75:
    print("molt feble")
"""
# Exercici 6: Nivell de recepció d'una connexió de fibra òptica
# Demana la potència òptica rebuda en dBm. Per a aquest exercici, considera
# acceptable un nivell entre -27 dBm i -8 dBm, ambdós inclosos.
# Indica si el nivell és massa baix, acceptable o massa alt.
"""
potencia=float(input("intro potencia; "))

if potencia>=-27 and potencia<=-8:
    print("acceptable")
elif potencia> -8:
    print("massa alt")
else:
    print("massa baix")
"""
# Exercici 7: Consum mensual de dades mòbils
# Demana el consum de dades en GB d'una línia mòbil. El pla inclou 20 GB.
# Indica si el consum és dins del límit o si l'ha superat; en aquest últim cas,
# calcula quants GB addicionals s'han consumit.



# Exercici 8: Diagnòstic d'una connexió de fibra
# Demana si l'indicador LOS del terminal òptic està encès i si l'indicador
# d'Internet del router està encès. Segons aquestes dues dades, indica si cal
# revisar el cable de fibra, comprovar el servei del proveïdor o si la connexió
# sembla funcionar correctament.



# Exercici 9: Bateria d'un sistema d'alimentació ininterrompuda (SAI)
# Demana el percentatge de bateria disponible al SAI que alimenta un armari
# de comunicacions. Indica si el nivell és crític (menys del 20 %), baix
# (del 20 % al 49 %) o suficient (50 % o més). Rebutja valors fora del rang
# del 0 % al 100 %.



# Exercici 10: Qualitat d'una connexió de xarxa
# Demana la latència en mil·lisegons i el percentatge de paquets perduts.
# Rebutja una latència negativa o una pèrdua fora del rang del 0 % al 100 %.
# Classifica la connexió com a excel·lent si la latència és de 30 ms o menys
# i la pèrdua és de l'1 % o menys; bona si és de 80 ms o menys i la pèrdua és
# del 3 % o menys; acceptable si és de 150 ms o menys i la pèrdua és del 5 %
# o menys; en qualsevol altre cas, deficient.

# Exercici 11: Cost mensual d'un pla de dades
# Demana el tipus de pla (bàsic o plus) i el consum mensual en GB.
# El pla bàsic costa 10 € i inclou 10 GB; cada GB addicional costa 1,50 €.
# El pla plus costa 20 € i inclou 30 GB; cada GB addicional costa 0,75 €.
# Rebutja un consum negatiu o un tipus de pla desconegut. Calcula i mostra el
# cost total, tenint en compte que no es cobra l'excés si no se supera el límit.

# Exercici 12: Accés a un compte de client
# Demana si el compte està actiu, si la contrasenya és correcta i si el codi
# de doble verificació és correcte. Demana el codi només si el compte és actiu
# i la contrasenya és correcta. Indica si l'accés es denega perquè el compte
# està desactivat, perquè la contrasenya és incorrecta o perquè falla el codi;
# si totes les comprovacions necessàries són correctes, permet l'accés.

# Exercici 13: Diagnòstic d'un router
# Demana si el router està encès, si l'indicador LOS del terminal òptic està
# encès i si l'indicador d'Internet del router està encès. Indica primer si
# cal encendre el router; si ja està encès, comprova si cal revisar el cable
# de fibra (LOS encès), si cal contactar amb el proveïdor (Internet apagat) o
# si la connexió funciona correctament. Considera els casos en aquest ordre.

# Exercici 14: Prioritat d'una incidència de xarxa
# Demana si la incidència afecta un servei crític, el nombre d'usuaris afectats
# i si hi ha una alternativa de connexió disponible. Rebutja un nombre negatiu
# d'usuaris. Assigna prioritat crítica si afecta un servei crític i no hi ha
# alternativa, o si afecta almenys 50 usuaris i no hi ha alternativa; alta si
# afecta almenys 10 usuaris o un servei crític; en qualsevol altre cas, baixa.
"""
servei=(input("intro xifra (s/n): "))# .lower() i .strip()!!!
usuaris_afectats=int(input("intro xifra: "))
alternativa=(input("intro xifra (s/n): "))

if usuaris_afectats<0 :
    print("els usuaris han de ser positius")
elif (servei=="s" and alternativa=="n") or (usuaris_afectats>= 50 and alternativa=="n"):
    print("prioritat critica")
elif usuaris_afectats>=10 or servei=="s":
    print("alta")
else:
    print("baixa")
"""