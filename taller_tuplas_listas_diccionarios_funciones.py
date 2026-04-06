#Ejercicio 1
def procesar_notas(notas):
    promedio = sum(notas) / len(notas)
    nota_max = max(notas)
    nota_min = min(notas)
    return promedio, nota_max, nota_min

mis_notas = [4.5, 3.0, 2.1, 5.0, 3.8]
p, alta, baja = procesar_notas(mis_notas)
print(f"Promedio: {p}, Más alta: {alta}, Más baja: {baja}")

#Ejercicio 2
def obtener_aprobados(estudiantes):
    # Retorna solo los que tienen nota >= 3.0
    return [nombre for nombre, nota in estudiantes if nota >= 3.0]

estudiantes = [("Ana", 4.5), ("Luis", 2.8), ("Pedro", 3.2)]
print(f"Aprobados: {obtener_aprobados(estudiantes)}")

#Ejercicio 3
agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono

def buscar_contacto(nombre):
    return agenda.get(nombre, "No encontrado")

def eliminar_contacto(nombre):
    if nombre in agenda:
        del agenda[nombre]

agregar_contacto("Juan", "123456")
print(f"Buscando a Juan: {buscar_contacto('Juan')}")

#EJERCICIO 4
def valor_inventario(productos):
    total = 0
    for prod in productos.values():
        total += prod['precio'] * prod['cantidad']
    return total

inventario = {
    "Manzana": {"precio": 1.5, "cantidad": 10},
    "Pan": {"precio": 2.0, "cantidad": 5}
}
print(f"Valor total: {valor_inventario(inventario)}")

#EJERCICIO 5
def frecuencia_palabras(lista):
    frecuencias = {}
    for palabra in lista:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias

palabras = ["hola", "mundo", "hola", "python", "mundo", "hola"]
print(f"Frecuencias: {frecuencia_palabras(palabras)}")

#EJERCICIO 6
def clima_semanal(datos_clima):
    reporte = {}
    for ciudad, temps in datos_clima.items():
        reporte[ciudad] = {"max": max(temps), "min": min(temps)}
    return reporte

datos = {"Bogotá": [12, 15, 14, 18, 10], "Medellín": [22, 25, 24, 28, 21]}
print(f"Reporte Clima: {clima_semanal(datos)}")

#EJERCICIO 7
def reporte_letras(estudiantes):
    # Definimos los rangos: (Letra, nota_minima)
    rangos = [("A", 4.5), ("B", 4.0), ("C", 3.0), ("D", 2.0), ("F", 0.0)]
    reporte = []
    
    for nombre, nota in estudiantes:
        letra = "F"
        for l, min_nota in rangos:
            if nota >= min_nota:
                letra = l
                break
        reporte.append((nombre, letra))
    return reporte

notas_num = [("Maria", 4.8), ("Jose", 3.5), ("Pilar", 1.5)]
print(f"Reporte Letras: {reporte_letras(notas_num)}")

#EJERCICIO 8
def generar_total(carrito, descuento=0):
    subtotal = sum(item['precio'] for item in carrito)
    total = subtotal * (1 - descuento)
    return total

carrito = [{"nombre": "Camisa", "precio": 50}, {"nombre": "Gorra", "precio": 20}]
print(f"Total con 10% desc: {generar_total(carrito, 0.10)}")

#EJERCICIO 9
def agrupar_categorias(productos):
    categorias = {}
    for prod, cat in productos:
        if cat not in categorias:
            categorias[cat] = []
        categorias[cat].append(prod)
    return categorias

lista_prod = [("Leche", "Lácteos"), ("Queso", "Lácteos"), ("Manzana", "Frutas")]
print(f"Agrupados: {agrupar_categorias(lista_prod)}")

#EJERCICIO 10
def procesar_votos(votos, candidatos_validos):
    conteo = {c: 0 for c in candidatos_validos}
    invalidos = 0
    
    for v in votos:
        if v in conteo:
            conteo[v] += 1
        else:
            invalidos += 1
            
    total_validos = sum(conteo.values())
    ganador = max(conteo, key=conteo.get)
    porcentaje = (conteo[ganador] / total_validos) * 100
    
    return ganador, porcentaje, invalidos

votos = ["A", "B", "A", "C", "A", "B", "X"] # 'X' es inválido
cands = ["A", "B", "C"]
g, p, inv = procesar_votos(votos, cands)
print(f"Ganador: {g} ({p:.1f}%), Inválidos: {inv}")
