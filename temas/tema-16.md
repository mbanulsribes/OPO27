# Tema 16. Sistemas operativos: gestión de procesos

**Parada 2 · Sala de servidores** · Sigla del índice: **P-P-S-I** («Para Poner Sus Inicios»): Procesos e hilos, Planificación, Sincronización y comunicación, Interbloqueos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-16.pdf)

## Índice

- 1\. Introducción
- 2\. Procesos e hilos
    - 2.1. Concepto de proceso
    - 2.2. Estados y transiciones
    - 2.3. Bloque de control de proceso y cambio de contexto
    - 2.4. Hilos
- 3\. Planificación del procesador
    - 3.1. Niveles y criterios de planificación
    - 3.2. Algoritmos de planificación
    - 3.3. Planificación en sistemas actuales
- 4\. Sincronización y comunicación entre procesos
    - 4.1. Concurrencia y sección crítica
    - 4.2. Mecanismos de sincronización
    - 4.3. Comunicación entre procesos
- 5\. Interbloqueos
    - 5.1. Concepto y condiciones
    - 5.2. Tratamiento de los interbloqueos
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Un servidor atiende a la vez a cientos de personas usuarias con un número limitado de procesadores, y lo consigue porque el sistema operativo reparte el tiempo de CPU entre muchos programas en ejecución de forma rápida, justa y segura.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En la sala de servidores, la aplicación de notas es un proceso con varios hilos: uno atiende a la profesora que guarda el 8, otro a la familia que consulta las notas y otro envía los avisos. El sistema operativo decide quién usa el procesador en cada momento y evita que dos hilos modifiquen la misma nota a la vez.

Para ello, el tema se estructura en los siguientes apartados: los procesos e hilos; la planificación del procesador; la sincronización y comunicación entre procesos; los interbloqueos; y, por último, su aplicación en el aula.

## 2. Procesos e hilos

### 2.1. Concepto de proceso

Un **proceso** es un programa en ejecución. El programa es estático (un fichero en el disco); el proceso es dinámico e incluye el código, los datos, la **pila**, el **montón** (*heap*), el contador de programa, los registros y los recursos asignados (ficheros abiertos, conexiones).

Los procesos se crean al arrancar el sistema, por petición de otro proceso (en UNIX, `fork()` y `exec()`; en Windows, `CreateProcess`) o por acción del usuario, y forman una **jerarquía** padre-hijo.

### 2.2. Estados y transiciones

| Estado | Significado |
| --- | --- |
| **Nuevo** | Se está creando |
| **Listo** (preparado) | Espera a que le asignen el procesador |
| **En ejecución** | Usa el procesador |
| **Bloqueado** (en espera) | Espera un evento, como una lectura de disco |
| **Terminado** | Ha finalizado y se liberan sus recursos |

Transiciones: listo → ejecución (el planificador lo elige), ejecución → listo (se acaba su cuanto o llega uno más prioritario), ejecución → bloqueado (pide E/S), bloqueado → listo (llega el evento). Algunos sistemas añaden estados **suspendidos**, cuando el proceso se lleva al área de intercambio.

### 2.3. Bloque de control de proceso y cambio de contexto

El **bloque de control de proceso** (BCP o PCB) es la estructura en la que el sistema guarda todo lo que necesita de cada proceso: identificador (PID), estado, contador de programa, registros, prioridad, información de memoria, ficheros abiertos y estadísticas. Todos los BCP forman la **tabla de procesos**.

El **cambio de contexto** guarda el estado del proceso que deja el procesador en su BCP y carga el del siguiente. Es tiempo perdido, así que debe ser rápido.

### 2.4. Hilos

Un **hilo** (*thread*) es la unidad básica de uso del procesador dentro de un proceso. Los hilos de un mismo proceso **comparten** el código, los datos y los ficheros, pero cada uno tiene su propia pila, registros y contador de programa.

- **Ventajas**: más rapidez de creación y de cambio, comunicación sencilla por memoria compartida y aprovechamiento de los procesadores multinúcleo.
- **Tipos**: hilos de **usuario** (gestionados por una biblioteca) y de **núcleo** (gestionados por el sistema), con modelos muchos a uno, uno a uno (Linux, Windows) y muchos a muchos.
- En Java se crean con `Thread`, `Runnable` o, mejor, con un `ExecutorService`; desde Java 21 existen los **hilos virtuales**. En Python, el módulo `threading`.

## 3. Planificación del procesador

### 3.1. Niveles y criterios de planificación

- **A largo plazo**: decide qué trabajos entran en el sistema (grado de multiprogramación).
- **A medio plazo**: suspende y reanuda procesos (intercambio con el disco).
- **A corto plazo** (*dispatcher*): elige qué proceso listo pasa a ejecución; actúa muchas veces por segundo.

Criterios: **uso del procesador** y **rendimiento** (procesos terminados por unidad de tiempo), que interesa maximizar; **tiempo de retorno**, **tiempo de espera** y **tiempo de respuesta**, que interesa minimizar; y **equidad**.

La planificación puede ser **no expropiativa** (el proceso conserva el procesador hasta que termina o se bloquea) o **expropiativa** (el sistema se lo puede quitar).

### 3.2. Algoritmos de planificación

| Algoritmo | Funcionamiento | Expropiativo | Ventajas e inconvenientes |
| --- | --- | --- | --- |
| **FCFS** (FIFO) | Por orden de llegada | No | Sencillo; efecto convoy |
| **SJF** | El trabajo más corto primero | No | Tiempo de espera medio mínimo; hay que estimar la duración; inanición |
| **SRTF** | El que menos tiempo restante tiene | Sí | Versión expropiativa de SJF |
| **Prioridades** | El de mayor prioridad | Ambos | Inanición, que se evita con el **envejecimiento** |
| **Round Robin** | Turno rotatorio con un **cuanto** de tiempo | Sí | Buen tiempo de respuesta; el cuanto no debe ser ni muy corto ni muy largo |
| **Colas multinivel** | Varias colas con distinto algoritmo y prioridad | Sí | Separa procesos interactivos y por lotes |
| **Colas multinivel con realimentación** | Los procesos cambian de cola según su comportamiento | Sí | Flexible; la más usada en la práctica |

### 3.3. Planificación en sistemas actuales

- **Linux**: planificador CFS (*Completely Fair Scheduler*), sustituido desde la versión 6.6 por **EEVDF**, que reparte el procesador de forma proporcional a la prioridad (valor *nice*).
- **Windows**: prioridades con 32 niveles y realimentación.
- **Multiprocesador**: equilibrio de carga entre núcleos y **afinidad** (mantener un proceso en el mismo núcleo para aprovechar la caché).
- **Tiempo real**: algoritmos como el de plazo más próximo (EDF) o tasa monotónica.

## 4. Sincronización y comunicación entre procesos

### 4.1. Concurrencia y sección crítica

Cuando varios procesos o hilos acceden a la vez a datos compartidos aparece una **condición de carrera**: el resultado depende del orden de ejecución. La parte del código que accede al recurso compartido es la **sección crítica**, y una solución correcta debe garantizar:

1. **Exclusión mutua**: solo uno a la vez dentro de la sección crítica.
2. **Progreso**: si nadie está dentro, alguien que quiera entrar podrá hacerlo.
3. **Espera limitada**: nadie espera indefinidamente.

En el ejemplo: si dos profesores modifican a la vez la media de la misma alumna, una de las dos actualizaciones puede perderse.

### 4.2. Mecanismos de sincronización

- **Soluciones de software**: algoritmos de Dekker y de Peterson (dos procesos).
- **Soporte del hardware**: deshabilitar interrupciones e instrucciones atómicas como *test-and-set* o *compare-and-swap*.
- **Semáforos** (Dijkstra, 1965): variable entera con las operaciones atómicas `wait` (P) y `signal` (V). Binarios (*mutex*) o contadores.
- **Monitores** (Hoare y Brinch Hansen): módulo que solo permite un proceso dentro a la vez, con **variables de condición**. En Java, `synchronized`, `wait()` y `notify()`, o las clases de `java.util.concurrent`.
- **Problemas clásicos**: productor-consumidor, lectores-escritores y la cena de los filósofos.

```java
public synchronized void ponerNota(String modulo, double nota) {
    notas.put(modulo, nota);       // sección crítica protegida
    media = calcularMedia();
}
```

### 4.3. Comunicación entre procesos

- **Memoria compartida**: rápida, pero exige sincronización.
- **Paso de mensajes**: operaciones `send` y `receive`, directas o mediante buzones, síncronas o asíncronas.
- Mecanismos concretos: **tuberías** (*pipes*, `ls | grep`), **señales** (`kill`), **colas de mensajes**, **sockets** (también entre equipos, tema 66) y llamadas a procedimientos remotos (RPC).

## 5. Interbloqueos

### 5.1. Concepto y condiciones

Un **interbloqueo** (*deadlock*) es una situación en la que un conjunto de procesos queda bloqueado para siempre porque cada uno espera un recurso que tiene otro del conjunto. Se representa con un **grafo de asignación de recursos**. Coffman (1971) estableció que solo puede producirse si se cumplen a la vez cuatro condiciones:

1. **Exclusión mutua**: los recursos no se pueden compartir.
2. **Retención y espera**: un proceso retiene recursos mientras espera otros.
3. **No expropiación**: no se puede quitar un recurso a quien lo tiene.
4. **Espera circular**: existe una cadena circular de procesos que se esperan.

### 5.2. Tratamiento de los interbloqueos

| Estrategia | Idea | Ejemplo |
| --- | --- | --- |
| **Prevención** | Impedir que se cumpla alguna de las cuatro condiciones | Pedir todos los recursos a la vez; ordenarlos y pedirlos siempre en el mismo orden |
| **Evitación** | Conceder un recurso solo si el sistema queda en **estado seguro** | **Algoritmo del banquero** (Dijkstra) |
| **Detección y recuperación** | Dejar que ocurra, detectarlo y romperlo | Terminar procesos o expropiar recursos |
| **Ignorarlo** | Asumir que es muy raro | Algoritmo del avestruz, habitual en sistemas de propósito general |

También existen la **inanición** (un proceso nunca consigue el recurso) y el **bloqueo activo** (*livelock*).

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0222 Sistemas Operativos Monopuesto de SMR, 0374 Administración de Sistemas Operativos de ASIR, 0483 Sistemas Informáticos de DAM y DAW y 0490 Programación de Servicios y Procesos de DAM. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado observa los procesos del servidor con `ps`, `top` y el Administrador de tareas, simula los algoritmos de planificación con los tiempos de varias peticiones y programa en Java el envío concurrente de avisos con hilos, provocando y corrigiendo una condición de carrera. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: diagramas de Gantt guiados y ampliación con un simulador de interbloqueos.

## 7. Conclusión

Como hemos visto, el sistema operativo gestiona los procesos e hilos a través de sus estados y de su BCP, reparte el procesador con algoritmos de planificación, sincroniza el acceso a los recursos compartidos con semáforos y monitores, y trata los interbloqueos. Este tema no puede entenderse de forma aislada: la nota de la alumna llega como petición a la aplicación que se programó en el aula (temas 25 a 27), el sistema operativo (tema 15) la ejecuta como proceso, necesita memoria para ella (tema 17), se administra y supervisa (tema 20) y la comunica por sockets a través de la red (tema 66) hasta el móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de sistemas operativos y de programación de servicios y procesos, porque los servidores, las aplicaciones web y los videojuegos actuales son concurrentes. Como reflexión personal, la concurrencia es uno de los conceptos que más cuesta al alumnado, y verla fallar en un ejemplo propio, como una nota que se pierde, es la mejor forma de que entienda por qué hay que sincronizar.

## 8. Bibliografía, webgrafía y normativa

- Silberschatz, A.; Galvin, P. B.; Gagne, G. *Fundamentos de sistemas operativos*. McGraw-Hill.
- Tanenbaum, A. S.; Bos, H. *Sistemas operativos modernos*. Pearson.
- Stallings, W. *Sistemas operativos: aspectos internos y principios de diseño*. Pearson.
- Dijkstra, E. W. (1965). *Cooperating Sequential Processes*. Universidad Técnica de Eindhoven.
- Coffman, E. G.; Elphick, M.; Shoshani, A. (1971). «System Deadlocks». *ACM Computing Surveys*.
- Documentación oficial de Java (Oracle): concurrencia y `java.util.concurrent`; documentación del núcleo Linux.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; muchos programas, pocos procesadores · E: la aplicación de notas = proceso con hilos (guardar el 8, consultar, avisar) · S: P-P-S-I.
2. **Procesos e hilos**: programa en ejecución (código, datos, pila, heap) · fork/exec · estados nuevo, listo, ejecución, bloqueado, terminado (+ suspendidos) · BCP y cambio de contexto · hilos: comparten código y datos; usuario/núcleo; Java Thread, ExecutorService, hilos virtuales.
3. **Planificación**: largo, medio y corto plazo · criterios: uso, rendimiento, retorno, espera, respuesta, equidad · expropiativa o no · FCFS, SJF, SRTF, prioridades (envejecimiento), Round Robin (cuanto), multinivel con realimentación · Linux CFS → EEVDF, afinidad, EDF.
4. **Sincronización**: condición de carrera · sección crítica: exclusión mutua, progreso, espera limitada · Peterson, test-and-set, semáforos (P/V), monitores (`synchronized`) · productor-consumidor, lectores-escritores, filósofos · memoria compartida, mensajes, pipes, señales, sockets, RPC.
5. **Interbloqueos**: 4 condiciones de Coffman (exclusión mutua, retención y espera, no expropiación, espera circular) · prevención, evitación (banquero), detección y recuperación, avestruz · inanición, livelock.
6. **Aplicación en el aula**: 0222, 0374, 0483, 0490 · ps/top, Gantt de planificación, avisos con hilos y condición de carrera · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: procesos, planificación, sincronización, interbloqueos · I: 25–27 → 15 → 17 → 20 → 66 · N: todo es concurrente + reflexión: ver perderse una nota.
