# Tema 58. Ayudas automatizadas para el desarrollo de software (herramientas CASE). Tipos. Estructura. Prestaciones

**Parada 5 · Despacho de dirección** · Sigla del índice: **C-T-E-P** («CASE Te Echa una Pata»): Concepto, Tipos, Estructura, Prestaciones.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-58.pdf)

## Índice

- 1\. Introducción
- 2\. Las herramientas CASE
    - 2.1. Concepto y evolución
    - 2.2. Objetivos, ventajas e inconvenientes
- 3\. Tipos de herramientas CASE
    - 3.1. Según la fase del ciclo de vida
    - 3.2. Según su función
    - 3.3. Según su integración
- 4\. Estructura de un entorno CASE
    - 4.1. El repositorio
    - 4.2. Componentes y niveles de integración
    - 4.3. Estándares de intercambio
- 5\. Prestaciones
    - 5.1. Modelado y diagramación
    - 5.2. Generación de código e ingeniería inversa
    - 5.3. Documentación, validación y gestión
    - 5.4. Las ayudas automatizadas actuales
- 6\. Selección e implantación de herramientas CASE
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. El software que los trata es tan grande que no puede desarrollarse solo con papel y un editor de texto: dibujar los modelos, mantenerlos coherentes con el código, generar documentación, controlar las versiones y probar en cada cambio exige ayudas automatizadas. Esas ayudas son las herramientas CASE, que hoy van desde los modeladores UML hasta los asistentes de programación con inteligencia artificial.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el despacho de dirección, el equipo de la aplicación de notas dibuja el diagrama entidad-relación en una herramienta que genera el script SQL, el diagrama de clases que genera el esqueleto en Java, guarda todo en un repositorio Git y deja que la integración continua compile y pruebe cada cambio.

Para ello, el tema se estructura en los siguientes apartados: el concepto y la evolución de las herramientas CASE; sus tipos; la estructura de un entorno CASE; sus prestaciones; su selección e implantación; y, por último, su aplicación en el aula.

## 2. Las herramientas CASE

### 2.1. Concepto y evolución

**CASE** (*Computer Aided Software Engineering*, ingeniería del software asistida por ordenador) es el conjunto de **herramientas y métodos** que automatizan o ayudan en las actividades del **ciclo de vida del software** (tema 48), desde la planificación hasta el mantenimiento.

Evolución:

- **Años setenta**: ensambladores, compiladores, editores y depuradores aislados.
- **Años ochenta**: herramientas de **diagramación** para el análisis y diseño estructurado (DFD, entidad-relación) y **generadores de código** y de informes, con productos como Excelerator, IEW de Knowledgeware o Oracle Designer.
- **Años noventa**: herramientas **orientadas a objetos** basadas en UML (Rational Rose) y **entornos integrados** con repositorio común (I-CASE).
- **Desde 2000**: **entornos de desarrollo integrados** (IDE) como Eclipse, NetBeans, IntelliJ IDEA o Visual Studio, **desarrollo dirigido por modelos** (MDA), control de versiones distribuido, **integración y entrega continuas**, plataformas *low-code* y, desde 2021, **asistentes de programación con inteligencia artificial**.

### 2.2. Objetivos, ventajas e inconvenientes

**Objetivos**: mejorar la **productividad** y la **calidad** del software, automatizar tareas repetitivas, aplicar una **metodología** de forma uniforme, facilitar la **reutilización** y el **mantenimiento**, y mantener la **coherencia** entre modelos, código y documentación.

**Ventajas**:

- Diagramas y documentación normalizados y siempre actualizados.
- Validación automática de los modelos (detecta inconsistencias).
- Generación de código y de esquemas de bases de datos, con menos errores.
- Trabajo en equipo sobre un repositorio común.
- Menor coste de mantenimiento y mejor trazabilidad entre requisitos, diseño y código.

**Inconvenientes**:

- Coste de las licencias y de la **formación**.
- **Curva de aprendizaje** y resistencia al cambio.
- **Dependencia** del fabricante y problemas de interoperabilidad.
- Riesgo de dedicar más esfuerzo al modelo que al producto o de generar código difícil de mantener.
- No sustituyen el criterio del equipo: una herramienta no arregla un mal análisis.

## 3. Tipos de herramientas CASE

### 3.1. Según la fase del ciclo de vida

- **Upper CASE** (U-CASE) o de alto nivel: ayudan en la **planificación**, el **análisis de requisitos** y el **modelado del negocio** y conceptual (diagramas de casos de uso, entidad-relación, flujo de datos).
- **Middle CASE** (M-CASE) o de nivel medio: ayudan en el **análisis y el diseño** (diagramas de clases, de estructura, diseño lógico de datos e interfaces).
- **Lower CASE** (L-CASE) o de bajo nivel: ayudan en la **construcción**, las **pruebas**, la implantación y el **mantenimiento** (generadores de código, compiladores, depuradores, herramientas de pruebas).
- **I-CASE** o integradas: cubren **todo el ciclo de vida** con un repositorio común.

### 3.2. Según su función

Clasificación de Pressman, entre otras:

- De **planificación y gestión de proyectos**: estimación, planificación y seguimiento (MS Project, Jira, GitHub Projects) (tema 59).
- De **gestión de requisitos**: captura y trazabilidad (IBM DOORS, Jama).
- De **modelado y análisis**: diagramas UML y entidad-relación (StarUML, Visual Paradigm, Enterprise Architect, Modelio, MySQL Workbench, PlantUML).
- De **diseño de interfaces** y prototipado (Figma, Penpot, Scene Builder) (tema 54).
- De **programación**: editores, compiladores, intérpretes y **IDE** (IntelliJ IDEA, Eclipse, Visual Studio Code, NetBeans, PyCharm).
- **Generadores de código** y de aplicaciones, y plataformas *low-code* (OutSystems, Mendix, Power Apps).
- De **pruebas y calidad**: JUnit, pytest, Selenium, JMeter, SonarQube (tema 57).
- De **gestión de la configuración y de versiones**: Git, GitHub, GitLab.
- De **construcción y despliegue**: Maven, Gradle, pip, Docker, GitHub Actions, Jenkins.
- De **documentación**: Javadoc, Doxygen, Sphinx, MkDocs (tema 30).
- De **ingeniería inversa y reingeniería** y de **mantenimiento**.

### 3.3. Según su integración

- **Herramientas** aisladas: automatizan una tarea concreta.
- **Bancos de trabajo** (*workbenches*): conjunto integrado de herramientas para una fase o una actividad (por ejemplo, el análisis y diseño).
- **Entornos** de ingeniería del software: integran varios bancos de trabajo para todo el proceso, sobre un repositorio común.

Otra clasificación distingue las herramientas **verticales** (una fase) y **horizontales** (transversales a todas las fases, como la documentación o la gestión de la configuración).

## 4. Estructura de un entorno CASE

### 4.1. El repositorio

El **repositorio** o **diccionario de datos** del entorno es su núcleo: una **base de datos** que almacena todos los elementos del proyecto, como requisitos, modelos, diagramas, especificaciones, código, pruebas y documentación, y sus **relaciones**. Funciones:

- **Integridad** y **coherencia** entre los modelos (si se renombra una clase, cambia en todos los diagramas).
- **Compartir** la información entre herramientas y entre las personas del equipo.
- **Control de versiones**, de **configuración** y de **accesos**.
- **Metamodelo**: la descripción de los tipos de elementos que puede guardar y sus reglas.
- **Trazabilidad** de requisitos a diseño, código y pruebas.

Hoy ese papel lo cumplen en gran parte los **repositorios Git** junto con plataformas como GitHub o GitLab, que unen el código, las incidencias, la documentación y la integración continua.

### 4.2. Componentes y niveles de integración

Una arquitectura típica tiene, de abajo arriba:

1. La **plataforma** de hardware y sistema operativo.
2. El **sistema de gestión del repositorio** y de los objetos.
3. Un **marco de integración** con servicios comunes.
4. Las **herramientas** CASE.
5. Una **interfaz de usuario** homogénea.

Niveles de **integración** (Wasserman):

- **De datos**: las herramientas comparten la información a través del repositorio o de formatos comunes.
- **De control**: unas herramientas pueden activar a otras (al guardar el código, se lanzan las pruebas).
- **De presentación**: interfaz común y coherente.
- **De proceso**: las herramientas siguen una misma metodología.
- **De plataforma**: funcionan sobre la misma infraestructura.

Los IDE actuales consiguen esta integración con **extensiones** o **complementos** (*plugins*) y con protocolos como el **Language Server Protocol** (LSP).

### 4.3. Estándares de intercambio

- **UML** y **XMI** (XML Metadata Interchange) del OMG, para intercambiar modelos entre herramientas.
- **MOF** (Meta-Object Facility) para describir metamodelos, y **MDA** (*Model Driven Architecture*) del OMG, que transforma modelos independientes de la plataforma (**PIM**) en modelos específicos (**PSM**) y en código.
- **BPMN** para los procesos de negocio.
- **SQL DDL** para los esquemas de datos y **OpenAPI** para las interfaces REST.
- **ISO/IEC 14102** (evaluación y selección de herramientas CASE) e **ISO/IEC 14471** (adopción de herramientas CASE).

## 5. Prestaciones

### 5.1. Modelado y diagramación

- Editores gráficos de diagramas **UML** (casos de uso, clases, secuencia, estados, actividad, componentes, despliegue) (tema 56), **entidad-relación** (tema 50), **DFD** y diagramas de estructura (tema 52), **BPMN** y diagramas de arquitectura.
- **Validación** de las reglas de la notación y de la coherencia entre diagramas.
- **Diagramas como código** con PlantUML o Mermaid, que se versionan junto al proyecto.

### 5.2. Generación de código e ingeniería inversa

- **Ingeniería directa**: generar código a partir de los modelos, como el esqueleto de las clases Java o el script SQL DDL desde el diagrama de datos.
- **Ingeniería inversa**: obtener los modelos a partir del código o de una base de datos existente, por ejemplo el diagrama de una base de datos heredada.
- **Ingeniería de ida y vuelta** (*round-trip*): mantener sincronizados modelo y código en ambos sentidos.
- **Reingeniería**: reestructurar un sistema existente, apoyada por la **refactorización** automática de los IDE.
- Generadores de **interfaces**, de **informes**, de **API** (desde OpenAPI) y de **pruebas**.

```sql
-- Script generado por la herramienta a partir del diagrama ER de la aplicación de notas
CREATE TABLE modulo (cod_modulo CHAR(4) PRIMARY KEY, nombre VARCHAR(80) NOT NULL);
```

### 5.3. Documentación, validación y gestión

- **Generación automática de documentación** e informes del repositorio (diccionario de datos, especificaciones), y documentación del código con Javadoc, Doxygen o Sphinx.
- **Análisis estático** del código, métricas y detección de errores (SonarQube, linters como Checkstyle o Ruff) (tema 57).
- **Ejecución y cobertura de pruebas**.
- **Gestión de la configuración**, de versiones, de incidencias y de cambios.
- **Integración continua**: compilación, pruebas y despliegue automáticos en cada cambio.
- **Gestión del proyecto** y trazabilidad de los requisitos.

### 5.4. Las ayudas automatizadas actuales

- **IDE** con autocompletado inteligente, depuración, refactorización, control de versiones y terminal integrados.
- **Contenedores** (Docker) y **entornos de desarrollo en la nube** (GitHub Codespaces).
- **DevOps** y **CI/CD** (GitHub Actions, GitLab CI, Jenkins) e infraestructura como código.
- **Plataformas *low-code* y *no-code***, herederas de los generadores de aplicaciones.
- **Asistentes de programación con inteligencia artificial** (como GitHub Copilot o los asistentes basados en grandes modelos de lenguaje): sugieren código, explican fragmentos, generan pruebas y documentación. Exigen **revisar** siempre lo que proponen, cuidar la **seguridad** y la **propiedad intelectual** y cumplir el **Reglamento (UE) 2024/1689 de inteligencia artificial**.

## 6. Selección e implantación de herramientas CASE

- **Criterios de selección** (ISO/IEC 14102): cobertura del ciclo de vida y de la metodología, notaciones soportadas, integración y estándares de intercambio, facilidad de uso, rendimiento, soporte multiusuario, coste y licencias (software libre o privativo), soporte del fabricante y comunidad.
- **Implantación** (ISO/IEC 14471): estudio de necesidades, prueba piloto en un proyecto real, formación del equipo, adaptación a la metodología de la organización y evaluación de los resultados.
- En la Administración pública, **Métrica v3** recomienda el uso de herramientas que soporten sus técnicas, y se favorece el **software libre** y la reutilización a través del **Centro de Transferencia de Tecnología** (CTT).

## 7. Aplicación en el aula

Estos contenidos se trabajan en el módulo 0487 Entornos de Desarrollo de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado dibuja los diagramas de casos de uso y de clases de la aplicación en una herramienta CASE libre, genera el esqueleto del código en Java, obtiene por ingeniería inversa el diagrama de su base de datos, configura un proyecto en IntelliJ IDEA o Visual Studio Code con Git, Maven y pruebas, prepara una integración continua en GitHub Actions y analiza de forma crítica qué propone un asistente de inteligencia artificial y qué errores comete. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: guías visuales de instalación, proyectos de partida configurados y ampliación con la comparación entre dos herramientas según la ISO/IEC 14102.

## 8. Conclusión

Como hemos visto, las herramientas CASE automatizan o ayudan en todas las actividades del ciclo de vida del software, desde los primeros diagramadores hasta los IDE, la integración continua y los asistentes de inteligencia artificial; se clasifican según la fase (upper, middle, lower e I-CASE), su función y su grado de integración; se estructuran alrededor de un repositorio común con distintos niveles de integración y estándares como UML, XMI y MDA; y ofrecen prestaciones de modelado, generación de código, ingeniería inversa, documentación, validación, pruebas y gestión, que deben seleccionarse e implantarse con criterio. Este tema no puede entenderse de forma aislada: da soporte a las metodologías y al ciclo de vida del tema 48, a los modelos de los temas 50, 52, 53 y 56, a las interfaces del tema 54, a las utilidades de desarrollo del tema 29, a la calidad y las pruebas del tema 57 y a la gestión de proyectos del tema 59, de modo que la aplicación que lleva la nota de la alumna se construye con un equipo bien equipado. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Entornos de Desarrollo de DAM y DAW, porque las empresas esperan que sepan trabajar desde el primer día con un IDE, Git, la integración continua y las herramientas de modelado. Como reflexión personal, enseñar a usar un asistente de inteligencia artificial con espíritu crítico es hoy tan importante como enseñar a programar, porque la herramienta propone, pero la responsabilidad sigue siendo de quien firma el código.

## 9. Bibliografía, webgrafía y normativa

- Pressman, R. S.; Maxim, B. R. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Sommerville, I. *Ingeniería de software*. Pearson.
- Piattini, M. y otros. *Análisis y diseño de aplicaciones informáticas de gestión*. Ra-Ma.
- Wasserman, A. I. (1990). «Tool Integration in Software Engineering Environments». *Software Engineering Environments*, Springer.
- OMG: UML, XMI, MOF y MDA (omg.org); ISO/IEC 14102 e ISO/IEC 14471; Métrica v3 (administracionelectronica.gob.es); Centro de Transferencia de Tecnología.
- Reglamento (UE) 2024/1689, de inteligencia artificial.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el software es demasiado grande para papel y editor · E: el ER genera el SQL, el diagrama de clases genera Java, Git y la integración continua prueban cada cambio · S: C-T-E-P.
2. **CASE**: ingeniería del software asistida por ordenador · años 70 herramientas sueltas, 80 diagramadores y generadores, 90 UML e I-CASE, 2000 IDE, MDA, CI/CD, low-code, IA · objetivos: productividad, calidad, metodología, coherencia · ventajas y inconvenientes (coste, curva, dependencia).
3. **Tipos**: upper (planificación, requisitos, conceptual), middle (análisis y diseño), lower (construcción, pruebas, mantenimiento), I-CASE · por función: gestión, requisitos, modelado, interfaces, IDE, generadores, pruebas, versiones, despliegue, documentación, reingeniería · herramientas, bancos de trabajo, entornos · verticales y horizontales.
4. **Estructura**: repositorio (integridad, compartir, versiones, metamodelo, trazabilidad; hoy Git y GitHub) · plataforma, gestor del repositorio, marco de integración, herramientas, interfaz · integración de datos, control, presentación, proceso, plataforma (Wasserman); plugins y LSP · UML, XMI, MOF, MDA (PIM → PSM), BPMN, OpenAPI, ISO/IEC 14102 y 14471.
5. **Prestaciones**: modelado y validación, diagramas como código · ingeniería directa, inversa, de ida y vuelta, reingeniería y refactorización · documentación automática, análisis estático, pruebas, configuración, CI · IDE, Docker, Codespaces, DevOps, low-code, asistentes de IA (revisar, seguridad, Reglamento 2024/1689).
6. **Selección e implantación**: criterios ISO/IEC 14102, piloto, formación y evaluación (ISO/IEC 14471) · Métrica v3, software libre y CTT.
7. **Aplicación en el aula**: 0487 · casos de uso y clases en una herramienta CASE, generar Java, ingeniería inversa de la base de datos, IDE + Git + Maven + GitHub Actions, IA con espíritu crítico · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: concepto, tipos, estructura, prestaciones · I: 48 → 50/52/53/56 → 54 → 29 → 57 → 59 · N: IDE, Git y CI desde el primer día + reflexión: la IA propone, la responsabilidad es de quien firma.
