# Tema 29. Utilidades para el desarrollo y prueba de programas. Compiladores. Intérpretes. Depuradores

**Parada 3 · Aula de programación** · Sigla del índice: **T-E-H-P** («Todo Está Hecho, Probado»): Traductores, Etapas, Herramientas, Prueba y depuración.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-29.pdf)

## Índice

- 1\. Introducción
    - 1.1. Importancia del tema
    - 1.2. El viaje del dato
    - 1.3. Secciones del tema
- 2\. Traductores
    - 2.1. Concepto de traductor
    - 2.2. Tipos de traductores
    - 2.3. Etapas de traducción
        - 2.3.1. Análisis (parte frontal)
        - 2.3.2. Síntesis (parte final)
        - 2.3.3. Tabla de símbolos
    - 2.4. Herramientas de traducción
- 3\. Prueba de programas
    - 3.1. Tipos de pruebas
    - 3.2. Herramientas para pruebas
    - 3.3. Depuradores
- 4\. Aplicación en el aula
    - 4.1. Marco normativo y módulos
    - 4.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 4.3. Evaluación e inclusión
- 5\. Conclusión
    - 5.1. Fundamental: síntesis
    - 5.2. Interrelación con otros temas
    - 5.3. Nuestro alumnado
- 6\. Bibliografía, webgrafía y normativa

## 1. Introducción

### 1.1. Importancia del tema

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Detrás de cada aplicación que los maneja hay un conjunto de herramientas que convierten el código en programas ejecutables y ayudan a encontrar sus errores. Sin ellas, programar a la escala actual sería imposible.

### 1.2. El viaje del dato

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el aula de programación, el código que valida y guarda el 8 está escrito en Java, un lenguaje que el procesador no entiende. El compilador lo traduce, la máquina virtual lo ejecuta y, cuando la media sale mal, el depurador permite detener el programa justo en la línea donde se suma el 8 y ver qué está pasando.

### 1.3. Secciones del tema

Para ello, el tema se estructura en los siguientes apartados: los traductores, sus tipos, etapas y herramientas; la prueba de programas y los depuradores; y, por último, su aplicación en el aula.

## 2. Traductores

### 2.1. Concepto de traductor

Un **traductor** es un programa que recibe un programa escrito en un lenguaje (**lenguaje fuente**) y genera otro equivalente en un lenguaje distinto (**lenguaje objeto**), informando de los errores que encuentra. Es el puente entre los lenguajes de alto nivel (tema 24) y el lenguaje máquina del procesador (tema 33).

### 2.2. Tipos de traductores

| Tipo | Qué hace | Ejemplos |
| --- | --- | --- |
| **Compilador** | Traduce todo el programa de alto nivel a código objeto antes de ejecutarlo; ejecución rápida, hay que recompilar para cada plataforma | `gcc`, `javac`, `rustc` |
| **Intérprete** | Traduce y ejecuta instrucción a instrucción, sin generar un ejecutable; más flexible y lento | CPython, intérprete de PHP |
| **Máquina virtual** | Ejecuta un código intermedio (*bytecode*) independiente de la plataforma, a menudo con compilación JIT | JVM (Java), CLR (.NET) |
| **Preprocesador** | Transforma el código fuente antes de compilar: macros, inclusión de ficheros, compilación condicional | `cpp` de C (`#include`, `#define`) |
| **Intérprete de comandos** | Interpreta órdenes del usuario o guiones para el sistema operativo (tema 20) | Bash, PowerShell |
| **Ensamblador** | Traduce lenguaje ensamblador a código máquina, casi uno a uno | NASM, `as` |
| **Transpilador** | Traduce entre lenguajes de alto nivel | TypeScript → JavaScript, Babel |
| **Enlazador** (*linker*) | Une los módulos objeto y las librerías en un ejecutable; enlace estático o dinámico (tema 26) | `ld` |

Junto al enlazador actúa el **cargador** (*loader*) del sistema operativo, que lleva el ejecutable a memoria para ejecutarlo.

En la aplicación de notas: `javac` compila `Alumno.java` a `Alumno.class` (bytecode), la JVM lo ejecuta con JIT en el servidor, y el TypeScript del frontal se transpila a JavaScript para el navegador.

### 2.3. Etapas de traducción

Un compilador trabaja en dos grandes fases:

#### 2.3.1. Análisis (parte frontal)

1. **Análisis léxico** (*scanner*): divide el código en **componentes léxicos** o *tokens* (palabras reservadas, identificadores, números, operadores) y elimina espacios y comentarios. Se basa en expresiones regulares y autómatas finitos.
2. **Análisis sintáctico** (*parser*): comprueba que los *tokens* siguen la gramática del lenguaje y construye el **árbol sintáctico**. Se basa en gramáticas libres de contexto (notación BNF).
3. **Análisis semántico**: comprueba el significado: tipos compatibles, variables declaradas, número de parámetros. Asignar un texto a una variable `double nota` es un error semántico.

#### 2.3.2. Síntesis (parte final)

4. **Generación de código intermedio**: una representación independiente de la máquina (código de tres direcciones, bytecode).
5. **Optimización**: mejora el código intermedio para que sea más rápido o pequeño (eliminar código muerto, propagar constantes, optimizar bucles).
6. **Generación de código final**: produce el código máquina o ensamblador del procesador destino.

#### 2.3.3. Tabla de símbolos

Estructura de datos (normalmente una tabla hash, tema 12) que usan todas las fases. Guarda cada identificador con su tipo, ámbito y dirección. El **gestor de errores** también acompaña a todas las fases e informa de los errores léxicos, sintácticos y semánticos.

### 2.4. Herramientas de traducción

- **Generadores de analizadores**: Lex/Flex (léxicos), Yacc/Bison y ANTLR (sintácticos).
- **Herramientas de construcción**: Make, Maven, Gradle, que automatizan la compilación, las dependencias y el empaquetado (tema 26).
- **Entornos integrados de desarrollo (IDE)**: IntelliJ IDEA, Eclipse, NetBeans, Visual Studio Code; reúnen editor, compilador, depurador, control de versiones y pruebas.
- **Control de versiones**: Git y plataformas como GitHub o GitLab.
- **Asistentes de código con inteligencia artificial**, cada vez más presentes en los IDE.

## 3. Prueba de programas

### 3.1. Tipos de pruebas

Las técnicas de diseño de casos y la documentación se desarrollan en el tema 30. Aquí interesa su clasificación como base para elegir herramientas:

- Por técnica: **caja blanca** (con el código) y **caja negra** (desde la especificación).
- Por nivel: **unitarias, de integración, de sistema y de aceptación**.
- Por objetivo: funcionales, de rendimiento, de seguridad, de usabilidad y de **regresión**.
- Por ejecución: **estáticas** (sin ejecutar el código) y **dinámicas**.

### 3.2. Herramientas para pruebas

| Finalidad | Herramientas |
| --- | --- |
| Pruebas unitarias | JUnit 5, TestNG (Java), pytest (Python), Jest (JavaScript) |
| Dobles de prueba | Mockito |
| Cobertura | JaCoCo |
| Interfaz y extremo a extremo | Selenium, Playwright |
| Rendimiento y carga | JMeter |
| Análisis estático | SonarQube, Checkstyle, PMD |
| Integración continua | GitHub Actions, Jenkins, GitLab CI |

### 3.3. Depuradores

Un **depurador** (*debugger*) permite ejecutar un programa de forma controlada para localizar la causa de un fallo. Funciones:

- **Puntos de ruptura** (*breakpoints*), también **condicionales** (parar solo si `nota > 10`).
- **Ejecución paso a paso**: entrar en el método (*step into*), pasar por encima (*step over*) y salir (*step out*).
- **Inspección** de variables, expresiones vigiladas (*watches*) y modificación de valores en caliente.
- **Pila de llamadas**: ver qué métodos se han llamado hasta llegar al punto actual.
- **Depuración remota**: conectarse a un programa que se ejecuta en otro equipo o servidor.

Ejemplos: el depurador integrado en IntelliJ, Eclipse o VS Code; `gdb` para C y C++; `jdb` para Java; las herramientas de desarrollo del navegador para JavaScript. Se complementa con los **registros** (*logs*, por ejemplo con Log4j) y los **perfiladores**, que miden tiempo y memoria.

En la aplicación de notas: un punto de ruptura en `calcularMedia()` muestra que la suma usa una variable `int` y pierde los decimales, y por eso la media de la alumna sale 7 en lugar de 7,5.

## 4. Aplicación en el aula

### 4.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0487 Entornos de Desarrollo** de DAM y DAW, en los resultados de aprendizaje sobre el reconocimiento de los elementos y herramientas que intervienen en el desarrollo de un programa, la evaluación de entornos integrados y la verificación del funcionamiento mediante pruebas y depuración, y en **0485 Programación**, que los aplica a diario.

### 4.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Herramientas.*

- **Reto**: el equipo recibe una versión de la aplicación con tres errores escondidos y tiene que encontrarlos y corregirlos usando solo las herramientas del entorno.
- **Desarrollo**: compilar a mano con `javac` y `java` para ver el bytecode; comparar con un lenguaje interpretado; configurar el proyecto en un IDE con Maven; usar el depurador (puntos de ruptura condicionales, paso a paso, inspección) para localizar los errores; escribir una prueba JUnit para cada error corregido.
- **Producto final**: un informe con capturas de la sesión de depuración, las pruebas que demuestran cada corrección y una comparativa de dos IDE.
### 4.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre el uso del depurador, la corrección de los errores, las pruebas añadidas y la comparativa; autoevaluación.
- **Inclusión educativa**: guía paso a paso del depurador para quien lo necesite; ampliación con un analizador léxico sencillo con ANTLR o con integración continua en GitHub Actions. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 5. Conclusión

### 5.1. Fundamental: síntesis

Como hemos visto, los traductores (compiladores, intérpretes, máquinas virtuales y el resto) convierten el código en programas ejecutables siguiendo unas fases de análisis y síntesis, y las herramientas de prueba y los depuradores permiten encontrar y corregir sus errores.

### 5.2. Interrelación con otros temas

Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí escrita en un lenguaje (tema 24), organizada en estructuras, módulos y clases (temas 11, 12, 25 a 27); se traduce al lenguaje máquina del procesador (tema 33), se prueba con las técnicas del tema 30 y, una vez libre de errores, viaja por la red hasta el móvil de su familia (tema 66).

### 5.3. Nuestro alumnado

Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Entornos de Desarrollo y Programación de DAM y DAW, porque saber usar bien el IDE y el depurador es lo que distingue a un perfil profesional productivo. Como reflexión personal, enseñar a depurar es enseñar a afrontar un error con método, una competencia útil mucho más allá de la programación.

## 6. Bibliografía, webgrafía y normativa

- Aho, A. V.; Lam, M. S.; Sethi, R.; Ullman, J. D. *Compiladores: principios, técnicas y herramientas*. Pearson.
- Louden, K. C. *Construcción de compiladores: principios y práctica*. Thomson.
- Myers, G. J. *The Art of Software Testing*. Wiley.
- Documentación oficial de Java (Oracle), JUnit 5, Maven e IntelliJ IDEA.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; herramientas que convierten y corrigen · E: javac traduce el 8, la JVM lo ejecuta, el depurador para en la suma · S: T-E-H-P.
2. **Traductores**: fuente → objeto · compilador, intérprete, máquina virtual (JIT), preprocesador, intérprete de comandos, ensamblador, transpilador, enlazador (+ cargador).
3. **Etapas**: análisis léxico (tokens), sintáctico (árbol, BNF), semántico (tipos) · síntesis: intermedio, optimización, código final · tabla de símbolos y gestor de errores.
4. **Herramientas**: Lex/Yacc/ANTLR · Make, Maven, Gradle · IDE · Git · IA.
5. **Pruebas**: blanca/negra, niveles, objetivos, estáticas/dinámicas · JUnit, Mockito, JaCoCo, Selenium, JMeter, SonarQube, CI.
6. **Depuradores**: breakpoints (condicionales), step into/over/out, watches, pila, remota · gdb, jdb, navegador · logs y perfiladores · la media que sale 7.
7. **Aula**: 0487 (+0485) · tres errores escondidos + depurador + JUnit + comparativa de IDE.
8. **FIN** · F: traducir, probar, depurar · I: 24 → 11/12, 25–27 → 33 → 30 → 66 · N: el IDE y el depurador hacen productivo al programador.
