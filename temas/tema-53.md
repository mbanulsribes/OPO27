# Tema 53. Diseño lógico de datos. Transformación del modelo conceptual a modelos lógicos. Análisis relacional de datos. Documentación

**Parada 4 · Secretaría** · Sigla del índice: **D-T-A-D** («De Tablas A Datos»): Diseño lógico, Transformación, Análisis relacional, Documentación.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-53.pdf)

## Índice

- 1\. Introducción
- 2\. El diseño lógico de datos
    - 2.1. Del modelo conceptual al modelo lógico
    - 2.2. Modelos lógicos de datos
- 3\. El modelo relacional
    - 3.1. Estructura: relaciones, atributos y dominios
    - 3.2. Claves
    - 3.3. Restricciones de integridad
- 4\. Transformación del modelo conceptual al modelo lógico
    - 4.1. Transformación de entidades y atributos
    - 4.2. Transformación de relaciones
    - 4.3. Transformación de jerarquías y entidades débiles
    - 4.4. Transformación a otros modelos lógicos
- 5\. Análisis relacional de datos
    - 5.1. Anomalías y dependencias funcionales
    - 5.2. Formas normales
    - 5.3. Desnormalización
- 6\. Documentación
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Un buen modelo conceptual describe la realidad, pero no se puede guardar tal cual en un sistema gestor: hay que traducirlo a un modelo lógico, casi siempre el relacional, y comprobar que no tenga redundancias que provoquen datos contradictorios. Un mal diseño lógico se paga después con errores, duplicados y consultas lentas.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En la secretaría, el diagrama entidad-relación de la aplicación de notas se convierte en tablas como ESTUDIANTE, MÓDULO y CALIFICACIÓN, con sus claves primarias y ajenas, y se normaliza para que el nombre de la alumna se guarde una sola vez y la nota no pueda quedar asignada a una matrícula inexistente.

Para ello, el tema se estructura en los siguientes apartados: el diseño lógico de datos; el modelo relacional; la transformación del modelo conceptual al lógico; el análisis relacional de datos mediante la normalización; la documentación; y, por último, su aplicación en el aula.

## 2. El diseño lógico de datos

### 2.1. Del modelo conceptual al modelo lógico

El diseño de una base de datos sigue tres fases:

1. **Diseño conceptual**: el modelo entidad-relación, independiente de la tecnología (tema 50).
2. **Diseño lógico**: transforma el esquema conceptual en un esquema adaptado a un **tipo de sistema gestor** (relacional, de documentos…), pero todavía independiente de un producto concreto.
3. **Diseño físico**: decide los ficheros, índices, particiones y parámetros de un sistema gestor concreto (tema 55).

El diseño lógico tiene dos etapas: la **transformación** del esquema conceptual y la **optimización** o refinamiento con la **normalización**, teniendo en cuenta las transacciones más frecuentes. En **Métrica v3** forma parte del proceso **DSI**, con la técnica de **normalización** y el modelo lógico de datos normalizado.

### 2.2. Modelos lógicos de datos

- **Jerárquico** (IMS de IBM): datos en árboles padre-hijo.
- **En red** (CODASYL): grafos de registros enlazados.
- **Relacional** (**Codd**, 1970): datos en **tablas** relacionadas por valores. Es el dominante (MySQL, MariaDB, PostgreSQL, Oracle, SQL Server).
- **Orientado a objetos** y **objeto-relacional** (PostgreSQL, Oracle).
- **NoSQL**: de **documentos** (MongoDB), **clave-valor** (Redis), **columnas** (Cassandra) y **grafos** (Neo4j).

## 3. El modelo relacional

### 3.1. Estructura: relaciones, atributos y dominios

- Una **relación** (tabla) es un conjunto de **tuplas** (filas) con los mismos **atributos** (columnas).
- Cada atributo toma valores de un **dominio**: el conjunto de valores atómicos permitidos.
- **Grado**: número de atributos; **cardinalidad**: número de tuplas.
- **Esquema** de la relación (intensión): ESTUDIANTE(NIA, nombre, apellidos, fecha_nac); **instancia** (extensión): las filas en un momento dado.
- Propiedades: no hay tuplas repetidas, no importa el orden de filas ni de columnas y los valores son **atómicos**.

### 3.2. Claves

- **Superclave**: conjunto de atributos que identifica cada tupla de forma única.
- **Clave candidata**: superclave mínima.
- **Clave primaria** (PK): la candidata elegida; no admite nulos.
- **Claves alternativas**: las candidatas no elegidas (restricción UNIQUE).
- **Clave ajena** o foránea (FK): atributo que referencia la clave primaria de otra relación (o de la misma).
- Claves **naturales** (el NIA) frente a **sustitutas** o artificiales (un identificador autonumérico).

### 3.3. Restricciones de integridad

- **Inherentes** al modelo: no hay tuplas repetidas, los valores son atómicos.
- **De entidad**: ningún atributo de la clave primaria puede ser nulo.
- **Referencial**: el valor de una clave ajena debe existir en la relación referenciada o ser nulo. Acciones ante el borrado o la modificación: **RESTRICT** o **NO ACTION**, **CASCADE**, **SET NULL** y **SET DEFAULT**.
- **Semánticas** o de usuario: **NOT NULL**, **UNIQUE**, **CHECK** (la nota entre 0 y 10), **valores por defecto**, **disparadores** (*triggers*) y **aserciones**.

## 4. Transformación del modelo conceptual al modelo lógico

### 4.1. Transformación de entidades y atributos

- Cada **entidad** se transforma en una **tabla** con sus atributos; el **identificador** pasa a ser la **clave primaria**.
- Los **atributos compuestos** se descomponen en sus atributos simples.
- Los **atributos multivaluados** generan una **nueva tabla** con la clave de la entidad (TELÉFONO(NIA, teléfono)).
- Los **atributos derivados** normalmente no se guardan (la media se calcula), salvo por rendimiento.
- Los **atributos opcionales** admiten nulos.

### 4.2. Transformación de relaciones

- **Relación 1:N**: la clave primaria del lado 1 se **propaga** como clave ajena a la tabla del lado N. Un GRUPO tiene N ESTUDIANTES: ESTUDIANTE(NIA, …, cod_grupo FK).
- **Relación 1:1**: se propaga la clave de una tabla a la otra (normalmente hacia la de participación obligatoria) o, si ambas son totales, se pueden **fusionar** en una sola tabla.
- **Relación N:M**: genera una **tabla nueva** cuya clave primaria es la combinación de las claves de las entidades participantes, con sus atributos propios. La nota: CALIFICACIÓN(NIA FK, cod_modulo FK, evaluacion, nota), con clave primaria (NIA, cod_modulo, evaluacion).
- **Relaciones ternarias** o de grado mayor: siempre una tabla nueva con las claves de todas las entidades, y la clave primaria según las cardinalidades.
- **Relaciones reflexivas**: clave ajena a la propia tabla (1:N) o tabla nueva (N:M).
- Las **cardinalidades mínimas** se traducen en NOT NULL y en restricciones adicionales.

```sql
CREATE TABLE calificacion (
  nia        CHAR(8)      NOT NULL REFERENCES estudiante(nia) ON DELETE CASCADE,
  cod_modulo CHAR(4)      NOT NULL REFERENCES modulo(cod_modulo),
  evaluacion SMALLINT     NOT NULL CHECK (evaluacion BETWEEN 1 AND 3),
  nota       DECIMAL(4,2) CHECK (nota BETWEEN 0 AND 10),
  PRIMARY KEY (nia, cod_modulo, evaluacion)
);
```

### 4.3. Transformación de jerarquías y entidades débiles

**Jerarquías** de generalización y especialización (PERSONA en ESTUDIANTE, PROFESORADO y FAMILIAR). Hay tres opciones:

1. **Una tabla para el supertipo y otra por subtipo**, con la misma clave primaria, que es también clave ajena. Es la más general.
2. **Solo tablas de los subtipos**, que repiten los atributos comunes; sirve si la jerarquía es total y exclusiva.
3. **Una única tabla** con todos los atributos y un atributo **discriminante** del tipo; sencilla, pero con muchos nulos.

**Entidades débiles**: su tabla incluye la clave primaria de la entidad fuerte como clave ajena, que forma parte de su clave primaria si la dependencia es de identificación, normalmente con borrado en cascada.

### 4.4. Transformación a otros modelos lógicos

- **Objeto-relacional**: tipos estructurados, colecciones y referencias.
- **NoSQL de documentos**: se diseña a partir de las **consultas**; las relaciones 1:N pequeñas se **incrustan** (las notas dentro del documento del estudiante) y las grandes o N:M se **referencian**. Se acepta cierta redundancia a cambio de rendimiento.
- **Grafos**: entidades como nodos y relaciones como aristas con propiedades.

## 5. Análisis relacional de datos

El **análisis relacional** o **normalización** (Codd) comprueba y mejora el esquema para eliminar **redundancias** y **anomalías**.

### 5.1. Anomalías y dependencias funcionales

En una tabla mal diseñada como NOTAS(NIA, nombre, cod_modulo, nombre_modulo, nota):

- **Anomalía de inserción**: no se puede dar de alta un módulo hasta que tenga una nota.
- **Anomalía de modificación**: cambiar el nombre de la alumna obliga a cambiar todas sus filas; si se olvida una, hay datos contradictorios.
- **Anomalía de borrado**: al borrar la última nota de un módulo se pierde el propio módulo.

Una **dependencia funcional** X → Y indica que cada valor de X determina un único valor de Y (NIA → nombre).

- **Completa**: Y depende de todo X y no de una parte.
- **Parcial**: Y depende solo de una parte de la clave.
- **Transitiva**: X → Y y Y → Z, luego X → Z, sin que Y sea clave.
- Las **dependencias multivaluadas** (X →→ Y) y de **combinación** están en la base de la 4FN y la 5FN.
- Los **axiomas de Armstrong** (reflexividad, aumento, transitividad) permiten deducir dependencias y calcular el **cierre**.

### 5.2. Formas normales

| Forma normal | Condición | Se elimina |
| --- | --- | --- |
| **1FN** | Todos los atributos son atómicos; no hay grupos repetitivos | Atributos multivaluados |
| **2FN** | 1FN y todo atributo no clave depende de **toda** la clave | Dependencias parciales |
| **3FN** | 2FN y ningún atributo no clave depende de otro no clave | Dependencias transitivas |
| **FNBC** (Boyce-Codd) | Todo determinante es clave candidata | Determinantes que no son clave |
| **4FN** | FNBC y sin dependencias multivaluadas no triviales | Dependencias multivaluadas |
| **5FN** | Sin dependencias de combinación no implicadas por las claves | Dependencias de combinación |

La tabla NOTAS anterior, con clave (NIA, cod_modulo), no está en 2FN porque nombre depende solo de NIA y nombre_modulo solo de cod_modulo. Se descompone en ESTUDIANTE(NIA, nombre), MÓDULO(cod_modulo, nombre_modulo) y CALIFICACIÓN(NIA, cod_modulo, nota). La descomposición debe ser **sin pérdida de información** (la reunión natural devuelve la tabla original) y, a ser posible, **conservar las dependencias**. En la práctica se suele llegar a la **3FN** o la **FNBC**.

Truco: en 3FN, cada atributo no clave depende «de la clave, de toda la clave y nada más que de la clave» (Kent).

### 5.3. Desnormalización

En ocasiones se introduce **redundancia controlada** para mejorar el rendimiento de las consultas más frecuentes: guardar la nota media en el expediente, tablas resumen, vistas materializadas o los modelos **en estrella** de los almacenes de datos. Debe justificarse, documentarse y mantenerse coherente con disparadores o procesos periódicos.

## 6. Documentación

La documentación del diseño lógico debe recoger:

- El **esquema relacional** completo: tablas, atributos, claves primarias, alternativas y ajenas (con notación textual o un **diagrama relacional**).
- El **diccionario de datos**: tipo, dominio, nulos, valores por defecto y descripción de cada atributo.
- Las **restricciones de integridad** y las acciones referenciales.
- La **correspondencia** con el modelo conceptual y las decisiones de transformación (por ejemplo, la opción elegida para cada jerarquía).
- El **análisis de normalización**, con las dependencias funcionales y la forma normal alcanzada, y la justificación de cualquier desnormalización.
- El **script DDL** en SQL que crea el esquema, guardado con **control de versiones** y **migraciones** (Flyway, Liquibase).
- Herramientas: **MySQL Workbench**, **Oracle SQL Developer Data Modeler**, **pgModeler**, **DBeaver** y **dbdiagram.io**, con ingeniería directa e inversa (tema 58), y generadores de documentación como SchemaSpy.

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0484 Bases de Datos de DAM y DAW y 0372 Gestión de Bases de Datos de ASIR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado transforma el diagrama entidad-relación de la aplicación en el esquema relacional, decide cómo resolver la jerarquía de personas, normaliza hasta la 3FN una hoja de cálculo real de notas con sus anomalías, escribe el script SQL con las claves y las restricciones CHECK y comprueba la integridad referencial insertando datos de prueba. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de transformación, ejemplos resueltos paso a paso y ampliación con la versión en documentos de MongoDB.

## 8. Conclusión

Como hemos visto, el diseño lógico de datos transforma el esquema conceptual en un esquema adaptado a un tipo de sistema gestor, sobre todo el relacional de Codd, con sus relaciones, dominios, claves y restricciones de integridad; aplica reglas para transformar entidades, atributos, relaciones 1:1, 1:N y N:M, jerarquías y entidades débiles, también hacia modelos NoSQL; analiza el resultado con las dependencias funcionales y las formas normales hasta la 3FN o la FNBC, desnormalizando solo de forma justificada; y lo documenta con el esquema, el diccionario de datos y el script DDL. Este tema no puede entenderse de forma aislada: parte del modelo conceptual del tema 50, se completa con el diseño físico del tema 55, se apoya en las herramientas CASE del tema 58 y se usa desde los programas de los temas 23 a 27 y desde las interfaces del tema 54, de modo que la nota de la alumna queda guardada una sola vez, en su sitio y sin contradicciones. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Bases de Datos de DAM y DAW y en Gestión de Bases de Datos de ASIR, porque casi toda aplicación empresarial depende de una base de datos bien diseñada, y es además el problema de SQL del ejercicio práctico. Como reflexión personal, cuando el alumnado normaliza una hoja de cálculo real llena de duplicados entiende por qué el orden en los datos es una forma de respeto hacia quien los usará después.

## 9. Bibliografía, webgrafía y normativa

- Codd, E. F. (1970). «A Relational Model of Data for Large Shared Data Banks». *Communications of the ACM*.
- Date, C. J. *Introducción a los sistemas de bases de datos*. Pearson.
- Elmasri, R.; Navathe, S. B. *Fundamentos de sistemas de bases de datos*. Pearson.
- De Miguel, A.; Piattini, M.; Marcos, E. *Diseño de bases de datos relacionales*. Ra-Ma.
- Kent, W. (1983). «A Simple Guide to Five Normal Forms in Relational Database Theory». *Communications of the ACM*.
- ISO/IEC 9075 (SQL); Métrica v3: técnica de normalización (administracionelectronica.gob.es); documentación de PostgreSQL y MySQL.
- Reglamento (UE) 2016/679 (RGPD) y Ley Orgánica 3/2018 (LOPDGDD), por los datos personales del alumnado.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; un mal diseño lógico se paga con duplicados y errores · E: el ER se convierte en ESTUDIANTE, MÓDULO y CALIFICACIÓN; el nombre una vez, sin notas huérfanas · S: D-T-A-D.
2. **Diseño lógico**: conceptual → lógico → físico · transformación + optimización (normalización) · Métrica v3: DSI · jerárquico, red, relacional (Codd 1970), OO y objeto-relacional, NoSQL (documentos, clave-valor, columnas, grafos).
3. **Relacional**: relación, tupla, atributo, dominio, grado, cardinalidad, esquema e instancia · superclave, candidata, primaria, alternativa, ajena; natural o sustituta · integridad de entidad, referencial (RESTRICT, CASCADE, SET NULL, SET DEFAULT), semánticas (NOT NULL, UNIQUE, CHECK, triggers).
4. **Transformación**: entidad → tabla, identificador → PK; compuestos se descomponen; multivaluados → tabla; derivados no · 1:N propaga la clave al lado N · 1:1 propaga o fusiona · N:M tabla nueva con clave compuesta (CALIFICACIÓN) · ternarias y reflexivas · jerarquías: supertipo + subtipos, solo subtipos o tabla única con discriminante · débiles con clave de la fuerte · documentos: incrustar o referenciar.
5. **Análisis relacional**: anomalías de inserción, modificación y borrado · dependencias funcionales completa, parcial, transitiva; multivaluadas; Armstrong · 1FN atómicos, 2FN sin parciales, 3FN sin transitivas, FNBC determinantes clave, 4FN, 5FN · sin pérdida y conservando dependencias · «la clave, toda la clave y nada más que la clave» · desnormalización justificada.
6. **Documentación**: esquema relacional, diccionario, restricciones, correspondencia con el ER, normalización, DDL con versiones y migraciones · Workbench, Data Modeler, pgModeler, DBeaver, SchemaSpy.
7. **Aplicación en el aula**: 0484 y 0372 · transformar el ER de la aplicación de notas, normalizar una hoja real a 3FN, script SQL con CHECK, probar la integridad · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: lógico, relacional, transformación, normalización, documentación · I: 50 → 55 → 58 → 23–27 y 54 · N: toda aplicación tiene base de datos; el problema SQL del práctico + reflexión: el orden en los datos es respeto.
