print("Programa para índice de aridez \n")

def limites_semiarido():
    return 10, 20

def interpretar_indice(I):
    li, ls = limites_semiarido()

    if I < li:
        return "IEl municipio es más seco que el rango semiárido."
    elif li <= I < ls:
        return "El municipio se encuentra dentro del rango semiárido."
    else:
        return "El municipio es más húmedo que el rango semiárido."
    
def imprimir_porcentajes(cantidad, total):
    categorias = ["muy húmedo", "húmedo", "subhúmedo", "semiárido", "árido"]

    print("\nPorcentaje de municipios por categoría:")
    for i in range(len(categorias)):
        porcentaje = (cantidad[i] / Cantidad_Muni) * 100
        print(f"{categorias[i]}: {round(porcentaje, 2)} %")

Cantidad_Muni = int(input("Por favor ingresar la cantidad de municipios que desea conocer su índice de aridez: "))

Lista1 = []
cantidad = [0] * 5

for i in range(Cantidad_Muni):

    print(f"\nMunicipio {i+1}")
    Datos = input("Ingrese la precipitación total anual (mm) y la temperatura media anual (°C) separados por coma (ej. 900,20): ")

    valores = list(Datos.split(","))
    P, T = float(valores[0]), float(valores[1])
    I = P / (T + 10)

    if I > 60:
        categoria = "muy húmedo"
        cantidad[0] += 1
    elif I > 30:
        categoria = "húmedo"
        cantidad[1] += 1
    elif I > 20:
        categoria = "subhúmedo"
        cantidad[2] += 1
    elif I >= 10:
        categoria = "semiárido"
        cantidad[3] += 1
    elif I >= 0:
        categoria = "árido"
        cantidad[4] += 1
    else:
        categoria = "dato erróneo"

    interpretacion = interpretar_indice(I)

    Lista1.append(
        f"Municipio {i+1}: índice = {round(I,2)}, "
        f"categoría = {categoria}. "
        f"{interpretacion}")

print("\nResumen final de municipios:")
for resultado in Lista1:
    print(resultado)

imprimir_porcentajes(cantidad, Cantidad_Muni)