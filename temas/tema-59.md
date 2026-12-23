# Tema 59. Gestión y control de proyectos informáticos. Estimación de recursos. Planificación temporal y organizativa. Seguimiento

**Parada 5 · Despacho de dirección** · Sigla del índice: **G-E-P-S** («Gestiono, Estimo, Planifico y Sigo»): Gestión, Estimación, Planificación, Seguimiento.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-59.pdf)

## Índice

- 1\. Introducción
- 2\. Gestión de proyectos informáticos
    - 2.1. Concepto de proyecto y de gestión
    - 2.2. Ciclo de vida del proyecto y áreas de conocimiento
    - 2.3. Marcos y metodologías de gestión
- 3\. Estimación de recursos
    - 3.1. Técnicas de estimación
    - 3.2. Modelos algorítmicos: COCOMO
    - 3.3. Estimación ágil
- 4\. Planificación temporal y organizativa
    - 4.1. Estructura de descomposición del trabajo
    - 4.2. Planificación temporal: Gantt, PERT y CPM
    - 4.3. Planificación organizativa
    - 4.4. Gestión de riesgos
- 5\. Seguimiento y control
    - 5.1. Seguimiento del avance
    - 5.2. Gestión del valor ganado
    - 5.3. Seguimiento ágil, cambios y cierre
    - 5.4. Herramientas de gestión de proyectos
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Muchos proyectos informáticos fracasan no por razones técnicas, sino por una mala gestión: estimaciones optimistas, planes poco realistas, riesgos que nadie vigiló o cambios sin control. La gestión de proyectos aporta las técnicas para entregar el sistema con el alcance, el plazo, el coste y la calidad acordados.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Para que ese viaje sea posible en la primera evaluación, en el despacho de dirección alguien tiene que estimar cuánto esfuerzo costará la aplicación de notas, planificar las tareas y quién las hace, prever los riesgos y seguir el avance cada semana hasta su puesta en marcha.

Para ello, el tema se estructura en los siguientes apartados: la gestión de proyectos informáticos; la estimación de recursos; la planificación temporal y organizativa; el seguimiento y control; y, por último, su aplicación en el aula.

## 2. Gestión de proyectos informáticos

### 2.1. Concepto de proyecto y de gestión

Un **proyecto** es un esfuerzo **temporal** que se lleva a cabo para crear un producto, servicio o resultado **único** (PMI). Tiene un inicio y un final, unos objetivos y unos recursos limitados. La **gestión de proyectos** es la aplicación de conocimientos, habilidades, herramientas y técnicas a las actividades del proyecto para cumplir sus requisitos.

Debe equilibrar la **triple restricción**: **alcance**, **tiempo** y **coste**, con la **calidad** en el centro; si cambia uno, cambian los demás. La persona que dirige el proyecto (**jefa o jefe de proyecto**) planifica, coordina al equipo, se comunica con las partes interesadas y toma decisiones.

### 2.2. Ciclo de vida del proyecto y áreas de conocimiento

Los **grupos de procesos** de dirección son: **inicio** (acta de constitución, partes interesadas), **planificación**, **ejecución**, **seguimiento y control** y **cierre**.

Las **áreas de conocimiento** clásicas del PMBOK son la gestión de la integración, el alcance, el cronograma, los costes, la calidad, los recursos, las comunicaciones, los riesgos, las adquisiciones y las partes interesadas. La 7.ª edición del PMBOK (2021) las reorganiza en **principios** y **dominios de desempeño**, con un enfoque más adaptativo.

### 2.3. Marcos y metodologías de gestión

- **PMBOK** del **Project Management Institute** (PMI), con la certificación PMP.
- **PRINCE2** (Reino Unido): basada en procesos, temas y principios, y en la justificación continua del negocio.
- **PM²** de la Comisión Europea y la interfaz de **gestión de proyectos** de **Métrica v3** (tema 48).
- **ISO 21502**: guía de gestión de proyectos.
- **Marcos ágiles**: **Scrum** y **Kanban** (tema 48), donde el alcance es variable y el tiempo y el coste son fijos por iteración.

## 3. Estimación de recursos

Estimar es predecir el **tamaño**, el **esfuerzo** (personas-mes), el **plazo** y el **coste** del proyecto, además de los recursos materiales (equipos, licencias, servidores). Se hace al principio y se **refina** a medida que se conoce más el proyecto (el **cono de incertidumbre** de Boehm).

### 3.1. Técnicas de estimación

- **Juicio de expertos** y **método Delphi**: varias personas expertas estiman de forma anónima y se repiten las rondas hasta llegar a un consenso.
- **Por analogía**: con datos de proyectos similares ya terminados.
- **Descendente** (de la estimación global a las partes) y **ascendente** (se estima cada tarea y se suman).
- **Estimación de tres valores** o **PERT**: con una estimación optimista (O), una más probable (M) y una pesimista (P), la duración esperada es **(O + 4M + P) / 6**.
- **Basadas en el tamaño**: líneas de código o **puntos de función** (tema 57), convertidos en esfuerzo con la productividad histórica.
- **Modelos algorítmicos** o paramétricos.

### 3.2. Modelos algorítmicos: COCOMO

El **modelo constructivo de costes** (COCOMO) de **Boehm** (1981) estima el esfuerzo a partir del tamaño en miles de líneas de código (KLOC):

- **Esfuerzo** = a · (KLOC)^b, en personas-mes, y **tiempo de desarrollo** = c · (Esfuerzo)^d.
- Los coeficientes dependen del **modo** del proyecto: **orgánico** (pequeño, equipo con experiencia), **semiacoplado** (intermedio) y **empotrado** (restricciones fuertes de hardware o de requisitos).
- Hay tres niveles: **básico**, **intermedio** (añade 15 **factores de coste** o multiplicadores) y **detallado**.
- **COCOMO II** (2000) se adapta al desarrollo moderno y permite partir de puntos de función o de puntos objeto.

Otros modelos son el de **Putnam** (SLIM) y la estimación por **puntos de casos de uso**.

### 3.3. Estimación ágil

- Se estima el tamaño relativo de las **historias de usuario** en **puntos de historia**, con la serie de Fibonacci.
- **Planning poker**: cada persona del equipo muestra una carta a la vez y se debate cuando hay diferencias.
- **Tallas de camiseta** (S, M, L, XL) para estimaciones rápidas.
- La **velocidad** (puntos completados por sprint) permite prever cuántos sprints harán falta.

## 4. Planificación temporal y organizativa

### 4.1. Estructura de descomposición del trabajo

La **EDT** (*work breakdown structure*, WBS) descompone de forma jerárquica el alcance del proyecto en **entregables** y **paquetes de trabajo** que se pueden estimar, asignar y controlar. Para la aplicación de notas: análisis, diseño, módulo de notas, módulo de avisos a las familias, pruebas, formación del profesorado e implantación. Se acompaña de un **diccionario de la EDT** y de la lista de **hitos**.

### 4.2. Planificación temporal: Gantt, PERT y CPM

1. Definir las **actividades** de cada paquete de trabajo y su **duración**.
2. Establecer las **dependencias**: fin-inicio (la más habitual), inicio-inicio, fin-fin e inicio-fin, con posibles adelantos y retrasos.
3. Construir la **red del proyecto** y calcular el calendario.

- **Diagrama de Gantt** (Henry Gantt): barras horizontales sobre una escala de tiempo, con dependencias e hitos. Es muy visual y sirve para comunicar y seguir el avance.
- **PERT** (Marina de EE. UU., 1958): red de actividades con duraciones probabilísticas (estimación de tres valores), que permite calcular la probabilidad de terminar en una fecha.
- **CPM**, el **método del camino crítico** (DuPont, 1957): calcula para cada actividad su inicio y fin más tempranos y más tardíos y su **holgura**. El **camino crítico** es la secuencia de actividades con holgura cero: si una se retrasa, se retrasa todo el proyecto.
- **Compresión del calendario**: **intensificación** (*crashing*, añadir recursos) y **ejecución rápida** (*fast tracking*, solapar actividades). La **ley de Brooks** advierte que añadir personas a un proyecto retrasado lo retrasa aún más.

### 4.3. Planificación organizativa

- **Estructura organizativa**: funcional, por proyectos o matricial.
- **Roles** del equipo: dirección del proyecto, análisis, diseño, desarrollo, pruebas, sistemas; y en Scrum, *product owner*, *scrum master* y desarrolladores.
- **Matriz de asignación de responsabilidades** (RACI): quién es **responsable**, quién **rinde cuentas** (*accountable*), a quién se **consulta** y a quién se **informa** de cada tarea.
- **Nivelación de recursos**: evitar sobreasignaciones ajustando las fechas dentro de la holgura.
- **Plan de comunicaciones** con las partes interesadas (dirección, profesorado, familias) y gestión del **presupuesto**.

### 4.4. Gestión de riesgos

Un **riesgo** es un evento incierto que, si ocurre, afecta a los objetivos del proyecto. Proceso:

1. **Identificar** los riesgos (tormenta de ideas, listas de comprobación): requisitos cambiantes, baja de una persona clave, retrasos del proveedor, fallos de seguridad.
2. **Analizarlos**: **probabilidad** por **impacto** en una **matriz de riesgos**.
3. **Planificar la respuesta**: **evitar**, **transferir**, **mitigar** o **aceptar**, con planes de contingencia.
4. **Seguirlos** y actualizar el **registro de riesgos** durante todo el proyecto.

El modelo en espiral de Boehm sitúa el análisis de riesgos en el centro de cada iteración (tema 48).

## 5. Seguimiento y control

### 5.1. Seguimiento del avance

Consiste en **comparar lo planificado con lo real** y tomar **medidas correctoras**:

- Establecer una **línea base** del alcance, del cronograma y del coste.
- Recoger el avance con **reuniones de seguimiento**, partes de trabajo e informes de estado.
- Controlar los **hitos** y las **desviaciones** de plazo y coste.
- Usar **indicadores** y cuadros de mando (semáforos de estado).

### 5.2. Gestión del valor ganado

La **gestión del valor ganado** (EVM) integra el alcance, el tiempo y el coste:

- **PV** (valor planificado): coste presupuestado del trabajo previsto hasta la fecha.
- **EV** (valor ganado): coste presupuestado del trabajo realmente realizado.
- **AC** (coste real): lo que realmente se ha gastado.
- **Variación del cronograma** SV = EV − PV y **variación del coste** CV = EV − AC (negativas indican retraso o sobrecoste).
- **Índices**: SPI = EV / PV y CPI = EV / AC (menores que 1, mal).
- **Estimación a la conclusión**: EAC = BAC / CPI, donde BAC es el presupuesto total.

Ejemplo: si se planificó haber hecho trabajo por 10.000 € (PV), se ha hecho trabajo por 8.000 € (EV) y se han gastado 9.000 € (AC), SPI = 0,8 (retraso) y CPI ≈ 0,89 (sobrecoste).

### 5.3. Seguimiento ágil, cambios y cierre

- **Seguimiento ágil**: la **reunión diaria**, el **gráfico de trabajo pendiente** (*burndown*) y el de trabajo completado (*burnup*), la velocidad del equipo y el tablero **Kanban**, con su **diagrama de flujo acumulado** y el tiempo de ciclo.
- **Control integrado de cambios**: toda petición de cambio se registra, se evalúa su impacto en el alcance, el plazo y el coste, y se aprueba o rechaza (comité de control de cambios), junto con la **gestión de la configuración** (versiones con Git).
- **Cierre**: aceptación formal de los entregables, liberación de los recursos, archivo de la documentación y **lecciones aprendidas** (o retrospectiva) para los proyectos futuros.

### 5.4. Herramientas de gestión de proyectos

- Planificación clásica: **Microsoft Project**, **ProjectLibre** y **GanttProject** (libres).
- Gestión ágil y colaborativa: **Jira**, **GitHub Projects**, **GitLab**, **Trello**, **Taiga** y **OpenProject**.
- Comunicación y documentación: wikis, Teams o Slack y hojas de cálculo para los cálculos de valor ganado.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos de Proyecto intermodular de DAM, DAW y ASIR y en 0487 Entornos de Desarrollo, y en el módulo transversal de Itinerario personal para la empleabilidad. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado elabora la EDT de la aplicación, estima las tareas con el método PERT y con planning poker, construye el diagrama de Gantt y calcula el camino crítico en GanttProject, reparte los roles con una matriz RACI, redacta un registro de riesgos y sigue el proyecto en GitHub Projects con un gráfico burndown y un pequeño cálculo de valor ganado al final de cada sprint. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de EDT y de riesgos, roles adaptados a cada estudiante y ampliación con una estimación por COCOMO.

## 7. Conclusión

Como hemos visto, la gestión de proyectos informáticos equilibra el alcance, el tiempo y el coste con marcos como el PMBOK, PRINCE2, PM² o Scrum; estima los recursos con el juicio de expertos, la analogía, el PERT, los puntos de función, COCOMO o los puntos de historia; planifica con la EDT, el diagrama de Gantt, el camino crítico, la matriz RACI y la gestión de riesgos; y sigue y controla el proyecto con la línea base, el valor ganado, el burndown y el control de cambios hasta su cierre. Este tema no puede entenderse de forma aislada: aplica las metodologías y el ciclo de vida del tema 48, organiza el análisis y el diseño de los temas 50, 52 y 56, usa las métricas de tamaño y calidad del tema 57 y coordina la programación y las pruebas de los temas 23 a 30, para que la nota de la alumna llegue a su familia en la primera evaluación, como se prometió. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en el Proyecto intermodular de DAM, DAW y ASIR, porque en la empresa trabajará siempre en proyectos con plazos, presupuestos y equipos, y con el tiempo podrá dirigirlos. Como reflexión personal, cuando el alumnado compara al final lo que planificó con lo que de verdad hizo aprende la lección más útil de la gestión: estimar es aprender de los propios errores.

## 8. Bibliografía, webgrafía y normativa

- Project Management Institute. *Guía de los fundamentos para la dirección de proyectos (Guía del PMBOK)*, 7.ª ed. PMI, 2021.
- Boehm, B. W. *Software Engineering Economics*. Prentice Hall, 1981; Boehm, B. W. y otros. *Software Cost Estimation with COCOMO II*. Prentice Hall, 2000.
- Brooks, F. P. *The Mythical Man-Month*. Addison-Wesley.
- Pressman, R. S.; Maxim, B. R. *Ingeniería del software: un enfoque práctico*. McGraw-Hill.
- Cohn, M. *Agile Estimating and Planning*. Prentice Hall.
- AXELOS, *PRINCE2*; Comisión Europea, *PM² Project Management Methodology*; ISO 21502:2020; Métrica v3, interfaz de gestión de proyectos (administracionelectronica.gob.es).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; los proyectos fracasan por mala gestión · E: estimar, planificar tareas y personas, prever riesgos y seguir cada semana hasta la primera evaluación · S: G-E-P-S.
2. **Gestión**: proyecto temporal y único (PMI) · triple restricción alcance, tiempo, coste + calidad · inicio, planificación, ejecución, seguimiento y control, cierre · áreas PMBOK; PMBOK 7: principios y dominios · PRINCE2, PM², Métrica v3, ISO 21502, Scrum y Kanban.
3. **Estimación**: tamaño, esfuerzo, plazo, coste; cono de incertidumbre · expertos y Delphi, analogía, descendente y ascendente, PERT (O + 4M + P) / 6, puntos de función · COCOMO (Boehm 1981): E = a·KLOC^b; orgánico, semiacoplado, empotrado; básico, intermedio (15 factores), detallado; COCOMO II · ágil: puntos de historia, planning poker, tallas, velocidad.
4. **Planificación**: EDT (entregables, paquetes, hitos) · actividades, duraciones, dependencias FI, II, FF, IF · Gantt, PERT (1958), CPM (1957): holgura y camino crítico · crashing, fast tracking, ley de Brooks · funcional, por proyectos, matricial · roles, RACI, nivelación, comunicaciones · riesgos: identificar, analizar (probabilidad × impacto), responder (evitar, transferir, mitigar, aceptar), seguir.
5. **Seguimiento**: línea base, reuniones, informes, hitos, desviaciones, semáforos · valor ganado: PV, EV, AC; SV = EV − PV, CV = EV − AC; SPI = EV/PV, CPI = EV/AC; EAC = BAC/CPI · burndown, burnup, velocidad, Kanban · control de cambios y configuración · cierre y lecciones aprendidas · Project, ProjectLibre, GanttProject, Jira, GitHub Projects, Trello, Taiga.
6. **Aplicación en el aula**: Proyecto intermodular, 0487 e IPE · EDT, PERT y planning poker, Gantt y camino crítico, RACI, riesgos, GitHub Projects con burndown y valor ganado · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: gestión, estimación, planificación, seguimiento · I: 48 → 50/52/56 → 57 → 23–30 · N: siempre en proyectos, y algún día dirigirlos + reflexión: estimar es aprender de los errores.
