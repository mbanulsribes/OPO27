# Tema 61. Redes y servicios de comunicaciones

**Parada 6 · Pasillos y cableado** · Sigla del índice: **A-T-C-S-E** («A Todos Conecta Su Escuela»): Arquitecturas, Tipos, Componentes, Servicios, Ejemplos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-61.pdf)

## Índice

- 1\. Introducción
- 2\. Arquitecturas de red
    - 2.1. Modelo de referencia OSI
    - 2.2. Arquitectura TCP/IP
    - 2.3. Comparación entre OSI y TCP/IP
- 3\. Tipos de redes
    - 3.1. Según su extensión
    - 3.2. Según su ámbito
    - 3.3. Según su medio de transmisión
    - 3.4. Según su arquitectura
    - 3.5. Según su topología
- 4\. Componentes de una red
    - 4.1. Componentes hardware
    - 4.2. Componentes software
- 5\. Servicios de comunicaciones
    - 5.1. El correo electrónico
    - 5.2. La web y la navegación por Internet
    - 5.3. Transferencia de archivos
    - 5.4. Servicios de voz
    - 5.5. Otros servicios
- 6\. Ejemplos de redes
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Esos datos solo tienen valor si llegan a quien los necesita, y para eso existen las redes de comunicaciones, que hoy conectan a miles de millones de personas y dispositivos y sostienen desde el correo hasta la enseñanza a distancia.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Es la última parada del viaje, los pasillos y el cableado: el 8 sale del servidor por la red local del instituto, cruza Internet y llega al móvil de la familia por la red móvil, convertido en una notificación, un correo o una página web.

Para ello, el tema se estructura en los siguientes apartados: las arquitecturas de red; los tipos de redes; sus componentes; los servicios de comunicaciones; algunos ejemplos de redes; y, por último, su aplicación en el aula.

## 2. Arquitecturas de red

Una **red de comunicaciones** es un conjunto de equipos y dispositivos conectados entre sí para compartir información, recursos y servicios. Para que equipos de distintos fabricantes se entiendan, la comunicación se organiza en **niveles** o **capas**, cada uno con sus funciones y **protocolos** (tema 62).

### 2.1. Modelo de referencia OSI

Definido por la **ISO** (norma ISO/IEC 7498, 1984), tiene siete niveles:

| Nivel | Nombre | Función principal | Unidad de datos |
| --- | --- | --- | --- |
| 7 | Aplicación | Servicios para las aplicaciones | Datos |
| 6 | Presentación | Formato, cifrado y compresión | Datos |
| 5 | Sesión | Diálogo y sincronización | Datos |
| 4 | Transporte | Comunicación extremo a extremo fiable | Segmento |
| 3 | Red | Direccionamiento y encaminamiento | Paquete |
| 2 | Enlace | Tramas, control de errores y acceso al medio | Trama |
| 1 | Físico | Transmisión de bits por el medio | Bit |

Cada nivel añade su cabecera al bajar (**encapsulación**) y la quita al subir.

### 2.2. Arquitectura TCP/IP

Es la arquitectura real de Internet, desarrollada a partir de ARPANET y publicada en los documentos RFC del IETF. Tiene cuatro niveles: **acceso a la red** (Ethernet, Wi-Fi), **Internet** (IP, ICMP), **transporte** (TCP, UDP) y **aplicación** (HTTP, DNS, SMTP).

### 2.3. Comparación entre OSI y TCP/IP

| | OSI | TCP/IP |
| --- | --- | --- |
| Origen | Modelo teórico de la ISO | Protocolos reales de Internet |
| Niveles | 7 | 4 (o 5, si se separan físico y enlace) |
| Aplicación | Separa sesión, presentación y aplicación | Las reúne en una sola |
| Uso | Referencia para enseñar y describir | Implantación en todo el mundo |

## 3. Tipos de redes

### 3.1. Según su extensión

- **PAN** (área personal): pocos metros; Bluetooth.
- **LAN** (área local): un edificio o un campus; Ethernet y Wi-Fi (tema 67).
- **MAN** (área metropolitana): una ciudad.
- **WAN** (área extensa): países y continentes; Internet es la mayor (tema 69).

### 3.2. Según su ámbito

- **Públicas** y **privadas**.
- **Intranet** (red privada de una organización con tecnología de Internet), **extranet** (intranet abierta a colaboradores externos) e **Internet**.
- **VPN**: red privada virtual que crea un túnel cifrado sobre una red pública (tema 72).

### 3.3. Según su medio de transmisión

**Cableadas** (par trenzado, coaxial, fibra óptica) e **inalámbricas** (Wi-Fi, redes móviles 4G y 5G, satélite). Los medios se estudian en el tema 63.

### 3.4. Según su arquitectura

- **Cliente-servidor**: unos equipos ofrecen servicios y otros los piden. Es el modelo de la aplicación de notas.
- **Entre iguales** (P2P): todos los equipos pueden ser clientes y servidores a la vez.
- **Computación en la nube**: servicios ofrecidos a través de Internet como infraestructura (IaaS), plataforma (PaaS) o software (SaaS).

### 3.5. Según su topología

| Topología | Descripción | Ventajas e inconvenientes |
| --- | --- | --- |
| **Bus** | Todos los equipos en un cable común | Barata; un fallo del cable corta la red |
| **Anillo** | Cada equipo conectado al siguiente, cerrando un círculo | Ordenada; un fallo puede romper el anillo |
| **Estrella** | Todos conectados a un nodo central (conmutador) | La más usada en LAN; depende del nodo central |
| **Árbol** o jerárquica | Estrellas conectadas entre sí | Escalable; habitual en edificios |
| **Malla** | Varios caminos entre nodos | Muy fiable; cara; típica de WAN e Internet |

Se distingue la topología **física** (cómo están los cables) de la **lógica** (cómo circulan los datos).

## 4. Componentes de una red

### 4.1. Componentes hardware

- **Equipos finales**: ordenadores, servidores, móviles, impresoras, dispositivos IoT.
- **Tarjeta de red** (NIC), con una **dirección MAC** única de 48 bits.
- **Dispositivos de interconexión**: **conmutador** (*switch*, nivel 2), **encaminador** (*router*, nivel 3), **punto de acceso** inalámbrico, **cortafuegos** y, en el pasado, concentradores (*hubs*) y puentes.
- **Medios de transmisión** y **cableado estructurado** (armarios de comunicaciones, paneles de parcheo y rosetas, según la norma ISO/IEC 11801).

### 4.2. Componentes software

- **Sistemas operativos de red** y de servidor (tema 68).
- **Protocolos** de cada nivel y **controladores** de las tarjetas.
- **Servicios de red**: DHCP, DNS, servicios de directorio y de ficheros.
- **Aplicaciones** cliente y servidor: navegadores, servidores web, clientes de correo.
- **Herramientas de gestión** y de seguridad.

## 5. Servicios de comunicaciones

### 5.1. El correo electrónico

Envío asíncrono de mensajes entre buzones. **SMTP** envía el correo entre servidores; **POP3** lo descarga e **IMAP** lo gestiona en el servidor. El formato **MIME** permite adjuntos y caracteres de cualquier idioma. Para evitar la suplantación se usan SPF, DKIM y DMARC.

### 5.2. La web y la navegación por Internet

La **World Wide Web** (Berners-Lee, CERN, 1989) es un sistema de documentos de hipertexto enlazados. Se basa en **HTTP** y su versión segura **HTTPS** (HTTP sobre TLS), en las **URL** para identificar los recursos y en **HTML**, CSS y JavaScript para las páginas. El **DNS** traduce los nombres de dominio a direcciones IP. Versiones actuales: HTTP/2 y HTTP/3 (sobre QUIC).

### 5.3. Transferencia de archivos

**FTP** (y sus versiones seguras **SFTP** y FTPS), servicios de ficheros en red como **SMB** (Windows) y **NFS** (Linux), y almacenamiento en la nube.

### 5.4. Servicios de voz

**Voz sobre IP** (VoIP): la voz se digitaliza y viaja en paquetes por la red, con protocolos como **SIP** para establecer la llamada y **RTP** para transportar el audio. Incluye la telefonía IP de las organizaciones y las aplicaciones de mensajería y videollamada.

### 5.5. Otros servicios

Acceso remoto (SSH, escritorio remoto), mensajería instantánea, videoconferencia (como las plataformas de clases a distancia), *streaming* de audio y vídeo, servicios en la nube y notificaciones *push* en los móviles.

## 6. Ejemplos de redes

- **Internet**: red mundial de redes basada en TCP/IP, gobernada por organismos como el IETF, la ICANN y el W3C.
- **Redes de telefonía móvil**: 4G (LTE) y **5G**, con mayor velocidad, menor latencia y conexión masiva de dispositivos IoT.
- **Redes de fibra hasta el hogar** (FTTH), que dan acceso a Internet a la mayoría de los hogares.
- **Redes educativas**: en la Comunitat Valenciana, la red de los centros educativos públicos gestionada por la Conselleria, y **RedIRIS**, la red académica y de investigación española.
- **Redes de sensores e IoT** y **redes de satélites** de órbita baja.

En el ejemplo: el 8 viaja por la LAN del instituto (estrella de Ethernet), sale por la red educativa a Internet y llega al móvil de la familia por la red 5G.

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales y 0227 Servicios en Red de SMR, 0370 Planificación y Administración de Redes de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado dibuja el mapa de la red del instituto, identifica sus componentes, topología y tipo, y sigue con `tracert`, `nslookup` y Wireshark el camino que recorre una petición desde el servidor de notas hasta un móvil, reconociendo cada servicio que interviene. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas del mapa de red y ampliación con un simulador como Packet Tracer.

## 8. Conclusión

Como hemos visto, las redes de comunicaciones se organizan en arquitecturas por niveles como OSI y TCP/IP, se clasifican por extensión, ámbito, medio, arquitectura y topología, se componen de elementos hardware y software, y ofrecen servicios como el correo, la web, la transferencia de archivos o la voz. Este tema no puede entenderse de forma aislada: es la puerta de la última parada del viaje de la nota de la alumna, que se desarrolla nivel a nivel en los temas 62 a 66, se concreta en la red local (tema 67) y en las redes de área extensa (tema 69), y se protege con la seguridad en red (tema 72) hasta llegar al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes y servicios de SMR, ASIR y DAM y DAW, porque no existe ya ningún sistema informático aislado. Como reflexión personal, partir de la propia red del instituto convierte algo invisible para el alumnado en un objeto de estudio cercano que puede ver, tocar y analizar.

## 9. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- ISO/IEC 7498-1 (modelo OSI); RFC 1122 (requisitos de los equipos en Internet); ISO/IEC 11801 (cableado estructurado).
- Cisco Networking Academy (netacad.com); IETF (ietf.org).
- Ley 11/2022, General de Telecomunicaciones.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; solo valen si llegan · E: última parada, pasillos y cableado: LAN, Internet, red móvil · S: A-T-C-S-E.
2. **Arquitecturas**: red = compartir · niveles y protocolos · OSI 7 (físico, enlace, red, transporte, sesión, presentación, aplicación; bit, trama, paquete, segmento) · TCP/IP 4 (acceso, Internet, transporte, aplicación) · teórico frente a real.
3. **Tipos**: PAN, LAN, MAN, WAN · pública/privada, intranet, extranet, VPN · cableada/inalámbrica · cliente-servidor, P2P, nube (IaaS, PaaS, SaaS) · bus, anillo, estrella, árbol, malla; física/lógica.
4. **Componentes**: equipos finales, NIC y MAC, switch, router, punto de acceso, cortafuegos, cableado estructurado (ISO/IEC 11801) · SO de red, protocolos, drivers, DHCP/DNS, aplicaciones, gestión.
5. **Servicios**: correo SMTP/POP3/IMAP, MIME, SPF/DKIM/DMARC · web HTTP/HTTPS, URL, HTML, DNS, HTTP/3 · FTP/SFTP, SMB, NFS · VoIP SIP y RTP · SSH, videoconferencia, streaming, push.
6. **Ejemplos**: Internet (IETF, ICANN, W3C), 4G/5G, FTTH, red educativa y RedIRIS, IoT, satélites.
7. **Aplicación en el aula**: 0225, 0227, 0370, 0483 · mapa de la red del instituto + tracert, nslookup, Wireshark · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: arquitecturas, tipos, componentes, servicios · I: 62–66 → 67 → 69 → 72 · N: ningún sistema aislado + reflexión: la red del instituto, visible.
