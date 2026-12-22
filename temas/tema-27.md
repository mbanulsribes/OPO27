# Tema 27. Programación orientada a objetos. Objetos. Clases. Herencia. Polimorfismo. Lenguajes

**Parada 3 · Aula de programación** · Sigla del índice: **C-R-L** («Clase, Relación, Lenguaje»), y para los cuatro pilares **A-E-H-P** («A Ella Hay que Premiarla»): Abstracción, Encapsulamiento, Herencia, Polimorfismo.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-27.pdf)

## Índice

- 1\. Introducción
- 2\. Características de clases y objetos
    - 2.1. Clases y objetos
    - 2.2. Elementos de clases y objetos
    - 2.3. Visibilidad de los elementos
    - 2.4. Encapsulamiento y ocultación
- 3\. Relaciones entre clases
    - 3.1. Asociaciones
        - 3.1.1. Agregación y composición
    - 3.2. Herencia
        - 3.2.1. Clases abstractas
        - 3.2.2. Interfaces
        - 3.2.3. Clases anónimas
        - 3.2.4. Delegados y expresiones lambda
    - 3.3. Polimorfismo
- 4\. Lenguajes orientados a objetos
    - 4.1. Comparativa: C++, Java, PHP y C#
    - 4.2. Otros lenguajes orientados a objetos
- 5\. Aplicación en el aula
    - 5.1. Marco normativo y módulos
    - 5.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 5.3. Evaluación e inclusión
- 6\. Conclusión
- 7\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Las aplicaciones que los gestionan son cada vez más grandes y cambian constantemente, y la programación orientada a objetos (POO) es hoy el paradigma dominante para construirlas, porque modela el software como el mundo real: con objetos que tienen datos y comportamiento.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el aula de programación, la alumna deja de ser una fila de una matriz (tema 11) y pasa a ser un objeto de la clase `Alumno`, con sus atributos (NIA, nombre, notas) y sus métodos (`calcularMedia()`, `ponerNota()`). La profesora es otro objeto, y el aviso a la familia puede ser un correo o una notificación al móvil gracias al polimorfismo.

Para ello, el tema se estructura en los siguientes apartados: las características de clases y objetos; las relaciones entre clases, incluidas la herencia y el polimorfismo; los principales lenguajes orientados a objetos; y, por último, su aplicación en el aula.

## 2. Características de clases y objetos

La POO surge con **Simula 67** (Dahl y Nygaard) y se consolida con **Smalltalk** (Alan Kay, años setenta). Responde a los límites de la programación estructurada y modular (temas 25 y 26) en programas grandes, al unir en una misma unidad los datos y las operaciones que los manejan.

### 2.1. Clases y objetos

- Una **clase** es una plantilla o molde que define los atributos y los métodos comunes a un conjunto de objetos. Es un tipo abstracto de datos.
- Un **objeto** es una **instancia** concreta de una clase, con un **estado** (valores de sus atributos), un **comportamiento** (sus métodos) y una **identidad** propia.

```java
Alumno alumna = new Alumno(1234, "Alumna 1");   // objeto de la clase Alumno
alumna.ponerNota("Programación", 8);
```

### 2.2. Elementos de clases y objetos

- **Atributos**: los datos. De **instancia** (cada objeto tiene el suyo) o de **clase** (`static`, compartidos por todos).
- **Métodos**: las operaciones. Incluyen los **getters** y **setters** de acceso.
- **Constructores**: inicializan el objeto al crearlo; pueden **sobrecargarse**.
- **Destructores**: liberan recursos al eliminarlo (C++); en Java y C# los objetos sin referencias los libera el recolector de basura.
- **Mensajes**: los objetos se comunican llamando a los métodos de otros objetos.

### 2.3. Visibilidad de los elementos

| Modificador | Acceso (Java) | UML |
| --- | --- | --- |
| `public` | Desde cualquier clase | + |
| `protected` | Desde la clase, sus subclases y el paquete | # |
| (de paquete) | Desde las clases del mismo paquete | ~ |
| `private` | Solo desde la propia clase | − |

### 2.4. Encapsulamiento y ocultación

El **encapsulamiento** agrupa datos y métodos en la clase; la **ocultación de información** impide el acceso directo a los atributos (`private`) y obliga a usar métodos que controlan su uso.

```java
public class Alumno {
    private final int nia;
    private String nombre;
    private final Map<String, Double> notas = new HashMap<>();

    public void ponerNota(String modulo, double nota) {
        if (nota < 0 || nota > 10) throw new IllegalArgumentException("Nota no válida");
        notas.put(modulo, nota);
    }
}
```

Así nadie puede guardar un 11 a la alumna saltándose la validación. Junto a la **abstracción** (quedarse con lo esencial de cada entidad), la herencia y el polimorfismo, forma los **cuatro pilares de la POO**.

## 3. Relaciones entre clases

### 3.1. Asociaciones

Una **asociación** es una relación estructural entre objetos de distintas clases, con una **multiplicidad** (1, 0..1, 1..\*, \*): un grupo tiene mucho alumnado matriculado; cada estudiante pertenece a un grupo.

#### 3.1.1. Agregación y composición

- **Agregación** («tiene un», débil): el todo contiene partes que pueden existir por separado. Un grupo agrega estudiantes; si el grupo desaparece, el alumnado sigue existiendo. En UML, rombo blanco.
- **Composición** («se compone de», fuerte): las partes no existen sin el todo y se crean y destruyen con él. Un boletín se compone de sus líneas de calificación. En UML, rombo negro.
- **Dependencia**: una clase usa a otra de forma puntual, por ejemplo como parámetro.

### 3.2. Herencia

La **herencia** («es un») permite crear una **subclase** que hereda los atributos y métodos de una **superclase** y añade o redefine los suyos. Favorece la reutilización y la especialización.

```java
public class Persona { protected String nombre; }
public class Alumno extends Persona { private int nia; }
public class Profesor extends Persona { private String departamento; }
```

- **Simple** (una superclase: Java, C#) o **múltiple** (varias: C++; puede causar el *problema del diamante*).
- **Redefinición** (*override*) de métodos heredados; `super` llama a la versión del padre.

#### 3.2.1. Clases abstractas

No se pueden instanciar; definen métodos **abstractos** (sin cuerpo) que las subclases deben implementar. `Persona` puede ser abstracta: no hay personas «genéricas» en el instituto, solo alumnado, profesorado o familias.

#### 3.2.2. Interfaces

Un contrato con métodos que una clase se compromete a implementar. Una clase puede implementar varias interfaces, lo que sustituye a la herencia múltiple en Java y C#. Desde Java 8 admiten métodos `default` y `static`.

```java
public interface Notificador { void enviar(String destinatario, String mensaje); }
```

#### 3.2.3. Clases anónimas

Clases sin nombre que se declaran e instancian a la vez, normalmente para implementar una interfaz en un único sitio.

#### 3.2.4. Delegados y expresiones lambda

- Un **delegado** (C#) es un tipo que referencia a un método; permite pasar métodos como parámetros y es la base de los eventos.
- Una **expresión lambda** es una función anónima. En Java (desde la versión 8) implementa una **interfaz funcional** (con un solo método abstracto) y sustituye a muchas clases anónimas.

```java
alumnos.sort((a, b) -> Double.compare(b.media(), a.media()));   // ordenar por media
```

### 3.3. Polimorfismo

Capacidad de que un mismo mensaje produzca comportamientos distintos según el objeto que lo recibe.

- **De inclusión o de subtipos**: una referencia de la superclase o interfaz apunta a objetos de distintas subclases, y el método que se ejecuta se decide al ejecutar (**ligadura dinámica**).
- **Sobrecarga** (polimorfismo *ad hoc*): mismos nombres con distintos parámetros; se decide al compilar.
- **Paramétrico** o **genericidad**: clases y métodos que funcionan con cualquier tipo (`List<Alumno>`).

```java
List<Notificador> canales = List.of(new NotificadorCorreo(), new NotificadorMovil());
for (Notificador n : canales) {
    n.enviar("familia", "Nueva nota: 8 en Programación");   // cada uno a su manera
}
```

En Python, el polimorfismo se apoya en el *duck typing*: basta con que el objeto tenga el método.

```python
class NotificadorCorreo:
    def enviar(self, destino, mensaje): print(f"Correo a {destino}: {mensaje}")

class NotificadorMovil:
    def enviar(self, destino, mensaje): print(f"Móvil de {destino}: {mensaje}")

for canal in (NotificadorCorreo(), NotificadorMovil()):
    canal.enviar("familia", "Nueva nota: 8 en Programación")
```

Los principios **SOLID** (Martin) y los **patrones de diseño** (Gamma y otros, 1994) recogen las buenas prácticas para usar estas relaciones.

## 4. Lenguajes orientados a objetos

### 4.1. Comparativa: C++, Java, PHP y C#

| Lenguaje | Año | Rasgos | Uso habitual |
| --- | --- | --- | --- |
| **C++** | 1985 (Stroustrup) | Extiende C; herencia múltiple; gestión manual de memoria; muy eficiente | Videojuegos, sistemas, software de alto rendimiento |
| **Java** | 1995 (Sun, hoy Oracle) | Compilado a bytecode para la JVM; herencia simple + interfaces; recolector de basura; lambdas desde Java 8, `record` desde Java 16 | Aplicaciones empresariales, Android, servidor |
| **PHP** | 1995; POO completa desde PHP 5 | Interpretado, de servidor; clases, interfaces y *traits*; tipado cada vez más estricto | Desarrollo web en servidor (WordPress, Laravel) |
| **C#** | 2000 (Microsoft) | Plataforma .NET; herencia simple + interfaces; propiedades, delegados, eventos, LINQ | Aplicaciones Windows, web con ASP.NET, videojuegos con Unity |

### 4.2. Otros lenguajes orientados a objetos

Otros: Smalltalk (POO pura), Python, Ruby, Kotlin, Swift y JavaScript (orientado a objetos basado en prototipos, con sintaxis de clases desde 2015). La clasificación general de los lenguajes está en el tema 24.

## 5. Aplicación en el aula

### 5.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW (clases, objetos, herencia, polimorfismo, interfaces y colecciones), en **0487 Entornos de Desarrollo** (diagramas de clases UML) y se aplican en **0486 Acceso a Datos** y **0613 Desarrollo Web en Entorno Servidor**.

### 5.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Versión orientada a objetos.*

- **Reto**: diseñar y programar el modelo de clases de la aplicación: `Persona`, `Alumno`, `Profesor`, `Grupo`, `Modulo`, `Nota` y una interfaz `Notificador` con dos implementaciones (correo y móvil).
- **Desarrollo**: diagrama de clases UML en equipo; implementación con encapsulamiento y validación; herencia desde `Persona`; agregación grupo-estudiantes y composición boletín-líneas; polimorfismo para los avisos; ordenación con lambdas.
- **Producto final**: el diagrama UML, el código en un repositorio Git y una demostración del envío de avisos por los dos canales.

### 5.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre el diseño de clases, el uso correcto de visibilidad, herencia y polimorfismo, y la calidad del código; coevaluación de los diagramas.
- **Inclusión educativa**: diagrama de partida con algunas clases ya hechas; ampliación con un tercer canal de aviso o con el patrón Observador. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 6. Conclusión

Como hemos visto, la programación orientada a objetos organiza el software en clases y objetos que encapsulan datos y comportamiento, se relacionan por asociación, agregación, composición y herencia, y ganan flexibilidad con el polimorfismo; C++, Java, PHP y C# son sus lenguajes de referencia. Este tema no puede entenderse de forma aislada: la nota de la alumna llega aquí desde la programación estructurada y modular (temas 25 y 26) y las estructuras de datos (temas 11 y 12); el modelo de clases se diseña con UML en la ingeniería del software (temas 50 y 52), se compila y depura con las herramientas del tema 29, se prueba (tema 30) y la clase `Notificador` la hace salir por la red hasta el móvil de su familia (tema 66). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Programación y Entornos de Desarrollo de DAM y DAW, porque la POO es el paradigma que se encontrarán en casi cualquier empresa de desarrollo. Como reflexión personal, modelar con objetos el propio instituto acerca la abstracción al alumnado, porque parte de una realidad que conoce y vive cada día.

## 7. Bibliografía, webgrafía y normativa

- Booch, G. *Object-Oriented Analysis and Design with Applications*. Addison-Wesley.
- Meyer, B. *Construcción de software orientado a objetos*. Prentice Hall.
- Gamma, E.; Helm, R.; Johnson, R.; Vlissides, J. *Patrones de diseño*. Addison-Wesley.
- Martin, R. C. *Código limpio*. Anaya Multimedia.
- Stroustrup, B. *The C++ Programming Language*. Addison-Wesley.
- Documentación oficial de Python (docs.python.org).
- Documentación oficial de Java (Oracle), C# (Microsoft Learn) y PHP (php.net).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; POO paradigma dominante · E: Lucía = objeto `Alumno`; avisos por correo o móvil = polimorfismo · S: C-R-L.
2. **Características de clases y objetos**: Simula 67, Smalltalk · clase = molde, objeto = instancia (estado, comportamiento, identidad) · atributos de instancia y `static`, métodos, constructores, destructores, mensajes · visibilidad + # ~ − · encapsulamiento y ocultación → nadie pone un 11 · pilares A-E-H-P (Abstracción, Encapsulamiento, Herencia, Polimorfismo).
3. **Relaciones entre clases**: asociación y multiplicidad · agregación (rombo blanco, grupo-estudiantes) y composición (rombo negro, boletín-líneas) · herencia simple y múltiple, override, super · abstractas · interfaces · anónimas · delegados y lambdas · polimorfismo: inclusión con ligadura dinámica, sobrecarga, genericidad, duck typing en Python · SOLID y patrones.
4. **Lenguajes orientados a objetos**: C++ 85 (múltiple, memoria manual) · Java 95 (JVM, interfaces, lambdas) · PHP 5 (web, traits) · C# 2000 (.NET, delegados, LINQ) · otros: Python, Kotlin, Swift.
5. **Aplicación en el aula**: 0485, 0487 · modelo de clases UML de la aplicación + interfaz Notificador.
6. **Conclusión (FIN)** · F: clases, relaciones, polimorfismo, lenguajes · I: 25/26 → 11/12 → 50/52 → 29 → 30 → 66 · N: el paradigma de casi cualquier empresa + reflexión: modelar el propio instituto.
