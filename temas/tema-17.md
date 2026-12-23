# Tema 17. Sistemas operativos: gestión de memoria

**Parada 2 · Sala de servidores** · Sigla del índice: **J-C-V-R** («Juntos Cuidamos Vuestra Red»): Jerarquía, Contigua, Virtual, Reemplazo.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-17.pdf)

## Índice

- 1\. Introducción
- 2\. Memoria y gestor de memoria
    - 2.1. Jerarquía de memoria
    - 2.2. Funciones del gestor de memoria
    - 2.3. Espacio de direcciones y reubicación
- 3\. Asignación contigua
    - 3.1. Particiones fijas y variables
    - 3.2. Fragmentación y estrategias de asignación
    - 3.3. Intercambio
- 4\. Asignación no contigua
    - 4.1. Paginación
    - 4.2. Segmentación
    - 4.3. Segmentación paginada
- 5\. Memoria virtual
    - 5.1. Concepto y paginación por demanda
    - 5.2. Algoritmos de reemplazo de páginas
    - 5.3. Hiperpaginación y conjunto de trabajo
    - 5.4. La memoria en los sistemas actuales
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Para trabajar con esos datos, todo programa necesita estar en memoria principal, un recurso caro y limitado que el sistema operativo debe repartir entre muchos procesos sin que unos invadan a otros, y haciendo creer a cada uno que dispone de más memoria de la que realmente existe.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En la sala de servidores, el proceso de la aplicación de notas necesita memoria para su código, para la lista del alumnado y para el 8 recién recibido. El gestor de memoria le asigna páginas, traduce las direcciones que usa el programa a direcciones físicas y, si la memoria se llena, lleva al disco las páginas que menos se usan.

Para ello, el tema se estructura en los siguientes apartados: la memoria y el gestor de memoria; la asignación contigua; la asignación no contigua; la memoria virtual; y, por último, su aplicación en el aula.

## 2. Memoria y gestor de memoria

### 2.1. Jerarquía de memoria

| Nivel | Tamaño típico | Tiempo de acceso | Gestión |
| --- | --- | --- | --- |
| Registros | Bytes | < 1 ns | Compilador |
| Caché L1, L2, L3 | KB a MB | 1–10 ns | Hardware |
| Memoria principal (RAM) | GB | 50–100 ns | Sistema operativo |
| Almacenamiento secundario (SSD, HDD) | TB | µs a ms | Sistema operativo |

Cuanto más rápida, más cara y más pequeña. El sistema funciona gracias al **principio de localidad**: **temporal** (lo que se usó se volverá a usar pronto) y **espacial** (se usarán posiciones cercanas). La arquitectura de la memoria se estudia en el tema 1 y en los temas de hardware.

### 2.2. Funciones del gestor de memoria

1. **Asignar** memoria a los procesos y **liberarla** cuando terminan.
2. **Llevar el control** de qué partes están libres y ocupadas.
3. **Proteger** la memoria de cada proceso y la del sistema operativo.
4. **Permitir compartir** zonas comunes, como bibliotecas dinámicas.
5. **Ofrecer memoria virtual** mayor que la física.

### 2.3. Espacio de direcciones y reubicación

- **Dirección lógica** (o virtual): la que genera el programa.
- **Dirección física**: la posición real en la RAM.
- La **unidad de gestión de memoria** (MMU) del procesador traduce de una a otra en cada acceso.
- La **reubicación** (o vinculación de direcciones) puede hacerse al compilar, al cargar o, en los sistemas actuales, **al ejecutar** (reubicación dinámica, con registro base).
- La **protección** se consigue con registros **base y límite**: cada acceso se compara con el límite del proceso.

## 3. Asignación contigua

Cada proceso ocupa un único bloque de memoria seguido.

### 3.1. Particiones fijas y variables

- **Particiones fijas**: la memoria se divide en zonas de tamaño fijo al arrancar. Sencillo, pero desaprovecha espacio y limita el número de procesos.
- **Particiones variables** (dinámicas): cada proceso recibe exactamente lo que necesita.

### 3.2. Fragmentación y estrategias de asignación

- **Fragmentación interna**: espacio desaprovechado dentro de una partición asignada (particiones fijas).
- **Fragmentación externa**: hay suficiente memoria libre en total, pero en huecos pequeños separados (particiones variables). Se soluciona con la **compactación**, que es costosa.

Estrategias para elegir el hueco: **primer ajuste** (*first fit*, el primero que cabe; rápido), **mejor ajuste** (*best fit*, el más ajustado; deja huecos diminutos), **peor ajuste** (*worst fit*, el mayor) y **siguiente ajuste** (*next fit*). El **sistema de colegas** (*buddy system*) divide la memoria en bloques de potencias de dos y lo usa Linux para la memoria del núcleo.

### 3.3. Intercambio

El **intercambio** (*swapping*) lleva procesos completos de la memoria al disco y los trae de vuelta para dejar sitio a otros. Permite más procesos que memoria, pero es lento al mover procesos enteros. Es la idea que la memoria virtual aplica por páginas.

## 4. Asignación no contigua

El proceso se reparte en trozos que pueden estar en cualquier parte de la memoria, lo que elimina la fragmentación externa.

### 4.1. Paginación

- La memoria lógica se divide en **páginas** y la física en **marcos** del mismo tamaño (normalmente 4 KB).
- Cada proceso tiene una **tabla de páginas** que indica en qué marco está cada página.
- La dirección lógica se divide en **número de página** y **desplazamiento**: la MMU busca el marco en la tabla y le suma el desplazamiento.
- Para no hacer dos accesos a memoria en cada lectura se usa una caché de traducciones, el **TLB** (*Translation Lookaside Buffer*).
- Con espacios de direcciones grandes se usan **tablas multinivel** (cuatro o cinco niveles en x86-64) o tablas invertidas.
- Solo hay **fragmentación interna**, en la última página del proceso.

Ejemplo: con páginas de 4 KB, la dirección lógica 8.200 está en la página 2 (8.200 / 4.096), con desplazamiento 8.

### 4.2. Segmentación

- El programa se divide en **segmentos** de tamaño variable que corresponden a partes lógicas: código, datos, pila, bibliotecas.
- La dirección lógica es **segmento + desplazamiento**, y la **tabla de segmentos** guarda la base y el límite de cada uno.
- Facilita la protección y el uso compartido por partes lógicas, pero vuelve a sufrir fragmentación externa.

### 4.3. Segmentación paginada

Combina las dos: el programa se divide en segmentos lógicos, y cada segmento se divide en páginas. Reúne la visión lógica de la segmentación y la ausencia de fragmentación externa de la paginación. Era la base de la arquitectura x86 de 32 bits; en x86-64 la segmentación casi no se usa y domina la paginación.

## 5. Memoria virtual

### 5.1. Concepto y paginación por demanda

La **memoria virtual** permite ejecutar procesos que no caben enteros en la memoria física: solo están en la RAM las páginas que se usan, y el resto queda en el disco (área de intercambio o fichero de paginación).

- **Paginación por demanda**: una página solo se carga cuando se necesita.
- Cada entrada de la tabla de páginas tiene un **bit de validez**: si la página no está en memoria, el acceso provoca un **fallo de página**, el sistema la trae del disco a un marco libre y repite la instrucción.
- Si no hay marcos libres hay que **reemplazar** una página. Si esa página se había modificado (**bit de modificación** o *dirty bit*) hay que escribirla antes en el disco.
- Ventajas: más procesos a la vez, programas más grandes que la RAM y arranque más rápido. Técnicas asociadas: **copia en escritura** (*copy-on-write*) tras `fork()` y ficheros proyectados en memoria.

### 5.2. Algoritmos de reemplazo de páginas

| Algoritmo | Página que sustituye | Observaciones |
| --- | --- | --- |
| **Óptimo** (OPT) | La que más tardará en usarse | Imposible de implementar; sirve de referencia |
| **FIFO** | La que lleva más tiempo en memoria | Sencillo; sufre la **anomalía de Belady** (más marcos, más fallos) |
| **LRU** | La que lleva más tiempo sin usarse | Muy bueno, pero costoso de implementar exactamente |
| **Segunda oportunidad / reloj** | FIFO que salva las páginas con el bit de referencia activo | Aproximación práctica a LRU, la más usada |
| **NRU** | Según los bits de referencia y modificación | Sencillo |
| **LFU / MFU** | La menos o la más usada | Poco empleados |

Además, la **asignación de marcos** puede ser fija o variable, y el reemplazo **local** (entre las páginas del propio proceso) o **global**.

### 5.3. Hiperpaginación y conjunto de trabajo

La **hiperpaginación** (*thrashing*) ocurre cuando los procesos tienen menos marcos de los que necesitan: el sistema pasa más tiempo cargando y descargando páginas que ejecutando, y el rendimiento se hunde. Se combate con el **modelo del conjunto de trabajo** (Denning), que mantiene en memoria las páginas que cada proceso ha usado recientemente, controlando la **frecuencia de fallos de página** o reduciendo el número de procesos.

### 5.4. La memoria en los sistemas actuales

- **Linux**: paginación con tablas de cuatro o cinco niveles, *buddy system* y *slab* para el núcleo, área de **swap** y el *OOM killer*, que termina procesos si se agota la memoria. Herramientas: `free`, `top`, `vmstat`.
- **Windows**: memoria virtual con fichero de paginación (`pagefile.sys`) y conjunto de trabajo por proceso; se observa en el Administrador de tareas y el Monitor de recursos.
- En las aplicaciones: la JVM gestiona su propio montón con un **recolector de basura** (tema 12), y los contenedores limitan la memoria de cada servicio.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0222 Sistemas Operativos Monopuesto de SMR, 0369 Implantación de Sistemas Operativos y 0374 Administración de Sistemas Operativos de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado dimensiona la memoria del servidor que la alojará: mide su consumo con `free`, `vmstat` y el Monitor de recursos, configura el área de intercambio, provoca la hiperpaginación limitando la memoria de un contenedor y resuelve ejercicios de traducción de direcciones y de reemplazo de páginas con las peticiones del servidor. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas para las tablas de marcos y ampliación con un simulador de memoria virtual.

## 7. Conclusión

Como hemos visto, el gestor de memoria reparte y protege la memoria principal aprovechando la jerarquía y la localidad, ha evolucionado desde la asignación contigua hasta la paginación y la segmentación, y con la memoria virtual permite ejecutar más y mayores procesos que la memoria física, eligiendo bien qué páginas reemplazar. Este tema no puede entenderse de forma aislada: la nota de la alumna se guarda en estructuras de datos (temas 11 y 12) dentro de un proceso (tema 16) que el sistema operativo (tema 15) mantiene en memoria; el rendimiento del servidor depende de administrarla bien (tema 20) para que el aviso salga a tiempo por la red (tema 66). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de sistemas operativos de SMR y ASIR y en Sistemas Informáticos de DAM y DAW, porque dimensionar la memoria de un servidor o de un contenedor es una tarea diaria en cualquier departamento de sistemas. Como reflexión personal, conceptos tan abstractos como la paginación se entienden mucho mejor cuando el alumnado ve en directo cómo un servidor se vuelve lento al quedarse sin memoria.

## 8. Bibliografía, webgrafía y normativa

- Silberschatz, A.; Galvin, P. B.; Gagne, G. *Fundamentos de sistemas operativos*. McGraw-Hill.
- Tanenbaum, A. S.; Bos, H. *Sistemas operativos modernos*. Pearson.
- Stallings, W. *Sistemas operativos: aspectos internos y principios de diseño*. Pearson.
- Denning, P. J. (1968). «The Working Set Model for Program Behavior». *Communications of the ACM*.
- Belady, L. A. (1966). «A study of replacement algorithms for a virtual-storage computer». *IBM Systems Journal*.
- Documentación del núcleo Linux (gestión de memoria) y Microsoft Learn (memoria virtual en Windows).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; memoria cara y limitada, hacer creer que hay más · E: el proceso de notas pide memoria, la MMU traduce, las páginas poco usadas van al disco · S: J-C-V-R.
2. **Memoria y gestor**: jerarquía registros-caché-RAM-disco · localidad temporal y espacial · funciones: asignar, controlar, proteger, compartir, virtualizar · lógica/física, MMU, reubicación dinámica, base y límite.
3. **Contigua**: particiones fijas y variables · fragmentación interna y externa, compactación · first, best, worst, next fit, buddy · swapping.
4. **No contigua**: paginación (páginas, marcos, tabla, página + desplazamiento, TLB, multinivel) · segmentación (segmento + desplazamiento, base y límite) · segmentación paginada.
5. **Memoria virtual**: paginación por demanda, bit de validez, fallo de página, dirty bit, copy-on-write · OPT, FIFO (Belady), LRU, reloj, NRU · local/global · thrashing y conjunto de trabajo (Denning) · Linux swap y OOM killer, Windows pagefile.
6. **Aplicación en el aula**: 0222, 0369, 0374, 0483 · dimensionar la memoria del servidor: free/vmstat, swap, thrashing en un contenedor, ejercicios de traducción y reemplazo · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: repartir, proteger, paginar, virtualizar · I: 11/12 → 16 → 15 → 20 → 66 · N: dimensionar memoria es diario + reflexión: ver el servidor ir lento.
