# Tema 11. Organización lógica de los datos. Estructuras estáticas

**Parada 3 · Aula de programación** · Sigla del índice: **T-A-R-C** («Tu Agenda Recoge Calificaciones»): Tipos de datos, Arrays, Registros, Cadenas.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-11.pdf)

## Índice

- 1\. Introducción
- 2\. Datos, tipos y estructuras de datos
    - 2.1. Dato y tipo de dato
    - 2.2. Clasificación de las estructuras de datos
    - 2.3. Características de las estructuras estáticas
- 3\. Arrays: vectores y matrices
    - 3.1. Vectores (una dimensión)
    - 3.2. Matrices (dos o más dimensiones)
- 4\. Registros
    - 4.1. Concepto y declaración
    - 4.2. Los registros en los lenguajes actuales
    - 4.3. Arrays de registros
- 5\. Cadenas de caracteres y conjuntos
    - 5.1. Cadenas
    - 5.2. Conjuntos y enumerados
- 6\. Operaciones básicas: recorrido, búsqueda y ordenación
    - 6.1. Operaciones y coste
    - 6.2. Limitaciones de las estructuras estáticas
- 7\. Aplicación en el aula
    - 7.1. Marco normativo y módulos
    - 7.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 7.3. Evaluación e inclusión
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Pero un dato suelto sirve de poco: hay que organizarlo para poder guardarlo, recorrerlo y encontrarlo rápido. Wirth lo resumió en el título de su libro: *algoritmos + estructuras de datos = programas*.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el aula de programación, ese 8 no viaja solo: se guarda junto a las otras notas de la alumna en un vector, junto a su nombre y su NIA en un registro, y las notas de toda la clase forman una matriz estudiantes × módulos.

Para ello, el tema se estructura en los siguientes apartados: los conceptos de dato, tipo y estructura de datos; los arrays; los registros; las cadenas y los conjuntos; las operaciones básicas sobre estas estructuras; y, por último, su aplicación en el aula.

## 2. Datos, tipos y estructuras de datos

### 2.1. Dato y tipo de dato

Un **dato** es la representación de un hecho, y su **tipo** determina qué valores puede tomar, cuánta memoria ocupa y qué operaciones admite.

- **Tipos simples o primitivos**: entero (`int`, `long`), real (`float`, `double`), carácter (`char`), lógico (`boolean`). Su representación interna (complemento a dos, IEEE 754, Unicode) se estudia en el tema 1.
- **Tipos estructurados**: agrupan varios datos bajo un mismo nombre. Son las **estructuras de datos**.
- **Tipo abstracto de datos (TAD)**: un conjunto de valores y de operaciones definido por lo que hace, no por cómo se implementa.

### 2.2. Clasificación de las estructuras de datos

Clasificación de las estructuras de datos:

| Criterio | Tipos |
| --- | --- |
| Tamaño en memoria | **Estáticas** (tamaño fijo, decidido al compilar o al crearlas) y **dinámicas** (crecen y decrecen al ejecutar, tema 12) |
| Organización | **Lineales** (array, lista, pila, cola) y **no lineales** (árbol, grafo) |
| Tipo de elementos | **Homogéneas** (array) y **heterogéneas** (registro) |
| Ubicación | **Internas** (memoria principal) y **externas** (ficheros, bases de datos) |

### 2.3. Características de las estructuras estáticas

Las **estructuras estáticas** reservan un espacio fijo, normalmente **contiguo** en memoria. Su ventaja es el acceso directo y rápido; su inconveniente, que no pueden crecer y pueden desperdiciar espacio.

## 3. Arrays: vectores y matrices

Un **array** es una colección de un número fijo de elementos **del mismo tipo**, almacenados de forma contigua y accesibles mediante un **índice**.

### 3.1. Vectores (una dimensión)

```java
double[] notasLucia = new double[6];   // 6 módulos de 1.º DAM
notasLucia[0] = 8;                     // primer módulo
```

En Python, el equivalente habitual es la lista (`notas = [8, 7, 9, 6, 8, 7]`), que en realidad es dinámica; para cálculo numérico se usan los arrays de NumPy, de tamaño fijo y tipo único.

- En Java y C los índices empiezan en 0.
- El acceso a cualquier posición es directo, de coste O(1): dirección = dirección base + índice × tamaño del elemento.
- Acceder fuera de los límites provoca un error (`ArrayIndexOutOfBoundsException`).

### 3.2. Matrices (dos o más dimensiones)

```java
double[][] notasGrupo = new double[30][6];   // 30 estudiantes × 6 módulos
notasGrupo[12][0] = 8;                       // la alumna, Programación
```

- En memoria se guardan **por filas** (C, Java) o **por columnas** (Fortran).
- En Java una matriz es un array de arrays, y las filas pueden tener longitudes distintas (*arrays irregulares*).
- Usos: tablas, tableros, imágenes (píxeles), matrices matemáticas.

## 4. Registros

### 4.1. Concepto y declaración

Un **registro** agrupa datos **de distinto tipo** relacionados con una misma entidad. Cada componente se llama **campo**.

```
registro Alumno
    nia: entero
    nombre: cadena
    notas: vector[6] de real
fin registro
```

### 4.2. Los registros en los lenguajes actuales

- En C es `struct`; en Pascal, `record`; en Java se usan clases y, desde Java 16, los `record`:

```java
record Alumno(int nia, String nombre, double[] notas) { }
```

En Python se usan las *dataclasses*:

```python
from dataclasses import dataclass

@dataclass
class Alumno:
    nia: int
    nombre: str
    notas: list[float]
```

### 4.3. Arrays de registros

- Un **array de registros** representa una tabla: una fila por alumno y una columna por campo. Es la idea que, guardada en disco, da lugar a los ficheros de registros y a las tablas de una base de datos.

## 5. Cadenas de caracteres y conjuntos

### 5.1. Cadenas

Una **cadena** es una secuencia de caracteres. Puede implementarse:

- Como **array de caracteres con terminador** `'\0'` (C).
- Como **objeto inmutable** (`String` en Java y Python). Para modificarlas a menudo se usan `StringBuilder` o similares.

Operaciones habituales: longitud, concatenación, extracción de subcadenas, búsqueda, comparación y conversión a número. La codificación (ASCII, UTF-8, UTF-16) determina cuánto ocupa cada carácter.

### 5.2. Conjuntos y enumerados

- **Enumerado**: tipo con una lista cerrada de valores (`enum Evaluacion {PRIMERA, SEGUNDA, FINAL}`).
- **Conjunto**: colección sin orden ni repetidos, con operaciones de unión, intersección y pertenencia. En Pascal es un tipo estático (`set of`); en Java, `EnumSet` o `HashSet`.

## 6. Operaciones básicas: recorrido, búsqueda y ordenación

### 6.1. Operaciones y coste

| Operación | Algoritmos | Coste |
| --- | --- | --- |
| Recorrido | Bucle `for` sobre todos los elementos | O(n) |
| Búsqueda secuencial | Comparar uno a uno | O(n) |
| Búsqueda binaria | Partir a la mitad un array **ordenado** | O(log n) |
| Ordenación simple | Burbuja, selección, inserción | O(n²) |
| Ordenación avanzada | *Quicksort*, *mergesort* | O(n log n) |
| Inserción o borrado | Desplazar los elementos posteriores | O(n) |

### 6.2. Limitaciones de las estructuras estáticas

La inserción y el borrado son lentos en un array porque hay que desplazar elementos, y el tamaño fijo limita el crecimiento. Estas dos limitaciones justifican las estructuras dinámicas del tema 12. El diseño y la eficiencia de estos algoritmos se estudian en el tema 23.

En la aplicación de notas: ordenar al alumnado por nota media y buscar a la alumna por su NIA con búsqueda binaria.

## 7. Aplicación en el aula

### 7.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW, en los resultados de aprendizaje sobre el uso de estructuras de datos (arrays, matrices, cadenas) y la aplicación de algoritmos de búsqueda y ordenación.

### 7.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Estructuras estáticas.*

- **Reto**: guardar las notas de un grupo en una matriz y los datos de cada alumno en un `record`, y obtener un listado ordenado con la media de cada alumno y de cada módulo.
- **Desarrollo**: primero un vector con las notas de una alumna; después la matriz del grupo; luego el array de registros; por último, búsqueda por NIA y ordenación por media comparando burbuja y `Arrays.sort`.
- **Producto final**: el programa y una tabla con los tiempos de ordenación para 30, 1.000 y 100.000 registros ficticios.

### 7.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre elección de la estructura, recorridos correctos, búsqueda y ordenación; autoevaluación con lista de cotejo.
- **Inclusión educativa**: plantillas con la declaración de las estructuras; ampliación con arrays irregulares o con un enumerado de evaluaciones. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 8. Conclusión

Como hemos visto, las estructuras estáticas (arrays, registros y cadenas) organizan los datos en un espacio fijo y contiguo, con acceso directo y rápido, a costa de no poder crecer. Este tema no puede entenderse de forma aislada: la nota de la alumna se representa en binario (tema 1), se guarda en vectores y registros que recorren los algoritmos (tema 23) y las estructuras de control (tema 25), y cuando la clase crece y cambia, pasa a las estructuras dinámicas (tema 12) y a los objetos (tema 27). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en el módulo de Programación de DAM y DAW, porque elegir bien la estructura de datos es la mitad de un buen programa. Como reflexión personal, entender cómo se guarda un dato en memoria ayuda al alumnado a usar después con criterio las colecciones y las herramientas de inteligencia artificial que generan código.

## 9. Bibliografía, webgrafía y normativa

- Wirth, N. *Algoritmos + estructuras de datos = programas*. Ediciones del Castillo.
- Joyanes Aguilar, L.; Zahonero, I. *Estructuras de datos en Java*. McGraw-Hill.
- Cormen, T. H. y otros. *Introduction to Algorithms*. MIT Press.
- Documentación oficial de Python (docs.python.org).
- Documentación oficial de Java (Oracle): arrays, `String`, `record` y `enum`.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; algoritmos + estructuras = programas · E: el 8 en un vector, en un registro y en la matriz del grupo · S: T-A-R-C.
2. **Tipos**: simples y estructurados · TAD · estáticas/dinámicas, lineales/no lineales, homogéneas/heterogéneas, internas/externas · estático = fijo y contiguo.
3. **Arrays**: mismo tipo, índice desde 0, acceso O(1), fuera de límites = error · matrices por filas, arrays de arrays, irregulares.
4. **Registros**: distinto tipo, campos · struct, record (Java 16) · array de registros = tabla.
5. **Cadenas**: terminador `\0` o String inmutable · operaciones · codificación · enumerados y conjuntos.
6. **Operaciones**: recorrido O(n), secuencial O(n), binaria O(log n), burbuja O(n²), quicksort O(n log n) · insertar y borrar = desplazar → tema 12.
7. **Aula**: 0485 · matriz de notas + record + ordenar y buscar + tabla de tiempos.
8. **FIN** · F: fijo, contiguo, rápido, no crece · I: 1 → 23/25 → 12 → 27 · N: elegir bien la estructura.
