# Tema 24. Lenguajes de programación. Tipos. Características

**Parada 3 · Aula de programación** · Sigla del índice: **E-C-T-T** («En Clase Todo Tranquilo»): Evolución, Características, Tipos, Traducción.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-24.pdf)

## Índice

- 1\. Introducción
- 2\. Concepto y evolución de los lenguajes de programación
    - 2.1. Concepto: léxico, sintaxis y semántica
    - 2.2. Generaciones de lenguajes
    - 2.3. Hitos de la evolución
- 3\. Características de un lenguaje
    - 3.1. Criterios generales
    - 3.2. Sistema de tipos
    - 3.3. Gestión de memoria y otros rasgos
- 4\. Tipos de lenguajes
    - 4.1. Según su nivel de abstracción
    - 4.2. Según su paradigma
    - 4.3. Según su propósito
    - 4.4. Según su forma de ejecución
    - 4.5. Lenguajes modernos
- 5\. Traducción y ejecución
    - 5.1. Compilación, interpretación y máquina virtual
    - 5.2. Fases de la traducción
- 6\. Aplicación en el aula
    - 6.1. Marco normativo y módulos
    - 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 6.3. Evaluación e inclusión
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Para que un ordenador haga algo con esos datos hay que decírselo en un idioma que entienda: un lenguaje de programación. Hoy conviven cientos de ellos, y elegir el adecuado es una de las primeras decisiones de cualquier proyecto.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En este tema seguimos en el aula de programación: el algoritmo que valida el 8 (tema 23) tiene que escribirse en un lenguaje. La aplicación de notas usa Java en el servidor, JavaScript en el navegador y SQL para hablar con la base de datos. ¿Por qué tantos lenguajes y en qué se diferencian?

Para ello, el tema se estructura en los siguientes apartados: el concepto y la evolución de los lenguajes; sus características; su clasificación; los procesos de traducción y ejecución; y, por último, su aplicación en el aula.

## 2. Concepto y evolución de los lenguajes de programación

### 2.1. Concepto: léxico, sintaxis y semántica

Un **lenguaje de programación** es un lenguaje formal, con un conjunto de símbolos y reglas, que permite expresar algoritmos de forma que una máquina pueda ejecutarlos. Se define por su:

- **Léxico**: los símbolos válidos (palabras reservadas, identificadores, operadores, literales).
- **Sintaxis**: las reglas para combinar esos símbolos, normalmente descritas con notación BNF.
- **Semántica**: el significado de cada construcción.

### 2.2. Generaciones de lenguajes

La evolución suele contarse por **generaciones**:

| Generación | Época | Ejemplo | Idea clave |
| --- | --- | --- | --- |
| 1.ª Lenguaje máquina | 1940s | Binario | Instrucciones en ceros y unos, dependientes del procesador |
| 2.ª Ensamblador | 1950s | ASM | Nombres simbólicos (MOV, ADD) en lugar de binario |
| 3.ª Alto nivel | 1957 en adelante | Fortran, COBOL, C, Java, Python | Independientes de la máquina y cercanos al lenguaje humano |
| 4.ª Muy alto nivel | 1970s–80s | SQL, generadores de informes | Se dice qué se quiere, no cómo |
| 5.ª Lógicos e IA | 1980s | Prolog | Se describen hechos y reglas |

### 2.3. Hitos de la evolución

Algunos hitos: Fortran (1957, cálculo científico), COBOL (1959, gestión), C (1972, sistemas), C++ (1985), Java (1995, «escribe una vez, ejecuta en cualquier lugar»), JavaScript (1995, web), Python (1991, hoy dominante en ciencia de datos e IA), y lenguajes recientes como Kotlin, Go o Rust, centrados en seguridad y concurrencia.

## 3. Características de un lenguaje

### 3.1. Criterios generales

Para comparar lenguajes se usan estos criterios:

- **Legibilidad y facilidad de escritura**: Python frente a C++.
- **Fiabilidad**: comprobación de tipos y manejo de excepciones.
- **Portabilidad**: capacidad de ejecutarse en distintas plataformas (la JVM de Java).
- **Eficiencia**: velocidad y consumo de memoria del programa resultante (C, Rust).
### 3.2. Sistema de tipos

- **Sistema de tipos**:
    - *Estático* (se comprueba al compilar: Java, C) o *dinámico* (al ejecutar: Python, JavaScript).
    - *Fuerte* (no mezcla tipos sin conversión explícita: Python) o *débil* (conversiones implícitas: JavaScript, donde `"8" + 1` da `"81"`).
### 3.3. Gestión de memoria y otros rasgos

- **Gestión de memoria**: manual (C) o automática con recolector de basura (Java, Python).
- **Soporte de concurrencia**, bibliotecas disponibles y comunidad.

En el ejemplo de la nota, un tipado débil podría guardar «81» en lugar de 9: por eso la validación del tema 23 es tan importante.

## 4. Tipos de lenguajes

### 4.1. Según su nivel de abstracción

- **Bajo nivel**: máquina y ensamblador; máximo control y eficiencia, dependientes del hardware (tema 33).
- **Alto nivel**: independientes de la máquina; la mayoría de los actuales.
- Algunos autores hablan de **nivel medio** para C, que combina alto nivel con acceso directo a memoria.

### 4.2. Según su paradigma

| Paradigma | Idea | Lenguajes |
| --- | --- | --- |
| Imperativo / estructurado | Secuencia de órdenes que cambian el estado | C, Pascal (tema 25) |
| Orientado a objetos | Objetos con atributos y métodos; herencia, polimorfismo | Java, C#, C++ (tema 27) |
| Funcional | Funciones matemáticas sin efectos secundarios | Haskell, Lisp; rasgos funcionales en Java 8+, JavaScript |
| Lógico | Hechos y reglas; el motor deduce | Prolog |
| Declarativo de consulta | Se dice qué datos se quieren | SQL |
| Orientado a eventos | El programa reacciona a eventos | JavaScript en el navegador |

Los lenguajes modernos son **multiparadigma**: Python, JavaScript o Kotlin combinan imperativo, orientado a objetos y funcional.

### 4.3. Según su propósito

- **De propósito general**: Java, Python, C#.
- **De dominio específico**: SQL (datos), HTML y CSS (marcado y estilo, que no son lenguajes de programación propiamente), R (estadística).
- **De guion (*scripting*)**: Bash, PowerShell, para automatizar tareas del sistema (tema 20).

### 4.4. Según su forma de ejecución

Compilados, interpretados o híbridos (siguiente apartado).

### 4.5. Lenguajes modernos

- **Python**: interpretado, multiparadigma y de sintaxis muy legible; domina la ciencia de datos y la inteligencia artificial y es hoy uno de los más usados (índice TIOBE).
- **Kotlin**: moderno y conciso, compatible con Java en la JVM; lenguaje recomendado por Google para Android desde 2019.
- **Rust**: compilado y tan eficiente como C, pero con seguridad de memoria garantizada por el compilador (sistema de propiedad), sin recolector de basura.
- **Go** (concurrencia en servidores y la nube) y **TypeScript** (JavaScript con tipos estáticos).

## 5. Traducción y ejecución

El ordenador solo entiende lenguaje máquina, así que el código fuente debe traducirse:

### 5.1. Compilación, interpretación y máquina virtual

- **Compilación**: un compilador traduce todo el programa a código objeto antes de ejecutarlo; el enlazador lo une con las bibliotecas y genera un ejecutable. Ejecución rápida; hay que recompilar para cada plataforma. Ejemplo: C, Go, Rust.
- **Interpretación**: un intérprete traduce y ejecuta instrucción a instrucción. Más flexible y portable, pero más lento. Ejemplo: Python, Bash.
- **Híbrido con máquina virtual**: se compila a un código intermedio (*bytecode*) que ejecuta una máquina virtual, a menudo con compilación justo a tiempo (JIT). Ejemplo: Java (JVM), C# (.NET CLR).

### 5.2. Fases de la traducción

Las fases de un compilador son: análisis léxico, sintáctico y semántico, generación de código intermedio, optimización y generación de código final. Las herramientas que acompañan a la traducción (depuradores, IDE) se estudian en el tema 29.

En la aplicación de notas: el código Java del servidor se compila a bytecode y lo ejecuta la JVM; el JavaScript lo interpreta (y compila con JIT) el navegador del móvil de la familia.

## 6. Aplicación en el aula

### 6.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW, al reconocer la estructura de un programa y los entornos de desarrollo, y en **0487 Entornos de Desarrollo**, que trata la compilación y ejecución.

### 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Elección de lenguajes.*

- **Reto**: cada equipo programa el mismo algoritmo de validación de notas en tres lenguajes (Java, Python y JavaScript) y presenta una recomendación razonada de qué lenguaje usar en cada parte de la aplicación.
- **Desarrollo**: comparan sintaxis, tipado, forma de ejecución y rendimiento, y provocan errores de tipos a propósito (`"8" + 1`).
- **Producto final**: una tabla comparativa y una breve presentación ante el «cliente» (el resto de la clase).

### 6.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre corrección del código, rigor de la comparación y defensa oral; coevaluación.
- **Inclusión educativa**: plantillas de código de partida; ampliación con un cuarto lenguaje (Kotlin o Go). Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 7. Conclusión

Como hemos visto, los lenguajes de programación son el puente entre el algoritmo y la máquina; han evolucionado del binario a lenguajes multiparadigma de alto nivel, y se eligen según sus características, su paradigma y su forma de ejecución. Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí con un algoritmo ya diseñado (tema 23), que se escribe siguiendo la programación estructurada o la orientada a objetos (temas 25 y 27), se traduce con compiladores e intérpretes (tema 29) y continúa su viaje por la red gracias a protocolos que también se programan (tema 66). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Programación y Entornos de Desarrollo de DAM y DAW, porque un buen profesional no conoce un lenguaje: sabe elegir el adecuado. Como reflexión personal, más que enseñar un lenguaje concreto, que puede quedar obsoleto, conviene enseñar a aprender lenguajes nuevos con rapidez y autonomía.

## 8. Bibliografía, webgrafía y normativa

- Sebesta, R. W. *Concepts of Programming Languages*. Pearson.
- Joyanes Aguilar, L. *Fundamentos de programación*. McGraw-Hill.
- Aho, A. V.; Lam, M. S.; Sethi, R.; Ullman, J. D. *Compiladores: principios, técnicas y herramientas*. Pearson.
- Índice TIOBE y encuesta anual de Stack Overflow, para la popularidad actual de los lenguajes.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023, que la desarrolla.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023, que los actualiza; currículos de la Comunitat Valenciana para estos ciclos.

## Esquema para memorizar

1. **IES** · I: datos = activo; hablar con el ordenador · E: el algoritmo del 8 se escribe en Java, JavaScript y SQL · S: E-C-T-T.
2. **Evolución**: léxico, sintaxis (BNF), semántica · 5 generaciones: máquina, ensamblador, alto nivel, 4GL (SQL), lógicos (Prolog) · hitos: Fortran 57, COBOL 59, C 72, Java y JS 95, Python 91.
3. **Características**: legibilidad, fiabilidad, portabilidad, eficiencia · tipos estático/dinámico, fuerte/débil (`"8"+1`) · memoria manual/recolector.
4. **Tipos**: nivel (bajo, alto, medio) · paradigma (imperativo, OO, funcional, lógico, declarativo, eventos; multiparadigma) · propósito (general, específico, scripting).
5. **Traducción**: compilado (C) · interpretado (Python) · híbrido bytecode + VM + JIT (Java) · fases del compilador.
6. **Aula**: 0485 Programación y 0487 Entornos · mismo algoritmo en tres lenguajes · recomendación al cliente.
7. **FIN** · F: puente algoritmo-máquina · I: 23 → 25/27 → 29 → 66 · N: saber elegir el lenguaje.
