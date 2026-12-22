# Tema 30. Prueba y documentación de programas. Técnicas

**Parada 3 · Aula de programación** · Sigla del índice: **P-C-N-D** («Probar Cada Nota Despacio»): Principios, Caja blanca y negra, Niveles, Documentación.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-30.pdf)

## Índice

- 1\. Introducción
    - 1.1. Importancia del tema
    - 1.2. El viaje del dato
    - 1.3. Secciones del tema
- 2\. La prueba del software: conceptos y principios
    - 2.1. Concepto de prueba
    - 2.2. Conceptos básicos
    - 2.3. Principios de la prueba
- 3\. Técnicas de diseño de casos de prueba
    - 3.1. Caja blanca (estructurales)
    - 3.2. Caja negra (funcionales)
    - 3.3. Caja gris
- 4\. Niveles y tipos de prueba
    - 4.1. Niveles (modelo en V)
    - 4.2. Tipos
- 5\. Herramientas y automatización
    - 5.1. Herramientas
    - 5.2. Desarrollo guiado por pruebas (TDD)
- 6\. Documentación de programas
    - 6.1. Tipos de documentación
    - 6.2. Buenas prácticas y normas
- 7\. Aplicación en el aula
    - 7.1. Marco normativo y módulos
    - 7.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 7.3. Evaluación e inclusión
- 8\. Conclusión
    - 8.1. Fundamental: síntesis
    - 8.2. Interrelación con otros temas
    - 8.3. Nuestro alumnado
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

### 1.1. Importancia del tema

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Un error en el software que los maneja puede costar dinero, prestigio o, en un instituto, la nota de un alumno. Por eso probar y documentar no es un trámite final, sino una parte del desarrollo tan importante como programar.

### 1.2. El viaje del dato

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Antes de salir del aula de programación hay que asegurarse de que el código que valida y guarda el 8 funciona: ¿qué pasa si se teclea un 11, un −1 o «ocho»? ¿Y si la media sale 4,999? Y otra persona tiene que poder entender ese código el año que viene.

### 1.3. Secciones del tema

Para ello, el tema se estructura en los siguientes apartados: los conceptos y principios de la prueba; las técnicas de diseño de casos; los niveles y tipos de prueba; las herramientas; la documentación; y, por último, su aplicación en el aula.

## 2. La prueba del software: conceptos y principios

### 2.1. Concepto de prueba

**Probar** es ejecutar un programa con la intención de encontrar errores (Myers). No sirve para demostrar que no los hay: «las pruebas pueden mostrar la presencia de errores, nunca su ausencia» (Dijkstra).

### 2.2. Conceptos básicos

Conceptos:

- **Error** (equivocación humana) → **defecto** o fallo en el código (*bug*) → **fallo** observable al ejecutar.
- **Caso de prueba**: entradas, condiciones de ejecución y **resultado esperado**.
- **Verificación** («¿construimos bien el producto?») y **validación** («¿construimos el producto correcto?»).
- **Depuración**: localizar y corregir el defecto una vez detectado (tema 29).

### 2.3. Principios de la prueba

Principios (ISTQB):

1. Las pruebas muestran la presencia de defectos.
2. Las pruebas exhaustivas son imposibles: hay que elegir casos.
3. Probar pronto: un defecto es más barato cuanto antes se encuentra.
4. Los defectos se agrupan en pocos módulos.
5. Paradoja del pesticida: repetir las mismas pruebas deja de encontrar errores nuevos.
6. Las pruebas dependen del contexto.
7. La ausencia de errores no garantiza que el sistema sea útil.

## 3. Técnicas de diseño de casos de prueba

### 3.1. Caja blanca (estructurales)

Se diseñan conociendo el código interno.

- **Cobertura**: de sentencias (cada instrucción se ejecuta al menos una vez), de decisiones o ramas (cada condición toma verdadero y falso) y de condiciones.
- **Camino básico (McCabe)**: se dibuja el grafo de flujo y se calcula la **complejidad ciclomática** V(G) = aristas − nodos + 2 = número de condiciones + 1. Indica cuántos caminos independientes hay que probar.
- **Pruebas de bucles**: cero, una, dos, n y n+1 iteraciones.

Ejemplo: la función que dice si la nota es válida, aprobada o suspensa tiene dos condiciones, así que V(G) = 3 caminos.

### 3.2. Caja negra (funcionales)

Se diseñan a partir de la especificación, sin mirar el código.

- **Particiones de equivalencia**: se dividen las entradas en clases que el programa debería tratar igual y se prueba un valor de cada una.
- **Análisis de valores límite**: se prueban los bordes de cada clase, donde más errores aparecen.
- **Tablas de decisión** y **transición de estados**, para combinaciones de condiciones.
- **Conjetura de errores**: casos basados en la experiencia (vacío, nulo, texto en un campo numérico).

| Clase | Válida / no válida | Valores de prueba (límites) |
| --- | --- | --- |
| nota < 0 | No válida | −0,01 |
| 0 ≤ nota < 5 | Válida: suspenso | 0 · 4,99 |
| 5 ≤ nota ≤ 10 | Válida: aprobado | 5 · 10 |
| nota > 10 | No válida | 10,01 |
| No numérica | No válida | «ocho», vacío |

### 3.3. Caja gris

Combina ambas: conoce parte de la estructura interna (por ejemplo, la base de datos) y prueba desde fuera.

## 4. Niveles y tipos de prueba

### 4.1. Niveles (modelo en V)

| Nivel | Qué prueba | Quién | Se compara con |
| --- | --- | --- | --- |
| **Unitarias** | Cada función o clase aislada | Desarrollador | Diseño detallado |
| **Integración** | La comunicación entre módulos (descendente, ascendente, *sandwich*) | Desarrolladores | Diseño de la arquitectura |
| **Sistema** | El sistema completo, requisitos funcionales y no funcionales | Equipo de pruebas | Requisitos |
| **Aceptación** | Que el cliente da el visto bueno (pruebas alfa y beta) | Usuario o cliente | Necesidades del cliente |

Para aislar un módulo se usan **dobles de prueba**: *stubs* (sustituyen a un módulo llamado) y *mocks* (simulan un objeto y comprueban cómo se le llama).

### 4.2. Tipos

- **Funcionales**: hace lo que debe.
- **No funcionales**: rendimiento y carga (¿aguanta que 1.000 familias consulten la nota a la vez?), seguridad, usabilidad, accesibilidad y compatibilidad.
- **De regresión**: tras cada cambio se repiten las pruebas para comprobar que no se ha roto nada; son la razón principal para automatizar.
- **Estáticas**: sin ejecutar el código, como las revisiones e inspecciones de código y el análisis estático.

## 5. Herramientas y automatización

### 5.1. Herramientas

- **Pruebas unitarias**: JUnit 5 (Java), pytest (Python), Jest (JavaScript). Con **Mockito** se crean *mocks*.
- **Cobertura**: JaCoCo informa del porcentaje de líneas y ramas cubiertas.
- **Interfaz y extremo a extremo**: Selenium, Playwright.
- **Rendimiento**: JMeter.
- **Análisis estático**: SonarQube, Checkstyle.
- **Integración continua**: GitHub Actions o Jenkins ejecutan todas las pruebas en cada cambio.
### 5.2. Desarrollo guiado por pruebas (TDD)

- **Desarrollo guiado por pruebas (TDD)**: primero se escribe la prueba que falla, después el código mínimo que la pasa y por último se refactoriza («rojo, verde, refactorizar»).

```java
@Test
void notaFueraDeRangoLanzaExcepcion() {
    assertThrows(IllegalArgumentException.class, () -> Nota.validar(11));
}

@Test
void cincoEsAprobado() {
    assertEquals("Aprobado", Nota.calificar(5));
}
```

## 6. Documentación de programas

### 6.1. Tipos de documentación

Documentar es explicar el programa para quien lo va a usar, mantener o ampliar.

| Tipo | Para quién | Contenido | Ejemplos |
| --- | --- | --- | --- |
| **Interna** | Programadores | Comentarios, nombres significativos, código limpio | Comentarios Javadoc |
| **Técnica** | Equipo de desarrollo y mantenimiento | Requisitos, diseño, diagramas UML, API, plan de pruebas, instalación | README, Javadoc generado, diagramas |
| **De usuario** | Usuarios finales | Manual de uso, ayuda en línea, tutoriales, preguntas frecuentes | Manual de la aplicación de notas |

### 6.2. Buenas prácticas y normas

Buenas prácticas:

- Comentar **por qué**, no **qué**: el código ya dice qué hace.
- Documentación generada desde el código: **Javadoc** (`@param`, `@return`, `@throws`), Sphinx o Doxygen.
- Documentación como código: **Markdown** en el repositorio (README, CHANGELOG), versionada con Git (tema 29).
- Mantenerla al día: documentación desactualizada es peor que ninguna.
- Normas de referencia: ISO/IEC/IEEE 29119 (pruebas del software) e ISO/IEC/IEEE 26514 (documentación de usuario).

## 7. Aplicación en el aula

### 7.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0487 Entornos de Desarrollo** de DAM y DAW, en los resultados de aprendizaje sobre diseño y realización de pruebas, optimización y documentación del código, y en **0485 Programación**, que aplica pruebas y documentación a los programas del alumnado.

### 7.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Calidad.*

- **Reto**: el equipo de pruebas recibe la aplicación de otro equipo y tiene que encontrar todos los errores posibles antes de entregarla al «instituto».
- **Desarrollo**: tabla de particiones y valores límite para la nota; grafo de flujo y complejidad ciclomática de la función de calificar; pruebas JUnit con cobertura JaCoCo; informe de defectos; y documentación Javadoc y manual de usuario.
- **Producto final**: el plan y el informe de pruebas, el informe de cobertura, la documentación generada y un manual de usuario de una página.
### 7.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre calidad de los casos, cobertura alcanzada, claridad del informe y de la documentación; coevaluación entre equipos.
- **Inclusión educativa**: plantilla de tabla de casos y pruebas ya iniciadas; ampliación con TDD o integración continua en GitHub Actions. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 8. Conclusión

### 8.1. Fundamental: síntesis

Como hemos visto, probar es buscar errores con técnicas de caja blanca y caja negra, en todos los niveles del desarrollo y apoyados en herramientas automáticas, y documentar es hacer que el programa se pueda usar y mantener.

### 8.2. Interrelación con otros temas

Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí tras el algoritmo, el lenguaje, la programación estructurada y modular y las estructuras de datos (temas 23 a 26, 11 y 12); se apoya en las herramientas de desarrollo y depuración (tema 29), en la ingeniería del software y su calidad (temas 48 y 57), y solo cuando supera las pruebas sale del aula hacia la red (tema 66).

### 8.3. Nuestro alumnado

Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Entornos de Desarrollo y Programación de DAM y DAW, porque en la empresa el código que no está probado ni documentado no se entrega. Como reflexión personal, introducir las pruebas automáticas desde el primer curso crea el hábito de la calidad que hoy exige cualquier empresa del sector.

## 9. Bibliografía, webgrafía y normativa

- Myers, G. J. *The Art of Software Testing*. Wiley.
- Pressman, R. S. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Sommerville, I. *Ingeniería de software*. Pearson.
- ISTQB. *Certified Tester Foundation Level Syllabus*.
- ISO/IEC/IEEE 29119 (pruebas del software) e ISO/IEC/IEEE 26514 (documentación de usuario).
- Documentación oficial de JUnit 5, JaCoCo y Javadoc.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; un error cuesta la nota de un alumno · E: ¿11, −1, «ocho», 4,999? · S: P-C-N-D.
2. **Principios**: probar = buscar errores (Myers, Dijkstra) · error → defecto → fallo · verificación y validación · 7 principios ISTQB.
3. **Técnicas**: caja blanca (cobertura, camino básico, V(G) = condiciones + 1, bucles) · caja negra (particiones, valores límite, tablas de decisión, conjetura) · caja gris.
4. **Niveles**: modelo en V: unitarias, integración, sistema, aceptación (alfa, beta) · stubs y mocks · funcionales, no funcionales, regresión, estáticas.
5. **Herramientas**: JUnit, Mockito, JaCoCo, Selenium, JMeter, SonarQube, integración continua · TDD rojo-verde-refactorizar.
6. **Documentación**: interna, técnica, de usuario · por qué y no qué · Javadoc, Markdown en Git · al día · ISO 29119 y 26514.
7. **Aula**: 0487 Entornos (+0485) · el equipo de pruebas caza errores de otro equipo + Javadoc + manual.
8. **FIN** · F: buscar errores y hacer el programa mantenible · I: 23–26, 11/12 → 29 → 48/57 → 66 · N: sin pruebas ni documentación no se entrega.
