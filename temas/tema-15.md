# Tema 15. Sistemas operativos. Componentes. Estructura. Funciones. Tipos

**Parada 2 · Sala de servidores** · Sigla del índice: **C-E-F-T** («Con El Fichero Terminado»): Componentes, Estructura, Funciones, Tipos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-15.pdf)

## Índice

- 1\. Introducción
- 2\. Concepto y evolución del sistema operativo
    - 2.1. Concepto y objetivos
    - 2.2. Evolución histórica
- 3\. Componentes del sistema operativo
    - 3.1. Núcleo
    - 3.2. Gestores de recursos
    - 3.3. Interfaz con el usuario y con los programas
- 4\. Estructura del sistema operativo
    - 4.1. Monolítica
    - 4.2. En capas
    - 4.3. Micronúcleo e híbrida
    - 4.4. Máquinas virtuales y contenedores
- 5\. Funciones del sistema operativo
    - 5.1. Gestión de procesos y de memoria
    - 5.2. Gestión de ficheros y de entrada/salida
    - 5.3. Protección, seguridad y comunicaciones
- 6\. Tipos de sistemas operativos
    - 6.1. Según usuarios, tareas y procesadores
    - 6.2. Según el tiempo de respuesta
    - 6.3. Según su distribución y su uso
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Ningún programa que los maneja trabaja directamente con el hardware: entre ambos está el sistema operativo, el software más importante de cualquier ordenador, desde el móvil hasta el servidor del instituto.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Tras salir del aula de programación, el 8 llega a la sala de servidores. Allí el sistema operativo del servidor ejecuta la aplicación de notas, le asigna memoria y tiempo de procesador, guarda el dato en el disco y lo entrega a la tarjeta de red; y en el otro extremo, el sistema operativo del móvil muestra el aviso a la familia.

Para ello, el tema se estructura en los siguientes apartados: el concepto y la evolución del sistema operativo; sus componentes; su estructura; sus funciones; sus tipos; y, por último, su aplicación en el aula.

## 2. Concepto y evolución del sistema operativo

### 2.1. Concepto y objetivos

Un **sistema operativo** es el conjunto de programas que gestiona los recursos del hardware y ofrece servicios a las aplicaciones y a las personas usuarias, actuando como intermediario entre ambos. Se puede ver de dos formas:

- Como **máquina extendida**: oculta la complejidad del hardware y ofrece una interfaz más sencilla (abstracciones como fichero o proceso).
- Como **gestor de recursos**: reparte de forma ordenada y protegida el procesador, la memoria, los dispositivos y los datos entre los programas que compiten por ellos.

Objetivos: **comodidad** para quien lo usa, **eficiencia** en el uso de los recursos y **capacidad de evolución** sin dejar de funcionar.

### 2.2. Evolución histórica

| Generación | Época | Hardware | Sistemas |
| --- | --- | --- | --- |
| 1.ª | 1945–1955 | Válvulas | Sin sistema operativo; programación directa |
| 2.ª | 1955–1965 | Transistores | **Procesamiento por lotes** (*batch*) con monitor residente |
| 3.ª | 1965–1980 | Circuitos integrados | **Multiprogramación** y **tiempo compartido**: OS/360, MULTICS, UNIX (1969) |
| 4.ª | 1980–hoy | Microprocesadores | Ordenadores personales e interfaces gráficas: MS-DOS, Windows, macOS, Linux (1991) |
| Actual | 2007–hoy | Móviles, nube | Android, iOS; virtualización y contenedores |

## 3. Componentes del sistema operativo

### 3.1. Núcleo

El **núcleo** (*kernel*) es la parte que se ejecuta en **modo privilegiado** (modo núcleo o supervisor), con acceso total al hardware. Las aplicaciones se ejecutan en **modo usuario** y piden servicios al núcleo mediante **llamadas al sistema** (*system calls*), que provocan un cambio controlado de modo. También atiende las **interrupciones** del hardware.

### 3.2. Gestores de recursos

- **Gestor de procesos**: crea, planifica y sincroniza procesos (tema 16).
- **Gestor de memoria**: asigna y protege la memoria principal y la virtual (tema 17).
- **Sistema de ficheros**: organiza los datos en ficheros y directorios.
- **Gestor de entrada/salida**: controla los dispositivos mediante **controladores** (*drivers*).
- **Gestor de red y de seguridad**.

### 3.3. Interfaz con el usuario y con los programas

- **Intérprete de órdenes** (*shell*): interfaz de línea de comandos (Bash, PowerShell).
- **Interfaz gráfica** (GUI): ventanas, iconos y menús.
- **Interfaz de programación** (API): conjunto de funciones que usan los programas (POSIX, API de Windows).
- **Utilidades del sistema**: administración, copias de seguridad, configuración.

## 4. Estructura del sistema operativo

### 4.1. Monolítica

Todo el sistema es un único programa en modo núcleo, con procedimientos que se llaman entre sí. Es rápido, pero un fallo en una parte puede bloquear todo. Ejemplo: los primeros UNIX y, con módulos cargables, **Linux**.

### 4.2. En capas

El sistema se divide en niveles jerárquicos y cada capa solo usa los servicios de la inferior. Facilita el diseño y la depuración, pero añade sobrecarga. Ejemplo: THE (Dijkstra, 1968) y MULTICS con sus anillos de protección.

### 4.3. Micronúcleo e híbrida

- **Micronúcleo** (*microkernel*): el núcleo solo mantiene lo mínimo (comunicación entre procesos, planificación básica, memoria) y el resto se ejecuta como servidores en modo usuario. Más fiable y seguro, algo más lento. Ejemplos: Mach, MINIX 3, QNX.
- **Híbrida**: combina ambas ideas. Ejemplos: **Windows NT** (y sus sucesores) y **macOS** (núcleo XNU).

### 4.4. Máquinas virtuales y contenedores

- **Máquina virtual**: un **hipervisor** permite ejecutar varios sistemas operativos invitados sobre el mismo hardware. Tipo 1 o nativo (VMware ESXi, Hyper-V, KVM) y tipo 2 o alojado (VirtualBox).
- **Contenedores**: comparten el núcleo del anfitrión y aíslan las aplicaciones con menos sobrecarga (Docker, orquestados con Kubernetes).

En el ejemplo: la aplicación de notas se ejecuta en un contenedor Docker dentro de una máquina virtual Linux del servidor del instituto.

## 5. Funciones del sistema operativo

### 5.1. Gestión de procesos y de memoria

- **Procesos**: creación y finalización, planificación del procesador, sincronización y comunicación, y tratamiento de interbloqueos (tema 16).
- **Memoria**: asignación y liberación, protección entre procesos y memoria virtual con paginación y segmentación (tema 17).

### 5.2. Gestión de ficheros y de entrada/salida

- **Ficheros**: creación, borrado, lectura y escritura, organización en directorios, permisos y sistemas de ficheros (NTFS, ext4, APFS).
- **Entrada/salida**: comunicación con los dispositivos mediante controladores, técnicas de E/S programada, por interrupciones y por **acceso directo a memoria** (DMA), *buffering* y *spooling*.

### 5.3. Protección, seguridad y comunicaciones

- **Protección**: control de acceso a los recursos (usuarios, grupos, permisos, listas de control de acceso).
- **Seguridad**: autenticación, cifrado, actualizaciones y registro de eventos.
- **Comunicaciones**: pila de protocolos de red (TCP/IP) y servicios en red.
- **Contabilidad y detección de errores**.

## 6. Tipos de sistemas operativos

### 6.1. Según usuarios, tareas y procesadores

| Criterio | Tipos | Ejemplos |
| --- | --- | --- |
| Usuarios | **Monousuario** / **multiusuario** | MS-DOS / Linux, Windows Server |
| Tareas | **Monotarea** / **multitarea** | MS-DOS / todos los actuales |
| Procesadores | **Monoprocesador** / **multiprocesador** (simétrico SMP o asimétrico) | Actuales con varios núcleos: SMP |

### 6.2. Según el tiempo de respuesta

- **Por lotes**: sin interacción, trabajos en cola.
- **De tiempo compartido**: interactivos, reparten el procesador en pequeños intervalos.
- **De tiempo real**: garantizan una respuesta en un plazo fijo; **críticos** (*hard*) o **no críticos** (*soft*). Ejemplos: FreeRTOS, VxWorks, en automoción o aviónica.

### 6.3. Según su distribución y su uso

- **Centralizados**, **de red** (cada equipo con su sistema y recursos compartidos: Windows Server con Active Directory) y **distribuidos** (varios equipos que funcionan como uno solo).
- **De escritorio** (Windows 11, macOS, distribuciones Linux como Ubuntu), **de servidor** (Windows Server, Ubuntu Server, Red Hat), **móviles** (Android, iOS) y **empotrados** (dispositivos IoT).
- Según su licencia: **propietarios** y **libres o de código abierto** (GNU/Linux, licencia GPL).

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0222 Sistemas Operativos Monopuesto de SMR, 0369 Implantación de Sistemas Operativos de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado prepara el servidor que la alojará: compara sistemas operativos, instala una máquina virtual con Ubuntu Server y Windows Server, y despliega la aplicación en un contenedor Docker. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: guías de instalación paso a paso con capturas y ampliación con un hipervisor de tipo 1.

## 8. Conclusión

Como hemos visto, el sistema operativo es el intermediario entre el hardware y las aplicaciones: se compone de núcleo, gestores e interfaces, se organiza en estructuras monolíticas, en capas, de micronúcleo o híbridas, cumple funciones de gestión de procesos, memoria, ficheros, entrada/salida y seguridad, y se clasifica según usuarios, tareas, tiempo de respuesta y uso. Este tema no puede entenderse de forma aislada: la nota de la alumna llega a la sala de servidores desde el aula de programación (temas 23 a 30); el sistema operativo la ejecuta como proceso (tema 16), le asigna memoria (tema 17), se administra para que el servicio funcione (tema 20) y la entrega a la red (temas 61 a 69) para que llegue al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de sistemas operativos de SMR y ASIR y en Sistemas Informáticos de DAM y DAW, porque todo servicio informático se apoya en un sistema operativo bien elegido y configurado. Como reflexión personal, la virtualización y los contenedores han convertido el aula en un pequeño centro de datos, donde cada estudiante puede instalar, romper y reconstruir sistemas sin riesgo.

## 9. Bibliografía, webgrafía y normativa

- Silberschatz, A.; Galvin, P. B.; Gagne, G. *Fundamentos de sistemas operativos*. McGraw-Hill.
- Tanenbaum, A. S.; Bos, H. *Sistemas operativos modernos*. Pearson.
- Stallings, W. *Sistemas operativos: aspectos internos y principios de diseño*. Pearson.
- Documentación oficial de Ubuntu Server, Microsoft Learn (Windows Server) y Docker.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el SO entre hardware y programas · E: el 8 llega a la sala de servidores: proceso, memoria, disco, red; el SO del móvil muestra el aviso · S: C-E-F-T.
2. **Concepto y evolución**: máquina extendida + gestor de recursos · comodidad, eficiencia, evolución · generaciones: sin SO, lotes, multiprogramación y tiempo compartido (UNIX 69), PC y GUI (Linux 91), móviles y nube.
3. **Componentes**: núcleo (modo núcleo/usuario, llamadas al sistema, interrupciones) · gestores de procesos, memoria, ficheros, E/S (drivers), red · shell, GUI, API, utilidades.
4. **Estructura**: monolítica (Linux) · capas (THE) · micronúcleo (MINIX, QNX) · híbrida (Windows NT, macOS) · hipervisor tipo 1 y 2 · contenedores (Docker, Kubernetes).
5. **Funciones**: procesos y memoria · ficheros y E/S (DMA, buffering, spooling) · protección, seguridad, comunicaciones.
6. **Tipos**: mono/multiusuario, mono/multitarea, mono/multiprocesador (SMP) · lotes, tiempo compartido, tiempo real (hard/soft) · centralizado, de red, distribuido · escritorio, servidor, móvil, empotrado · propietario/libre.
7. **Aplicación en el aula**: 0222 SMR, 0369 ASIR, 0483 DAM/DAW · preparar el servidor de la aplicación de notas: VM + Docker · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: intermediario, componentes, estructura, funciones, tipos · I: 23–30 → 16 → 17 → 20 → 61–69 · N: todo servicio se apoya en un SO + reflexión: el aula como centro de datos.
