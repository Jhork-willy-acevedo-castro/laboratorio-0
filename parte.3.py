muni = []    
# variables contadoras
n1 = 0
n2 = 0
n3 = 0
n4 = 0
n5 = 0
n6 = 0
n_cat = [n1,n2,n3,n4,n5,n6] # guardar resultados de las variable contadoras en lista
p_cat=[]     # guardar porcentaje

# funciones creadas:

def rango_mediterraneo():
    limite_inferior = 10
    limite_superior = 20
    return limite_inferior, limite_superior

def catagorizar_clima(Yo,inferior,superior):
    if Yo < inferior:
        print(f"mas seco")
    elif superior < Yo:
        print("mas humedo")
    else:
        print("esta en el rango mediterraneo")
    

def porcentaje():
    for i in range(6):
        indices_aridez = ["arida", "semidesertica","mediterranea","subhumedo","humedo","prehumedo"]
        p_cat.append((n_cat[i]/municipio)*100)
        print(f"{indices_aridez[i]}: porcentaje: {p_cat[i]}")
        
municipio = int(input("ingresa el numero de municipios a ingresar: "))

for i in range(municipio):
    
    datos = str(input("ingresa recepcion y temperatura: ")) 
    recep_temp = datos.split(",")
    
    recepcion = float(recep_temp[0])  
    temperatura = float(recep_temp[1])

    tupla = (recepcion, temperatura)

    Yo = recepcion / (10 + temperatura)

    if Yo <= 5:
        muni.append("Arida")
        n1+=1
        n_cat[0]=n1
    elif 5 < Yo <= 10:
        muni.append("semidesertica")
        n2+=1
        n_cat[1]=n2
    elif 10 < Yo <= 20:
        muni.append("mediterranea")
        n3+=1
        n_cat[2]=n3
    elif 20 < Yo <= 30:
        muni.append("subhumedo")
        n4+=1
        n_cat[3]=n4
    elif 30 < Yo <= 60:
        muni.append("humedo")
        n5+=1
        n_cat[4]=n5
    else:
        muni.append("perhumeda")
        n6+=1
        n_cat[5]=n6
        
    inferior, superior = rango_mediterraneo() 
    catagorizar_clima(Yo, inferior, superior)

porcentaje()





