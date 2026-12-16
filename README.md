# Gestión de Inventario en Python

Primer proyecto que hice en Python, del curso *Programación inicial con Python* (Talento Tech, Agencia de Habilidades para el Futuro, Gobierno de la Ciudad de Buenos Aires, septiembre a diciembre de 2024). Es una aplicación de consola para gestionar un inventario de productos usando estructuras básicas del lenguaje.

Lo retomé en 2026 para revisarlo, corregirlo y documentarlo. El historial de commits muestra cada cambio.

Certificación (emitida el 17/01/2025, con vencimiento el 17/01/2027): [Programación inicial con Python](https://openbadgefactory.com/v1/assertion/b609e934a7f63fe606a4d2ab2ae1f5e5bf29d1bf.html) · [PDF](docs/certificado/insignia-programacion-inicial-python.pdf) · [verificación del 08/12/2026](docs/certificado/verificacion-2026-12-08.png)

## Funcionalidades
- Registrar, mostrar, actualizar, eliminar y buscar productos
- Actualizar modifica solo la cantidad en stock (no el resto de los datos)
- Reporte de productos con bajo stock

## Conceptos aplicados
Diccionarios anidados, funciones, bucles, condicionales, f-strings, manejo de errores con `try/except`, validación de entradas y normalización de texto con `unicodedata`.

## Cómo ejecutarlo
Probado con Python 3.13.

```bash
python src/TPI_final.py
```

## Supuestos y reglas de validación
- La cantidad puede ser 0 (producto registrado sin stock), pero no negativa.
- El precio debe ser un número finito, mayor a cero y no superior a 1.000.000 (se rechazan nan e inf).
- Dos productos no pueden tener el mismo nombre (se compara sin distinguir mayúsculas ni tildes; la ñ se considera distinta de la n).
- Nombre, descripción y categoría deben tener al menos 3 caracteres e incluir al menos una letra.
- Si se ingresa un dato con formato inválido (por ejemplo, letras donde va un número), el programa avisa y vuelve a pedirlo.
- Los precios se muestran con dos decimales.
- Los precios se ingresan con punto o con coma decimal (`3.5` o `3,5`).
- Nombre y categoría se guardan con mayúscula inicial en cada palabra, salvo conectores como "de" o "y" (por ejemplo, `Bola de Fraile`).
- La descripción se guarda con mayúscula solo en la primera letra (el resto del texto pasa a minúscula).
- Los números no admiten guiones bajos (`1_00` o `1_000` se rechazan).

## Limitaciones
- Los datos viven en memoria con productos de ejemplo: al cerrar el programa no se guardan.
- No se contemplan separadores de miles: `1.500,50` se rechaza, `1.500` se interpreta como 1,5 y `1,000` como 1. Los precios de mil o más se deben ingresar sin separador (por ejemplo, `1500`).
- Solo se valida el formato de los textos, no su sentido: un nombre como `abc` es aceptado.
- Los precios con más de dos decimales se aceptan y se guardan completos: solo se redondean al mostrarlos (`750.56789` se muestra como `750.57`). La cantidad no tiene límite superior.
- La descripción se guarda con `.capitalize()`, que pasa a minúscula el resto del texto: una sigla como `ADN` se guarda como `Adn`.
- En nombres y categorías, las palabras con guion o apóstrofo solo llevan mayúscula en la primera parte: `coca-cola` se guarda como `Coca-cola`.

## Posibles mejoras
- Persistencia de datos: guardar el inventario en un archivo (JSON) o en una base de datos (SQLite) para que no se pierda al cerrar el programa.
- Permitir actualizar también nombre, descripción, precio y categoría.

## Proceso de mejora (2026)
Mientras armaba mi portfolio volví a este proyecto para revisarlo y documentarlo. Usé Claude (IA) como revisor, con Repomix para convertir el repositorio en un único archivo legible, y lo hice en varias rondas. Cada punto lo revisé yo: verifiqué que entendía el motivo, lo corregí y probé el programa con entradas inválidas. Cada cambio está en el historial de commits.

**Lo que señaló la revisión:**
- Un contador que se incrementaba antes de mostrarse, por lo que se informaba el código equivocado al registrar un producto.
- Comillas dobles dentro de un f-string, que solo funciona desde Python 3.12.
- Entradas inválidas (letras en vez de números) que cortaban el programa, y que convenía aceptar coma y punto decimal.
- `inf` aceptado como precio, y criterio inconsistente de mayúsculas entre nombre, descripción y categoría.
- Python acepta guiones bajos dentro de los números (`1_000`); lo comprobé con una prueba manual y lo corregí en `pedir_entero` y `pedir_float`.

**Lo que encontré probando por mi cuenta:**
- Cantidades y precios negativos que se aceptaban.
- Un precio como `1e99` que se aceptaba aunque no tiene sentido: agregué un tope de 1.000.000.
- `.title()` ponía en mayúscula los conectores (`Bola De Fraile`): lo reemplacé por una función propia, `formatear_titulo`.
- Nombres con y sin tildes (`Bananá` y `Banana`) que se registraban como productos distintos: ahora la comparación ignora mayúsculas y tildes (función `normalizar`).

Las pruebas están documentadas en los informes de la sección «Demo y pruebas», más abajo. Las limitaciones que dejé afuera por el alcance del proyecto están documentadas arriba.

## Convención de commits
Desde la revisión de 2026, los commits siguen el formato [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/) (`feat:`, `fix:`, `docs:`, `refactor:`, `style:`, `chore:`). Los commits anteriores a esa revisión no usan este formato.

## Demo y pruebas
- [Demo (1:34 min)](https://youtu.be/qvxYILWJZYU): uso normal, sin entradas inválidas
- [Pruebas de validación con entradas inválidas (9 min)](https://youtu.be/rHY4q4jUh5g): versión de la primera ronda
- [Prueba de formato, rango y precios inválidos (nan, inf) (1:03 min)](https://youtu.be/wkBkuNktnps): versión de la segunda ronda
- [Informe de pruebas: formato de nombres y detección de duplicados](docs/pruebas-formato-nombres.md)
- [Informe de pruebas: guiones bajos, valores límite y duplicados con tildes](docs/pruebas-guiones-bajos-y-tildes.md) (versión más reciente de las pruebas)

## Qué aprendí
- Los fundamentos de Python: ejecutar un programa, pedir datos por consola con `input` y mostrar resultados.
- A modelar datos con diccionarios (anidados) y a recorrerlos con `for`, modificarlos y eliminarlos.
- A dividir el programa en funciones y a controlar el flujo con `while` y condicionales.
- A manejar errores con `try/except` para que el programa no se corte ante entradas inválidas, y a probar con entradas absurdas para encontrar casos que se me escapaban.
- A estructurar el programa con `main()` y `if __name__ == "__main__"`.
- Que Python es de tipado dinámico: no hace falta declarar tipos. En este proyecto no usé type hints, pero en proyectos más grandes vi que ser explícita con los tipos ayuda a evitar errores.
- A verificar las correcciones ejecutando el programa con entradas inválidas y dejando la prueba grabada, en lugar de dar por hecho que el cambio funciona.
