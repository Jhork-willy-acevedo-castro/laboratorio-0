P = float(input("Precipitación total anual"))
T = float(input(" temperatura media anual: "))
Yo = P/(10+T)
print(f"indice de aridez es: {Yo}")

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
        
