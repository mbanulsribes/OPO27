# Tema 25. Programación estructurada. Estructuras básicas. Funciones y procedimientos

**Parada 3 · Aula de programación** · Sigla del índice: **S-S-I-F** («Sin Saber Inglés Funciona»): Secuencia, Selección, Iteración, Funciones.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-25.pdf)

## Índice

- 1\. Introducción
- 2\. Origen y principios de la programación estructurada
    - 2.1. Origen: la crisis del software
    - 2.2. Principios
- 3\. Estructuras básicas de control
    - 3.1. Secuencia
    - 3.2. Selección (alternativa)
    - 3.3. Iteración (repetitiva)
- 4\. Funciones y procedimientos
    - 4.1. Funciones y procedimientos
    - 4.2. Parámetros, paso de argumentos y ámbito
- 5\. Ventajas, limitaciones y situación actual
    - 5.1. Ventajas
    - 5.2. Limitaciones
    - 5.3. Situación actual
- 6\. Aplicación en el aula
    - 6.1. Marco normativo y módulos
    - 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 6.3. Evaluación e inclusión
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. El software que maneja esos datos tiene que ser fiable y fácil de mantener, y eso empieza por cómo se organiza el código. La programación estructurada fue la primera gran respuesta a ese problema y sigue siendo la base de todo lo que se programa hoy.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Seguimos en el aula de programación: el algoritmo que valida el 8 (tema 23) ya tiene lenguaje (tema 24) y ahora hay que escribirlo con orden. Comprobar que la nota está entre 0 y 10 es una selección; recorrer todas las notas de la clase es una iteración; calcular la media es una función.

Para ello, el tema se estructura en los siguientes apartados: el origen y los principios de la programación estructurada; las estructuras básicas de control; las funciones y procedimientos; sus ventajas y su situación actual; y, por último, su aplicación en el aula.

## 2. Origen y principios de la programación estructurada

### 2.1. Origen: la crisis del software

En los años sesenta los programas se escribían con saltos incondicionales (`GOTO`), lo que producía un código enmarañado, difícil de leer y de corregir: el llamado **código espagueti**. Es la época de la «crisis del software».

- **Teorema de la estructura (Böhm y Jacopini, 1966)**: todo programa propio, con una sola entrada y una sola salida, puede escribirse usando solo tres estructuras de control: **secuencia, selección e iteración**.
- **Dijkstra (1968)**, en su carta *Go To Statement Considered Harmful*, defendió eliminar el `GOTO`.
- **Wirth** creó Pascal (1970) como lenguaje para enseñar estos principios.

### 2.2. Principios

Principios:

1. Uso exclusivo de las tres estructuras básicas, que pueden anidarse.
2. Cada bloque tiene **una única entrada y una única salida**.
3. **Diseño descendente** (*top-down*): el problema se divide en subproblemas cada vez más sencillos, que se resuelven con subprogramas (refinamiento sucesivo).
4. Uso de **recursos abstractos**: se razona primero con acciones de alto nivel y se concretan después.

## 3. Estructuras básicas de control

### 3.1. Secuencia

Las instrucciones se ejecutan una detrás de otra, en el orden en que están escritas.

```
leer nota
guardar nota
mostrar "Nota guardada"
```

### 3.2. Selección (alternativa)

Se elige qué instrucciones ejecutar según una condición.

| Tipo | Uso | Java |
| --- | --- | --- |
| Simple | Si se cumple, se hace algo | `if (c) {...}` |
| Doble | Una acción u otra | `if (c) {...} else {...}` |
| Múltiple | Varias opciones según un valor | `switch (x) {...}` |

```java
if (nota < 0 || nota > 10) {
    System.out.println("Nota no válida");
} else if (nota >= 5) {
    System.out.println("Aprobado");
} else {
    System.out.println("Suspenso");
}
```

En Python, los bloques se marcan con la sangría:

```python
if nota < 0 or nota > 10:
    print("Nota no válida")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")
```

### 3.3. Iteración (repetitiva)

Un bloque se repite mientras se cumpla una condición.

| Tipo | Comprobación | Se ejecuta | Java |
| --- | --- | --- | --- |
| Mientras | Antes | 0 o más veces | `while` |
| Hasta / hacer-mientras | Después | 1 o más veces | `do ... while` |
| Para (contador) | Número de veces conocido | n veces | `for`, y `for-each` para colecciones |

```java
double suma = 0;
for (double n : notas) {
    suma += n;
}
double media = suma / notas.length;
```

```python
media = sum(notas) / len(notas)   # o con un bucle: for n in notas: suma += n
```

Conceptos asociados: **contador**, **acumulador**, **centinela** (valor que marca el final, por ejemplo −1), e **interruptor** o bandera. Deben evitarse los bucles infinitos y, en la medida de lo posible, las salidas forzadas (`break`) que rompen la regla de una única salida.

## 4. Funciones y procedimientos

### 4.1. Funciones y procedimientos

Un **subprograma** es un bloque de código con nombre que resuelve una parte del problema y puede llamarse desde otros puntos del programa. Es la herramienta del diseño descendente.

| | Función | Procedimiento |
| --- | --- | --- |
| Devuelve | Un valor | Nada (realiza acciones) |
| Uso | Dentro de una expresión | Como instrucción |
| Java | Método con tipo de retorno | Método `void` |

```java
static double media(double[] notas) {      // función
    double suma = 0;
    for (double n : notas) suma += n;
    return suma / notas.length;
}

static void mostrarBoletin(String alumna, double nota) {   // procedimiento
    System.out.println(alumna + ": " + nota);
}
```

```python
def media(notas: list[float]) -> float:   # función
    return sum(notas) / len(notas)
```

### 4.2. Parámetros, paso de argumentos y ámbito

Elementos clave:

- **Parámetros formales** (en la definición) y **argumentos** o parámetros reales (en la llamada).
- **Paso por valor**: el subprograma recibe una copia y no modifica la variable original. **Paso por referencia**: recibe la dirección y puede modificarla. En Java todo se pasa por valor, pero en los objetos y arrays se copia la referencia, así que su contenido sí puede cambiar.
- **Ámbito**: variables **locales** (solo existen dentro del subprograma) y **globales** (accesibles desde todo el programa; conviene evitarlas por sus efectos laterales).
- **Pila de llamadas**: cada llamada guarda sus variables locales y su dirección de retorno en la pila (base de la recursividad, tema 26).

## 5. Ventajas, limitaciones y situación actual

### 5.1. Ventajas

**Ventajas**: programas más legibles, fáciles de probar (tema 30) y de mantener; reparto del trabajo en equipo; reutilización de subprogramas.

### 5.2. Limitaciones

**Limitaciones**: en programas muy grandes, los datos y las funciones quedan separados y cuesta controlar quién modifica cada dato. De ahí nacen la programación modular (tema 26) y la orientada a objetos (tema 27).

### 5.3. Situación actual

**Hoy**: las estructuras de control siguen dentro de cada método de Java, Python o JavaScript. Toda la programación actual es estructurada «por dentro».

## 6. Aplicación en el aula

### 6.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW, en los resultados de aprendizaje relativos a la estructura de un programa, el uso de estructuras de control y la programación con subprogramas.

### 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Versión de consola.*

- **Reto**: programar en Java un menú que permita introducir las notas de un grupo, validarlas, calcular media, máxima y mínima y mostrar el número de aprobados.
- **Desarrollo**: primero, diseño descendente en papel; después, cada opción del menú como un subprograma; por último, pruebas con notas límite (0, 5, 10, −1, 11).
- **Producto final**: el programa funcionando y su diagrama de estructura.

### 6.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre uso correcto de las estructuras, división en funciones, nombres significativos y pruebas; autoevaluación con lista de cotejo.
- **Inclusión educativa**: esqueleto del programa con huecos; ampliación con estadísticas por evaluación. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 7. Conclusión

Como hemos visto, la programación estructurada demuestra que cualquier programa puede construirse con secuencia, selección e iteración, organizado en funciones y procedimientos mediante diseño descendente. Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí con un algoritmo (tema 23) y un lenguaje (tema 24); se organiza en módulos y librerías (tema 26), se encapsula en objetos (tema 27), se apoya en estructuras de datos (temas 11 y 12) y se prueba antes de viajar por la red (tema 30). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en el módulo de Programación de DAM y DAW, porque es la primera forma de pensar como profesionales del desarrollo. Como reflexión personal, las tres estructuras básicas son el mejor punto de partida para cualquier persona que empieza a programar, porque le dan seguridad antes de abordar paradigmas más complejos.

## 8. Bibliografía, webgrafía y normativa

- Böhm, C.; Jacopini, G. (1966). «Flow diagrams, Turing machines and languages with only two formation rules». *Communications of the ACM*.
- Dijkstra, E. W. (1968). «Go To Statement Considered Harmful». *Communications of the ACM*.
- Wirth, N. *Algoritmos + estructuras de datos = programas*. Ediciones del Castillo.
- Joyanes Aguilar, L. *Fundamentos de programación*. McGraw-Hill.
- Documentación oficial de Python (docs.python.org).
- Documentación oficial de Java (Oracle): *The Java Tutorials*, sección de control de flujo.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; código fiable y mantenible · E: validar el 8 = selección, recorrer notas = iteración, media = función · S: S-S-I-F.
2. **Origen**: código espagueti y GOTO · Böhm-Jacopini 1966 (tres estructuras) · Dijkstra 1968 · Wirth y Pascal · principios: tres estructuras, una entrada y una salida, top-down, recursos abstractos.
3. **Estructuras**: secuencia · selección simple, doble, múltiple · iteración while (0+), do-while (1+), for · contador, acumulador, centinela, bandera.
4. **Subprogramas**: función devuelve valor / procedimiento no · parámetros formales y reales · valor y referencia (Java: copia de la referencia) · ámbito local y global · pila de llamadas.
5. **Balance**: legible, probable, mantenible · límite en programas grandes → modular y POO · hoy, estructurada por dentro.
6. **Aula**: 0485 Programación · menú de notas por consola con subprogramas y pruebas límite.
7. **FIN** · F: tres estructuras + subprogramas · I: 23 → 24 → 26 → 27 → 11/12 → 30 · N: pensar como programadores.
