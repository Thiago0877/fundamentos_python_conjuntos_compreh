# Taller: Operaciones con Conjuntos en Python

##  Objetivo
Crear un programa que utilice **operaciones básicas con conjuntos** (`set`) para analizar los estudiantes inscritos en diferentes asignaturas y encontrar elementos comunes y únicos.

---

##  Descripción del programa
El programa define tres conjuntos de estudiantes:

- `estudiantes_matematicas`: conjunto con 5 estudiantes que cursan matemáticas.  
- `estudiantes_fisica`: conjunto con 5 estudiantes que cursan física.  
- `estudiantes_programacion`: conjunto con 5 estudiantes que cursan programación.  

Se asegura que algunos estudiantes estén inscritos en más de una asignatura para poder realizar los análisis.

---

##  Operaciones realizadas
El programa utiliza **operadores de conjuntos** en Python (`|`, `&`, `-`, `^`) para responder a las siguientes preguntas:

1. **Estudiantes que cursan las tres asignaturas**  
   ```python
   tres_asignaturas = estudiantes_matematicas & estudiantes_fisica & estudiantes_programacion
Se utiliza la intersección (&).

Estudiantes que cursan matemáticas y física, pero no programación

   
mat_fis_no_prog = (estudiantes_matematicas & estudiantes_fisica) - estudiantes_programacion
Se usa la intersección (&) y la diferencia (-).

Estudiantes que solo cursan una asignatura
   
solo_matematicas = estudiantes_matematicas - (estudiantes_fisica | estudiantes_programacion)
solo_fisica = estudiantes_fisica - (estudiantes_matematicas | estudiantes_programacion)
solo_programacion = estudiantes_programacion - (estudiantes_matematicas | estudiantes_fisica)
solo_una_asignatura = solo_matematicas | solo_fisica | solo_programacion
Se usa la diferencia (-) y la unión (|).

Todos los estudiantes únicos (conjunto total)

todos_estudiantes = estudiantes_matematicas | estudiantes_fisica | estudiantes_programacion
Se usa la unión (|).

 Ejecución del programa
Clonar o descargar el archivo conjuntos_estudiantes.py.

Ejecutar el programa en la terminal:
   
   conjuntos_estudiantes.py
Se mostrará en pantalla:

Los conjuntos iniciales de estudiantes.

Los resultados de las operaciones de intersección, diferencia y unión.

 Aprendizajes
Uso de conjuntos en   para representar grupos de datos sin duplicados.

Aplicación de operaciones de intersección, unión y diferencia.

Identificación de elementos comunes y únicos entre conjuntos.

Resolución de problemas prácticos de clasificación con estructuras de datos.

