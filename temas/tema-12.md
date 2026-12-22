# Tema 12. Organización lógica de los datos. Estructuras dinámicas

**Parada 3 · Aula de programación** · Sigla del índice: **P-L-P-C-Á-G** («Para Lucía, Paciencia: Con Ánimo Gana»): Punteros, Listas, Pilas, Colas, Árboles, Grafos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-12.pdf)

## Índice

- 1\. Introducción
- 2\. Estructuras dinámicas, memoria y punteros
    - 2.1. Concepto y comparación con las estáticas
    - 2.2. Nodos, punteros y referencias
    - 2.3. Riesgos de la gestión de memoria
- 3\. Estructuras lineales: listas, pilas y colas
    - 3.1. Listas enlazadas
    - 3.2. Pilas (LIFO)
    - 3.3. Colas (FIFO)
- 4\. Estructuras no lineales: árboles y grafos
    - 4.1. Árboles
    - 4.2. Grafos
- 5\. Tablas hash y colecciones de los lenguajes actuales
    - 5.1. Tablas hash
    - 5.2. El Java Collections Framework
- 6\. Aplicación en el aula
    - 6.1. Marco normativo y módulos
    - 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»
    - 6.3. Evaluación e inclusión
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Esos datos cambian sin parar: llegan nuevas matrículas, otras se dan de baja y las notas se añaden durante todo el curso. Una estructura de tamaño fijo no basta; hacen falta estructuras que crezcan y se reorganicen mientras el programa se ejecuta.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En el aula de programación, el 8 se añade a la lista de notas de la alumna, que no tiene tamaño fijo; el aviso a la familia espera su turno en una cola de notificaciones; el instituto se organiza como un árbol (centro, ciclos, cursos, grupos) y la red por la que viajará el aviso es un grafo.

Para ello, el tema se estructura en los siguientes apartados: el concepto de estructura dinámica y la gestión de memoria; las estructuras lineales; las no lineales; las tablas hash y las colecciones actuales; y, por último, su aplicación en el aula.

## 2. Estructuras dinámicas, memoria y punteros

### 2.1. Concepto y comparación con las estáticas

Una **estructura dinámica** reserva y libera memoria **durante la ejecución**, de modo que su tamaño se adapta a los datos. Frente a las estáticas (tema 11):

| | Estáticas | Dinámicas |
| --- | --- | --- |
| Tamaño | Fijo | Variable |
| Memoria | Contigua | Dispersa, enlazada |
| Acceso | Directo por índice, O(1) | Secuencial, siguiendo enlaces |
| Insertar o borrar | Desplazar elementos, O(n) | Cambiar enlaces, O(1) si ya se está en la posición |
| Espacio extra | Ninguno | Un enlace por elemento |

### 2.2. Nodos, punteros y referencias

Se construyen con **nodos**: cada nodo guarda un dato y uno o varios **enlaces** a otros nodos.

- Un **puntero** es una variable que contiene una dirección de memoria. En C se gestiona de forma explícita (`malloc`, `free`).
- En Java no hay punteros explícitos, sino **referencias** a objetos creados con `new` en el **montón** (*heap*), y el **recolector de basura** libera los que ya nadie referencia.
### 2.3. Riesgos de la gestión de memoria

- Riesgos de la gestión manual: **fugas de memoria** (no liberar), **punteros colgantes** (usar memoria ya liberada) y desreferenciar un puntero nulo.

La gestión de la memoria por parte del sistema operativo se estudia en el tema 17.

## 3. Estructuras lineales: listas, pilas y colas

### 3.1. Listas enlazadas

Secuencia de nodos en la que cada uno apunta al siguiente.

- **Simple**: cada nodo apunta al siguiente; el último, a `null`.
- **Doble**: cada nodo apunta al siguiente y al anterior; permite recorrerla en ambos sentidos.
- **Circular**: el último nodo apunta al primero.

```java
class Nodo {
    double nota;
    Nodo siguiente;
    Nodo(double nota) { this.nota = nota; }
}
// insertar al principio: O(1)
Nodo nuevo = new Nodo(8);
nuevo.siguiente = cabeza;
cabeza = nuevo;
```

Operaciones: insertar (al principio, al final, en orden), borrar, buscar (O(n)) y recorrer.

### 3.2. Pilas (LIFO)

El último en entrar es el primero en salir. Operaciones: `push` (apilar), `pop` (desapilar), `peek` (consultar la cima) y `isEmpty`.

Usos: la **pila de llamadas** de los subprogramas y la recursividad (temas 25 y 26), deshacer en un editor, el botón «atrás» del navegador, comprobar paréntesis y evaluar expresiones en notación postfija.

### 3.3. Colas (FIFO)

El primero en entrar es el primero en salir. Operaciones: `enqueue` (encolar), `dequeue` (desencolar) y `peek`.

Variantes: **cola circular** (sobre un array), **bicola** o *deque* (por ambos extremos) y **cola de prioridad** (sale primero el de mayor prioridad; se implementa con un montículo).

Usos: cola de impresión, planificación de procesos del sistema operativo (tema 16), *buffers* de red y colas de mensajes.

En la aplicación de notas: los avisos a las familias se encolan y se envían por orden de llegada.

## 4. Estructuras no lineales: árboles y grafos

### 4.1. Árboles

Estructura jerárquica de nodos con un nodo **raíz**, en la que cada nodo tiene un único padre (salvo la raíz) y cero o más **hijos**. Conceptos: hoja, nivel, altura, grado y subárbol.

- **Árbol binario**: cada nodo tiene como máximo dos hijos.
- **Recorridos**: en profundidad **preorden** (raíz, izquierda, derecha), **inorden** (izquierda, raíz, derecha) y **postorden** (izquierda, derecha, raíz); y en **anchura** por niveles, usando una cola. Los recorridos en profundidad se programan de forma natural con recursividad (tema 26).
- **Árbol binario de búsqueda (ABB)**: los menores a la izquierda y los mayores a la derecha; búsqueda en O(log n) si está equilibrado; el recorrido inorden da los datos ordenados.
- **Árboles equilibrados**: AVL y rojinegros, que se reequilibran con rotaciones.
- **Árboles B y B+**: muchos hijos por nodo; se usan en los índices de bases de datos y sistemas de ficheros.
- **Montículo** (*heap*): árbol binario completo en el que el padre es mayor (o menor) que sus hijos; base de las colas de prioridad y del *heapsort*.

Otros usos: el árbol de directorios del sistema operativo, el DOM de una página web y los documentos XML y JSON.

### 4.2. Grafos

Conjunto de **vértices** unidos por **aristas**. Pueden ser **dirigidos** o no, y **ponderados** (cada arista con un peso) o no.

- **Representación**: **matriz de adyacencia** (rápida de consultar, ocupa n²) o **listas de adyacencia** (ocupa menos si hay pocas aristas).
- **Recorridos**: en **profundidad** (DFS, con pila o recursividad) y en **anchura** (BFS, con cola).
- **Algoritmos clásicos**: camino mínimo de **Dijkstra**, árbol de expansión mínima de **Prim** y **Kruskal**, y ordenación topológica.
- **Usos**: redes de ordenadores y encaminamiento (temas 64 y 66), mapas y GPS, redes sociales y dependencias entre tareas.

## 5. Tablas hash y colecciones de los lenguajes actuales

### 5.1. Tablas hash

Una **tabla hash** guarda pares clave-valor y, mediante una **función hash**, calcula a partir de la clave la posición donde está el valor. El acceso es O(1) de media. Las **colisiones** (dos claves en la misma posición) se resuelven por **encadenamiento** o por **direccionamiento abierto**.

### 5.2. El Java Collections Framework

Hoy rara vez se programan estas estructuras desde cero: los lenguajes las ofrecen ya hechas. En Java, el **Java Collections Framework**:

| Interfaz | Implementaciones | Estructura |
| --- | --- | --- |
| `List` | `ArrayList`, `LinkedList` | Array redimensionable, lista doble |
| `Deque` / `Queue` | `ArrayDeque`, `LinkedList`, `PriorityQueue` | Pila y cola, cola de prioridad |
| `Set` | `HashSet`, `TreeSet` | Tabla hash, árbol rojinegro |
| `Map` | `HashMap`, `TreeMap` | Tabla hash, árbol rojinegro |

En Python, las equivalentes son `list` (array dinámico), `dict` y `set` (tablas hash), `collections.deque` (pila y cola) y `heapq` (montículo):

```python
from collections import deque
avisos = deque()
avisos.append("Nueva nota: 8")   # encolar
siguiente = avisos.popleft()     # desencolar (FIFO)
alumnado = {1234: "Alumna 1"}   # búsqueda por NIA en O(1)
```

Saber cómo funcionan por dentro permite elegir la adecuada: `HashMap` para buscar a la alumna por su NIA en O(1), `TreeMap` si se quiere el listado ordenado o `ArrayDeque` para la cola de avisos.

## 6. Aplicación en el aula

### 6.1. Marco normativo y módulos

Estos contenidos se trabajan en el módulo **0485 Programación** de DAM y DAW, en el resultado de aprendizaje sobre el uso de colecciones y estructuras dinámicas, y en DAM se amplían en **0486 Acceso a Datos** y **0490 Programación de Servicios y Procesos** (colas y concurrencia).

### 6.2. Situación de aprendizaje: «El instituto necesita una aplicación de notas»

*Estructuras dinámicas.*

- **Reto**: sustituir la matriz fija del tema 11 por colecciones que crezcan: una lista del alumnado, un mapa NIA → expediente, una cola de avisos a las familias y un árbol con la organización del centro.
- **Desarrollo**: primero se programa a mano una lista enlazada y una cola para entender los enlaces; después se pasa al Collections Framework; por último se recorre el árbol del centro con recursividad para calcular medias por nivel.
- **Producto final**: la aplicación con altas y bajas de matrícula en tiempo de ejecución y una tabla que justifique la colección elegida para cada caso.

### 6.3. Evaluación e inclusión

- **Evaluación**: rúbrica sobre corrección de las operaciones, elección razonada de la estructura y eficiencia; coevaluación de la tabla de justificación.
- **Inclusión educativa**: diagramas de nodos y enlaces en papel antes de programar; ampliación con un grafo de las aulas y el camino mínimo de Dijkstra. Se aplican los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas de respuesta educativa para la inclusión del Decreto 104/2018 y la Orden 20/2019.

## 7. Conclusión

Como hemos visto, las estructuras dinámicas reservan memoria al ejecutar y enlazan nodos para crecer sin límite fijo: listas, pilas y colas en lo lineal; árboles y grafos en lo jerárquico y en red; y tablas hash para el acceso inmediato. Este tema no puede entenderse de forma aislada: la nota de la alumna pasa de las estructuras estáticas (tema 11) a las dinámicas; se recorren con algoritmos y recursividad (temas 23 y 26), se encapsulan en clases (tema 27), se apoyan en la gestión de memoria y de procesos del sistema operativo (temas 16 y 17) y el grafo de la red la lleva hasta el móvil de su familia (tema 66). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en el módulo de Programación de DAM y DAW, porque en cada aplicación real tendrán que elegir la colección adecuada, y en las entrevistas técnicas se lo preguntarán. Como reflexión personal, aunque las colecciones ya vienen hechas, programar una lista enlazada al menos una vez sigue siendo la mejor forma de entender qué ocurre por debajo y elegir con criterio.

## 8. Bibliografía, webgrafía y normativa

- Wirth, N. *Algoritmos + estructuras de datos = programas*. Ediciones del Castillo.
- Joyanes Aguilar, L.; Zahonero, I. *Estructuras de datos en Java*. McGraw-Hill.
- Cormen, T. H. y otros. *Introduction to Algorithms*. MIT Press.
- Knuth, D. E. *The Art of Computer Programming*, vol. 1. Addison-Wesley.
- Documentación oficial de Python (docs.python.org).
- Documentación oficial de Java (Oracle): *Collections Framework*.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; los datos cambian → estructuras que crecen · E: lista de notas, cola de avisos, árbol del centro, grafo de la red · S: P-L-P-C-Á-G.
2. **Memoria**: reservar al ejecutar · nodos y enlaces · tabla estática frente a dinámica · punteros (C), referencias y recolector (Java) · fugas, colgantes, nulos.
3. **Lineales**: lista simple, doble, circular · pila LIFO (push, pop; pila de llamadas, deshacer) · cola FIFO (circular, bicola, prioridad; impresión, procesos).
4. **No lineales**: árbol (raíz, hojas, altura) · binario, recorridos pre/in/post y anchura · ABB O(log n) · AVL, rojinegro, B/B+, montículo · grafo dirigido y ponderado, matriz o listas, DFS y BFS, Dijkstra, Prim, Kruskal.
5. **Hash y colecciones**: clave → posición, O(1), colisiones · List, Deque, Set, Map; HashMap para el NIA.
6. **Aula**: 0485 (+0486, 0490) · de matriz fija a lista, mapa, cola y árbol + tabla de justificación.
7. **FIN** · F: memoria al ejecutar y nodos enlazados · I: 11 → 23/26 → 27 → 16/17 → 66 · N: elegir la colección adecuada.
