#  Taller sobre Comprehensions en Python

##  Objetivo
Este taller tiene como finalidad aprender y aplicar **list comprehensions**, **dict comprehensions** y **set comprehensions** en Python para transformar datos de forma **rápida, eficiente y legible**.

---

##  ¿Qué son los *Comprehensions*?

Los **comprehensions** en Python son una forma compacta de crear estructuras de datos (listas, diccionarios y conjuntos) en una sola línea de código, sin necesidad de usar bucles tradicionales.

###  Ventajas
- Sintaxis más **concisa** y **legible**.  
- Mejor **rendimiento** en comparación con los bucles for.  
- Permiten **filtrar y transformar** datos fácilmente.  

---

##  Tipos de Comprehensions

### 1️ List Comprehension
Se usa para crear **listas** aplicando transformaciones o filtros.

**Sintaxis:**
```python
[expresion for elemento in iterable if condicion]
