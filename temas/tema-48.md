# Tema 48. Ingeniería del software. Ciclo de desarrollo del software. Tipos de ciclos de desarrollo. Metodologías de desarrollo. Características distintivas de las principales metodologías de desarrollo utilizadas en la Unión Europea

**Parada 5 · Despacho de dirección** · Sigla del índice: **I-C-M-E** («Ideas Claras, Método Europeo»): Ingeniería del software, Ciclos, Metodologías, Europa.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-48.pdf)

## Índice

- 1\. Introducción
- 2\. Ingeniería del software
    - 2.1. Concepto y origen
    - 2.2. Elementos y principios
- 3\. Ciclos de desarrollo del software
    - 3.1. Etapas del desarrollo del software
    - 3.2. Modelos de ciclo de vida
        - 3.2.1. Modelo en cascada
        - 3.2.2. Modelo en V
        - 3.2.3. Modelos incremental e iterativo
        - 3.2.4. Modelo en espiral
        - 3.2.5. Prototipos y desarrollo rápido
- 4\. Metodologías de desarrollo
    - 4.1. Metodologías tradicionales
        - 4.1.1. RUP
        - 4.1.2. MSF
    - 4.2. Metodologías ágiles
        - 4.2.1. Manifiesto y prácticas habituales
        - 4.2.2. Scrum
        - 4.2.3. Programación extrema (XP)
        - 4.2.4. Kanban y DevOps
- 5\. Metodologías utilizadas en la Unión Europea
    - 5.1. Merise
    - 5.2. SSADM
    - 5.3. Métrica versión 3
    - 5.4. Otras referencias europeas
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. El software que los gestiona es cada vez más grande y crítico, y ya no puede construirse de forma artesanal: necesita un proceso ordenado, con fases, métodos y herramientas, igual que cualquier otra ingeniería. Sin ese proceso, los proyectos se retrasan, cuestan más de lo previsto o no hacen lo que se necesitaba.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Antes de que ese viaje fuera posible, en el despacho de dirección alguien tuvo que decidir que el instituto necesitaba una aplicación de notas, recoger qué querían el profesorado y las familias, elegir cómo organizar el proyecto y planificar su análisis, diseño, programación, pruebas e implantación. Esa es la tarea de la ingeniería del software.

Para ello, el tema se estructura en los siguientes apartados: la ingeniería del software; los ciclos de desarrollo y sus tipos; las metodologías de desarrollo, tradicionales y ágiles; las metodologías utilizadas en la Unión Europea; y, por último, su aplicación en el aula.

## 2. Ingeniería del software

### 2.1. Concepto y origen

La **ingeniería del software** es la aplicación de un enfoque sistemático, disciplinado y cuantificable al desarrollo, la operación y el mantenimiento del software (definición del IEEE, norma 610.12). El término se popularizó en la **conferencia de la OTAN de 1968** en Garmisch, como respuesta a la **crisis del software**: proyectos que se retrasaban, superaban su presupuesto, tenían errores y eran difíciles de mantener.

El **software** no es solo el programa: incluye los datos, la documentación y los procedimientos. A diferencia del hardware, no se desgasta, pero se deteriora con los cambios, y su mayor coste suele estar en el **mantenimiento**.

### 2.2. Elementos y principios

Pressman describe la ingeniería del software como una tecnología en capas:

- **Compromiso con la calidad** como base (tema 57).
- **Proceso**: el marco de trabajo y sus fases.
- **Métodos**: cómo hacer cada tarea técnica (análisis, diseño, pruebas).
- **Herramientas**: soporte automatizado, como las herramientas CASE o los entornos integrados.

Principios: abstracción, modularidad (tema 26), ocultación de información, separación de responsabilidades, reutilización, verificación continua y gestión del cambio. El cuerpo de conocimientos de la disciplina está recogido en la guía **SWEBOK** del IEEE, y los procesos del ciclo de vida, en la norma **ISO/IEC/IEEE 12207**.

## 3. Ciclos de desarrollo del software

El **ciclo de vida del software** es el conjunto de etapas por las que pasa un producto desde que se concibe hasta que se retira.

### 3.1. Etapas del desarrollo del software

1. **Planificación** y estudio de viabilidad (tema 59).
2. **Análisis de requisitos**: qué debe hacer el sistema; requisitos funcionales y no funcionales (temas 50 y 51).
3. **Diseño**: cómo lo hará; arquitectura, datos, funciones e interfaces (temas 52 y 56).
4. **Codificación** o implementación (temas 23 a 27).
5. **Pruebas**: unitarias, de integración, de sistema y de aceptación (temas 30 y 57).
6. **Implantación** o despliegue, con formación de las personas usuarias.
7. **Mantenimiento**: **correctivo** (corregir errores), **adaptativo** (adaptarse a cambios del entorno), **perfectivo** (mejorar) y **preventivo**.

La **documentación** y la **gestión de la configuración** acompañan a todas las etapas.

### 3.2. Modelos de ciclo de vida

#### 3.2.1. Modelo en cascada

Propuesto por **Royce** (1970): las etapas se suceden de forma lineal y cada una empieza cuando termina la anterior, con documentación al final de cada fase. Es fácil de planificar y controlar, pero rígido: los requisitos deben estar claros desde el principio y el cliente no ve el producto hasta el final. Su versión con **realimentación** permite volver a fases anteriores.

#### 3.2.2. Modelo en V

Variante del modelo en cascada que asocia cada fase de desarrollo con una fase de prueba: los requisitos con las pruebas de aceptación, el diseño del sistema con las de sistema, el diseño de la arquitectura con las de integración y el diseño detallado con las unitarias. Pone el acento en la **verificación y validación**.

#### 3.2.3. Modelos incremental e iterativo

- **Incremental**: el producto se entrega por partes funcionales (incrementos), cada una con su ciclo; el cliente dispone pronto de una versión útil.
- **Iterativo**: el producto completo se refina en sucesivas versiones.
- La combinación de ambos es la base de las metodologías ágiles y de RUP.

#### 3.2.4. Modelo en espiral

Propuesto por **Boehm** (1986): el desarrollo avanza en vueltas de una espiral, y cada vuelta tiene cuatro sectores: determinar objetivos, **analizar los riesgos**, desarrollar y probar, y planificar la siguiente vuelta. Es adecuado para proyectos grandes y con mucha incertidumbre.

#### 3.2.5. Prototipos y desarrollo rápido

- **Prototipado**: se construye una versión simplificada para validar los requisitos con el cliente; puede ser **desechable** o **evolutivo**.
- **Desarrollo rápido de aplicaciones** (RAD): ciclos muy cortos con herramientas de generación de código, y hoy plataformas *low-code*.

## 4. Metodologías de desarrollo

Una **metodología** define qué hacer, cómo, cuándo y quién en cada fase: procesos, actividades, roles, técnicas y productos.

### 4.1. Metodologías tradicionales

Planificación detallada, mucha documentación y procesos bien definidos. Adecuadas para proyectos grandes, con requisitos estables o en sectores regulados.

#### 4.1.1. RUP

El **Proceso Unificado de Rational** (Jacobson, Booch y Rumbaugh) es iterativo e incremental, **dirigido por casos de uso**, **centrado en la arquitectura** y basado en **UML** (tema 56). Tiene cuatro **fases** (inicio, elaboración, construcción y transición) y disciplinas como el modelado del negocio, los requisitos, el análisis y diseño, la implementación, las pruebas y el despliegue, que se reparten de forma distinta en cada fase.

#### 4.1.2. MSF

**Microsoft Solutions Framework**: marco de Microsoft con un modelo de equipo de roles iguales (gestión del producto, del programa, desarrollo, pruebas, experiencia de usuario y entrega) y un proceso por fases con hitos: visión, planificación, desarrollo, estabilización y despliegue. Sus versiones más recientes incorporan prácticas ágiles.

### 4.2. Metodologías ágiles

#### 4.2.1. Manifiesto y prácticas habituales

El **Manifiesto Ágil** (2001) valora más a **las personas y sus interacciones** que los procesos y las herramientas, el **software que funciona** que la documentación exhaustiva, la **colaboración con el cliente** que la negociación de contratos, y la **respuesta al cambio** que seguir un plan; y lo desarrolla en doce principios.

Prácticas habituales: entregas frecuentes en iteraciones cortas, historias de usuario, reuniones diarias breves, equipos autoorganizados y multidisciplinares, integración continua, pruebas automatizadas, desarrollo guiado por pruebas (TDD) y mejora continua mediante retrospectivas.

#### 4.2.2. Scrum

Marco ágil (Schwaber y Sutherland, guía oficial de 2020) para desarrollar productos complejos en iteraciones llamadas **sprints**, de una a cuatro semanas.

- **Roles**: ***product owner*** (maximiza el valor y gestiona la pila del producto), ***scrum master*** (facilita y elimina impedimentos) y **desarrolladores**.
- **Eventos**: planificación del sprint, **reunión diaria** (15 minutos), revisión del sprint y retrospectiva.
- **Artefactos**: **pila del producto** (*product backlog*), **pila del sprint** e **incremento**, con su definición de terminado.

#### 4.2.3. Programación extrema (XP)

Propuesta por **Kent Beck** (1999). Valores: comunicación, simplicidad, realimentación, valentía y respeto. Prácticas: **programación en parejas**, **TDD**, integración continua, **refactorización**, diseño simple, propiedad colectiva del código, entregas pequeñas, estándares de código, cliente en el sitio y ritmo sostenible.

#### 4.2.4. Kanban y DevOps

- **Kanban**: gestión visual del flujo de trabajo con un tablero (pendiente, en curso, hecho), limitando el trabajo en curso.
- **Lean**: eliminar desperdicios.
- **DevOps**: une desarrollo y operaciones con automatización, **integración y entrega continuas** (CI/CD) y supervisión, para desplegar con frecuencia y fiabilidad.
- **Marcos ágiles a escala**, como SAFe, para grandes organizaciones.

| | Tradicionales | Ágiles |
| --- | --- | --- |
| Planificación | Detallada al inicio | Adaptativa por iteraciones |
| Requisitos | Estables y cerrados | Cambiantes, priorizados |
| Documentación | Exhaustiva | La necesaria |
| Cliente | Al principio y al final | Durante todo el proyecto |
| Entregas | Al final | Frecuentes |
| Adecuadas para | Proyectos grandes y regulados | Entornos cambiantes y equipos pequeños |

## 5. Metodologías utilizadas en la Unión Europea

En Europa, las administraciones públicas crearon metodologías estructuradas para ordenar el desarrollo de sus sistemas de información.

### 5.1. Merise

Metodología francesa de los años setenta y ochenta, impulsada por el Ministerio de Industria de Francia. Su rasgo distintivo es que separa el tratamiento de los **datos** y de los **procesos** en tres niveles de abstracción: **conceptual** (qué), **organizativo o lógico** (quién, cuándo, dónde) y **físico** (cómo). Su modelo conceptual de datos es muy similar al modelo entidad-relación (tema 50).

### 5.2. SSADM

**Structured Systems Analysis and Design Method**, metodología del Gobierno del Reino Unido (1981), obligatoria durante años en su Administración. Es estructurada y en cascada, y se distingue por usar tres vistas complementarias del sistema: el **modelado lógico de datos**, los **diagramas de flujo de datos** y la **historia de la vida de las entidades**, en una serie de módulos y etapas con productos definidos.

### 5.3. Métrica versión 3

Metodología del **Consejo Superior de Administración Electrónica** del Gobierno de España (versión de 2001), pensada para el desarrollo de sistemas en la Administración pública. Rasgos distintivos:

- Cubre tanto el **desarrollo estructurado** como el **orientado a objetos**.
- Se organiza en **procesos**: **Planificación de Sistemas de Información** (PSI) y **Desarrollo** (estudio de viabilidad EVS, análisis ASI, diseño DSI, construcción CSI e implantación y aceptación IAS), además de **Mantenimiento** (MSI).
- Incluye **interfaces** transversales: gestión de proyectos, aseguramiento de la calidad, seguridad y gestión de la configuración.
- Define actividades, tareas, productos, técnicas y participantes, y se apoya en las normas ISO/IEC 12207 e ISO/IEC 15504.

### 5.4. Otras referencias europeas

- **PM²**: metodología de gestión de proyectos de la **Comisión Europea** (2016), que combina buenas prácticas tradicionales con una guía ágil (PM² Agile), de uso libre.
- Otras metodologías nacionales históricas: **V-Modell** (Alemania), **Euromethod** (marco europeo para la contratación de sistemas de información) y **PRINCE2** (gestión de proyectos, Reino Unido).
- En la actualidad, las administraciones europeas combinan estas metodologías con prácticas ágiles y con los requisitos de seguridad e interoperabilidad (Esquema Nacional de Seguridad y Esquema Nacional de Interoperabilidad en España).

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0487 Entornos de Desarrollo y en el módulo de Proyecto intermodular de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado organiza el desarrollo de la aplicación como un proyecto real: compara qué modelo de ciclo de vida y qué metodología convienen, redacta la pila del producto con historias de usuario del profesorado y las familias, y trabaja en sprints de dos semanas con Scrum, con sus roles rotativos, un tablero Kanban en GitHub Projects y una revisión con el «cliente» al final de cada sprint. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de historias de usuario, roles adaptados a cada estudiante y ampliación con la comparación entre Scrum y Métrica v3.

## 7. Conclusión

Como hemos visto, la ingeniería del software aplica un enfoque sistemático al desarrollo; organiza el ciclo de vida en etapas con modelos como la cascada, la V, el incremental, la espiral o los prototipos; lo concreta en metodologías tradicionales como RUP y MSF o ágiles como Scrum, XP, Kanban y DevOps; y, en Europa, en metodologías públicas como Merise, SSADM, Métrica v3 y PM². Este tema no puede entenderse de forma aislada: es el marco que ordena todo el desarrollo de la aplicación que recibe la nota de la alumna, desde el análisis de los datos (tema 50) y el diseño de funciones y de objetos (temas 52 y 56) hasta la programación (temas 23 a 27), la calidad y las pruebas (temas 30 y 57) y la gestión del proyecto (tema 59). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Entornos de Desarrollo y en el Proyecto intermodular de DAM y DAW, porque las empresas de desarrollo trabajan con metodologías, y casi todas con prácticas ágiles. Como reflexión personal, vivir un proyecto con sprints, revisiones y retrospectivas enseña al alumnado a trabajar en equipo, a recibir críticas y a mejorar, competencias tan valiosas como saber programar.

## 8. Bibliografía, webgrafía y normativa

- Pressman, R. S.; Maxim, B. R. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Sommerville, I. *Ingeniería de software*. Pearson.
- Schwaber, K.; Sutherland, J. *La Guía de Scrum* (2020). scrumguides.org.
- Beck, K. *Extreme Programming Explained*. Addison-Wesley.
- Boehm, B. W. (1988). «A Spiral Model of Software Development and Enhancement». *IEEE Computer*.
- Manifiesto por el Desarrollo Ágil de Software (agilemanifesto.org); SWEBOK v4 (IEEE); ISO/IEC/IEEE 12207.
- Métrica versión 3 (Portal de Administración Electrónica, administracionelectronica.gob.es); PM² (Comisión Europea).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el software ya no puede ser artesanal · E: dirección decide la aplicación de notas, recoge requisitos, elige metodología y planifica · S: I-C-M-E.
2. **Ingeniería del software**: enfoque sistemático, disciplinado y cuantificable (IEEE 610.12) · OTAN 1968, crisis del software · software = programas + datos + documentación; el coste está en el mantenimiento · capas de Pressman: calidad, proceso, métodos, herramientas · principios · SWEBOK, ISO/IEC/IEEE 12207.
3. **Ciclos**: planificación, análisis, diseño, codificación, pruebas, implantación, mantenimiento (correctivo, adaptativo, perfectivo, preventivo) · cascada (Royce 1970), V (verificación), incremental e iterativo, espiral (Boehm, riesgos), prototipos desechables o evolutivos, RAD y low-code.
4. **Metodologías**: tradicionales: RUP (casos de uso, arquitectura, UML; inicio, elaboración, construcción, transición), MSF (roles iguales, fases con hitos) · ágiles: Manifiesto 2001 (personas, software que funciona, colaboración, cambio), Scrum (product owner, scrum master, desarrolladores; sprint, reunión diaria, revisión, retrospectiva; pilas e incremento), XP (Beck; parejas, TDD, refactorización), Kanban, Lean, DevOps y CI/CD · tabla comparativa.
5. **Unión Europea**: Merise (Francia; datos y procesos; conceptual, organizativo, físico) · SSADM (Reino Unido; datos lógicos, DFD, historia de vida de entidades) · Métrica v3 (España; estructurado y OO; PSI, EVS, ASI, DSI, CSI, IAS, MSI; interfaces: proyectos, calidad, seguridad, configuración) · PM² (Comisión Europea), V-Modell, Euromethod, PRINCE2.
6. **Aplicación en el aula**: 0487 y Proyecto intermodular · la aplicación de notas como proyecto Scrum: pila con historias de usuario, sprints, Kanban, revisión con el cliente · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: ingeniería, ciclos, metodologías, Europa · I: 50 → 52/56 → 23–27 → 30/57 → 59 · N: las empresas trabajan con metodologías ágiles + reflexión: trabajar en equipo y mejorar.
