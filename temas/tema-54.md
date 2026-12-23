# Tema 54. Diseño de interfaces de usuario. Criterios de diseño. Descripción de interfaces. Documentación. Herramientas para la construcción de interfaces

**Parada 5 · Despacho de dirección** · Sigla del índice: **I-C-D-D-H** («Interfaces Claras Dan Datos Humanos»): Interfaces, Criterios, Descripción, Documentación, Herramientas.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-54.pdf)

## Índice

- 1\. Introducción
- 2\. Interfaces de usuario
    - 2.1. Concepto e interacción persona-ordenador
    - 2.2. Tipos de interfaces
    - 2.3. El proceso de diseño centrado en el usuario
- 3\. Criterios de diseño
    - 3.1. Principios de usabilidad
    - 3.2. Accesibilidad
    - 3.3. Diseño visual y de la información
    - 3.4. Diseño adaptable y multiplataforma
- 4\. Descripción de interfaces
    - 4.1. Bocetos, wireframes, maquetas y prototipos
    - 4.2. Diagramas de navegación y de estados
    - 4.3. Sistemas de diseño y guías de estilo
- 5\. Documentación
    - 5.1. Documentación del diseño
    - 5.2. Documentación para la persona usuaria
- 6\. Herramientas para la construcción de interfaces
    - 6.1. Herramientas de diseño y prototipado
    - 6.2. Bibliotecas y marcos de escritorio y móvil
    - 6.3. Tecnologías y marcos web
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Pero para la mayoría de las personas el sistema informático es lo que ven en la pantalla: si la interfaz es confusa, lenta o inaccesible, el sistema fracasa aunque por dentro funcione perfectamente. Diseñar interfaces usables y accesibles es, además, una obligación legal en el sector público.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. El viaje empieza y termina en una interfaz: el formulario en el que la profesora escribe la nota, que debe impedir que teclee un 80 por error, y la pantalla del móvil en la que la familia la consulta, que debe leerse bien con un lector de pantalla o con poca vista.

Para ello, el tema se estructura en los siguientes apartados: las interfaces de usuario y su proceso de diseño; los criterios de diseño; la descripción de interfaces; la documentación; las herramientas para construirlas; y, por último, su aplicación en el aula.

## 2. Interfaces de usuario

### 2.1. Concepto e interacción persona-ordenador

La **interfaz de usuario** es el conjunto de elementos de un sistema a través de los cuales una persona interactúa con él: lo que **percibe** (pantallas, sonidos) y lo que **usa para actuar** (teclado, ratón, pantalla táctil, voz). La **interacción persona-ordenador** (IPO o HCI) es la disciplina que estudia esa interacción, combinando informática, psicología cognitiva, diseño y ergonomía.

Conceptos clave: la **usabilidad** (ISO 9241-11: grado en que un producto permite a unas personas concretas alcanzar sus objetivos con **eficacia**, **eficiencia** y **satisfacción** en un contexto), la **experiencia de usuario** (UX), que incluye emociones y percepciones antes, durante y después del uso, y la **accesibilidad**.

### 2.2. Tipos de interfaces

- **De línea de órdenes** (CLI): texto y órdenes; potentes y automatizables, pero difíciles de aprender.
- **De texto a pantalla completa** con menús (TUI).
- **Gráficas** (GUI) con el paradigma **WIMP** (ventanas, iconos, menús y puntero), nacidas en el Xerox PARC.
- **Web**, que se ejecutan en el navegador.
- **Táctiles** y **móviles**, con gestos.
- **De voz** y **conversacionales** (asistentes, *chatbots*), **multimodales**, de **realidad aumentada y virtual**, y **naturales** (gestos, mirada).

### 2.3. El proceso de diseño centrado en el usuario

La norma **ISO 9241-210** define el **diseño centrado en las personas**, un proceso iterativo con cuatro actividades:

1. **Comprender y especificar el contexto de uso**: quién usará el sistema, para qué y dónde, con técnicas como entrevistas, observación, **personas** (perfiles ficticios representativos) y **escenarios**.
2. **Especificar los requisitos** de las personas usuarias.
3. **Producir soluciones de diseño**: arquitectura de la información, flujos, bocetos y prototipos.
4. **Evaluar** el diseño frente a los requisitos, con **pruebas con personas usuarias** y **evaluación heurística**, y volver a iterar.

Técnicas de evaluación: **test de usabilidad** con tareas y pensamiento en voz alta, **evaluación heurística** por personas expertas, **recorrido cognitivo**, **pruebas A/B**, **ordenación de tarjetas** (*card sorting*), mapas de calor y cuestionarios como el **SUS** (*System Usability Scale*).

## 3. Criterios de diseño

### 3.1. Principios de usabilidad

Las **10 heurísticas de Nielsen** (1994):

1. **Visibilidad del estado** del sistema (un mensaje de «nota guardada»).
2. **Correspondencia** con el mundo real y el lenguaje de las personas usuarias.
3. **Control y libertad** (deshacer, cancelar).
4. **Consistencia y estándares**.
5. **Prevención de errores** (solo admitir notas de 0 a 10).
6. **Reconocer mejor que recordar**.
7. **Flexibilidad y eficiencia** (atajos para las personas expertas).
8. **Diseño estético y minimalista**.
9. **Ayudar a reconocer, diagnosticar y recuperarse de los errores** con mensajes claros.
10. **Ayuda y documentación**.

Otros principios: las **ocho reglas de oro de Shneiderman**, los principios de **Norman** (*affordances* o pistas de uso, señales, correspondencia, realimentación y modelos mentales), la **ley de Fitts** (los objetivos grandes y cercanos se alcanzan antes), la **ley de Hick** (más opciones, más tiempo para decidir) y los principios de diálogo de la **ISO 9241-110**.

### 3.2. Accesibilidad

Una interfaz **accesible** puede usarse por todas las personas, incluidas las que tienen discapacidad visual, auditiva, motriz o cognitiva. Referencias:

- **WCAG 2.2** del W3C, basadas en cuatro principios (**POUR**): **perceptible**, **operable**, **comprensible** y **robusto**, con tres niveles de conformidad (A, AA y AAA). La administración exige el nivel **AA**.
- Norma europea **EN 301 549**, **Directiva (UE) 2016/2102** y **Real Decreto 1112/2018**, sobre accesibilidad de los sitios web y aplicaciones móviles del sector público, y **Directiva (UE) 2019/882** (Acta Europea de Accesibilidad), aplicable desde 2025 a productos y servicios privados, transpuesta por la Ley 11/2023.
- Buenas prácticas: textos alternativos en las imágenes, **contraste** suficiente (4,5:1 en texto normal), navegación con **teclado** y foco visible, etiquetas en los formularios, no depender solo del color, subtítulos, lenguaje claro, tamaños de texto adaptables y atributos **ARIA** cuando hagan falta.
- Herramientas: lectores de pantalla (NVDA, VoiceOver, TalkBack), validadores como WAVE, axe y Lighthouse.

### 3.3. Diseño visual y de la información

- **Arquitectura de la información**: organizar, etiquetar y estructurar los contenidos y la navegación.
- **Principios de la Gestalt**: proximidad, semejanza, continuidad, cierre y figura-fondo.
- **Jerarquía visual**, **rejilla**, **espacio en blanco** y **alineación**.
- **Tipografía** legible y **paleta de color** coherente y con contraste.
- **Iconografía** reconocible y **microinteracciones** que dan realimentación.
- **Formularios**: etiquetas claras, agrupación lógica, validación en línea, valores por defecto y mensajes de error junto al campo.

### 3.4. Diseño adaptable y multiplataforma

- **Diseño adaptable** (*responsive*, Marcotte, 2010): rejillas fluidas, imágenes flexibles y **consultas de medios** para adaptarse a cualquier pantalla. Enfoque **móvil primero**.
- Guías de cada plataforma: **Material Design** (Google), **Human Interface Guidelines** (Apple) y **Fluent** (Microsoft).
- **Internacionalización** y **localización**: textos externos, formatos de fechas y números, y en la Comunitat Valenciana, interfaces en valenciano y castellano.
- **Modo oscuro**, preferencia de movimiento reducido y rendimiento percibido.

## 4. Descripción de interfaces

### 4.1. Bocetos, wireframes, maquetas y prototipos

Por orden de fidelidad:

- **Bocetos** (*sketches*): dibujos rápidos en papel para explorar ideas.
- **Wireframes** o esquemas de página: la estructura y la disposición de los elementos, sin diseño visual.
- **Maquetas** (*mockups*): el diseño visual estático, con colores, tipografía e imágenes.
- **Prototipos**: versiones **interactivas**, de baja fidelidad (papel) o de alta fidelidad (casi el producto final), que permiten **probar** con personas usuarias antes de programar.

### 4.2. Diagramas de navegación y de estados

- **Mapa del sitio** o **diagrama de navegación**: las pantallas y los caminos entre ellas.
- **Flujo de usuario** (*user flow*): los pasos para completar una tarea (poner las notas de un grupo).
- **Storyboards** y **mapa del recorrido de la persona usuaria** (*customer journey map*).
- **Diagramas de estados** UML para el comportamiento de la interfaz, y **casos de uso** y **diagramas de secuencia** para la interacción con el sistema (tema 56).
- **Patrones de interfaz** (menús, pestañas, asistentes paso a paso, búsqueda, paginación) y el patrón arquitectónico **modelo-vista-controlador** (MVC) o sus variantes **MVP** y **MVVM**, que separan la interfaz de la lógica.

### 4.3. Sistemas de diseño y guías de estilo

Un **sistema de diseño** reúne los **principios**, los **tokens** de diseño (colores, tipografías, espacios), los **componentes** reutilizables (botones, campos, tablas) con sus estados y las normas de uso, para que todas las pantallas sean coherentes. Ejemplos: Material Design, el **sistema de diseño de la Generalitat** y las guías de la Administración. En el código se materializa en una **biblioteca de componentes**.

## 5. Documentación

### 5.1. Documentación del diseño

- **Requisitos** de usabilidad y accesibilidad, **personas** y escenarios.
- **Mapa de navegación**, flujos, wireframes y prototipos de cada pantalla.
- **Especificación** de cada pantalla: objetivo, campos con su tipo, validaciones y mensajes, acciones y navegación.
- **Guía de estilo** o sistema de diseño.
- **Informes de evaluación** (tests de usabilidad, heurísticas, auditoría de accesibilidad) y la **declaración de accesibilidad** que exige el RD 1112/2018 a la Administración.
- En **Métrica v3**, la especificación de interfaces forma parte de los procesos ASI y DSI, con prototipos de pantallas, formularios e informes.

### 5.2. Documentación para la persona usuaria

- **Ayuda contextual**: textos de ayuda, descripciones emergentes y mensajes de error claros.
- **Manual de usuario**, guías rápidas, **preguntas frecuentes** y **videotutoriales**, en formatos accesibles.
- **Recorridos guiados** (*onboarding*) para quien usa la aplicación por primera vez.
- Herramientas: Markdown con generadores como MkDocs, sistemas de ayuda en línea y wikis (tema 30).

## 6. Herramientas para la construcción de interfaces

### 6.1. Herramientas de diseño y prototipado

**Figma**, **Penpot** (libre), Adobe XD, Sketch, Balsamiq (wireframes), Axure y draw.io (flujos). Permiten el trabajo colaborativo, los prototipos interactivos y la exportación de medidas y estilos para el desarrollo.

### 6.2. Bibliotecas y marcos de escritorio y móvil

- **Java**: **Swing**, y **JavaFX** con diseño declarativo en **FXML** y el editor visual **Scene Builder**.
- **Python**: **Tkinter**, **PyQt** o **PySide** (con Qt Designer) y **Kivy**.
- **.NET**: Windows Forms, **WPF** con XAML y **.NET MAUI** (multiplataforma).
- **Móvil**: **Android** con **Jetpack Compose** (Kotlin), **iOS** con **SwiftUI**, y multiplataforma con **Flutter** (Dart) y **React Native**.
- **Escritorio con tecnologías web**: Electron y Tauri.
- Los **entornos de desarrollo** (IntelliJ IDEA, Android Studio, Visual Studio, NetBeans) incluyen editores visuales de interfaces.

```java
// JavaFX: campo de nota que solo acepta valores de 0 a 10
TextField campoNota = new TextField();
Label error = new Label();
campoNota.textProperty().addListener((obs, viejo, nuevo) -> {
    try {
        double n = Double.parseDouble(nuevo);
        error.setText(n < 0 || n > 10 ? "La nota debe estar entre 0 y 10" : "");
    } catch (NumberFormatException e) {
        error.setText("Escribe un número");
    }
});
```

### 6.3. Tecnologías y marcos web

- **HTML5** semántico, **CSS3** (Flexbox, Grid, consultas de medios) y **JavaScript** o **TypeScript**.
- Marcos y bibliotecas: **React**, **Angular**, **Vue** y Svelte; marcos de CSS como **Bootstrap** y **Tailwind CSS**.
- **Aplicaciones web progresivas** (PWA), que se instalan en el móvil y funcionan sin conexión.
- Pruebas de interfaz: **Selenium**, **Playwright** y Cypress, y de accesibilidad con **axe** y **Lighthouse** (tema 57).

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0488 Desarrollo de Interfaces de DAM y 0615 Diseño de Interfaces Web de DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado define las personas del profesorado y de las familias, dibuja los bocetos y el prototipo en Figma o Penpot de la pantalla para poner notas y de la consulta en el móvil, lo prueba con compañeras y compañeros aplicando las heurísticas de Nielsen, lo construye con JavaFX o con HTML y CSS adaptable, y lo audita con un lector de pantalla y con Lighthouse según las WCAG 2.2. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas de wireframes, componentes de partida y ampliación con la versión en Jetpack Compose o con el modo oscuro.

## 8. Conclusión

Como hemos visto, el diseño de interfaces de usuario se basa en la interacción persona-ordenador y en un proceso iterativo centrado en las personas; sigue criterios de usabilidad como las heurísticas de Nielsen, de accesibilidad como las WCAG 2.2 y la normativa europea y española, de diseño visual y de adaptación a cualquier dispositivo; se describe con bocetos, wireframes, maquetas, prototipos, diagramas de navegación y sistemas de diseño; se documenta para quien lo desarrolla y para quien lo usa; y se construye con herramientas como Figma, JavaFX, Tkinter, Jetpack Compose, Flutter o React. Este tema no puede entenderse de forma aislada: parte del análisis de requisitos y de los casos de uso (temas 48 y 56), se apoya en el diseño lógico de funciones y de datos (temas 52 y 53), se programa con los lenguajes de los temas 24 a 27 y se evalúa con las pruebas de usabilidad y accesibilidad del tema 57, porque la nota de la alumna solo tiene valor si su familia puede verla y entenderla. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Desarrollo de Interfaces de DAM y Diseño de Interfaces Web de DAW, porque el diseño UX y el desarrollo de interfaces son de los perfiles más demandados y la accesibilidad ya es obligatoria por ley. Como reflexión personal, cuando el alumnado navega su propia aplicación con los ojos cerrados y un lector de pantalla entiende que diseñar para todas las personas es, sobre todo, un acto de empatía.

## 9. Bibliografía, webgrafía y normativa

- Nielsen, J. *Usability Engineering*. Morgan Kaufmann; Nielsen Norman Group (nngroup.com).
- Norman, D. A. *La psicología de los objetos cotidianos*. Nerea.
- Shneiderman, B. y otros. *Designing the User Interface*. Pearson.
- Krug, S. *No me hagas pensar*. Anaya.
- Marcotte, E. *Responsive Web Design*. A Book Apart.
- ISO 9241-11, ISO 9241-110 e ISO 9241-210; W3C, *WCAG 2.2* (w3.org/WAI); EN 301 549; Material Design (m3.material.io).
- Directiva (UE) 2016/2102 y Real Decreto 1112/2018, sobre accesibilidad de los sitios web y aplicaciones para dispositivos móviles del sector público; Directiva (UE) 2019/882 y Ley 11/2023.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; para la gente, el sistema es la pantalla; accesibilidad obligatoria · E: el formulario que impide teclear un 80 y el móvil que se lee con lector de pantalla · S: I-C-D-D-H.
2. **Interfaces**: percibir y actuar · IPO/HCI · usabilidad ISO 9241-11 (eficacia, eficiencia, satisfacción), UX, accesibilidad · CLI, TUI, GUI WIMP, web, táctil, voz, multimodal, RA/RV · ISO 9241-210: contexto (personas, escenarios), requisitos, soluciones, evaluar · test con usuarios, heurística, A/B, card sorting, SUS.
3. **Criterios**: 10 heurísticas de Nielsen (estado, mundo real, control, consistencia, prevención, reconocer, flexibilidad, minimalismo, errores, ayuda) · Shneiderman, Norman (affordances, realimentación), Fitts, Hick · WCAG 2.2 POUR, A/AA/AAA, EN 301 549, RD 1112/2018, Ley 11/2023 · contraste 4,5:1, teclado, alt, ARIA · Gestalt, jerarquía, formularios · responsive, móvil primero, Material, HIG, Fluent, i18n.
4. **Descripción**: bocetos → wireframes → maquetas → prototipos · navegación, user flow, storyboard, journey map, estados UML · patrones, MVC, MVP, MVVM · sistema de diseño: tokens, componentes, normas.
5. **Documentación**: requisitos, personas, flujos, especificación de pantallas, guía de estilo, evaluaciones, declaración de accesibilidad, Métrica v3 · ayuda contextual, manual, FAQ, vídeos, onboarding.
6. **Herramientas**: Figma, Penpot, Balsamiq · Swing, JavaFX (FXML, Scene Builder), Tkinter, PyQt, WPF, MAUI, Jetpack Compose, SwiftUI, Flutter, React Native, Electron · HTML5, CSS3, JS/TS, React, Angular, Vue, Bootstrap, Tailwind, PWA · Playwright, axe, Lighthouse.
7. **Aplicación en el aula**: 0488 y 0615 · personas, prototipo en Figma, heurísticas, JavaFX o HTML adaptable, auditoría WCAG · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: interfaces, criterios, descripción, documentación, herramientas · I: 48/56 → 52/53 → 24–27 → 57 · N: UX demandado y accesibilidad por ley + reflexión: diseñar para todos es empatía.
