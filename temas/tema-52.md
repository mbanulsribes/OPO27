# Tema 52. Diseño lógico de funciones. Definición de funciones. Descomposición modular. Técnicas descriptivas. Documentación

**Parada 5 · Despacho de dirección** · Sigla del índice: **D-F-M-T-D** («Dirección Fija Módulos, Traza y Documenta»): Diseño lógico, Funciones, Módulos, Técnicas, Documentación.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-52.pdf)

## Índice

- 1\. Introducción
- 2\. El diseño lógico de funciones
    - 2.1. Del análisis al diseño
    - 2.2. Principios de diseño
- 3\. Definición de funciones
    - 3.1. Concepto de función
    - 3.2. Especificación de una función
- 4\. Descomposición modular
    - 4.1. Concepto de módulo
    - 4.2. Acoplamiento
    - 4.3. Cohesión
    - 4.4. Otros criterios de calidad modular
    - 4.5. Estrategias de descomposición
- 5\. Técnicas descriptivas
    - 5.1. Diagramas de estructura
    - 5.2. Del diagrama de flujo de datos al diagrama de estructura
    - 5.3. Otras técnicas
- 6\. Documentación
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Para tratarlos no basta con saber qué debe hacer el sistema: hay que decidir cómo se reparte ese trabajo en piezas pequeñas, independientes y comprensibles, que puedan programarse, probarse y mantenerse por separado. Esa es la tarea del diseño lógico de funciones.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el despacho de dirección, el análisis ya dijo qué debe hacer la aplicación de notas: registrar la nota, validarla, calcular la media y avisar a la familia. Ahora el diseño decide qué módulos harán cada cosa, cómo se comunican y en qué orden se llaman.

Para ello, el tema se estructura en los siguientes apartados: el diseño lógico de funciones; la definición de funciones; la descomposición modular y sus criterios de calidad; las técnicas descriptivas; la documentación; y, por último, su aplicación en el aula.

## 2. El diseño lógico de funciones

### 2.1. Del análisis al diseño

El **análisis** especifica **qué** debe hacer el sistema; el **diseño** decide **cómo** lo hará. En el enfoque estructurado, el diseño parte del modelo de procesos del análisis (los **diagramas de flujo de datos**, tema 49) y del modelo de datos (tema 50) y obtiene:

- El **diseño arquitectónico**: la estructura de módulos y sus relaciones.
- El **diseño de datos**: el modelo lógico y físico (temas 53 y 55).
- El **diseño de interfaces**: con las personas usuarias y con otros sistemas.
- El **diseño procedimental** o detallado: los algoritmos de cada módulo (tema 23).

El **diseño lógico** es independiente del lenguaje y de la plataforma concretos; el **diseño físico** los tiene en cuenta. En **Métrica v3**, corresponde al proceso **DSI** (Diseño del Sistema de Información), con actividades como definir la arquitectura, diseñar los casos de uso reales o los módulos, el modelo físico de datos y las interfaces.

### 2.2. Principios de diseño

- **Abstracción**: centrarse en lo esencial y ocultar los detalles; abstracción procedimental, de datos y de control.
- **Refinamiento sucesivo** (Wirth, 1971): descomponer de arriba abajo en pasos cada vez más detallados.
- **Modularidad**: dividir el sistema en módulos con nombre propio.
- **Ocultación de información** (Parnas, 1972): cada módulo oculta sus decisiones de diseño y solo muestra su interfaz.
- **Independencia funcional**: módulos con **alta cohesión** y **bajo acoplamiento**.
- **Jerarquía de control** y **arquitectura en capas** (presentación, lógica, datos).

## 3. Definición de funciones

### 3.1. Concepto de función

Una **función** del sistema es una transformación que, a partir de unas entradas, produce unas salidas para cumplir un objetivo de negocio, como *registrar la nota* o *calcular la media de la evaluación*. En el diseño, cada función se asigna a uno o varios **módulos**, y las funciones complejas se descomponen en subfunciones.

Las funciones se obtienen de los **requisitos funcionales** y de los **procesos** del diagrama de flujo de datos. Se clasifican, por ejemplo, en funciones de **entrada** o captura, de **proceso** o cálculo, de **salida** o consulta e informes, de **control** y de **mantenimiento** de datos.

### 3.2. Especificación de una función

Para cada función se define:

- **Nombre** e identificador, con un verbo y un objeto: *ValidarNota*.
- **Objetivo** y descripción.
- **Entradas** y **salidas**, con su tipo y origen o destino.
- **Precondiciones** y **postcondiciones**: qué debe cumplirse antes y qué garantiza después (la nota está entre 0 y 10).
- **Lógica** o algoritmo, en pseudocódigo, tabla o árbol de decisión.
- **Tratamiento de errores** y excepciones.
- **Restricciones** de rendimiento o seguridad.

```java
/** Valida una nota. Pre: ninguna. Post: devuelve true si 0 <= nota <= 10. */
static boolean validarNota(double nota) {
    return nota >= 0 && nota <= 10;
}
```

```python
def validar_nota(nota: float) -> bool:
    """Devuelve True si la nota está entre 0 y 10."""
    return 0 <= nota <= 10
```

## 4. Descomposición modular

### 4.1. Concepto de módulo

Un **módulo** es una unidad de programa con nombre, que realiza una función bien definida, tiene una **interfaz** (entradas y salidas) y puede compilarse, probarse y mantenerse por separado: un procedimiento, una función, una clase o un paquete (tema 26). Ventajas: reduce la complejidad, permite el trabajo en equipo, facilita la reutilización, las pruebas y el mantenimiento, y localiza los errores.

### 4.2. Acoplamiento

El **acoplamiento** mide el grado de **interdependencia entre módulos**. Debe ser **bajo**. De mejor a peor (Yourdon y Constantine):

1. **Normal** o de datos: se pasan solo los parámetros necesarios.
2. **De marca** o estampado: se pasa una estructura completa de la que solo se usa una parte.
3. **De control**: se pasa un indicador que decide qué hace el otro módulo.
4. **Externo**: dependen de un formato o dispositivo externo común.
5. **Común**: comparten datos globales.
6. **De contenido**: un módulo accede o modifica el interior de otro.

### 4.3. Cohesión

La **cohesión** mide el grado de **relación entre los elementos de un módulo**. Debe ser **alta**. De mejor a peor:

1. **Funcional**: todo el módulo contribuye a una única función (*CalcularMedia*).
2. **Secuencial**: la salida de una parte es la entrada de la siguiente.
3. **Comunicacional**: las partes usan los mismos datos.
4. **Procedimental**: las partes siguen un orden de ejecución.
5. **Temporal**: se ejecutan en el mismo momento (inicialización).
6. **Lógica**: hacen cosas parecidas y se elige cuál con un indicador.
7. **Coincidental**: no tienen relación.

Truco: el buen diseño tiene **cohesión alta y acoplamiento bajo**, como un equipo de profesorado en el que cada departamento hace bien lo suyo y se coordina poco y con claridad.

### 4.4. Otros criterios de calidad modular

- **Tamaño** adecuado del módulo: comprensible de un vistazo.
- **Fan-out** o abanico de salida (módulos a los que llama) moderado, y **fan-in** o abanico de entrada (módulos que lo llaman) alto en los módulos de utilidad, porque indica reutilización.
- **Alcance de efecto dentro del alcance de control**: una decisión solo afecta a módulos subordinados al que la toma.
- Interfaces **simples** y **sin efectos laterales**.
- Evitar estructuras **demasiado planas** o **demasiado profundas**.
- En orientación a objetos, los principios **SOLID** traducen estas ideas (responsabilidad única = cohesión; inversión de dependencias = acoplamiento bajo) (tema 56).

### 4.5. Estrategias de descomposición

- **Descendente** (*top-down*): del problema general a los detalles, por refinamiento sucesivo.
- **Ascendente** (*bottom-up*): de módulos básicos reutilizables hacia el sistema.
- **Análisis de transformación**: cuando el flujo de datos tiene una entrada, una transformación central y una salida, se identifica el **centro de transformación** y se crean módulos aferentes (entrada), de transformación y eferentes (salida).
- **Análisis de transacción**: cuando un dato de entrada provoca uno de varios caminos, se crea un **centro de transacción** que despacha a un módulo por cada tipo de transacción (por ejemplo, el menú de la aplicación).

## 5. Técnicas descriptivas

### 5.1. Diagramas de estructura

El **diagrama de estructura** de **Constantine** (diseño estructurado de Yourdon y Constantine, 1979) es la técnica principal. Representa:

- **Módulos** con rectángulos; los **módulos predefinidos** o de biblioteca, con doble línea lateral.
- **Llamadas** o conexiones con flechas, en una jerarquía de arriba abajo.
- **Parámetros** con pequeñas flechas: de **datos** (círculo vacío) y de **control** o indicadores (círculo relleno).
- **Iteración** (flecha curva sobre las llamadas), **decisión** o llamada condicional (rombo) y, en su caso, módulos de datos.

Ejemplo: *GestionarNotas* llama a *LeerNota*, *ValidarNota*, *GuardarNota*, *CalcularMedia* y *AvisarFamilia*; *ValidarNota* devuelve un indicador de nota correcta.

### 5.2. Del diagrama de flujo de datos al diagrama de estructura

1. Revisar y refinar el diagrama de flujo de datos del análisis.
2. Decidir si el flujo es de **transformación** o de **transacción**.
3. Identificar el centro de transformación o de transacción.
4. Construir el primer nivel del diagrama de estructura.
5. Descomponer cada rama en módulos subordinados.
6. **Refinar** con los criterios de cohesión, acoplamiento, fan-in y fan-out.
7. Especificar cada módulo.

### 5.3. Otras técnicas

- **Pseudocódigo**, **diagramas de flujo** (ordinogramas), **diagramas de Nassi-Shneiderman** y **Jackson** para la lógica interna de cada módulo (tema 23).
- **Tablas de decisión** y **árboles de decisión** para la lógica con muchas condiciones.
- **Diagramas HIPO** (jerarquía más entrada-proceso-salida) de IBM.
- **Diagrama de Warnier-Orr**, para estructuras jerárquicas de datos y procesos.
- **Diagramas de transición de estados** para el comportamiento dependiente del estado.
- En el enfoque orientado a objetos: **diagramas de secuencia**, **actividad** y **componentes** UML (tema 56).

## 6. Documentación

La documentación del diseño forma parte de la **especificación del diseño**, base para la codificación y el mantenimiento:

- **Descripción de la arquitectura** y diagramas de estructura completos.
- **Especificación de cada módulo**: nombre, función, interfaz (parámetros de entrada y salida y su tipo), precondiciones y postcondiciones, módulos que llama y que lo llaman, datos que usa, lógica en pseudocódigo y tratamiento de errores.
- **Matriz de trazabilidad** entre requisitos, funciones y módulos.
- **Especificación de interfaces** y del **plan de pruebas** de integración (tema 30).
- Se mantiene con **control de versiones** y se apoya en herramientas **CASE** (tema 58), generadores de documentación como **Javadoc**, **Doxygen** o las *docstrings* de Python con **Sphinx**, y documentación en **Markdown** junto al código.

En Métrica v3, estos productos se obtienen en el proceso **DSI** y se completan en **CSI** (construcción).

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0485 Programación y 0487 Entornos de Desarrollo de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado parte del diagrama de flujo de datos de la aplicación, dibuja su diagrama de estructura con el menú como centro de transacción y los módulos de leer, validar, guardar, calcular la media y avisar a la familia, especifica cada módulo con su interfaz y sus precondiciones, y después lo programa en Java y en Python, comprobando la cohesión y el acoplamiento de su propio código. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de especificación, diagramas parcialmente resueltos y ampliación con la refactorización de un código muy acoplado.

## 8. Conclusión

Como hemos visto, el diseño lógico de funciones transforma el qué del análisis en el cómo, definiendo cada función con sus entradas, salidas y condiciones, descomponiendo el sistema en módulos con cohesión alta y acoplamiento bajo mediante el análisis de transformación y de transacción, representándolo con diagramas de estructura y otras técnicas, y documentándolo para su construcción y mantenimiento. Este tema no puede entenderse de forma aislada: parte del análisis de datos y de procesos (temas 49 y 50), forma parte de las metodologías del tema 48, se convierte en código con la programación estructurada y modular (temas 25 y 26) y se verifica con las pruebas (temas 30 y 57), para que la nota de la alumna pase por módulos que hacen bien cada paso de su viaje. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Programación y Entornos de Desarrollo de DAM y DAW, porque un código bien dividido es el que se puede mantener, probar y ampliar en una empresa. Como reflexión personal, pedir al alumnado que diseñe antes de programar le enseña que dibujar diez minutos ahorra horas de errores.

## 9. Bibliografía, webgrafía y normativa

- Yourdon, E.; Constantine, L. L. *Structured Design*. Prentice Hall, 1979.
- Parnas, D. L. (1972). «On the Criteria To Be Used in Decomposing Systems into Modules». *Communications of the ACM*.
- Wirth, N. (1971). «Program Development by Stepwise Refinement». *Communications of the ACM*.
- Pressman, R. S.; Maxim, B. R. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Page-Jones, M. *The Practical Guide to Structured Systems Design*. Prentice Hall.
- Métrica versión 3: proceso DSI y técnica de diagrama de estructura (administracionelectronica.gob.es).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; repartir el trabajo en piezas pequeñas · E: el análisis dijo qué (registrar, validar, media, avisar); el diseño decide qué módulos y cómo se llaman · S: D-F-M-T-D.
2. **Diseño lógico**: qué → cómo · arquitectónico, datos, interfaces, procedimental · lógico (independiente) frente a físico · Métrica v3: DSI · principios: abstracción, refinamiento (Wirth), modularidad, ocultación (Parnas), independencia funcional, capas.
3. **Funciones**: transformación entradas → salidas · de requisitos y DFD · entrada, proceso, salida, control, mantenimiento · especificación: nombre verbo + objeto, objetivo, E/S, pre y postcondiciones, lógica, errores, restricciones · validarNota en Java y Python.
4. **Descomposición modular**: módulo = nombre + función + interfaz · acoplamiento bajo: datos, marca, control, externo, común, contenido · cohesión alta: funcional, secuencial, comunicacional, procedimental, temporal, lógica, coincidental · fan-in alto, fan-out moderado, efecto dentro del control, SOLID · descendente, ascendente, transformación (aferente, transformación, eferente), transacción.
5. **Técnicas**: diagrama de estructura de Constantine (módulos, llamadas, parámetros de datos y control, iteración, decisión) · DFD → estructura en 7 pasos · pseudocódigo, Nassi-Shneiderman, Jackson, tablas y árboles de decisión, HIPO, Warnier-Orr, estados, UML.
6. **Documentación**: arquitectura + diagramas + especificación de cada módulo + trazabilidad + interfaces + pruebas de integración · versiones, CASE, Javadoc, Doxygen, Sphinx, Markdown · DSI y CSI.
7. **Aplicación en el aula**: 0485 y 0487 · diagrama de estructura de la aplicación de notas con el menú como transacción, especificar y programar en Java y Python · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: diseño, funciones, módulos, técnicas, documentación · I: 49/50 → 48 → 25/26 → 30/57 · N: código bien dividido = mantenible + reflexión: diez minutos de diseño ahorran horas.
