# Tema 68. Software de sistemas en red. Componentes. Funciones. Estructura

**Parada 6 · Pasillos y cableado** · Sigla del índice: **S-C-F-E** («Servidores Conectan a Familias Enseguida»): Software de red, Componentes, Funciones, Estructura.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-68.pdf)

## Índice

- 1\. Introducción
- 2\. Software de sistemas en red
    - 2.1. Concepto y evolución
    - 2.2. Sistemas operativos de red y sistemas distribuidos
- 3\. Componentes
    - 3.1. Componentes en el servidor
    - 3.2. Componentes en el cliente
    - 3.3. Componentes de comunicaciones y middleware
- 4\. Funciones
    - 4.1. Gestión de usuarios y del directorio
    - 4.2. Compartición de recursos
    - 4.3. Servicios de infraestructura
    - 4.4. Seguridad, supervisión y alta disponibilidad
- 5\. Estructura
    - 5.1. Modelos de arquitectura
    - 5.2. Arquitecturas en capas y por servicios
    - 5.3. Virtualización y nube
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Una red no es solo cables y conmutadores: lo que la convierte en útil es el software que permite que muchos equipos compartan usuarios, ficheros, impresoras y aplicaciones como si fueran un único sistema. Ese software de sistemas en red es el que instala y mantiene cualquier departamento de informática.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, antes incluso de poner el 8, la profesora inicia sesión con su cuenta del dominio del instituto; el servicio de directorio comprueba quién es y qué puede hacer, el DHCP ya había dado una dirección a su portátil, el DNS le indica dónde está el servidor de notas y la aplicación web, desplegada en contenedores, guarda el dato en el servidor de bases de datos.

Para ello, el tema se estructura en los siguientes apartados: el concepto de software de sistemas en red; sus componentes; sus funciones; su estructura; y, por último, su aplicación en el aula.

## 2. Software de sistemas en red

### 2.1. Concepto y evolución

El **software de sistemas en red** es el conjunto de programas que permite que varios equipos conectados compartan recursos y servicios de forma coordinada, segura y transparente para quien los usa. Incluye los sistemas operativos de red, los servicios de red, el *middleware* y las herramientas de gestión.

Evolución:

- **Sistemas centralizados**: un gran ordenador con terminales.
- **Redes de ordenadores personales** con servidores de ficheros e impresión (Novell NetWare, años ochenta y noventa).
- **Sistemas operativos con red integrada**: UNIX y Linux, Windows NT y Windows Server, con dominios y directorios.
- **Sistemas distribuidos**, **virtualización**, **nube** y **contenedores**.

### 2.2. Sistemas operativos de red y sistemas distribuidos

- **Sistema operativo de red** (NOS): cada equipo tiene su propio sistema operativo, y el usuario sabe que hay varios equipos. Añade servicios para compartir recursos y gestionar usuarios de forma centralizada. Ejemplos: **Windows Server** con Active Directory, distribuciones **Linux** de servidor (Ubuntu Server, Red Hat Enterprise Linux, Debian) con Samba, OpenLDAP o FreeIPA.
- **Sistema operativo distribuido**: el conjunto de equipos se presenta como un único sistema; la distribución es **transparente** (de acceso, ubicación, replicación, concurrencia y fallos). Es más difícil de construir; hoy sus ideas aparecen en los clústeres, los sistemas de ficheros distribuidos y las plataformas de la nube.

## 3. Componentes

### 3.1. Componentes en el servidor

- **Núcleo del sistema operativo** con la pila de protocolos de red (tema 15).
- **Servicios** (demonios en Linux, servicios en Windows) que atienden peticiones: directorio, ficheros, impresión, web, correo, bases de datos.
- **Sistema de ficheros** con permisos y cuotas (tema 20).
- **Herramientas de administración** locales y remotas.

### 3.2. Componentes en el cliente

- **Redirector** o cliente de red: decide si una petición es local o debe enviarse a la red (por ejemplo, una unidad de red mapeada).
- **Clientes de los servicios**: cliente SMB o NFS, cliente DNS (resolutor), navegador, cliente de correo.
- **Agentes** de gestión y de seguridad.

### 3.3. Componentes de comunicaciones y middleware

- **Pila de protocolos** TCP/IP y **controladores** de las tarjetas de red.
- **Interfaz de *sockets***: la API con la que los programas usan la red.
- ***Middleware***: capa de software entre el sistema operativo y las aplicaciones distribuidas que oculta la heterogeneidad. Tipos:
    - Llamadas a procedimientos remotos: **RPC**, Java RMI, **gRPC**.
    - Objetos distribuidos: CORBA.
    - **Mensajería** asíncrona y colas: RabbitMQ, Apache Kafka, MQTT.
    - **Servicios web y API**: REST y SOAP sobre HTTP.
    - Acceso a datos: ODBC y JDBC.

## 4. Funciones

### 4.1. Gestión de usuarios y del directorio

- **Servicio de directorio**: base de datos jerárquica y centralizada de usuarios, grupos, equipos e impresoras. **Active Directory** organiza los objetos en dominios, árboles, bosques y unidades organizativas; en Linux, **OpenLDAP** o FreeIPA.
- **Autenticación única** (*single sign-on*) con **Kerberos**, y autorización mediante grupos y permisos.
- **Directivas de grupo** (GPO) para configurar de forma centralizada los equipos y las cuentas.
- **Perfiles móviles** y carpetas redirigidas.

### 4.2. Compartición de recursos

- **Ficheros**: carpetas compartidas con **SMB** (Windows, Samba) o **NFS** (Linux), con permisos de recurso compartido y de sistema de ficheros, y espacios de nombres distribuidos (DFS).
- **Impresión**: servidores de impresión con colas, controladores y permisos (IPP, CUPS).
- **Aplicaciones**: servidores de aplicaciones y escritorios remotos (RDS, VDI).

### 4.3. Servicios de infraestructura

- **DHCP**: direcciones IP automáticas, con ámbitos, reservas y concesiones.
- **DNS**: resolución de nombres, imprescindible también para Active Directory.
- **NTP**: hora sincronizada, necesaria para Kerberos y los registros.
- **Servidores web y de aplicaciones** (Apache, Nginx, IIS, Tomcat), **bases de datos** y **correo** (tema 66).
- **Instalación por red** y despliegue de software (PXE, WDS).

### 4.4. Seguridad, supervisión y alta disponibilidad

- **Seguridad**: cortafuegos, control de acceso, cifrado, certificados (infraestructura de clave pública), auditoría y registros (tema 72).
- **Supervisión y gestión**: SNMP, consolas de administración, herramientas como Zabbix o Nagios.
- **Copias de seguridad** centralizadas.
- **Alta disponibilidad**: **clústeres** de conmutación por error, **balanceo de carga**, **replicación** de servicios y de datos, y almacenamiento compartido (NAS, SAN).

## 5. Estructura

### 5.1. Modelos de arquitectura

- **Cliente-servidor**: los servidores ofrecen servicios y los clientes los piden. Puede ser de **dos niveles** (cliente y servidor de datos) o de **tres niveles** (presentación, lógica de negocio y datos), como la aplicación de notas: navegador, servidor de aplicaciones y base de datos.
- **Entre iguales** (P2P): todos los nodos son a la vez clientes y servidores; sin punto único de fallo.
- **Grupo de trabajo** frente a **dominio** en redes Windows: en el grupo de trabajo cada equipo gestiona sus cuentas; en el dominio, un controlador las centraliza.

### 5.2. Arquitecturas en capas y por servicios

- **En capas**: cada capa ofrece servicios a la superior (como los niveles de red del tema 62 y las capas de una aplicación web).
- **Orientada a servicios** (SOA): funcionalidades ofrecidas como servicios reutilizables.
- **Microservicios**: la aplicación se divide en servicios pequeños e independientes que se comunican por API y se despliegan por separado, frente a las aplicaciones **monolíticas**.
- **Arquitectura dirigida por eventos**, con colas de mensajes.

### 5.3. Virtualización y nube

- **Virtualización de servidores** con hipervisores (VMware ESXi, Hyper-V, KVM, Proxmox), que consolida muchos servidores en pocos equipos físicos (tema 15).
- **Contenedores** (Docker) y su **orquestación** (Kubernetes), base de los microservicios.
- **Computación en la nube**: modelos **IaaS**, **PaaS** y **SaaS**, y despliegues pública, privada e híbrida.
- **Redes definidas por software** (SDN) e **infraestructura como código** (Ansible, Terraform).

En el ejemplo: la aplicación de notas tiene tres niveles desplegados en contenedores Docker sobre un servidor virtualizado con Proxmox, y la autenticación de profesorado se integra con el directorio del instituto.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0224 Sistemas Operativos en Red y 0227 Servicios en Red de SMR, 0374 Administración de Sistemas Operativos y 0375 Servicios de Red e Internet de ASIR y 0614 Despliegue de Aplicaciones Web de DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado monta en máquinas virtuales la infraestructura que necesita: un controlador de dominio con Active Directory o Samba con las unidades organizativas de profesorado y alumnado, DHCP y DNS, una carpeta compartida con permisos por grupos, y la aplicación de notas en tres niveles con Docker Compose, comprobando que un cliente del dominio inicia sesión y accede a todo con su cuenta. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: guías paso a paso con capturas, máquinas virtuales ya preparadas para quien lo necesite y ampliación con Kubernetes o con un clúster de alta disponibilidad.

## 7. Conclusión

Como hemos visto, el software de sistemas en red, formado por sistemas operativos de red, servicios, *middleware* y herramientas de gestión, cumple funciones de directorio y autenticación, compartición de recursos, servicios de infraestructura, seguridad y alta disponibilidad, y se organiza en arquitecturas cliente-servidor, en capas, de microservicios, virtualizadas y en la nube. Este tema no puede entenderse de forma aislada: se apoya en el sistema operativo y su administración (temas 15 y 20), funciona sobre la red local (tema 67) con los servicios del nivel de aplicación (tema 66), y la seguridad en red (tema 72) lo protege, para que la aplicación de notas reciba el dato de la alumna y lo haga llegar al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de sistemas operativos en red, servicios y despliegue de SMR, ASIR y DAW, porque gestionar dominios, servidores y contenedores es el día a día de cualquier técnico de sistemas. Como reflexión personal, construir en clase un pequeño dominio igual que el del propio instituto, con sus cuentas y sus servicios, ayuda al alumnado a entender por qué todo funciona cuando inicia sesión cada mañana.

## 8. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Van Steen, M. *Sistemas distribuidos: principios y paradigmas*. Pearson.
- Coulouris, G.; Dollimore, J.; Kindberg, T.; Blair, G. *Sistemas distribuidos: conceptos y diseño*. Pearson.
- Silberschatz, A.; Galvin, P. B.; Gagne, G. *Fundamentos de sistemas operativos*. McGraw-Hill.
- Documentación oficial de Microsoft Learn (Windows Server y Active Directory), Samba, Ubuntu Server, Docker y Kubernetes.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el software convierte la red en un sistema · E: inicio de sesión en el dominio, directorio, DHCP, DNS, aplicación en contenedores, base de datos · S: S-C-F-E.
2. **Software de sistemas en red**: compartir de forma coordinada, segura y transparente · centralizado → NetWare → UNIX/Windows Server → distribuido, virtual, nube · NOS (cada equipo su SO; Windows Server, Linux) frente a SO distribuido (transparencias).
3. **Componentes**: servidor: núcleo, servicios (demonios), ficheros, administración · cliente: redirector, clientes SMB/NFS/DNS, agentes · comunicaciones: pila TCP/IP, drivers, sockets · middleware: RPC, RMI, gRPC, CORBA, RabbitMQ, Kafka, MQTT, REST/SOAP, ODBC/JDBC.
4. **Funciones**: directorio (AD: dominios, árboles, bosques, UO; OpenLDAP), Kerberos y SSO, GPO, perfiles · SMB, NFS, DFS, impresión IPP/CUPS, RDS/VDI · DHCP, DNS, NTP, web, bases de datos, correo, PXE · seguridad, PKI, SNMP, copias, clústeres, balanceo, replicación, NAS/SAN.
5. **Estructura**: cliente-servidor de 2 y 3 niveles, P2P, grupo de trabajo/dominio · capas, SOA, microservicios frente a monolito, eventos · hipervisores, Docker y Kubernetes, IaaS/PaaS/SaaS, SDN, infraestructura como código.
6. **Aplicación en el aula**: 0224, 0227, 0374, 0375, 0614 · dominio con UO, DHCP y DNS, carpeta compartida, aplicación de notas en 3 niveles con Docker Compose · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: componentes, funciones, estructura · I: 15/20 → 67 → 66 → 72 · N: dominios, servidores y contenedores a diario + reflexión: por qué funciona al iniciar sesión.
