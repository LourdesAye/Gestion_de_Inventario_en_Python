# Informe de pruebas manuales: guiones bajos en números, valores límite y duplicados con tildes

| | |
|---|---|
| **Proyecto** | `src/TPI_final.py` |
| **Funcionalidades bajo prueba** | Registrar Producto - ingreso de cantidad y precio usando guiones bajos y valores límite - nombres de productos duplicados con tildes - descripción de producto con menos de tres caracteres y sin letras - nombre, descripción y categoría del producto mezclando mayúsculas y minúsculas |
| **Versión probada** | Commit `cd42557` (*fix: rechaza guiones bajo en números ingresados*), rama `main` |
| **Fecha de ejecución** | 15 de Diciembre de 2026 |
| **Responsable** | Lourdes ([@LourdesAye](https://github.com/LourdesAye)) |
| **Tipo de prueba** | Manual y funcional |

## Objetivo y alcance

Verificar de forma manual cómo se comporta el registro de productos en estos casos:

- Números escritos con guiones bajos (`1_000` como cantidad y `1_00` como precio).
- Valores límite: precio máximo (`1_000_000`), cantidad `0` y precio `0`.
- Nombres duplicados que solo se diferencian en las tildes (`Bananá`, `Banana` y `Bánaná`).
- Formato al ingresar texto mezclando mayúsculas y minúsculas: nombre y categoría de una sola palabra deben quedar con mayúscula solo en la primera letra, y la descripción debe quedar con mayúscula solo en la primera letra del texto.
- Descripciones de menos de 3 caracteres o sin letras, que deben rechazarse.

## Entorno de prueba

| Elemento | Detalle |
|---|---|
| Sistema operativo | Windows 11 Home, versión 26H2 (compilación 26300.9711) |
| Terminal | Windows PowerShell 5.1 en la terminal integrada de Visual Studio Code|
| Control de versiones | Git 2.51.0.windows.1 (comandos `git` ejecutados desde la misma terminal de PowerShell) |
| Python | 3.13.3 |

## Casos probados inicialmente

| **Versión probada** | Commit `5023627` (*docs: aclara a qué versión del programa corresponde cada video*), rama `main` |
| **Fecha de ejecución** | 9 de Diciembre de 2026 |


| # | Opción | Entrada | Resultado esperado | Resultado obtenido | Estado |
|---|--------|---------|--------------------|--------------------|--------|
| 1 | Registrar producto | Nombre: `BANANÁ` | Se acepta y se guarda como Bananá | Aceptado, guardado como Bananá | ✅ |
| 2 | Registrar producto | Descripción: `0` | Se rechaza con un mensaje por consola "Debe ingresar al menos 3 caracteres e incluir al menos una letra (ejemplo: uva). Inténtelo de nuevo." y solicita reingreso | Rechazado, solicita reingreso | ✅ |
| 3 | Registrar producto | Descripción: `1_000_000` | Se rechaza con un mensaje por consola "Debe ingresar al menos 3 caracteres e incluir al menos una letra (ejemplo: uva). Inténtelo de nuevo." y solicita reingreso | Rechazado, solicita reingreso | ✅ |
| 4 | Registrar producto | Descripción: `fRUTA PROveniente de SaLTa` | Se guarda como `Fruta proveniente de Salta` | Aceptada, guardada como `Fruta proveniente de salta` | ⚠️ OBS-01 |
| 5 | Registrar producto | Cantidad: `1_000` | Se rechaza con el mensaje «Debe ingresar un número entero. Intente nuevamente.» y solicita reingreso | Aceptada, guardada como `1000` | ⚠️ OBS-02 |
| 6 | Registrar producto | Precio: `1_00` | Se rechaza con el mensaje «Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente.» y solicita reingreso | Aceptado, guardado como `100` (se muestra `100.00`) | ⚠️ OBS-02 |
| 7 | Registrar producto | Categoría: `FrUTAs` | Se guarda como `Frutas`. Indica por consola "Producto Bananá registrado exitosamente con el código 8" | Aceptado, guardada como `Frutas` y muestra mensaje por consola de registro exitoso | ✅ |
| 8 | Registrar producto | Nombre: `BANANA`(ya existía `Bananá`) | Se rechaza con un mensaje por consola "ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK", se muestra menú para que ingrese un número eligiendo la opción que prefiera | Aceptado, guardado como producto distinto (`Banana`), código 9 | ⚠️ OBS-03 |
| 9 | Registrar producto | Descripción: `fRutita` | Se guarda como `Frutita` | Aceptada, guardada como `Frutita` | ✅ |
| 10 | Registrar producto | Cantidad: `0` | Se guarda como `0`| Aceptada, guardada como `0`| ✅ |
| 11 | Registrar producto | Precio: `1_000_000` (escrito con guiones bajos, ver OBS-02) | Se guarda como `1000000.00` | Aceptado, guardado como `1000000.00` (valor máximo permitido) | ✅ |
| 12 | Registrar producto | Nombre: `BÁnaná` (ya existía `Bananá` y `Banana`) | Se rechaza con un mensaje por consola "ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK", se muestra menú para que ingrese un número eligiendo la opción que prefiera | Aceptado, guardado como producto distinto (`Bánaná`), código 10 | ⚠️ OBS-03 |
| 13 | Registrar producto | Precio: `0` | Se rechaza con un mensaje por consola : "EL PRECIO DEBE SER MAYOR A CERO Y NO SUPERAR 1000000. Reingrese el precio" y solicita reingreso | Rechazado, solicita reingreso | ✅ |

Leyenda: 
- ✅ coincide con lo esperado · 
- ⚠️ observación (distinto de lo deseado, documentado como limitación) · 
- ❌ falló.

*Resultado esperado: lo que el programa debería hacer según sus reglas y desde el punto de vista del usuario. No siempre coincide con lo que ya se sabía que iba a pasar.*

## Hallazgos iniciales

| **Versión probada** | Commit `5023627` (*docs: aclara a qué versión del programa corresponde cada video*), rama `main` |
| **Fecha de ejecución** | 9 de Diciembre de 2026 |

| ID | Descripción | Casos | Decisión |
|---|---|---|---|
| OBS-01 | La descripción se guarda con `.capitalize()`: solo la primera letra queda en mayúscula y el resto pasa a minúscula. Los nombres propios o siglas dentro del texto se modifican (`SaLTa` se guarda como `salta`; una sigla como `ADN` se guardaría como `Adn`). | 4 | Se documenta como limitación en el README; sin cambio de código |
| OBS-02 | Python acepta guiones bajos dentro de los números: `1_000` se interpreta como 1000 y `1_00` como 100 (los guiones bajos se ignoran). Es el comportamiento de `int()` y `float()`, no un error de cálculo, pero el programa no lo rechaza: quien escribe `1_00` pensando en 1,00 termina con 100. | 5, 6 y 11 | Se documenta como limitación en el README; sin cambio de código |
| OBS-03 | La comparación de nombres duplicados ignora las mayúsculas pero no las tildes: `Bananá`, `Banana` y `Bánaná` se registran como productos distintos. | 8 y 12 | Se documenta como limitación en el README; sin cambio de código |

## Salida de consola de los casos iniciales

Copiada de la ejecución. Quité los menús repetidos y, en los listados, los productos de ejemplo 1 a 7 (marcados con `[...]`); el resto está sin cambios.

```text
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: BANANÁ
Ingrese la descripción del producto: 0
Debe ingresar al menos 3 caracteres e incluir al menos una letra (ejemplo: uva). Inténtelo de nuevo.
Ingrese la descripción del producto: 1_000_000
Debe ingresar al menos 3 caracteres e incluir al menos una letra (ejemplo: uva). Inténtelo de nuevo.
Ingrese la descripción del producto: fRUTA PROveniente de SaLTa
Ingrese la cantidad: 1_000
Ingrese el precio del producto: 1_00
Ingrese la categoría: FrUTAs
Producto Bananá registrado exitosamente con el código 8

[menú]
Seleccione una opción: 2

*** Mostrar productos ***

[...]
Código: 8
Nombre: Bananá
Descripción: Fruta proveniente de salta
Cantidad: 1000
Precio: 100.00
Categoría: Frutas
------------------------------

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: BANANA
Ingrese la descripción del producto: fRutita
Ingrese la cantidad: 0
Ingrese el precio del producto: 1_000_000
Ingrese la categoría: Fruta
Producto Banana registrado exitosamente con el código 9

[menú]
Seleccione una opción: 2

*** Mostrar productos ***

[...]
Código: 9
Nombre: Banana
Descripción: Frutita
Cantidad: 0
Precio: 1000000.00
Categoría: Fruta
------------------------------

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: BÁnaná
Ingrese la descripción del producto: Fruta
Ingrese la cantidad: 0
Ingrese el precio del producto: 0
EL PRECIO DEBE SER MAYOR A CERO Y NO SUPERAR 1000000. Reingrese el precio
Ingrese nuevamente el precio del producto: 1_000
Ingrese la categoría: Fruta
Producto Bánaná registrado exitosamente con el código 10

[menú]
Seleccione una opción: 2

*** Mostrar productos ***

[...]
Código: 10
Nombre: Bánaná
Descripción: Fruta
Cantidad: 0
Precio: 1000.00
Categoría: Fruta
------------------------------

```
## Correcciones
- El 15 de diciembre del 2026 se implemnetó corrección para que el sistema rechace guiones bajos en números ingresados

### Casos probados

| **Versión probada** | Commit `cd42557` (*fix: rechaza guiones bajo en números ingresados*), rama `main` |
| **Fecha de ejecución** | 15 de Diciembre de 2026 |


| # | Opción | Entrada | Resultado esperado | Resultado obtenido | Estado |
|---|--------|---------|--------------------|--------------------|--------|
| 14 | Registrar Producto | `cantidad`: 1_000 | Se rechaza con un mensaje por consola : " Debe ingresar un número entero. Intente nuevamente. " y solicita reingreso | Rechazado, solicita reingreso | ✅ |
| 15 | Registrar Producto | `cantidad`: 1_00 | Se rechaza con un mensaje por consola : " Debe ingresar un número entero. Intente nuevamente. " y solicita reingreso | Rechazado, solicita reingreso | ✅ |
| 16 | Registrar Producto | `precio`: 1_00 | Se rechaza con un mensaje por consola : " Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente. " y solicita reingreso | Rechazado, solicita reingreso | ✅ |
| 17 | Registrar Producto | `precio`: 1_000 | Se rechaza con un mensaje por consola : " Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente. " y solicita reingreso | Rechazado, solicita reingreso | ✅ |

Leyenda: 
- ✅ coincide con lo esperado · 
- ⚠️ observación (distinto de lo deseado, documentado como limitación) · 
- ❌ falló.

*Resultado esperado: lo que el programa debería hacer según sus reglas y desde el punto de vista del usuario. No siempre coincide con lo que ya se sabía que iba a pasar.*

### Salida de consola de los casos

Copiada de la ejecución. Quité los menús repetidos; el resto está sin cambios.

```text
Menú de Gestión de Inventario:
1. Registrar producto
2. Mostrar productos
3. Actualizar producto
4. Eliminar producto
5. Buscar producto
6. Reporte de Bajo Stock
7. Salir

Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Banana
Ingrese la descripción del producto: Fruta proveniente de Salta
Ingrese la cantidad: 1_000
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 1_00
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 0
Ingrese el precio del producto: 1_00
Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente.
Ingrese el precio del producto: 1_000
Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente.
Ingrese el precio del producto: 1,000
Ingrese la categoría: Fruta
Producto Banana registrado exitosamente con el código 8

[menú]

Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 8

Nombre: Banana
Descripción: Fruta proveniente de salta
Cantidad: 0
Precio: 1.00
Categoría: Fruta

[menú]

Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Cerezas
Ingrese la descripción del producto: Frutos rojos muy demandados
Ingrese la cantidad: 1_000_000
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 4,9
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 500
Ingrese el precio del producto: 1_000_000
Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente.
Ingrese el precio del producto: 1000000
Ingrese la categoría: Fruta
Producto Cerezas registrado exitosamente con el código 9

[menú]

Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 9

Nombre: Cerezas
Descripción: Frutos rojos muy demandados
Cantidad: 500
Precio: 1000000.00
Categoría: Fruta

[menú]

Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Naranja
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]

Seleccione una opción: Pomelo
Debe ingresar un número entero. Intente nuevamente.
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Pomelo
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]

Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Zapallito
Ingrese la descripción del producto: Muy solicitado en invierno
Ingrese la cantidad: 400
Ingrese el precio del producto: 4567,987
Ingrese la categoría: Verdura
Producto Zapallito registrado exitosamente con el código 10

[menú]

Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 10

Nombre: Zapallito
Descripción: Muy solicitado en invierno
Cantidad: 400
Precio: 4567.99
Categoría: Verdura

[menú]

Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Cebolla
Ingrese la descripción del producto: Verdura para salsa, ensaladas, pizza, multiuso
Ingrese la cantidad: inf
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 1e99
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: 1e999
Debe ingresar un número entero. Intente nuevamente.
Ingrese la cantidad: -9
LA CANTIDAD NO PUEDE SER NEGATIVA. Reingrese la cantidad
Ingrese nuevamente la cantidad: 0_0
Debe ingresar un número entero. Intente nuevamente.
Ingrese nuevamente la cantidad: 0.0
Debe ingresar un número entero. Intente nuevamente.
Ingrese nuevamente la cantidad: 890
Ingrese el precio del producto: 78,99999
Ingrese la categoría: Verdura
Producto Cebolla registrado exitosamente con el código 11

[menú]

Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 11

Nombre: Cebolla
Descripción: Verdura para salsa, ensaladas, pizza, multiuso
Cantidad: 890
Precio: 79.00
Categoría: Verdura

```
## Qué muestra y qué no

- Confirma tres comportamientos que son limitaciones del programa:
  - La descripción solo conserva la mayúscula inicial y pasa el resto a minúscula: `SaLTa` se guarda como `salta` (caso 4, OBS-01).
  - Los guiones bajos dentro de los números no se aceptan: `1_000` y `1_00` se reachazan, solicitando al usuario ingresar un valor válido.
  - Los nombres duplicados se comparan sin distinguir mayúsculas pero sí tildes: `Bananá`, `Banana` y `Bánaná` se registraron como tres productos distintos (casos 1, 8 y 12, OBS-03).
- Confirma dos valores límite: el precio de exactamente 1.000.000 se acepta (caso 11) y la cantidad 0 también (caso 10).
- Confirma que el nombre, la descripción y la categoría se guardan con el formato esperado cuando se ingresan mezclando mayúsculas y minúsculas (casos 1, 7 y 9).
- Las descripciones sin letras o demasiado cortas se rechazan, incluso si tienen guiones bajos (casos 2 y 3), y el precio 0 se rechaza (caso 13).
- Es una prueba manual: no está automatizada.