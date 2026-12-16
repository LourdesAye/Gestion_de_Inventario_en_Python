# Informe de pruebas manuales: formato de nombres, categorías y detección de duplicados

| Campo | Detalle |
|---|---|
| **Proyecto** | `src/TPI_final.py` |
| **Funcionalidades bajo prueba** | Registrar producto: detección de nombres duplicados, formato de nombre, descripción y categoría, y visualización del precio |
| **Versión del programa** | Commit `3edffc8` (7 de diciembre de 2026, *fix: no poner en mayúscula los conectores (de, la, y) en nombre y categoría*), que agregó `formatear_titulo`, rama `main`. El informe se incorporó al repositorio el mismo día, en el commit `2770df2` |
| **Entorno** | Python 3.13 |
| **Responsable** | Lourdes ([@LourdesAye](https://github.com/LourdesAye)) |
| **Tipo de prueba** | Manual y funcional |

## Objetivo y alcance

Prueba manual del programa después de agregar la función `formatear_titulo`. Verifica tres cosas:

1. Que un nombre repetido se detecta sin importar las mayúsculas.
2. Que nombre y categoría se guardan con mayúscula inicial en cada palabra, salvo conectores como "de" (`Dulce de Leche`).
3. Que la descripción se guarda con mayúscula solo en la primera letra, y que los precios se muestran con dos decimales.

## Casos probados

| # | Opción | Entrada | Resultado esperado | Resultado obtenido | Estado |
|---|--------|---------|--------------------|--------------------|--------|
| 1 | Registrar | Nombre: `Bola de Fraile` | Se rechaza: el producto ya está en el stock | Rechazado: el producto ya está en el stock | ✅ |
| 2 | Registrar | Nombre: `BOLA DE FRAILE` | Se rechaza: el producto ya está en el stock | Rechazado: el producto ya está en el stock | ✅ |
| 3 | Registrar | Nombre: `bOLA de Fraile` | Se rechaza: el producto ya está en el stock | Rechazado: el producto ya está en el stock | ✅ |
| 4 | Registrar | Nombre: `dulce de leche`, descripción: `Producto de Almacén`, cantidad: `10`, precio: `1900`, categoría: `Almacén` | Se guarda como `Dulce de Leche` | Guardado como `Dulce de Leche`, código 8 | ✅ |
| 5 | Buscar | Código: `8` | Descripción `Producto de almacén` y precio `1900.00` | Descripción `Producto de almacén`, precio `1900.00` | ✅ |
| 6 | Registrar | Nombre: `Dulce de LecHE` | Se rechaza: detecta el producto recién creado | Rechazado: el producto ya está en el stock | ✅ |
| 7 | Menú | Opción: `UVA` | Se rechaza con el mensaje «Debe ingresar un número entero. Intente nuevamente.» | Rechazada, solicita reingreso | ✅ |
| 8 | Registrar | Nombre: `uva`, descripción: `fruta de primavera verano`, cantidad: `1230`, precio: `12000`, categoría: `frutas` | Se guarda como `Uva`, categoría `Frutas` | Guardado como `Uva`, categoría `Frutas`, código 9 | ✅ |
| 9 | Buscar | Código: `9` | Descripción `Fruta de primavera verano` y precio `12000.00` | Descripción `Fruta de primavera verano`, precio `12000.00` | ✅ |

Leyenda: ✅ coincide con lo esperado.

## Salida de consola

Copiada de la ejecución. Quité los menús repetidos entre pruebas (marcados con `[menú]`); el resto está sin cambios.

```text
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Bola de Fraile
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: BOLA DE FRAILE
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: bOLA de Fraile
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: dulce de leche
Ingrese la descripción del producto: Producto de Almacén
Ingrese la cantidad: 10
Ingrese el precio del producto: 1900
Ingrese la categoría: Almacén
Producto Dulce de Leche registrado exitosamente con el código 8

[menú]
Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 8

Nombre: Dulce de Leche
Descripción: Producto de almacén
Cantidad: 10
Precio: 1900.00
Categoría: Almacén

[menú]
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: Dulce de LecHE
ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK

[menú]
Seleccione una opción: UVA
Debe ingresar un número entero. Intente nuevamente.
Seleccione una opción: 1
***Registrar producto***

Ingrese el nombre del producto: uva
Ingrese la descripción del producto: fruta de primavera verano
Ingrese la cantidad: 1230
Ingrese el precio del producto: 12000
Ingrese la categoría: frutas
Producto Uva registrado exitosamente con el código 9

[menú]
Seleccione una opción: 5

*** Buscar producto ***

Ingrese el código del producto a buscar: 9

Nombre: Uva
Descripción: Fruta de primavera verano
Cantidad: 1230
Precio: 12000.00
Categoría: Frutas
```

## Qué muestra y qué no

- Muestra que la comparación de duplicados no distingue mayúsculas (casos 1, 2, 3 y 6), que el conector "de" queda en minúscula (caso 4) y que descripción y categoría se formatean con el criterio descrito (casos 4 y 8).
- No cubre las validaciones de precio y cantidad, que están en el [video de pruebas de formato, rango y precios inválidos](https://youtu.be/wkBkuNktnps).
- Observación: la descripción usa `.capitalize()`, que pasa a minúscula el resto del texto. Una sigla como `ADN` se guardaría como `Adn`. No lo corregí por el alcance del proyecto; está documentado como limitación en el README.
