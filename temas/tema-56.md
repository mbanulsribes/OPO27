# Tema 56. Análisis y diseño orientado a objetos

**Parada 5 · Despacho de dirección** · Sigla del índice: **C-C-U-A** («Cada Clase Une Alumnado»): Conceptos, Clases y objetos, UML y RUP, Análisis y diseño.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-56.pdf)

## Índice

- 1\. Introducción
- 2\. Conceptos de la orientación a objetos
    - 2.1. Origen y paradigma
    - 2.2. Principios fundamentales
- 3\. Clases y objetos
    - 3.1. Elementos de una clase
    - 3.2. Visibilidad
    - 3.3. Relaciones entre clases
- 4\. UML y RUP
    - 4.1. UML
        - 4.1.1. Diagramas estructurales
        - 4.1.2. Diagramas de comportamiento
    - 4.2. RUP
        - 4.2.1. Características
        - 4.2.2. Fases y disciplinas
- 5\. Análisis y diseño orientado a objetos
    - 5.1. Definición del problema
    - 5.2. Modelado estático
        - 5.2.1. Identificación de clases
        - 5.2.2. Relaciones y diagrama de clases
    - 5.3. Modelado dinámico
        - 5.3.1. Casos de uso
        - 5.3.2. Diagramas de actividad
        - 5.3.3. Diagramas de secuencia y de estados
    - 5.4. Del análisis al diseño: principios y patrones
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. La mayoría del software actual se construye con orientación a objetos, porque permite modelar el sistema con las mismas cosas que existen en la realidad, cada una con sus datos y su comportamiento. Analizar y diseñar con objetos, y comunicarlo con un lenguaje común como UML, es hoy una práctica estándar en la industria.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el despacho de dirección, el equipo de análisis ve en la aplicación de notas objetos como Estudiante, Profesor, Módulo, Nota y Familia; dibuja cómo se relacionan en un diagrama de clases y cómo colaboran en un diagrama de secuencia cuando se pone una nota.

Para ello, el tema se estructura en los siguientes apartados: los conceptos de la orientación a objetos; las clases, los objetos y sus relaciones; UML y RUP; el análisis y diseño orientado a objetos, con su modelado estático y dinámico; y, por último, su aplicación en el aula.

## 2. Conceptos de la orientación a objetos

### 2.1. Origen y paradigma

La orientación a objetos nace con **Simula 67** (Dahl y Nygaard) y se consolida con **Smalltalk** (Kay, Xerox PARC, años setenta); después llegan C++, Java, C#, Python o Kotlin (tema 27). En los años noventa aparecen los **métodos de análisis y diseño orientado a objetos**: **Booch**, **OMT** de **Rumbaugh** y **OOSE** de **Jacobson**, entre otros. Estos tres autores los unificaron en **UML** (1997, estándar del **OMG**) y en el **Proceso Unificado**.

El paradigma ve el sistema como un conjunto de **objetos** que colaboran enviándose **mensajes**. El **análisis orientado a objetos** (AOO) modela el dominio del problema con clases y objetos; el **diseño orientado a objetos** (DOO) define la solución software con clases, interfaces y su colaboración.

### 2.2. Principios fundamentales

- **Abstracción**: representar solo las características esenciales de una entidad.
- **Encapsulamiento**: unir datos y operaciones en el objeto y **ocultar** su estado interno, al que se accede solo por su interfaz.
- **Herencia**: una clase deriva de otra y reutiliza y especializa sus atributos y métodos (relación **es un**).
- **Polimorfismo**: un mismo mensaje provoca comportamientos distintos según el objeto que lo recibe.
- Además: **modularidad**, **jerarquía**, **tipado** y **persistencia** (Booch).

## 3. Clases y objetos

### 3.1. Elementos de una clase

Una **clase** es la plantilla que define los **atributos** (estado) y los **métodos** u operaciones (comportamiento) de un conjunto de objetos. Un **objeto** es una **instancia** concreta de una clase con **identidad**, **estado** y **comportamiento**.

- **Atributos** de instancia y de clase (estáticos).
- **Métodos**: constructores, consultores (*getters*), modificadores (*setters*) y métodos de negocio, con su **firma**.
- **Sobrecarga** (mismo nombre, distintos parámetros) y **sobrescritura** (redefinir un método heredado).
- **Clases abstractas** (no se instancian) e **interfaces** (contrato de operaciones).

```java
public class Nota {
    private final Estudiante estudiante;
    private final Modulo modulo;
    private double valor;

    public Nota(Estudiante estudiante, Modulo modulo, double valor) {
        if (valor < 0 || valor > 10) throw new IllegalArgumentException("Nota fuera de rango");
        this.estudiante = estudiante; this.modulo = modulo; this.valor = valor;
    }
    public boolean aprobada() { return valor >= 5; }
}
```

```python
from dataclasses import dataclass

@dataclass
class Nota:
    estudiante: "Estudiante"
    modulo: "Modulo"
    valor: float

    def aprobada(self) -> bool:
        return self.valor >= 5
```

### 3.2. Visibilidad

Controla qué elementos son accesibles desde fuera, y en UML se marca con un símbolo:

- **Pública** (`+`): accesible desde cualquier clase.
- **Privada** (`-`): solo desde la propia clase.
- **Protegida** (`#`): desde la clase y sus subclases.
- **De paquete** (`~`): desde las clases del mismo paquete.

Lo habitual es tener **atributos privados** y **métodos públicos**, para garantizar el encapsulamiento. En Python la privacidad es una convención (`_atributo`).

### 3.3. Relaciones entre clases

- **Asociación**: relación estructural entre clases, con nombre, **roles**, **multiplicidad** (1, 0..1, 0..*, 1..*) y **navegabilidad**. Una asociación puede tener una **clase asociación** con sus propios atributos.
- **Agregación** (rombo vacío): relación todo-parte **débil**; la parte puede existir sin el todo (un Grupo agrega Estudiantes).
- **Composición** (rombo relleno): todo-parte **fuerte**; la parte nace y muere con el todo (un Boletín se compone de sus Líneas de notas).
- **Generalización o herencia** (triángulo vacío): Persona se especializa en Estudiante, Profesor y Familiar.
- **Realización** (línea discontinua con triángulo): una clase implementa una interfaz.
- **Dependencia** (flecha discontinua): una clase usa otra de forma temporal, por ejemplo como parámetro.

## 4. UML y RUP

### 4.1. UML

El **Lenguaje Unificado de Modelado** (UML, versión actual 2.5.1, norma ISO/IEC 19505) es un lenguaje **gráfico** para **especificar, visualizar, construir y documentar** sistemas software. No es una metodología, sino una notación, que puede usarse con cualquier proceso. Tiene **14 diagramas** en dos grupos.

#### 4.1.1. Diagramas estructurales

Muestran la estructura estática:

- **Clases**: clases, atributos, métodos y relaciones (el más usado).
- **Objetos**: instancias en un momento concreto.
- **Paquetes**: agrupación lógica de elementos.
- **Componentes**: piezas software y sus interfaces.
- **Despliegue**: nodos físicos y artefactos desplegados.
- **Estructura compuesta** y **perfiles**.

#### 4.1.2. Diagramas de comportamiento

Muestran la dinámica:

- **Casos de uso**: funcionalidad vista por los actores.
- **Actividad**: flujo de acciones, con decisiones, paralelismo y calles.
- **Máquina de estados**: estados de un objeto y sus transiciones.
- **De interacción**: **secuencia** (mensajes en el tiempo), **comunicación** (mensajes entre objetos enlazados), **tiempos** y **visión global de la interacción**.

### 4.2. RUP

#### 4.2.1. Características

El **Proceso Unificado de Rational** (RUP), basado en el Proceso Unificado de Jacobson, Booch y Rumbaugh (1999), es el proceso de desarrollo asociado a UML (tema 48):

- **Dirigido por casos de uso**: los casos de uso guían todo el desarrollo.
- **Centrado en la arquitectura**: se define pronto una arquitectura estable.
- **Iterativo e incremental**: el proyecto avanza en iteraciones que producen incrementos.
- **Basado en modelos UML** y en la **gestión de riesgos**.

#### 4.2.2. Fases y disciplinas

- **Fases**, cada una con un hito: **inicio** (alcance y viabilidad), **elaboración** (requisitos y arquitectura), **construcción** (desarrollo del producto) y **transición** (entrega a las personas usuarias).
- **Disciplinas** de ingeniería: modelado del negocio, requisitos, análisis y diseño, implementación, pruebas y despliegue; y de soporte: gestión de la configuración y del cambio, gestión del proyecto y entorno.
- Cada disciplina tiene más o menos peso según la fase, como se ve en el conocido **gráfico de jorobas** de RUP.

## 5. Análisis y diseño orientado a objetos

### 5.1. Definición del problema

Se parte de la **descripción del problema** y de los **requisitos**, obtenidos con entrevistas y talleres con las personas usuarias. Se elabora un **glosario** del dominio y se identifican los **actores** (quién usa el sistema) y sus objetivos. Para la aplicación de notas: el profesorado pone y modifica notas, el alumnado y las familias las consultan y la jefatura de estudios cierra las evaluaciones.

### 5.2. Modelado estático

#### 5.2.1. Identificación de clases

- **Análisis gramatical** (Abbott): los **sustantivos** del enunciado son clases o atributos candidatos, y los **verbos**, operaciones o relaciones.
- **Tarjetas CRC** (clase, responsabilidades, colaboradores) de Beck y Cunningham.
- Clases del análisis según el Proceso Unificado: **entidad** (datos del dominio, como Nota), **interfaz** o frontera (pantallas) y **control** (coordinan un caso de uso).
- Se depuran las candidatas: se eliminan las redundantes, las irrelevantes y las que son en realidad atributos.

#### 5.2.2. Relaciones y diagrama de clases

Se determinan las asociaciones y su multiplicidad, las agregaciones y composiciones y las jerarquías de herencia, y se añaden los atributos y las operaciones principales. Resultado: el **diagrama de clases del análisis** (modelo del dominio), que en el diseño se completa con tipos, visibilidad, métodos, interfaces y clases técnicas. Este diagrama sustituye en el enfoque orientado a objetos al diagrama entidad-relación (tema 50).

### 5.3. Modelado dinámico

#### 5.3.1. Casos de uso

Un **caso de uso** describe una secuencia de interacciones entre un **actor** y el sistema que produce un resultado de valor: *Poner nota*, *Consultar notas*, *Cerrar evaluación*. Elementos:

- **Diagrama de casos de uso**: actores, casos de uso (elipses), límite del sistema y relaciones **«include»** (incluye siempre otro caso), **«extend»** (lo amplía en ciertas condiciones) y **generalización**.
- **Especificación** de cada caso: actores, precondiciones, **flujo básico**, **flujos alternativos** y de excepción y postcondiciones.

#### 5.3.2. Diagramas de actividad

Representan el **flujo de trabajo** de un caso de uso o de un proceso de negocio: acciones, **decisiones** y **fusiones**, **bifurcaciones** y **uniones** para el paralelismo y **calles** (*swimlanes*) para indicar quién hace cada acción. Por ejemplo, el cierre de la evaluación, con las calles del profesorado, la jefatura de estudios y el sistema.

#### 5.3.3. Diagramas de secuencia y de estados

- **Secuencia**: muestra los objetos (líneas de vida) y los **mensajes** que se intercambian en orden temporal para realizar un caso de uso, con fragmentos combinados (*alt*, *opt*, *loop*). En *Poner nota*: el profesor o profesora envía la nota a la interfaz, el controlador la valida, crea el objeto Nota, lo guarda en el repositorio y pide al servicio de avisos que notifique a la familia.
- **Máquina de estados**: los estados de un objeto a lo largo de su vida y los eventos que provocan los cambios: una Evaluación pasa de *abierta* a *en revisión* y a *cerrada*.

### 5.4. Del análisis al diseño: principios y patrones

En el diseño se asignan las **responsabilidades** a las clases y se refinan los diagramas:

- **Principios SOLID** (Martin): responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces e inversión de dependencias.
- **Patrones GRASP** (Larman): experto en información, creador, controlador, bajo acoplamiento y alta cohesión.
- **Patrones de diseño** de Gamma y otros (GoF, 1994): creacionales (Singleton, Factory), estructurales (Adapter, Facade) y de comportamiento (Observer, Strategy). El aviso a la familia encaja en **Observer**.
- **Arquitecturas**: modelo-vista-controlador (MVC), capas y repositorios.
- **Herramientas**: StarUML, Visual Paradigm, Modelio, draw.io y PlantUML (diagramas como código), con ingeniería directa e inversa (tema 58).

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0487 Entornos de Desarrollo y 0485 Programación de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado identifica las clases de la aplicación a partir de un enunciado, dibuja el diagrama de casos de uso, el de clases con la herencia de Persona y la composición del boletín, y el de secuencia de *Poner nota*, usando PlantUML o StarUML, y después genera y completa el código en Java y en Python. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: tarjetas CRC manipulables, diagramas incompletos para completar y ampliación con la aplicación del patrón Observer a los avisos.

## 7. Conclusión

Como hemos visto, el análisis y diseño orientado a objetos modela el sistema con objetos que colaboran, apoyándose en la abstracción, el encapsulamiento, la herencia y el polimorfismo; define clases con su visibilidad y sus relaciones; se comunica con UML y se organiza con RUP; y avanza desde la definición del problema por el modelado estático, con el diagrama de clases, y el dinámico, con los casos de uso y los diagramas de actividad, secuencia y estados, hasta un diseño guiado por SOLID, GRASP y los patrones. Este tema no puede entenderse de forma aislada: se apoya en las metodologías del tema 48, es la alternativa orientada a objetos al modelo de datos y al diseño de funciones (temas 50 y 52), se programa con la POO del tema 27 y se verifica con la calidad y las pruebas (temas 30 y 57), de modo que la nota de la alumna es un objeto que sabe validarse y avisar a su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Entornos de Desarrollo y Programación de DAM y DAW, porque UML es el idioma con el que los equipos de desarrollo explican y discuten sus diseños. Como reflexión personal, cuando el alumnado dibuja primero y programa después, descubre que un buen diagrama de clases ya contiene la mitad del programa.

## 8. Bibliografía, webgrafía y normativa

- Booch, G.; Rumbaugh, J.; Jacobson, I. *El lenguaje unificado de modelado. Guía del usuario*. Addison-Wesley.
- Jacobson, I.; Booch, G.; Rumbaugh, J. *El proceso unificado de desarrollo de software*. Addison-Wesley.
- Larman, C. *UML y patrones*. Pearson.
- Gamma, E.; Helm, R.; Johnson, R.; Vlissides, J. *Patrones de diseño*. Addison-Wesley.
- Martin, R. C. *Clean Architecture*. Prentice Hall.
- Fowler, M. *UML gota a gota*. Addison-Wesley.
- OMG Unified Modeling Language, versión 2.5.1 (omg.org/spec/UML); ISO/IEC 19505.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; modelar con las cosas reales · E: Estudiante, Profesor, Módulo, Nota y Familia en un diagrama de clases y uno de secuencia · S: C-C-U-A.
2. **Conceptos**: Simula 67, Smalltalk · Booch, OMT (Rumbaugh), OOSE (Jacobson) → UML 1997 (OMG) · objetos que se envían mensajes · AOO dominio, DOO solución · abstracción, encapsulamiento, herencia, polimorfismo (+ modularidad, jerarquía, tipado, persistencia).
3. **Clases y objetos**: atributos + métodos; objeto = identidad, estado, comportamiento · constructores, getters, setters, sobrecarga, sobrescritura, abstractas, interfaces · Nota en Java y Python · visibilidad + - # ~ · asociación (roles, multiplicidad, navegabilidad, clase asociación), agregación ◇, composición ◆, herencia △, realización, dependencia.
4. **UML y RUP**: UML 2.5.1, ISO/IEC 19505, notación y no metodología, 14 diagramas · estructurales: clases, objetos, paquetes, componentes, despliegue · comportamiento: casos de uso, actividad, estados, secuencia, comunicación, tiempos · RUP: casos de uso, arquitectura, iterativo e incremental · inicio, elaboración, construcción, transición · disciplinas y jorobas.
5. **Análisis y diseño**: problema, glosario, actores · estático: Abbott (sustantivos y verbos), CRC, entidad/interfaz/control, diagrama de clases · dinámico: casos de uso (include, extend, flujo básico y alternativos), actividad (calles), secuencia (Poner nota), estados (Evaluación) · SOLID, GRASP, GoF (Observer), MVC · StarUML, PlantUML.
6. **Aplicación en el aula**: 0487 y 0485 · casos de uso, clases y secuencia de la aplicación de notas, generar código en Java y Python · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: conceptos, clases, UML y RUP, análisis y diseño · I: 48 → 50/52 → 27 → 30/57 · N: UML = idioma de los equipos + reflexión: el diagrama ya es medio programa.
