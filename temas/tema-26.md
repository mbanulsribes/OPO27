# Tema 26. Programación modular. Diseño de funciones. Recursividad. Librerías

**Parada 3 · Aula de programación** · Sigla del índice: **M-D-R-L** («Mi Diario Recuerda Lucía»): Módulos, Diseño de funciones, Recursividad, Librerías.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-26.pdf)

## Índice

- 1\. Introducción
    - 1.1. Importancia del tema
    - 1.2. El viaje del dato
    - 1.3. Secciones del tema
- 2\. Programación modular: concepto y criterios
    - 2.1. Concepto de módulo
    - 2.2. Criterios de calidad: cohesión y acoplamiento
    - 2.3. Los módulos en los lenguajes actuales
- 3\. Diseño de funciones
    - 3.1. Reglas de diseño
    - 3.2. Sobrecarga y parámetros variables
- 4\. Recursividad
    - 4.1. Concepto: caso base y caso recursivo
    - 4.2. Recursividad y pila de llamadas
    - 4.3. Tipos de recursividad
    - 4.4. Recursividad frente a iteración
    - 4.5. Aplicaciones
- 5\. Librerías
    - 5.1. Concepto y tipos de librerías
    - 5.2. Librerías, frameworks y API
    - 5.3. Buenas prácticas
- 6\. Aplicación en el aula
    - 6.1. Marco normativo y módulos
    - 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 6.3. Evaluación e inclusión
- 7\. Conclusión
    - 7.1. Fundamental: síntesis
    - 7.2. Interrelación con otros temas
    - 7.3. Nuestro alumnado
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

### 1.1. Importancia del tema

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Las aplicaciones que gestionan esos datos tienen miles de líneas y las desarrollan equipos enteros. Nadie puede tener todo el programa en la cabeza, así que hay que dividirlo en piezas independientes: módulos.

### 1.2. El viaje del dato

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Seguimos en el aula de programación. Con la programación estructurada (tema 25) ya sabemos validar el 8 y calcular la media; ahora la aplicación crece y se reparte en módulos: uno para las notas, otro para los informes y otro para las notificaciones, que además usan librerías ya hechas para generar el PDF del boletín o enviar el aviso al móvil.

### 1.3. Secciones del tema

Para ello, el tema se estructura en los siguientes apartados: el concepto y los criterios de la programación modular; el diseño de funciones; la recursividad; las librerías; y, por último, su aplicación en el aula.

## 2. Programación modular: concepto y criterios

### 2.1. Concepto de módulo

La **programación modular** divide un programa en **módulos**: unidades con una función concreta, que se pueden diseñar, programar, probar y mantener por separado, y que se comunican mediante una **interfaz** bien definida. Es la evolución natural del diseño descendente.

Cada módulo tiene:

- **Interfaz**: lo que ofrece al exterior (qué hace y cómo se le llama).
- **Implementación**: cómo lo hace, oculta al resto (**ocultación de información**, Parnas, 1972).

### 2.2. Criterios de calidad: cohesión y acoplamiento

Criterios de calidad:

| Criterio | Qué significa | Objetivo |
| --- | --- | --- |
| **Cohesión** | Grado en que los elementos de un módulo se dedican a una misma tarea | **Alta** (cohesión funcional) |
| **Acoplamiento** | Grado de dependencia entre módulos | **Bajo** (acoplamiento de datos, solo por parámetros) |
| Tamaño | Lo bastante pequeño para entenderlo entero | Una responsabilidad por módulo |
| Reutilización | Que sirva en otros programas | Interfaces genéricas |

Ventajas: trabajo en equipo en paralelo, pruebas unitarias de cada módulo (tema 30), mantenimiento localizado y reutilización.

### 2.3. Los módulos en los lenguajes actuales

En los lenguajes actuales el módulo toma forma de **paquete** y **clase** en Java (y desde Java 9, el **sistema de módulos** con `module-info.java`), de **módulo** y **paquete** en Python o de **módulos ES** (`import`/`export`) en JavaScript.

## 3. Diseño de funciones

### 3.1. Reglas de diseño

Una buena función (tema 25) en un programa modular cumple estas reglas:

1. **Hace una sola cosa** y su nombre lo dice (`calcularMedia`, `validarNota`).
2. **Pocos parámetros** y sin efectos laterales: no modifica variables globales.
3. **Tamaño reducido**: que quepa en una pantalla.
4. **Precondiciones y postcondiciones** claras: qué necesita para funcionar y qué garantiza al terminar (diseño por contrato).
5. **Tratamiento de errores**: devuelve un resultado coherente o lanza una excepción ante datos no válidos.
6. **Documentada**: comentario con su propósito, parámetros y valor devuelto (Javadoc).
7. **Funciones puras** cuando sea posible: mismo resultado para los mismos argumentos.

```java
/**
 * Calcula la media de un conjunto de notas.
 * @param notas notas entre 0 y 10 (no vacío)
 * @return media aritmética
 * @throws IllegalArgumentException si no hay notas
 */
public static double calcularMedia(double[] notas) {
    if (notas.length == 0) throw new IllegalArgumentException("Sin notas");
    double suma = 0;
    for (double n : notas) suma += n;
    return suma / notas.length;
}
```

### 3.2. Sobrecarga y parámetros variables

Otros conceptos: **sobrecarga** (varias funciones con el mismo nombre y distintos parámetros) y **parámetros variables** (`double... notas`).

## 4. Recursividad

### 4.1. Concepto: caso base y caso recursivo

Una función es **recursiva** cuando se llama a sí misma para resolver una versión más pequeña del mismo problema. Necesita:

- **Caso base**: se resuelve sin llamarse de nuevo y detiene la recursión.
- **Caso recursivo**: reduce el problema y se acerca al caso base.

```java
static long factorial(int n) {
    if (n <= 1) return 1;          // caso base
    return n * factorial(n - 1);   // caso recursivo
}
```

### 4.2. Recursividad y pila de llamadas

Cada llamada ocupa un marco en la **pila de llamadas**; si no se alcanza el caso base, se produce un desbordamiento de pila (`StackOverflowError`).

### 4.3. Tipos de recursividad

Tipos: **directa** (se llama a sí misma) e **indirecta** (A llama a B y B a A); **lineal** (una llamada) y **múltiple** (varias, como Fibonacci); **de cola** (la llamada es lo último que se hace; algunos compiladores la optimizan).

### 4.4. Recursividad frente a iteración

| | Recursiva | Iterativa |
| --- | --- | --- |
| Claridad | Mayor en problemas recursivos por naturaleza | Mayor en recorridos simples |
| Memoria | Usa la pila en cada llamada | Constante |
| Rendimiento | Puede repetir cálculos (Fibonacci ingenuo) | Normalmente más eficiente |

### 4.5. Aplicaciones

Aplicaciones: recorrido de árboles y grafos (tema 12), algoritmos *divide y vencerás* como la búsqueda binaria, *quicksort* y *mergesort* (tema 23), *backtracking* y estructuras de carpetas. La **memoización** guarda resultados ya calculados para evitar repetirlos.

En la aplicación de notas: recorrer de forma recursiva el árbol de grupos del instituto (centro → ciclo → curso → grupo) para calcular la media de cada nivel.

## 5. Librerías

### 5.1. Concepto y tipos de librerías

Una **librería** (biblioteca) es un conjunto de módulos ya programados y probados que se pueden reutilizar en otros programas.

- **Estáticas**: se copian en el ejecutable al enlazar (`.lib`, `.a`). Ejecutable independiente pero más grande.
- **Dinámicas**: se cargan al ejecutar y se comparten entre programas (`.dll`, `.so`, `.jar` en Java). Ejecutables más pequeños; dependen de que la librería esté instalada.
- **Estándar del lenguaje**: la API de Java (`java.util`, `java.time`, `java.io`), la biblioteca estándar de Python.
- **De terceros**: se gestionan con **gestores de dependencias** como Maven o Gradle (Java), pip (Python) o npm (JavaScript), que descargan la versión indicada y sus dependencias.

### 5.2. Librerías, frameworks y API

Una **librería** se llama desde nuestro código; un **framework** llama a nuestro código (inversión del control), como Spring o Angular. Una **API** es la interfaz pública que ofrece cualquiera de ellos.

### 5.3. Buenas prácticas

Buenas prácticas: fijar versiones, revisar licencias (GPL, MIT, Apache) y vigilar las vulnerabilidades de las dependencias.

En la aplicación de notas: Apache PDFBox o iText para generar el boletín en PDF, y una librería de notificaciones para avisar al móvil de la familia, todas declaradas en el `pom.xml` de Maven.

## 6. Aplicación en el aula

### 6.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW (programación modular, subprogramas, recursividad y uso de librerías) y en **0487 Entornos de Desarrollo** (gestión de dependencias con Maven o Gradle).

### 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Versión modular.*

- **Reto**: el programa de consola del tema 25 se reorganiza en paquetes (`notas`, `informes`, `util`) y se le añade la generación del boletín en PDF con una librería externa.
- **Desarrollo**: cada pareja se encarga de un módulo con una interfaz acordada en clase; se programa una función recursiva para la media por niveles; se integran los módulos y se gestiona la dependencia con Maven.
- **Producto final**: el proyecto en un repositorio Git con su documentación Javadoc y un boletín en PDF generado.
### 6.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre cohesión y acoplamiento, calidad de las funciones, recursividad correcta e integración; coevaluación entre parejas.
- **Inclusión educativa**: interfaces ya escritas para quien lo necesite; ampliación con memoización o con una segunda librería. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 7. Conclusión

### 7.1. Fundamental: síntesis

Como hemos visto, la programación modular divide el programa en piezas con alta cohesión y bajo acoplamiento, se apoya en funciones bien diseñadas, en la recursividad para los problemas que se definen a sí mismos y en librerías para no reinventar lo que ya existe.

### 7.2. Interrelación con otros temas

Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí desde la programación estructurada (tema 25); los módulos dan paso a las clases y objetos (tema 27), la recursividad recorre las estructuras dinámicas (tema 12), las librerías las gestionan las herramientas de desarrollo (tema 29) y cada módulo se prueba por separado (tema 30) antes de que el boletín viaje por la red.

### 7.3. Nuestro alumnado

Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Programación y Entornos de Desarrollo de DAM y DAW, porque en la empresa nunca programarán solos: trabajarán en módulos de un proyecto común. Como reflexión personal, trabajar por módulos en el aula reproduce la forma real de trabajar de los equipos de desarrollo y fomenta la cooperación y la responsabilidad compartida.

## 8. Bibliografía, webgrafía y normativa

- Parnas, D. L. (1972). «On the Criteria To Be Used in Decomposing Systems into Modules». *Communications of the ACM*.
- Joyanes Aguilar, L. *Fundamentos de programación*. McGraw-Hill.
- Martin, R. C. *Código limpio*. Anaya Multimedia.
- Cormen, T. H. y otros. *Introduction to Algorithms*. MIT Press.
- Documentación oficial de Java (Oracle) y de Apache Maven.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; programas enormes → piezas · E: módulos de notas, informes y avisos + librería del PDF · S: M-D-R-L.
2. **Módulos**: interfaz + implementación oculta (Parnas 1972) · alta cohesión, bajo acoplamiento · paquetes y módulos de Java 9, Python, ES.
3. **Funciones**: una sola cosa, pocos parámetros, sin efectos laterales, pequeñas, contrato, errores, Javadoc, puras · sobrecarga.
4. **Recursividad**: caso base + caso recursivo · pila y StackOverflow · directa/indirecta, lineal/múltiple, de cola · frente a iterativa · árboles, divide y vencerás, memoización.
5. **Librerías**: estáticas y dinámicas · estándar y de terceros · Maven, Gradle, pip, npm · librería frente a framework · versiones, licencias, vulnerabilidades.
6. **Aula**: 0485 y 0487 · reorganizar en paquetes + PDF con librería + media recursiva.
7. **FIN** · F: piezas + funciones + recursividad + librerías · I: 25 → 27 → 12 → 29 → 30 · N: trabajarán en módulos de un proyecto común.
