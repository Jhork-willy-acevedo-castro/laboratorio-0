muni = []
n1 = 0
n2 = 0
n3 = 0
n4 = 0#hola mundo
n5 = 0
n6 = 0
n_cat = [n1,n2,n3,n4,n5,n6]
p_cat=[]

municipio = int(input("ingresa el numero de municipios a ingresar: "))

def porcentaje():
        
    for i in range(6):
        p_cat.append((n_cat[i]/municipio)*100)
        
        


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

print(" ")
print("Clasificación por municipio: ")
print(muni)
print(" ")
print("Porcentaje por categoria: ")
porcentaje()
dic_pcat = {
    "aridoz" : p_cat[0], 
    "semideserticos" : p_cat[1],
    "mediterraneos" : p_cat[2],
    "semihumedos" : p_cat[3],
    "humedos" : p_cat[4],
    "perhumedos" : p_cat[5]
}
print(dic_pcat)
print(" ")