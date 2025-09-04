# ==============================
# Conjuntos en Python - Ejemplos
# ==============================

# --- Creación de conjuntos ---
colores = {"rojo", "verde", "azul", "rojo"}
print(colores)  # {'verde', 'azul', 'rojo'}

numeros = set([1, 2, 3, 2, 1])
print(numeros)  # {1, 2, 3}

usuarios = set(["ana", "carlos", "ana", "elena", "carlos"])
print(usuarios)  # {'ana', 'elena', 'carlos'}

frutas = {"manzana", "naranja", "plátano"}
print("manzana" in frutas)  # True
print("uva" in frutas)      # False

conjunto_valido = {1, "hola", (1, 2)}

# --- Casos de uso prácticos ---
def eliminar_duplicados(secuencia):
    return list(dict.fromkeys(secuencia))

lista_con_duplicados = [3, 1, 4, 1, 5, 9, 2, 6, 5]
print(eliminar_duplicados(lista_con_duplicados))  # [3, 1, 4, 5, 9, 2, 6]

grupo_a = {"Ana", "Carlos", "Elena", "David"}
grupo_b = {"Elena", "Fernando", "Gabriela", "Carlos"}
solo_en_a = grupo_a - grupo_b
print(solo_en_a)  # {'Ana', 'David'}

def todos_unicos(items):
    return len(items) == len(set(items))

print(todos_unicos([1, 2, 3, 4]))     # True
print(todos_unicos([1, 2, 3, 1, 4]))  # False

# --- Restricciones ---
numeros = {3, 1, 4, 1, 5, 9}
print(numeros)

conjunto_vacio = set()
print(type(conjunto_vacio))

# --- Operaciones básicas ---
tecnologias = {"Python", "JavaScript", "SQL"}
tecnologias.add("Java")
print(tecnologias)

lenguajes = {"Python", "Java"}
nuevos_lenguajes = ["Go", "Rust", "TypeScript"]
lenguajes.update(nuevos_lenguajes)
print(lenguajes)

numeros = {1, 2, 3}
numeros.add(2)
print(numeros)

frutas = {"manzana", "naranja", "plátano"}
frutas.remove("naranja")
print(frutas)

animales = {"perro", "gato", "conejo"}
animales.discard("pájaro")
print(animales)

colores = {"rojo", "verde", "azul"}
color_eliminado = colores.pop()
print(f"Se eliminó: {color_eliminado}")
print(f"Conjunto resultante: {colores}")

numeros = {1, 2, 3, 4, 5}
numeros.clear()
print(numeros)

planetas = {"Mercurio", "Venus", "Tierra", "Marte"}
print(len(planetas))

dias = {"lunes", "martes", "miércoles", "jueves", "viernes"}
print("sábado" in dias)
print("lunes" in dias)

original = {1, 2, 3}
copia = original.copy()
copia.add(4)
print(original)
print(copia)

ciudades = {"Madrid", "Barcelona", "Valencia", "Sevilla"}
for ciudad in ciudades:
    print(f"Visitando {ciudad}")

lista_con_duplicados = [1, 2, 2, 3, 4, 4, 5]
print(set(lista_con_duplicados))

conjunto = {"a", "b", "c", "d"}
print(list(conjunto))

numeros_pares = {2, 4, 6, 8}
numeros = {1, 2, 3, 4, 5, 6, 7, 8, 9}
print(numeros_pares.issubset(numeros))

frutas = {"manzana", "naranja", "plátano", "fresa", "kiwi"}
frutas_tropicales = {"plátano", "kiwi"}
print(frutas.issuperset(frutas_tropicales))

# Ejemplo práctico asistencia
asistentes_dia1 = {"Ana", "Carlos", "Elena", "David", "Beatriz"}
asistentes_dia2 = {"Carlos", "Elena", "Fernando", "Gabriela"}
asistentes_dia1.add("Héctor")
print(asistentes_dia1)

asistentes_ambos_dias = asistentes_dia1.intersection(asistentes_dia2)
print(asistentes_ambos_dias)

asistentes_dia1.discard("David")
print(asistentes_dia1)

todos_repiten = asistentes_dia2.issubset(asistentes_dia1)
print(todos_repiten)

total_asistentes = len(asistentes_dia1.union(asistentes_dia2))
print(total_asistentes)

# --- Métodos set ---
grupo_a = {"Ana", "Carlos", "Elena", "David"}
grupo_b = {"Carlos", "Elena", "Fernando"}
print(grupo_a.intersection(grupo_b))

equipo1 = {"Juan", "María", "Pedro"}
equipo2 = {"Ana", "Pedro", "Luis"}
print(equipo1.union(equipo2))

inventario = {"laptop", "teléfono", "tablet", "auriculares"}
vendidos = {"laptop", "auriculares"}
print(inventario.difference(vendidos))

ciencias = {"física", "química", "biología", "matemáticas"}
artes = {"literatura", "música", "pintura", "matemáticas"}
print(ciencias.symmetric_difference(artes))

usuarios_activos = {"user1", "user2", "user3", "user4"}
usuarios_premium = {"user2", "user4", "user5"}
usuarios_activos.intersection_update(usuarios_premium)
print(usuarios_activos)

frutas_locales = {"manzana", "pera", "naranja"}
frutas_importadas = {"piña", "mango", "kiwi"}
frutas_locales.update(frutas_importadas)
print(frutas_locales)

todos_cursos = {"Python", "Java", "SQL", "JavaScript", "C++"}
cursos_completados = {"Python", "SQL"}
todos_cursos.difference_update(cursos_completados)
print(todos_cursos)

grupo1 = {"Ana", "Carlos", "David"}
grupo2 = {"Carlos", "Elena", "Fernando"}
grupo1.symmetric_difference_update(grupo2)
print(grupo1)

vegetales = {"zanahoria", "pepino", "lechuga"}
frutas = {"manzana", "plátano", "naranja"}
print(vegetales.isdisjoint(frutas))

numeros_pares = {2, 4, 6, 8}
numeros_primos = {2, 3, 5, 7}
print(numeros_pares.isdisjoint(numeros_primos))

original = {1, 2, (3, 4)}
copia = original.copy()
original.add(5)
print(original)
print(copia)

# Ejemplo práctico: ventas
tienda_centro = {"laptop", "teléfono", "tablet", "auriculares", "cámara"}
tienda_norte = {"laptop", "teléfono", "smartwatch", "altavoces"}
tienda_sur = {"tablet", "auriculares", "smartwatch", "monitor"}

productos_comunes = tienda_centro.intersection(tienda_norte, tienda_sur)
print(productos_comunes)

productos_exclusivos_centro = tienda_centro.difference(tienda_norte.union(tienda_sur))
print(productos_exclusivos_centro)

catalogo_completo = tienda_centro.union(tienda_norte, tienda_sur)
print(catalogo_completo)

son_disjuntos = tienda_centro.isdisjoint(tienda_norte) and tienda_centro.isdisjoint(tienda_sur) and tienda_norte.isdisjoint(tienda_sur)
print(son_disjuntos)

solo_centro = tienda_centro - (tienda_norte | tienda_sur)
solo_norte = tienda_norte - (tienda_centro | tienda_sur)
solo_sur = tienda_sur - (tienda_centro | tienda_norte)
productos_exclusivos = solo_centro | solo_norte | solo_sur
print(productos_exclusivos)

grupo_a = {1, 2, 3, 4, 5}
grupo_b = {4, 5, 6, 7}
grupo_c = {1, 5, 7, 9}
resultado = grupo_a.intersection(grupo_b).difference(grupo_c)
print(resultado)

import time
conjunto_a = set(range(10000))
conjunto_b = set(range(5000, 15000))
inicio = time.time()
interseccion = conjunto_a.intersection(conjunto_b)
fin = time.time()
print(len(interseccion))
print(f"Tiempo: {(fin - inicio)*1000:.2f} ms")

# --- Operadores matemáticos ---
ciudades_europa = {"Madrid", "París", "Roma", "Berlín"}
ciudades_asia = {"Tokio", "Pekín", "Seúl", "Bangkok"}
print(ciudades_europa | ciudades_asia)

estudiantes_matematicas = {"Ana", "Carlos", "Elena", "David"}
estudiantes_fisica = {"Carlos", "Elena", "Fernando", "Gabriela"}
print(estudiantes_matematicas & estudiantes_fisica)

ingredientes_disponibles = {"harina", "huevos", "azúcar", "leche", "mantequilla"}
ingredientes_usados = {"harina", "huevos", "azúcar"}
print(ingredientes_disponibles - ingredientes_usados)

equipo_a = {"Juan", "María", "Carlos", "Ana"}
equipo_b = {"Carlos", "Ana", "Pedro", "Lucía"}
print(equipo_a ^ equipo_b)

lenguajes = {"Python", "Java", "C++"}
nuevos_lenguajes = {"Go", "Rust", "TypeScript"}
lenguajes |= nuevos_lenguajes
print(lenguajes)

productos_tienda_a = {"laptop", "teléfono", "tablet", "auriculares"}
productos_oferta = {"laptop", "auriculares", "cámara"}
productos_tienda_a &= productos_oferta
print(productos_tienda_a)

tareas_pendientes = {"informe", "reunión", "correos", "presentación"}
tareas_completadas = {"informe", "correos"}
tareas_pendientes -= tareas_completadas
print(tareas_pendientes)

inventario_actual = {"mesa", "silla", "lámpara", "estantería"}
nueva_entrega = {"mesa", "sofá", "alfombra", "estantería"}
inventario_actual ^= nueva_entrega
print(inventario_actual)

conjunto_a = {1, 2, 3}
conjunto_b = {3, 1, 2}
conjunto_c = {1, 2, 3, 4}
print(conjunto_a == conjunto_b)
print(conjunto_a == conjunto_c)

numeros_pares = {2, 4, 6}
numeros = {1, 2, 3, 4, 5, 6, 7}
print(numeros_pares <= numeros)

conjunto_a = {1, 2}
conjunto_b = {1, 2, 3}
conjunto_c = {1, 2}
print(conjunto_a < conjunto_b)
print(conjunto_a < conjunto_c)

frutas = {"manzana", "naranja", "plátano", "fresa"}
frutas_seleccionadas = {"manzana", "naranja"}
print(frutas >= frutas_seleccionadas)

conjunto_a = {1, 2, 3, 4}
conjunto_b = {2, 3}
conjunto_c = {1, 2, 3, 4}
print(conjunto_a > conjunto_b)
print(conjunto_a > conjunto_c)

usuario1 = {"acción", "comedia", "ciencia ficción", "aventura"}
usuario2 = {"drama", "comedia", "romance", "documental"}
usuario3 = {"acción", "aventura", "fantasía", "ciencia ficción"}
print(usuario1 & usuario3)
print(usuario1 | usuario2)
print(usuario1 - usuario2)
print(usuario2 ^ usuario3)
print(len(usuario1) > len(usuario2))
print(usuario3 <= usuario1)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
C = {5, 6, 7, 8}
print((A & B) - C)
print((A | C) - B)

conjunto_a = {1, 2, 3}
conjunto_b = {4, 5}
conjunto_c = {3, 4}
resultado1 = conjunto_a.union(conjunto_b).difference(conjunto_c)
resultado2 = (conjunto_a | conjunto_b) - conjunto_c
print(resultado1, resultado2)
