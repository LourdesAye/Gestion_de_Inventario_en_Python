# Gestión de Inventario en Python
Primer proyecto que hice en Python, del curso de Introducción a Python de Talento Tech (2024). Es una aplicación de consola para gestionar un inventario de productos usando estructuras básicas del lenguaje.

## Funcionalidades
- Registrar, mostrar, actualizar, eliminar y buscar productos
- Reporte de productos con bajo stock

## Conceptos aplicados
Diccionarios anidados, funciones, bucles, condicionales, f-strings, manejo de errores con `try/except` y validación de entradas.

## Cómo ejecutarlo
Probado con Python 3.13.

```bash
python src/TPI_final.py
```

## Supuestos y reglas de validación
- La cantidad puede ser 0 (producto registrado sin stock), pero no negativa.
- El precio debe ser mayor a cero.
- Dos productos no pueden tener el mismo nombre (se compara sin distinguir mayúsculas).
- Nombre, descripción y categoría deben tener al menos 3 caracteres e incluir al menos una letra.
- Si se ingresa un dato con formato inválido (por ejemplo, letras donde va un número), el programa avisa y vuelve a pedirlo.

## Limitaciones
- Los datos viven en memoria con productos de ejemplo: al cerrar el programa no se guardan.
- Los precios se ingresan con punto o con coma decimal (`3.5` o `3,5`).
- - No se contemplan separadores de miles: `1.500,50` se rechaza y `1.500` se interpreta como 1,5. Los precios de mil o más se deben ingresar sin separador (por ejemplo, `1500`).
- Solo se valida el formato de los textos, no su sentido: un nombre como `abc` es aceptado.

## Proceso de mejora (2026)
Mientras armaba mi portfolio, volví a este proyecto y le pedí a una IA (Claude) una auditoría del código, usando Repomix para convertir el repositorio en un único archivo legible. Me señaló, entre otras cosas:
- Un contador que se incrementaba antes de mostrarse, por lo que se informaba el código equivocado al registrar un producto.
- Comillas dobles dentro de un f-string, que solo funciona desde Python 3.12.
- Typos y un texto que no correspondía al ejercicio.
- Entradas inválidas (letras en vez de números) que cortaban el programa.
- Que convenía aceptar coma y punto como separador decimal.
- Que el menú estaba suelto al final del archivo, en vez de dentro de una función `main()`.

Corregí cada punto, verifiqué que entendía el motivo y probé el programa con entradas absurdas, lo que me llevó a reforzar la validación de textos. Las limitaciones que dejé afuera por el alcance del proyecto están documentadas arriba.

Por mi cuenta detecté además que al registrar un producto se aceptaban cantidades y precios negativos, y agregué esas validaciones.

## Demo
- [Demo (1:34 min)](https://youtu.be/qvxYILWJZYU)
- [Pruebas de validación con entradas inválidas (9 min)](https://youtu.be/rHY4q4jUh5g)

## Qué aprendí
- Los fundamentos de Python: ejecutar un programa, pedir datos por consola con `input` y mostrar resultados.
- A modelar datos con diccionarios (anidados) y a recorrerlos con `for`, modificarlos y eliminarlos.
- A dividir el programa en funciones y a controlar el flujo con `while` y condicionales.
- A manejar errores con `try/except` para que el programa no se corte ante entradas inválidas, y a probar con entradas absurdas para encontrar casos que se me escapaban.
- A estructurar el programa con `main()` y `if __name__ == "__main__"`.
- Que Python es de tipado dinámico: no hace falta declarar tipos. En este proyecto no usé type hints, pero en proyectos más grandes vi que ser explícita con los tipos ayuda a evitar errores.
