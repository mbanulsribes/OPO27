# Tema 50. Análisis de sistemas: modelización conceptual de datos. Técnicas descriptivas. Documentación

**Parada 5 · Despacho de dirección** · Sigla del índice: **A-M-T-D** («Analizo, Modelo, Trazo, Documento»): Análisis, Modelización conceptual, Técnicas descriptivas, Documentación.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-50.pdf)

## Índice

- 1\. Introducción
- 2\. Análisis de sistemas
    - 2.1. Concepto y objetivos
    - 2.2. El análisis en el ciclo de vida
- 3\. Modelización conceptual de los datos
    - 3.1. Niveles de abstracción
    - 3.2. Modelos de datos
- 4\. Técnicas descriptivas
    - 4.1. Modelo entidad-relación
        - 4.1.1. Entidades
        - 4.1.2. Relaciones
        - 4.1.3. Atributos
        - 4.1.4. Extensiones del modelo entidad-relación
        - 4.1.5. Proceso de creación del modelo conceptual
        - 4.1.6. Herramientas de modelización conceptual
    - 4.2. Otras técnicas descriptivas
- 5\. Documentación
    - 5.1. Proceso de documentación
    - 5.2. Herramientas de documentación
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Antes de guardar un solo dato hay que entender qué información maneja la organización y cómo se relaciona: un error en esta fase arrastra problemas a todo el sistema. La modelización conceptual de datos describe esa realidad de forma independiente de cualquier tecnología, con un lenguaje que entienden tanto el equipo técnico como las personas usuarias.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el despacho de dirección, al analizar la aplicación de notas, se descubre que una nota no existe sola: pertenece a una alumna, en un módulo, en una evaluación, la pone un profesor o profesora y la consulta una familia. El modelo conceptual dibuja todas estas entidades y relaciones antes de construir nada.

Para ello, el tema se estructura en los siguientes apartados: el análisis de sistemas; la modelización conceptual de los datos; las técnicas descriptivas, en especial el modelo entidad-relación; la documentación; y, por último, su aplicación en el aula.

## 2. Análisis de sistemas

### 2.1. Concepto y objetivos

El **análisis de sistemas** es la fase del desarrollo en la que se estudia el sistema actual y las necesidades de la organización para especificar **qué** debe hacer el nuevo sistema, sin decidir todavía **cómo**. Objetivos:

- Comprender el dominio del problema y la organización.
- Obtener y especificar los **requisitos** funcionales y no funcionales.
- Construir los **modelos** del sistema: de **datos** (este tema), de **procesos** o tratamientos (tema 49) y, en el enfoque orientado a objetos, de clases y casos de uso (tema 56).
- Validar los modelos con las personas usuarias.

Técnicas de obtención de información: entrevistas, cuestionarios, observación, revisión de documentos, reuniones JAD (diseño conjunto de aplicaciones) y prototipos.

### 2.2. El análisis en el ciclo de vida

El análisis sigue al estudio de viabilidad y precede al diseño (tema 48). En **Métrica v3**, corresponde al proceso **ASI** (Análisis del Sistema de Información), cuyas actividades incluyen definir el sistema, establecer los requisitos, identificar los subsistemas, **elaborar el modelo de datos** y el de procesos, definir las interfaces y validar el análisis. El modelo conceptual obtenido se transforma después en el **modelo lógico** relacional en el diseño (tema 53).

## 3. Modelización conceptual de los datos

### 3.1. Niveles de abstracción

La arquitectura **ANSI/SPARC** (1975) distingue tres niveles para describir los datos:

- **Externo**: la visión de cada grupo de personas usuarias.
- **Conceptual**: la descripción global de todos los datos de la organización y sus relaciones, **independiente** del sistema gestor y del hardware.
- **Interno** o físico: cómo se almacenan.

La modelización conceptual trabaja en el nivel conceptual y busca representar fielmente la realidad, de forma comprensible y estable.

### 3.2. Modelos de datos

Un **modelo de datos** es un conjunto de conceptos, reglas y notaciones para describir los datos (estructura), sus relaciones, sus restricciones de integridad y, a veces, sus operaciones.

- **Modelos conceptuales**: de alto nivel, para el análisis: **entidad-relación** (Chen, 1976) y su versión extendida, y los diagramas de clases UML.
- **Modelos lógicos**: dependen del tipo de sistema gestor: **relacional** (Codd, 1970), jerárquico, en red, orientado a objetos y modelos NoSQL (documentos, clave-valor, columnas y grafos).
- **Modelos físicos**: estructuras de almacenamiento e índices (tema 55).

## 4. Técnicas descriptivas

### 4.1. Modelo entidad-relación

Propuesto por **Peter Chen** en 1976, es la técnica más utilizada para el modelo conceptual. Representa la realidad mediante entidades, relaciones y atributos en un **diagrama entidad-relación** (DER).

#### 4.1.1. Entidades

Una **entidad** es un objeto real o abstracto del que interesa guardar información y que se distingue de los demás: Alumna o Alumno, Módulo, Profesorado, Evaluación. Se representa con un **rectángulo**.

- Un **tipo de entidad** agrupa todas las ocurrencias con las mismas características; cada **ocurrencia** es un elemento concreto.
- **Entidad fuerte**: existe por sí misma.
- **Entidad débil**: depende de otra para existir (doble rectángulo); su dependencia puede ser **de existencia** o **de identificación**. Por ejemplo, la Evaluación de un curso concreto.

#### 4.1.2. Relaciones

Una **relación** es una asociación entre entidades: un profesor o profesora *imparte* un módulo; una alumna *obtiene* una nota en un módulo. Se representa con un **rombo**.

- **Grado**: número de entidades que participan: **unaria** o reflexiva (una entidad consigo misma), **binaria** (la más habitual), **ternaria** o de grado mayor.
- **Cardinalidad** o tipo de correspondencia: número máximo de ocurrencias de una entidad asociadas a otra: **1:1**, **1:N** y **N:M**.
- **Participación** o cardinalidades mínima y máxima de cada entidad, como (0,1), (1,1), (0,N) o (1,N). Una alumna puede estar matriculada en (1,N) módulos y un módulo tiene (0,N) estudiantes.
- Las relaciones también pueden tener **atributos**: la nota es un atributo de la relación entre Alumna y Módulo (con la Evaluación).

#### 4.1.3. Atributos

Un **atributo** es una propiedad de una entidad o relación (elipse o círculo), con un **dominio** de valores posibles.

- **Identificador** o **clave**: atributo o conjunto de atributos que identifica cada ocurrencia de forma única (subrayado), como el NIA; puede haber **claves candidatas** y **alternativas**.
- **Simples** o **compuestos** (dirección: calle, número, código postal).
- **Monovaluados** o **multivaluados** (varios teléfonos de contacto).
- **Obligatorios** u **opcionales**.
- **Derivados**: se calculan a partir de otros (la nota media, la edad).

#### 4.1.4. Extensiones del modelo entidad-relación

El **modelo entidad-relación extendido** (EER) añade:

- **Generalización y especialización** (jerarquías **es un**, con un triángulo): la entidad Persona se especializa en Estudiante, Profesorado y Familia. Pueden ser **totales o parciales** y **exclusivas o solapadas**, y los subtipos **heredan** los atributos del supertipo.
- **Agregación**: una relación se trata como una entidad para relacionarla con otra.
- **Restricciones** entre relaciones: exclusividad, inclusión y exclusión.
- **Dimensión temporal** de los datos.

#### 4.1.5. Proceso de creación del modelo conceptual

1. Estudiar los requisitos y el **enunciado** o el dominio del problema.
2. **Identificar las entidades** (suelen ser los sustantivos importantes).
3. **Identificar las relaciones** (suelen ser los verbos) y su grado.
4. Determinar las **cardinalidades** y participaciones.
5. Identificar los **atributos** y los **identificadores**.
6. Detectar **jerarquías** y entidades débiles.
7. Dibujar el **diagrama** y comprobar que no hay redundancias.
8. **Validar** el modelo con las personas usuarias y documentar las restricciones que el diagrama no recoge.

Se puede seguir una estrategia **descendente** (de lo general a lo concreto), **ascendente**, **de dentro hacia fuera** o **mixta**.

#### 4.1.6. Herramientas de modelización conceptual

Herramientas CASE y de diagramación (tema 58): **MySQL Workbench**, **Oracle SQL Developer Data Modeler**, **draw.io** (diagrams.net), **Lucidchart**, **DIA**, **ERDPlus**, StarUML y Visual Paradigm. Algunas generan automáticamente el modelo lógico y el código SQL, aplicando la **ingeniería directa**, o reconstruyen el modelo desde una base de datos existente (**ingeniería inversa**).

### 4.2. Otras técnicas descriptivas

- **Notaciones alternativas** del diagrama entidad-relación: la de **Chen** (rombos para las relaciones), la de **pata de gallo** (*crow's foot*, de Martin) y la de **Barker**, muy usadas en las herramientas.
- **Diagramas de clases UML**, que en el enfoque orientado a objetos sustituyen al diagrama entidad-relación (tema 56).
- **Diccionario de datos**: descripción textual de cada entidad, atributo, dominio y relación.
- **Normalización**, que se aplica ya en el diseño lógico (tema 53) para eliminar redundancias.

## 5. Documentación

### 5.1. Proceso de documentación

La documentación del modelo conceptual forma parte de la **especificación del análisis** y debe permitir que otra persona entienda y mantenga el modelo. Incluye:

- El **diagrama entidad-relación** completo.
- El **diccionario de datos**: para cada entidad, su descripción, atributos, identificador y volumen estimado; para cada atributo, su dominio, si es obligatorio y su descripción; para cada relación, sus entidades, grado, cardinalidades y atributos.
- Las **restricciones semánticas** que el diagrama no puede expresar (por ejemplo, que una nota esté entre 0 y 10).
- Las **decisiones** tomadas y sus razones, y el **control de versiones** del modelo.
- La **validación** firmada o aprobada por las personas usuarias.

En Métrica v3, el modelo de datos es un producto del proceso ASI y debe cumplir las normas de documentación del proyecto.

### 5.2. Herramientas de documentación

- Las propias **herramientas CASE**, que generan informes y el diccionario de datos a partir del modelo.
- Procesadores de texto y wikis, y documentación como código en **Markdown** con control de versiones en **Git**.
- Generadores de documentación de bases de datos (como SchemaSpy) a partir del esquema.
- Plantillas normalizadas del proyecto y, en su caso, de la metodología.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0484 Bases de Datos y 0487 Entornos de Desarrollo de DAM y DAW, y 0372 Gestión de Bases de Datos de ASIR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado entrevista al «cliente» (el profesorado y una familia), identifica las entidades, relaciones y atributos de la aplicación, dibuja el diagrama entidad-relación extendido con la jerarquía de personas y la nota como atributo de la relación entre estudiante, módulo y evaluación, lo dibuja también con una herramienta CASE y redacta su diccionario de datos con las restricciones. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: enunciados graduados, plantillas del diccionario y ampliación con la transformación al modelo relacional.

## 7. Conclusión

Como hemos visto, el análisis de sistemas especifica qué debe hacer el sistema, y la modelización conceptual describe sus datos en el nivel conceptual, independiente de la tecnología, sobre todo con el modelo entidad-relación de Chen y sus extensiones, siguiendo un proceso ordenado y con herramientas CASE, y documentándolo con el diagrama, el diccionario de datos y las restricciones. Este tema no puede entenderse de forma aislada: forma parte del ciclo de vida y de metodologías como Métrica v3 (tema 48), se complementa con el diseño de funciones (tema 52) y con el análisis orientado a objetos (tema 56), y sus entidades acaban convertidas en estructuras de datos y clases en el aula de programación (temas 11 y 27), donde la nota de la alumna se guarda antes de viajar al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Bases de Datos y Entornos de Desarrollo de DAM y DAW, porque saber traducir lo que pide un cliente a un modelo claro es lo que distingue a un buen analista. Como reflexión personal, entrevistar a un cliente real, aunque sea un compañero o compañera de clase en ese papel, enseña al alumnado que el análisis empieza por escuchar.

## 8. Bibliografía, webgrafía y normativa

- Chen, P. P. (1976). «The Entity-Relationship Model: Toward a Unified View of Data». *ACM Transactions on Database Systems*.
- Elmasri, R.; Navathe, S. B. *Fundamentos de sistemas de bases de datos*. Pearson.
- De Miguel, A.; Piattini, M.; Marcos, E. *Diseño de bases de datos relacionales*. Ra-Ma.
- Silberschatz, A.; Korth, H. F.; Sudarshan, S. *Fundamentos de bases de datos*. McGraw-Hill.
- Métrica versión 3: proceso ASI y técnica del modelo entidad-relación extendido (administracionelectronica.gob.es).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; entender antes de guardar · E: una nota pertenece a una alumna, en un módulo, en una evaluación, la pone el profesorado y la ve la familia · S: A-M-T-D.
2. **Análisis**: qué y no cómo · comprender, requisitos, modelos de datos y procesos, validar · entrevistas, cuestionarios, observación, JAD, prototipos · Métrica v3: proceso ASI.
3. **Modelización conceptual**: ANSI/SPARC: externo, conceptual, interno · modelo de datos = estructura + relaciones + restricciones · conceptuales (ER, UML), lógicos (relacional de Codd 1970, NoSQL), físicos.
4. **Técnicas**: ER de Chen 1976 · entidad (rectángulo), fuerte/débil (existencia, identificación) · relación (rombo), grado unaria/binaria/ternaria, cardinalidad 1:1, 1:N, N:M, participación (0,1), (1,N), atributos de relación · atributos (elipse), identificador subrayado, simple/compuesto, mono/multivaluado, derivado · EER: generalización/especialización (total/parcial, exclusiva/solapada), agregación, restricciones · proceso en 8 pasos · Workbench, Data Modeler, draw.io, ERDPlus · Chen, pata de gallo, Barker, UML, diccionario de datos.
5. **Documentación**: diagrama + diccionario + restricciones + decisiones + versiones + validación · CASE, Markdown y Git, SchemaSpy, plantillas.
6. **Aplicación en el aula**: 0484, 0487, 0372 · entrevista al cliente, ER extendido de la aplicación de notas, herramienta CASE y diccionario · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: análisis, modelo conceptual, ER, documentación · I: 48 → 52 → 56 → 11/27 · N: traducir al cliente, buen analista + reflexión: el análisis empieza por escuchar.
