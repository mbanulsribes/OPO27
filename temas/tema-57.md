# Tema 57. Calidad del software. Factores y métricas. Estrategias de prueba

**Parada 5 · Despacho de dirección** · Sigla del índice: **C-F-M-P** («Con Factores Medimos y Probamos»): Calidad, Factores, Métricas, Pruebas.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-57.pdf)

## Índice

- 1\. Introducción
- 2\. Calidad del software
    - 2.1. Concepto de calidad
    - 2.2. Gestión y aseguramiento de la calidad
    - 2.3. Normas y modelos de calidad
- 3\. Factores de calidad
    - 3.1. Modelo de McCall
    - 3.2. Modelo ISO/IEC 25010
- 4\. Métricas del software
    - 4.1. Concepto y clasificación
    - 4.2. Métricas de tamaño
    - 4.3. Métricas de complejidad
    - 4.4. Métricas de diseño orientado a objetos
    - 4.5. Métricas de proceso y de producto en uso
- 5\. Estrategias de prueba
    - 5.1. Principios de las pruebas
    - 5.2. Técnicas de diseño de casos de prueba
    - 5.3. Niveles de prueba
    - 5.4. Tipos de prueba
    - 5.5. Automatización y herramientas
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Un software que falla, que es lento o que expone datos personales puede causar daños graves, y corregir un error es mucho más caro cuanto más tarde se detecta. Por eso la calidad no se añade al final, sino que se planifica, se mide y se comprueba durante todo el desarrollo.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el despacho de dirección se exige que la aplicación de notas no pierda ni cambie ese 8, que responda rápido en la semana de evaluaciones, que sea fácil de usar y que proteja los datos de la alumna. Para garantizarlo hay que definir factores de calidad, medirlos con métricas y diseñar una estrategia de pruebas.

Para ello, el tema se estructura en los siguientes apartados: la calidad del software y sus normas; los factores de calidad; las métricas del software; las estrategias de prueba; y, por último, su aplicación en el aula.

## 2. Calidad del software

### 2.1. Concepto de calidad

La norma **ISO 9000** define la calidad como el grado en que un conjunto de características inherentes cumple con los requisitos. Aplicada al software, es la concordancia con los **requisitos funcionales** y **no funcionales** explícitos, con los estándares de desarrollo y con las características implícitas que se esperan de todo software profesional (Pressman).

Se distinguen la **calidad interna** (del código y el diseño), la **externa** (del comportamiento al ejecutarse) y la **calidad en uso** (la que percibe la persona usuaria en su contexto). El **coste de la calidad** incluye los costes de **prevención**, de **evaluación** y de **fallos** internos y externos.

### 2.2. Gestión y aseguramiento de la calidad

- **Planificación de la calidad**: definir los objetivos, estándares y procedimientos en un **plan de calidad**.
- **Aseguramiento de la calidad** (SQA): actividades sistemáticas para garantizar que el proceso y el producto cumplen los estándares (auditorías, revisiones).
- **Control de la calidad**: verificar los productos concretos con **revisiones** técnicas, **inspecciones**, *walkthroughs* y **pruebas**.
- **Verificación** (¿construimos el producto correctamente?) y **validación** (¿construimos el producto correcto?) (Boehm).
- **Mejora continua**: ciclo **PDCA** de Deming (planificar, hacer, comprobar, actuar).

### 2.3. Normas y modelos de calidad

- **ISO 9001**: sistema de gestión de la calidad de cualquier organización.
- **ISO/IEC 25000 (SQuaRE)**: familia de normas de requisitos y evaluación de la calidad del producto software, que incluye el modelo **ISO/IEC 25010** y la ISO/IEC 25040 de evaluación.
- **ISO/IEC/IEEE 29119**: pruebas del software.
- **ISO/IEC/IEEE 12207**: procesos del ciclo de vida.
- **CMMI** (SEI): modelo de **madurez** de los procesos en cinco niveles: inicial, gestionado, definido, gestionado cuantitativamente y en optimización.
- **ISO/IEC 33000** (antes **SPICE**, ISO/IEC 15504): evaluación de procesos.
- En España, **Métrica v3** incluye la interfaz de **aseguramiento de la calidad** (tema 48), y el **Esquema Nacional de Seguridad** marca requisitos para el software de la Administración.

## 3. Factores de calidad

### 3.1. Modelo de McCall

**McCall** (1977) organiza 11 **factores** en tres perspectivas, cada uno medido con **criterios** y métricas:

- **Operación del producto**: corrección, fiabilidad, eficiencia, integridad y facilidad de uso.
- **Revisión del producto**: facilidad de mantenimiento, flexibilidad y facilidad de prueba.
- **Transición del producto**: portabilidad, reusabilidad e interoperabilidad.

Otros modelos clásicos son el de **Boehm** (1978) y **FURPS** de Hewlett-Packard (funcionalidad, usabilidad, fiabilidad, rendimiento y soporte).

### 3.2. Modelo ISO/IEC 25010

El modelo de calidad del producto actual (versión de 2023) define nueve **características**, cada una con subcaracterísticas:

| Característica | Subcaracterísticas principales |
| --- | --- |
| Adecuación funcional | Completitud, corrección, pertinencia |
| Eficiencia de desempeño | Comportamiento temporal, uso de recursos, capacidad |
| Compatibilidad | Coexistencia, interoperabilidad |
| Capacidad de interacción (usabilidad) | Facilidad de aprendizaje y de uso, protección frente a errores, inclusividad, autodescripción |
| Fiabilidad | Ausencia de fallos, disponibilidad, tolerancia a fallos, recuperabilidad |
| Seguridad | Confidencialidad, integridad, no repudio, responsabilidad, autenticidad, resistencia |
| Mantenibilidad | Modularidad, reusabilidad, analizabilidad, modificabilidad, capacidad de prueba |
| Flexibilidad (portabilidad) | Adaptabilidad, escalabilidad, instalabilidad, reemplazabilidad |
| Protección (*safety*) | Restricción operativa, identificación de riesgos, protección ante fallos, avisos |

El modelo de **calidad en uso** valora la efectividad, la eficiencia, la satisfacción, la ausencia de riesgos y la cobertura del contexto. En la aplicación de notas, la **seguridad** y la **fiabilidad** son críticas, porque se tratan datos personales de menores protegidos por el RGPD y la LOPDGDD.

## 4. Métricas del software

### 4.1. Concepto y clasificación

Una **métrica** es una medida cuantitativa del grado en que un sistema, componente o proceso posee un atributo. Permiten **estimar**, **controlar** y **mejorar**. El enfoque **GQM** (*goal, question, metric*) de Basili parte de un objetivo, plantea preguntas y define las métricas que las responden.

Se clasifican en métricas de **producto** (tamaño, complejidad, diseño), de **proceso** (esfuerzo, defectos por fase) y de **proyecto** (coste, plazo); y en **directas** (líneas de código, número de errores) e **indirectas** (calidad, mantenibilidad).

### 4.2. Métricas de tamaño

- **Líneas de código** (LOC, KLOC): sencillas, pero dependen del lenguaje; permiten calcular la productividad (LOC por persona y mes) y la densidad de defectos (errores por KLOC).
- **Puntos de función** (Albrecht, IBM, 1979; normas IFPUG y COSMIC): miden la funcionalidad desde el punto de vista de la persona usuaria, independientemente del lenguaje. Cuentan las **entradas**, **salidas**, **consultas**, **ficheros lógicos internos** y **ficheros de interfaz externos**, con su complejidad, y los ajustan con 14 factores. Se usan para estimar (tema 59).
- **Puntos de casos de uso** (Karner) en desarrollos orientados a objetos.

### 4.3. Métricas de complejidad

- **Complejidad ciclomática** de **McCabe** (1976): número de caminos independientes del grafo de flujo de un módulo. Se calcula como **V(G) = A − N + 2** (aristas menos nodos más dos) o como el número de **condiciones simples más uno**. Un valor mayor que 10 indica un módulo difícil de probar y mantener; además, V(G) es el número mínimo de casos de prueba del **camino básico**.
- **Métricas de Halstead** (1977): a partir del número de operadores y operandos, calculan la longitud, el volumen, la dificultad y el esfuerzo del programa.
- **Índice de mantenibilidad**, que combina las anteriores con las líneas de código.

```java
// V(G) = 3 (dos condiciones + 1): hacen falta al menos 3 casos de prueba
static String calificar(double nota) {
    if (nota < 5) return "Suspenso";
    else if (nota < 9) return "Aprobado";
    return "Sobresaliente";
}
```

### 4.4. Métricas de diseño orientado a objetos

Las métricas **CK** de **Chidamber y Kemerer** (1994):

- **WMC**: métodos ponderados por clase.
- **DIT**: profundidad en el árbol de herencia.
- **NOC**: número de hijos.
- **CBO**: acoplamiento entre objetos.
- **RFC**: respuesta de una clase.
- **LCOM**: falta de cohesión en los métodos.

Cuanto menores sean CBO y LCOM, mejor (bajo acoplamiento y alta cohesión, tema 52). También se usan las métricas **MOOD** (factores de encapsulamiento, herencia y polimorfismo).

### 4.5. Métricas de proceso y de producto en uso

- **Densidad de defectos** y **eficacia en la eliminación de defectos** (DRE).
- **Cobertura de pruebas**: de sentencias, de ramas o de condiciones.
- **Tiempo medio entre fallos** (MTBF), **tiempo medio de reparación** (MTTR) y **disponibilidad**.
- Métricas de **DevOps** (DORA): frecuencia de despliegue, tiempo de entrega, tasa de fallos en los cambios y tiempo de recuperación.
- **Deuda técnica**, duplicación y *code smells*, medidos con herramientas como **SonarQube**.

## 5. Estrategias de prueba

### 5.1. Principios de las pruebas

**Probar** es ejecutar un programa con la intención de **encontrar errores** (Myers). Un buen caso de prueba es el que tiene alta probabilidad de encontrar un error no descubierto. Principios del ISTQB:

- Las pruebas muestran la presencia de defectos, no su ausencia.
- Las pruebas exhaustivas son imposibles.
- Probar pronto ahorra tiempo y dinero (*shift left*).
- Los defectos se agrupan: unos pocos módulos concentran la mayoría (Pareto).
- La paradoja del pesticida: los mismos casos dejan de encontrar errores.
- Las pruebas dependen del contexto.
- La falacia de la ausencia de errores: un sistema sin errores puede no servir a la persona usuaria.

Se distinguen **error** (equivocación humana), **defecto** (fallo en el código) y **fallo** (comportamiento incorrecto al ejecutar). Un **caso de prueba** define las entradas, las condiciones de ejecución y el **resultado esperado**.

### 5.2. Técnicas de diseño de casos de prueba

- **Caja blanca** o estructurales (conocen el código): **camino básico** con la complejidad ciclomática, cobertura de **sentencias**, **decisiones** y **condiciones**, prueba de **bucles** y de **flujo de datos**.
- **Caja negra** o funcionales (solo la especificación): **particiones de equivalencia**, **análisis de valores límite**, **tablas de decisión**, **transición de estados**, **casos de uso** y **conjetura de errores**. Para la nota: clases válida [0, 10] e inválidas (< 0 y > 10), y valores límite −0,01, 0, 10 y 10,01, y 4,99 y 5 para el aprobado.
- **Basadas en la experiencia**: pruebas exploratorias.

### 5.3. Niveles de prueba

Siguen el **modelo en V** (tema 48):

1. **Unitarias**: cada módulo o clase por separado, con **controladores** (*drivers*) y **sustitutos** (*stubs*, *mocks*).
2. **De integración**: la interacción entre módulos, de forma **incremental**, ya sea **descendente**, **ascendente** o **sándwich**, o **no incremental** (*big bang*).
3. **De sistema**: el sistema completo frente a los requisitos funcionales y no funcionales.
4. **De aceptación**: las personas usuarias validan el sistema; pruebas **alfa** (en el entorno de desarrollo) y **beta** (en su entorno real).

### 5.4. Tipos de prueba

- **Funcionales**.
- **No funcionales**: de **rendimiento**, **carga** y **estrés** (toda la semana de evaluaciones a la vez), de **usabilidad** y **accesibilidad** (WCAG 2.2, Real Decreto 1112/2018), de **seguridad** (OWASP), de **compatibilidad** y de **recuperación**.
- **De regresión**: tras cada cambio, para comprobar que no se ha estropeado lo que funcionaba.
- **De humo** (*smoke*): verificación rápida tras un despliegue.
- **Estáticas**: revisiones e inspecciones del código y análisis estático, sin ejecutarlo.

### 5.5. Automatización y herramientas

- **Desarrollo guiado por pruebas** (TDD): escribir la prueba, verla fallar, programar lo mínimo y refactorizar (rojo, verde, refactorizar). **BDD** con escenarios en lenguaje natural (Gherkin).
- **Herramientas**: **JUnit 5** y **Mockito** en Java, **pytest** en Python, **Selenium** y **Playwright** para interfaces web, **JMeter** para carga, **JaCoCo** y **coverage.py** para la cobertura y **SonarQube** para la calidad del código.
- **Integración continua** (GitHub Actions, Jenkins): las pruebas se ejecutan en cada cambio.
- Gestión de incidencias y del plan de pruebas con herramientas como Jira o GitHub Issues, documentados según la ISO/IEC/IEEE 29119.

```python
import pytest
from notas import calificar

@pytest.mark.parametrize("nota, esperado", [
    (4.99, "Suspenso"), (5, "Aprobado"), (8.99, "Aprobado"), (9, "Sobresaliente"),
])
def test_valores_limite(nota, esperado):
    assert calificar(nota) == esperado
```

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0487 Entornos de Desarrollo y 0485 Programación de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado define los requisitos de calidad de la aplicación con la ISO/IEC 25010, calcula la complejidad ciclomática de sus métodos, diseña casos de prueba con particiones de equivalencia y valores límite para la nota, los automatiza con JUnit y pytest, mide la cobertura y analiza su código con SonarQube en un flujo de integración continua en GitHub Actions. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de casos de prueba, parejas de prueba cruzada y ampliación con pruebas de carga o de accesibilidad.

## 7. Conclusión

Como hemos visto, la calidad del software es el cumplimiento de los requisitos explícitos e implícitos, se gestiona con el aseguramiento y el control de la calidad y se apoya en normas como ISO 9001, la familia ISO/IEC 25000 o CMMI; se concreta en factores como los de McCall o las características de la ISO/IEC 25010; se mide con métricas de tamaño, complejidad, diseño orientado a objetos y proceso; y se comprueba con una estrategia de pruebas que combina técnicas de caja blanca y caja negra, niveles del modelo en V, distintos tipos de prueba y su automatización. Este tema no puede entenderse de forma aislada: forma parte del ciclo de vida y de las metodologías (tema 48), mide la calidad de los diseños de funciones y de objetos (temas 52 y 56), se aplica a los programas de los temas 23 a 27 con la prueba y la documentación del tema 30 y se planifica en la gestión del proyecto (tema 59), para que la nota de la alumna llegue intacta, a tiempo y protegida al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Entornos de Desarrollo y Programación de DAM y DAW, porque las empresas exigen código probado, medido e integrado de forma continua, y el puesto de tester o QA es una salida profesional en sí misma. Como reflexión personal, cuando el alumnado escribe la prueba antes que el código aprende a pensar en los casos que fallan, que es el primer paso para programar con responsabilidad.

## 8. Bibliografía, webgrafía y normativa

- Pressman, R. S.; Maxim, B. R. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Myers, G. J.; Badgett, T.; Sandler, C. *The Art of Software Testing*. Wiley.
- McCabe, T. J. (1976). «A Complexity Measure». *IEEE Transactions on Software Engineering*.
- Chidamber, S. R.; Kemerer, C. F. (1994). «A Metrics Suite for Object Oriented Design». *IEEE Transactions on Software Engineering*.
- Piattini, M. y otros. *Calidad de sistemas informáticos*. Ra-Ma.
- ISTQB, *Programa de estudio de nivel básico* (istqb.org); ISO/IEC 25010:2023 (iso25000.com); ISO/IEC/IEEE 29119; CMMI.
- Reglamento (UE) 2016/679 (RGPD) y Ley Orgánica 3/2018 (LOPDGDD); Real Decreto 1112/2018, de accesibilidad de sitios web y aplicaciones móviles del sector público.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; corregir tarde es caro · E: que no se pierda el 8, que vaya rápido, sea fácil y proteja los datos · S: C-F-M-P.
2. **Calidad**: ISO 9000, requisitos explícitos e implícitos · interna, externa, en uso · coste: prevención, evaluación, fallos · plan, SQA, control (revisiones, inspecciones, pruebas) · verificación y validación (Boehm) · PDCA · ISO 9001, ISO/IEC 25000 SQuaRE, 29119, 12207, CMMI (5 niveles), ISO/IEC 33000 (SPICE), Métrica v3, ENS.
3. **Factores**: McCall: operación (corrección, fiabilidad, eficiencia, integridad, uso), revisión (mantenimiento, flexibilidad, prueba), transición (portabilidad, reusabilidad, interoperabilidad) · Boehm, FURPS · ISO/IEC 25010: 9 características (adecuación funcional, eficiencia, compatibilidad, interacción, fiabilidad, seguridad, mantenibilidad, flexibilidad, protección) + calidad en uso · RGPD.
4. **Métricas**: GQM (Basili) · producto, proceso, proyecto; directas e indirectas · LOC, puntos de función (Albrecht; entradas, salidas, consultas, ficheros internos y externos), puntos de casos de uso · McCabe V(G) = A − N + 2 = condiciones + 1, > 10 malo · Halstead · CK: WMC, DIT, NOC, CBO, RFC, LCOM · DRE, cobertura, MTBF, MTTR, DORA, deuda técnica, SonarQube.
5. **Pruebas**: probar = encontrar errores (Myers) · 7 principios ISTQB · error, defecto, fallo · caja blanca (camino básico, coberturas, bucles) y caja negra (particiones, valores límite: 0, 10, 4,99 y 5) · unitarias (drivers, stubs, mocks), integración (descendente, ascendente, sándwich, big bang), sistema, aceptación (alfa, beta) · funcionales, rendimiento, carga, estrés, usabilidad, accesibilidad, seguridad, regresión, humo, estáticas · TDD, BDD, JUnit, pytest, Selenium, JMeter, JaCoCo, CI.
6. **Aplicación en el aula**: 0487 y 0485 · requisitos ISO/IEC 25010, McCabe, valores límite de la nota, JUnit y pytest, cobertura, SonarQube y GitHub Actions · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: calidad, factores, métricas, pruebas · I: 48 → 52/56 → 23–27/30 → 59 · N: código probado y CI; tester/QA como salida + reflexión: la prueba antes que el código.
