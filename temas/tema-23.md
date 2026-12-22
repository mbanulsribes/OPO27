# Tema 23. Diseño de algoritmos. Técnicas descriptivas

**Parada 3 · Aula de programación** · Sigla del índice: **C-D-T-E** («Cada Día Te Espero»): Concepto, Diseño, Técnicas descriptivas, Eficiencia.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-23.pdf)

## Índice

- 1\. Introducción
    - 1.1. Importancia del tema
    - 1.2. El viaje del dato
    - 1.3. Secciones del tema
- 2\. Concepto de algoritmo y características
    - 2.1. Concepto de algoritmo
    - 2.2. Características
    - 2.3. Algoritmo y programa
- 3\. Diseño de algoritmos: fases y estrategias
    - 3.1. Fases de resolución de un problema
    - 3.2. Estrategias de diseño
- 4\. Técnicas descriptivas
    - 4.1. Lenguaje natural
    - 4.2. Pseudocódigo
    - 4.3. Diagramas de flujo (ordinogramas)
    - 4.4. Diagramas de Nassi-Shneiderman (N-S o de Chapin)
    - 4.5. Tablas de decisión
    - 4.6. Otras técnicas
- 5\. Eficiencia y corrección de los algoritmos
    - 5.1. Corrección
    - 5.2. Eficiencia y complejidad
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

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Detrás de cada aplicación que usamos a diario hay algoritmos que deciden qué hacer con esos datos: desde el buscador que ordena resultados hasta la aplicación que calcula una nota media.

### 1.2. El viaje del dato

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En este tema nos detenemos en el aula de programación, justo antes de escribir una sola línea de código: el momento en que alguien piensa los pasos para comprobar que el 8 es una nota válida, guardarla y recalcular la media de la alumna. Ese conjunto de pasos es un algoritmo.

### 1.3. Secciones del tema

Para ello, el tema se estructura en los siguientes apartados: el concepto de algoritmo y sus características; las fases y estrategias de diseño; las técnicas para describir algoritmos; la eficiencia y corrección; y, por último, su aplicación en el aula.

## 2. Concepto de algoritmo y características

### 2.1. Concepto de algoritmo

Un **algoritmo** es una secuencia finita y ordenada de instrucciones no ambiguas que, a partir de unos datos de entrada, resuelve un problema y produce unos datos de salida. El término procede del matemático persa al-Juarismi (siglo IX), y su formalización moderna se debe a Alan Turing (1936), cuya máquina define qué puede calcularse mediante un algoritmo.

### 2.2. Características

Un algoritmo debe cumplir cinco características (Knuth):

| Característica | Significado | En el ejemplo de la nota |
| --- | --- | --- |
| Finitud | Termina tras un número finito de pasos | La validación acaba siempre con «aceptada» o «rechazada» |
| Precisión | Cada paso está definido sin ambigüedad | «Nota entre 0 y 10, ambos incluidos» y no «una nota razonable» |
| Entrada | Recibe cero o más datos | La nota y el identificador de la alumna |
| Salida | Produce al menos un resultado | La nota guardada y la nueva media |
| Efectividad | Cada paso puede realizarse con los medios disponibles | Comparar y sumar números |

### 2.3. Algoritmo y programa

Conviene distinguir **algoritmo** y **programa**: el algoritmo es independiente del lenguaje y de la máquina; el programa es su traducción a un lenguaje de programación concreto (tema 24). Como resumió Niklaus Wirth: *algoritmos + estructuras de datos = programas* (temas 11 y 12).

## 3. Diseño de algoritmos: fases y estrategias

### 3.1. Fases de resolución de un problema

1. **Análisis**: qué hay que resolver. Se identifican entradas, salidas, restricciones y casos especiales (¿qué ocurre si la nota es 10,5 o está vacía?).
2. **Diseño**: cómo resolverlo. Se elabora el algoritmo con una técnica descriptiva.
3. **Codificación**: se traduce a un lenguaje de programación.
4. **Prueba y depuración**: se comprueba con casos de prueba (tema 30).
5. **Documentación y mantenimiento**.

### 3.2. Estrategias de diseño

- **Diseño descendente (*top-down*) o refinamiento sucesivo**: el problema se divide en subproblemas cada vez más simples. «Poner nota» se descompone en validar, guardar y recalcular la media. Es la base de la programación estructurada y modular (temas 25 y 26).
- **Diseño ascendente (*bottom-up*)**: se parte de componentes ya resueltos y se combinan.
- **Divide y vencerás**: se divide el problema en subproblemas del mismo tipo, se resuelven recursivamente y se combinan. Ejemplos: búsqueda binaria, ordenación por mezcla (*mergesort*) y *quicksort*.
- **Algoritmos voraces**: en cada paso se toma la mejor decisión local. Ejemplos: Dijkstra (caminos mínimos, que usan los routers del tema 65) o el cambio de monedas.
- **Programación dinámica**: se guardan los resultados de subproblemas para no repetirlos.
- **Vuelta atrás (*backtracking*)**: se exploran soluciones parciales y se retrocede cuando no llevan a una solución. Ejemplo: generar horarios sin solapamientos.

## 4. Técnicas descriptivas

Las técnicas descriptivas permiten expresar un algoritmo de forma comprensible antes de codificarlo. Se usará el mismo algoritmo en todas: **validar la nota de la alumna y recalcular su media**.

### 4.1. Lenguaje natural

Es la más intuitiva, pero ambigua y extensa: «Si la nota está entre 0 y 10, guárdala y vuelve a calcular la media; si no, avisa del error». Útil en el análisis, no para el diseño detallado.

### 4.2. Pseudocódigo

Lenguaje intermedio entre el natural y el de programación, con palabras reservadas para las estructuras de control. Es la técnica más usada en la enseñanza porque se traduce directamente a cualquier lenguaje.

```text
ALGORITMO PonerNota
ENTRADA: nota (real), notasLucia (lista de reales)
INICIO
    SI nota >= 0 Y nota <= 10 ENTONCES
        añadir nota a notasLucia
        suma <- 0
        PARA CADA n EN notasLucia HACER
            suma <- suma + n
        FIN PARA
        media <- suma / longitud(notasLucia)
        ESCRIBIR "Nota guardada. Nueva media: ", media
    SI NO
        ESCRIBIR "Error: la nota debe estar entre 0 y 10"
    FIN SI
FIN
```

### 4.3. Diagramas de flujo (ordinogramas)

Representación gráfica con símbolos normalizados por la norma **ISO 5807**: óvalo (inicio y fin), rectángulo (proceso), rombo (decisión), paralelogramo (entrada/salida) y flechas (flujo). Son muy visuales, pero se vuelven difíciles de mantener en algoritmos grandes y permiten saltos que rompen la programación estructurada.

```text
        ( Inicio )
            |
      / Leer nota /
            |
     < 0 <= nota <= 10 ? >
       | sí          | no
 [Añadir nota]   / "Error" /
 [Calcular media]    |
 / Mostrar media /   |
       |_____________|
            |
         ( Fin )
```

### 4.4. Diagramas de Nassi-Shneiderman (N-S o de Chapin)

Propuestos en 1973, representan el algoritmo como un rectángulo dividido en bloques que solo admiten las tres estructuras básicas: secuencia, selección e iteración. Al no tener flechas, **obligan a programar de forma estructurada**.

| Leer nota | |
| --- | --- |
| **¿0 ≤ nota ≤ 10?** — Sí | **No** |
| Añadir nota · Para cada n: suma ← suma + n · media ← suma / total · Mostrar media | Mostrar «Error» |

### 4.5. Tablas de decisión

Útiles cuando hay muchas condiciones combinadas. Cada columna es una regla: combinación de condiciones y acciones que se ejecutan.

| Condición / acción | R1 | R2 | R3 |
| --- | --- | --- | --- |
| Nota entre 0 y 10 | Sí | Sí | No |
| Nota ≥ 5 | Sí | No | — |
| Guardar nota | X | X | |
| Marcar «aprobado» | X | | |
| Avisar a tutoría | | X | |
| Mostrar error | | | X |

### 4.6. Otras técnicas

- **Diagramas de Jackson y de Warnier-Orr**: orientados a la estructura de los datos.
- **Diagramas de actividad UML**: la versión actual del diagrama de flujo, con calles para separar responsables; se estudian con el análisis orientado a objetos (tema 56).

## 5. Eficiencia y corrección de los algoritmos

Un buen algoritmo debe ser **correcto** (resuelve el problema para todas las entradas válidas) y **eficiente** (usa pocos recursos de tiempo y memoria).

### 5.1. Corrección

- La **corrección** se comprueba con pruebas (tema 30) o se demuestra formalmente con invariantes y precondiciones y postcondiciones (lógica de Hoare).
### 5.2. Eficiencia y complejidad

- La **eficiencia** se mide con la **complejidad**, que expresa cómo crece el número de operaciones según el tamaño de la entrada *n*, mediante la notación **O grande**.

| Complejidad | Nombre | Ejemplo con el alumnado del instituto |
| --- | --- | --- |
| O(1) | Constante | Consultar la nota de la posición 5 de un array |
| O(log n) | Logarítmica | Búsqueda binaria de la alumna en la lista ordenada por apellido |
| O(n) | Lineal | Búsqueda secuencial en una lista desordenada; calcular la media |
| O(n log n) | Cuasilineal | Ordenar la lista con *mergesort* |
| O(n²) | Cuadrática | Ordenar con el método de la burbuja |
| O(2ⁿ) | Exponencial | Probar todas las combinaciones de horarios |

Con 1.000 estudiantes, una búsqueda secuencial necesita hasta 1.000 comparaciones; una binaria, unas 10. Elegir bien el algoritmo importa más que tener un ordenador más rápido.

## 6. Aplicación en el aula

### 6.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo profesional **0485 Programación**, de primer curso de los ciclos de Desarrollo de Aplicaciones Multiplataforma (DAM) y Desarrollo de Aplicaciones Web (DAW), en relación con el resultado de aprendizaje de reconocer la estructura de un programa y utilizar estructuras de control. También son la base del módulo de Programación de los ciclos de grado medio y básico de la familia de Informática y Comunicaciones.

### 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Fase de diseño.*

- **Reto**: antes de programar, cada equipo diseña los algoritmos de la aplicación: validar una nota, calcular la media, buscar a un alumno y ordenar la lista de clase.
- **Desarrollo**: cada equipo describe el mismo algoritmo con tres técnicas (pseudocódigo, diagrama de flujo y N-S) y compara sus ventajas. Después prueba los algoritmos en PSeInt y mide cuántas comparaciones hace la búsqueda secuencial frente a la binaria.
- **Producto final**: un dosier de diseño que servirá para programar la aplicación en las siguientes unidades.
### 6.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre corrección, claridad y eficiencia del diseño; coevaluación cruzando dosieres entre equipos.
- **Inclusión educativa**: algoritmos graduados en tres niveles y plantillas de símbolos; ampliación con algoritmos recursivos y voraces. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 7. Conclusión

### 7.1. Fundamental: síntesis

Como hemos visto, el algoritmo es el núcleo de cualquier solución informática: una secuencia finita y precisa de pasos que se diseña antes de programar, se describe con técnicas como el pseudocódigo o los diagramas N-S y se evalúa por su corrección y su eficiencia.

### 7.2. Interrelación con otros temas

Este tema no puede entenderse de forma aislada: la nota de la alumna llega al aula de programación desde el ordenador y el sistema operativo (temas 1 y 15), y el algoritmo que la valida se convierte en programa con un lenguaje (tema 24) siguiendo la programación estructurada (tema 25), antes de continuar su viaje por la red hasta la familia (tema 65).

### 7.3. Nuestro alumnado

Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en el módulo de Programación de DAM y DAW, donde aprender a pensar el algoritmo antes de escribir el código marca la diferencia. Como reflexión personal, en una época en la que la inteligencia artificial genera código, saber diseñar y evaluar un algoritmo es lo que permite comprobar si ese código es correcto y eficiente.

## 8. Bibliografía, webgrafía y normativa

- Joyanes Aguilar, L. *Fundamentos de programación. Algoritmos, estructuras de datos y objetos*. McGraw-Hill.
- Cormen, T. H.; Leiserson, C. E.; Rivest, R. L.; Stein, C. *Introduction to Algorithms*. MIT Press.
- Wirth, N. *Algoritmos + Estructuras de datos = Programas*. Ediciones del Castillo.
- Knuth, D. E. *The Art of Computer Programming*, vol. 1. Addison-Wesley.
- ISO 5807:1985. *Information processing — Documentation symbols and conventions for data, program and system flowcharts*.
- PSeInt, intérprete de pseudocódigo: pseint.sourceforge.net.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023, que la desarrolla.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023, que los actualiza; currículos de la Comunitat Valenciana para estos ciclos.

## Esquema para memorizar

1. **IES** · I: datos = activo; algoritmos detrás de cada app · E: aula de programación, validar el 8 de Lucía · S: C-D-T-E.
2. **Concepto**: secuencia finita, ordenada, no ambigua; al-Juarismi, Turing 1936; 5 características (finitud, precisión, entrada, salida, efectividad); algoritmo ≠ programa; Wirth.
3. **Diseño**: fases (análisis, diseño, codificación, prueba, documentación) · estrategias: descendente, ascendente, divide y vencerás, voraces, dinámica, backtracking.
4. **Técnicas**: lenguaje natural · pseudocódigo · ordinograma ISO 5807 · N-S 1973 (obliga a estructurar) · tablas de decisión · Jackson, Warnier, UML actividad.
5. **Eficiencia**: correcto + eficiente · O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ) · 1.000 estudiantes: 1.000 vs 10 comparaciones.
6. **Aula**: 0485 Programación DAM/DAW · reto «aplicación de notas», fase de diseño · tres técnicas + PSeInt · dosier · rúbrica y coevaluación.
7. **FIN** · F: núcleo de la solución · I: temas 1 y 15 → 24 → 25 → 65 · N: pensar antes de programar.
