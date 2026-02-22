
datos = str(input("ingresa recepcion y temperatura: ")) 
recep_temp = datos.split(",")

recepcion = float(recep_temp[0])  
temperatura = float(recep_temp[1])

tupla = (recepcion, temperatura)

Yo = recepcion/(10+temperatura)

if Yo >=0:
    if Yo <=5:
        print("Zona arida: ")
    
    elif 5 < Yo <= 10:
        print("Zona semidestica: ")
    
    elif    10 < Yo <= 20:
        print("Zona mediterranea: ")
    
    elif    20 < Yo <= 30:
        print("Zona subhumeda: ")
    
    elif 30 < Yo <= 60:
        print("Zona humeda: ")
    
    elif 60<Yo:
        print("Zona perhumeda: ")

