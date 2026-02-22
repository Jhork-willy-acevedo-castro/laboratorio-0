muni = []
cont = 0 
municipio = int(input("ingresa el numero de municipios a ingresar: "))
for i in range(municipio):
    
    datos = str(input("ingresa recepcion y temperatura: ")) 
    recep_temp = datos.split(",")
    
    recepcion = float(recep_temp[0])  
    temperatura = float(recep_temp[1])

    tupla = (recepcion, temperatura)

    Yo = recepcion / (10 + temperatura)

    if 0 <= Yo <= 5:
        muni.append("Arida")
        
    elif 5 < Yo <= 10:
        muni.append("semidesertica")
        
    elif 10 < Yo <= 20:
        muni.append("mediterranea")
        
    elif 20 < Yo <= 30:
        muni.append("subhumedo")
        
    elif 30 < Yo <= 60:
        muni.append("humedo")
    
    else:
        muni.append("perhumeda")

print(muni)
