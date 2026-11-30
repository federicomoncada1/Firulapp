# Manual de usuario - Firulapp

![Logo de Firulapp](../images/logo_firulapp.png)

Este manual explica, paso a paso, cómo instalar y usar **Firulapp**, el programa de consola para registrar y gestionar las PQRS (peticiones, quejas, reclamos y sugerencias) de MEPEGA.

---

## Contenido

1. [¿Qué necesito para usar Firulapp?](#1-qué-necesito-para-usar-firulapp)
2. [¿Cómo descargo el programa?](#2-cómo-descargo-el-programa)
3. [¿Cómo ejecuto el programa?](#3-cómo-ejecuto-el-programa)
4. [Pantalla de inicio y alerta de tiempo](#4-pantalla-de-inicio-y-alerta-de-tiempo)
5. [Opción 1: Registrar PQRS](#5-opción-1-registrar-pqrs)
6. [Opción 2: Consultar PQRS](#6-opción-2-consultar-pqrs)
7. [Opción 3: Registrar Cambio en PQRS](#7-opción-3-registrar-cambio-en-pqrs)
8. [Opción 4: Estadísticas](#8-opción-4-estadísticas)
9. [Opción 5: Salir](#9-opción-5-salir)
10. [¿Dónde quedan guardados los datos?](#10-dónde-quedan-guardados-los-datos)
11. [Errores comunes y cómo solucionarlos](#11-errores-comunes-y-cómo-solucionarlos)

---

## 1. ¿Qué necesito para usar Firulapp?

* **Python 3.10 o más nuevo.** El programa usa `match` / `case`, que funciona desde la versión 3.10.
* **VS Code** (o cualquier editor que tenga terminal), **o Google Colab**.
* **No hay que instalar ninguna librería.** El programa solo usa `datetime` y `os`, que ya vienen con Python.

Para saber qué versión de Python tiene, escriba esto en la terminal:

```
python --version
```

---

## 2. ¿Cómo descargo el programa?

1. Entre al repositorio de Firulapp en GitHub.
2. Dele clic al botón verde **Code** y luego a **Download ZIP**.
3. Descomprima el archivo ZIP en su computador.

Le debe quedar una carpeta con esta estructura:

```
Firulapp/
├── src/      -> el código del programa (main.py, validaciones.py, archivos.py, reportes.py)
├── docs/     -> este manual
├── images/   -> el logo
└── data/     -> los archivos donde se guardan las PQRS
```

> **Importante:** no cambie los nombres de las carpetas ni de los archivos, porque el programa los busca con esos nombres exactos.

---

## 3. ¿Cómo ejecuto el programa?

### Opción A: en VS Code

1. Abra VS Code.
2. Vaya a **File → Open Folder** y escoja la carpeta **Firulapp** (la carpeta principal, no la carpeta `src`).
3. Abra la terminal con **Terminal → New Terminal**.
4. Escriba este comando y presione Enter:

```
python src/main.py
```

> En Mac a veces el comando es `python3` en vez de `python`.

### Opción B: en Google Colab

1. Abra un cuaderno nuevo en [Google Colab](https://colab.research.google.com/).
2. En la barra de la izquierda, dele clic al ícono de la **carpeta** (Archivos).
3. Suba los 4 archivos de la carpeta `src`: `main.py`, `validaciones.py`, `archivos.py` y `reportes.py`.
4. Cree una carpeta llamada `data` (clic derecho → **Nueva carpeta**).
5. En una celda escriba esto y ejecútela:

```
!python main.py
```

> **Ojo:** en Colab los archivos se borran cuando se cierra la sesión. Antes de salir, descargue los archivos de la carpeta `data` si quiere conservar las PQRS que registró.

---

## 4. Pantalla de inicio y alerta de tiempo

Al abrir el programa sale el título, el saludo, la **alerta de tiempo** y el menú:

```
█████   ███   ████    █   █   █        ███    ████    ████
█        █    █   █   █   █   █       █   █   █   █   █   █
████     █    ████    █   █   █       █████   ████    ████
█        █    █  █    █   █   █       █   █   █       █
█       ███   █   █    ███    █████   █   █   █       █

Bienvenido a Firulapp - Gestión de PQRS
----------------------------------------------------------------------
¡ALERTA DE TIEMPO!
  PQRS a punto de vencer (5 días o menos): 1
    - QUE-0002 | Luis Gómez | Registrada | vence 2026-11-25 (le quedan 2 día(s))
  PQRS vencidas sin respuesta: 0
----------------------------------------------------------------------
   1. Registrar PQRS
   2. Consultar PQRS
   3. Registrar Cambio en PQRS
   4. Estadísticas
   5. Salir

Escoja una opción:
```

**¿Qué es la alerta de tiempo?** Toda PQRS tiene máximo **30 días calendario** para ser respondida. La alerta le avisa al administrador:

* Cuáles PQRS están **a punto de vencer** (les quedan 5 días o menos).
* Cuáles PQRS ya **se vencieron** sin ser solucionadas.

Si todo está al día, sale el mensaje: *"Todo al día: no hay PQRS por vencer ni vencidas."*

Para escoger una opción del menú, escriba su número y presione **Enter**.

---

## 5. Opción 1: Registrar PQRS

Sirve para ingresar una PQRS nueva. El programa va haciendo preguntas una por una.

### ¿Cómo se responden las preguntas?

* **Preguntas con lista de opciones** (tipo de solicitud, tipo de documento, tipo de teléfono, canal, mascota y campus): escriba el **número** de la opción. Ejemplo:

```
Tipo de mascota:
   1. Perro
   2. Gato
Escriba el número de la opción: 2
```

* **Preguntas abiertas** (nombre, documento, teléfono, correo, dirección, asunto y descripción): escriba el dato y presione Enter.
* **Preguntas de sí o no:** responda `s` (sí) o `n` (no).

### Reglas de cada dato

Si escribe un dato mal, el programa **no se cierra**: le dice cuál es el error y le vuelve a preguntar.

| Dato | Regla | Ejemplo válido | Ejemplo NO válido |
|---|---|---|---|
| Nombre completo | Obligatorio. Entre 3 y 100 caracteres. Solo letras, espacios, tildes, ñ, apóstrofe (') y guion (-). | Juan David Pérez Gómez | Juan123 |
| Número de documento | Obligatorio. Solo números, entre 3 y 15 dígitos. | 1037654321 | 10376A321 |
| Teléfono de contacto | Obligatorio. Solo números, exactamente 10 dígitos. | 3001234567 | 300123ABCD |
| Correo electrónico | Obligatorio. Máximo 254 caracteres, un solo @ y un dominio válido. | usuario@correo.com | usuariocorreo.com |
| Dirección | **Opcional** (presione Enter para dejarla vacía). Entre 5 y 200 caracteres. Letras, números y # - . / | Avenida Siempreviva 742 | Calle 10 * 5 |
| Fecha de radicación | Formato AAAA-MM-DD. Debe existir y no puede ser futura. | 2026-11-20 | 2026-02-30 |
| Asunto o título | Obligatorio. Entre 5 y 150 caracteres. Letras, números y signos de puntuación básicos. | Solicitud de información sobre servicio veterinario. | Hola |
| Descripción detallada | Obligatoria. Entre 20 y 2000 caracteres. No puede estar vacía ni tener solo espacios. | Solicito información sobre los servicios de consulta para caninos disponibles en el campus Robledo. | Ayuda |

> **Nota:** ningún dato puede tener **punto y coma (;)**, porque el programa lo usa para separar los datos dentro de los archivos.

### La fecha de radicación

El programa pregunta: **"¿La PQRS llegó hoy? (s/n)"**

* Si responde `s`, el programa pone la fecha de hoy solo.
* Si responde `n`, le pide la fecha en que llegó la PQRS, con el formato **AAAA-MM-DD** (año-mes-día). Ejemplo: `2026-11-20`.

### Datos que el programa pone solo

| Dato | ¿Cómo se calcula? |
|---|---|
| Número de radicado (ID) | Es el siguiente número del archivo de ese tipo. Empieza en 1 y nunca se repite. Cada tipo tiene su propia numeración. |
| Fecha y hora de registro | La fecha y la hora exactas en que se guardó la PQRS en el programa. |
| Fecha máxima de respuesta | Fecha de registro + 30 días. |
| Estado | Toda PQRS nueva empieza en **Registrada**. |

El número de radicado se muestra con unas letras al inicio, según el tipo:

| Tipo | Ejemplo |
|---|---|
| Petición | PET-0001 |
| Queja | QUE-0001 |
| Reclamo | REC-0001 |
| Sugerencia | SUG-0001 |

### Guardar y radicado

Al final, el programa pregunta **"¿Desea guardar esta PQRS? (s/n)"**.

* Si responde `n`, no se guarda nada.
* Si responde `s`, la PQRS se guarda y el programa muestra el **radicado** (comprobante), que también queda guardado como archivo de texto en la carpeta `data`, por ejemplo `radicado_PET-0001.txt`.

Así se ve un radicado:

```
+----------------------------------------------------------------------------------------------------------------------+
|                                          COMPROBANTE DE RADICACIÓN DE PQRS                                           |
|                                         FIRULAPP - Gestión de PQRS de MEPEGA                                         |
|                       Movimiento Estudiantil de Perritos y Gaticos - Universidad de Antioquia                        |
+----------------------------------------------------------------------------------------------------------------------+
|                                                  DATOS DEL RADICADO                                                  |
+----------------------------------------------------------------------------------------------------------------------+
| Número de radicado:         PET-0001                                                                                 |
| Fecha de radicación:        2026-11-23                                                                               |
| Fecha y hora de registro:   2026-11-23 15:29                                                                         |
| Estado:                     Registrada                                                                               |
| Fecha máxima de respuesta:  2026-12-23                                                                               |
+----------------------------------------------------------------------------------------------------------------------+
|                                                DATOS DEL SOLICITANTE                                                 |
+----------------------------------------------------------------------------------------------------------------------+
| Nombre completo:            Juan David Pérez Gómez                                                                   |
| Documento:                  CC 1037654321                                                                            |
| Teléfono de contacto:       3001234567 (Celular)                                                                     |
| Correo electrónico:         usuario@correo.com                                                                       |
| Dirección:                  N/A                                                                                      |
+----------------------------------------------------------------------------------------------------------------------+
|                                                    CLASIFICACIÓN                                                     |
+----------------------------------------------------------------------------------------------------------------------+
| Tipo de solicitud:          Petición                                                                                 |
| Canal de recepción:         Página web                                                                               |
| Tipo de mascota:            Perro                                                                                    |
| Campus:                     Campus Medellín - Ciudadela Robledo                                                      |
+----------------------------------------------------------------------------------------------------------------------+
|                                                       RESUMEN                                                        |
+----------------------------------------------------------------------------------------------------------------------+
| Asunto:                     Solicitud de información sobre servicio veterinario.                                     |
+----------------------------------------------------------------------------------------------------------------------+
|                            Toda PQRS tiene máximo 30 días calendario para ser respondida.                            |
|                                       Comprobante generado el 2026-11-23 15:29                                       |
+----------------------------------------------------------------------------------------------------------------------+
```

* Cada línea mide exactamente **120 caracteres**.
* La **descripción detallada no aparece**, para ahorrar espacio.
* Si no se escribió dirección, aparece **N/A**.

---

## 6. Opción 2: Consultar PQRS

Sirve para ver el estado de las PQRS.

1. Escoja el tipo de solicitud (Petición, Queja, Reclamo o Sugerencia).
2. El programa muestra una lista con todas las PQRS de ese tipo:

```
RADICADO   ESTADO       VENCE       NOMBRE                      ASUNTO
QUE-0001   En proceso   2026-11-19  Ana López                   Demora en la atención
QUE-0002   Registrada   2026-11-25  Luis Gómez                  Cobro indebido
QUE-0003   Solucionada  2026-10-31  Sara Ruiz                   Mala atención
```

3. Escriba **solo el número** del radicado que quiere ver. Por ejemplo, para `QUE-0002` escriba `2`. Si quiere volver al menú, escriba `0`.
4. El programa muestra la PQRS con el mismo formato del radicado, con su **estado actual**. Si todavía no está solucionada, también le dice cuántos días le quedan.

---

## 7. Opción 3: Registrar Cambio en PQRS

Sirve para avanzar el estado de una PQRS. El estado solo puede avanzar en este orden:

**Registrada → En proceso → Solucionada**

No se puede saltar un paso (por ejemplo, pasar de Registrada a Solucionada) ni devolverse.

1. Escoja el tipo de solicitud y el número del radicado, igual que en la opción 2.
2. El programa le muestra el estado actual y le pregunta si quiere pasarla al siguiente. Ejemplo:

```
La PQRS QUE-0002 está en estado: Registrada
¿Desea pasarla a "En proceso"? (s/n): s
Listo. La PQRS QUE-0002 ahora está en estado: En proceso
```

3. Cuando una PQRS pasa a **Solucionada**, el programa guarda la fecha de hoy como **fecha de solución**. Esta fecha se usa para calcular las estadísticas.
4. Si la PQRS ya está **Solucionada**, el programa avisa que no se puede cambiar más.

---

## 8. Opción 4: Estadísticas

Muestra un reporte con las estadísticas de todas las PQRS (de los 4 tipos juntos). El reporte también se guarda en el archivo `data/estadisticas.txt`, que se reemplaza cada vez con el reporte más reciente.

| Estadística | ¿Qué muestra? |
|---|---|
| **Obligatoria:** promedio de días de respuesta | Cuántos días, en promedio (número entero), toma solucionar una PQRS. Se cuenta desde la fecha de registro hasta la fecha de solución. Solo usa las PQRS solucionadas. |
| A. Cantidad por tipo de solicitud | Cuántas peticiones, quejas, reclamos y sugerencias hay. |
| B. Cantidad para perros y gatos | Cuántas PQRS son de perros y cuántas de gatos. |
| C. Más antigua(s) sin solucionar | La PQRS o las PQRS pendientes que llevan más tiempo esperando. |
| D. A punto de vencer | Las PQRS pendientes a las que les quedan 5 días o menos. |
| 1. Vencidas sin respuesta | Las PQRS pendientes que ya pasaron los 30 días. |
| 2. Cantidad por canal de recepción | Por dónde llegan más PQRS (presencial, correo, redes, etc.). |
| 3. Cantidad por campus | En qué campus hay más PQRS. |
| 4. Cantidad por estado | Cuántas están Registradas, En proceso y Solucionadas. |
| 5. Porcentaje respondidas a tiempo | De las PQRS solucionadas, cuántas se respondieron dentro de los 30 días. |

Las estadísticas A, B, C y D son las que pide MEPEGA. Las estadísticas 1 a 5 son las adicionales que escogimos como equipo.

---

## 9. Opción 5: Salir

Cierra el programa con un mensaje de despedida. Toda la información ya queda guardada en los archivos, así que no se pierde nada al salir.

---

## 10. ¿Dónde quedan guardados los datos?

Todo se guarda en la carpeta **`data`**:

| Archivo | ¿Qué tiene? |
|---|---|
| `Peticion.txt` | Las peticiones registradas |
| `Queja.txt` | Las quejas registradas |
| `Reclamo.txt` | Los reclamos registrados |
| `Sugerencia.txt` | Las sugerencias registradas |
| `radicado_XXX-0000.txt` | Un comprobante por cada PQRS registrada |
| `estadisticas.txt` | El último reporte de estadísticas |

Si los 4 archivos de PQRS no existen, el programa los crea vacíos al arrancar.

Cada PQRS ocupa **una línea** del archivo, con sus datos separados por punto y coma (;), en este orden:

`id; nombre_completo; tipo_documento; numero_documento; tipo_telefono; telefono_contacto; correo_electronico; direccion; tipo_solicitud; fecha_radicacion; canal_recepcion; asunto_titulo; descripcion_detallada; tipo_mascota; campus_relacionado; fecha_registro; fecha_maxima_respuesta; estado_peticion; fecha_solucion`

> **Recomendación:** no edite estos archivos a mano. Si se borra o se cambia un punto y coma, esa PQRS deja de leerse bien.

---

## 11. Errores comunes y cómo solucionarlos

| Problema | ¿Qué hacer? |
|---|---|
| Sale *"No se encontró la carpeta data"* | Ejecute el programa desde la carpeta principal `Firulapp` con `python src/main.py`. En Colab, cree la carpeta `data` antes de ejecutar. |
| Sale un error de sintaxis en la palabra `match` | Su Python es muy viejo. Instale Python 3.10 o más nuevo. |
| Sale *"python no se reconoce como un comando"* | Python no está instalado, o en su computador el comando es `python3`. |
| El título se ve con símbolos raros | La terminal no muestra bien los caracteres especiales. El programa funciona igual; puede usar la terminal de VS Code. |
| No encuentro el radicado | Está en la carpeta `data`, con el nombre `radicado_` más el número, por ejemplo `radicado_QUE-0003.txt`. |
| Me equivoqué en un dato antes de guardar | Al final responda `n` a *"¿Desea guardar esta PQRS?"* y vuelva a registrarla. |
