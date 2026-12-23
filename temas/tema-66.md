# Tema 66. Funciones y servicios en niveles sesión, presentación y aplicación. Protocolos. Estándares

**Parada 6 · Pasillos y cableado** · Sigla del índice: **S-P-A-E** («Sale Para Avisar Enseguida»): Sesión, Presentación, Aplicación, Estándares.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-66.pdf)

## Índice

- 1\. Introducción
- 2\. Nivel de sesión
    - 2.1. Funciones y servicios
    - 2.2. Protocolos
- 3\. Nivel de presentación
    - 3.1. Funciones y servicios
    - 3.2. Protocolos y formatos
- 4\. Nivel de aplicación
    - 4.1. Funciones y modelos
    - 4.2. Servicios y protocolos
        - 4.2.1. Servicios de archivos
        - 4.2.2. Servicios web
        - 4.2.3. Servicios de nombres
        - 4.2.4. Servicios de directorio
        - 4.2.5. Servicios de correo electrónico y mensajería
        - 4.2.6. Servicios de conexión remota y configuración
        - 4.2.7. Servicios de transmisión en tiempo real
- 5\. Estándares
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Las personas no ven tramas ni paquetes: ven páginas web, correos, videollamadas y notificaciones. Los niveles superiores de la arquitectura son los que convierten la red en servicios útiles, y en ellos se deciden cosas tan importantes como el formato de los datos, su cifrado o el diálogo entre cliente y servidor.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, el móvil pregunta al DNS la dirección del servidor de notas, abre una sesión segura con TLS, recibe el 8 en formato JSON codificado en UTF-8 mediante una petición HTTPS y, además, el servidor le envía un correo y una notificación *push*.

Para ello, el tema se estructura en los siguientes apartados: el nivel de sesión; el nivel de presentación; el nivel de aplicación, con sus servicios y protocolos; los estándares; y, por último, su aplicación en el aula.

## 2. Nivel de sesión

### 2.1. Funciones y servicios

El **nivel de sesión** (nivel 5 de OSI) organiza y sincroniza el diálogo entre las aplicaciones de dos equipos.

- **Establecimiento, mantenimiento y liberación de sesiones**.
- **Control del diálogo**: quién habla en cada momento (símplex, semidúplex o dúplex), con un **testigo** de turno.
- **Sincronización**: inserta **puntos de control** para que, si la comunicación se corta, se reanude desde el último punto en lugar de empezar de nuevo.
- **Gestión de actividades** y agrupamiento de mensajes.

En TCP/IP no existe como nivel separado: sus funciones las asumen las aplicaciones o protocolos concretos. En la web, la **sesión** se mantiene con **cookies** o **tokens** (como JWT) porque HTTP no guarda estado.

### 2.2. Protocolos

- **ISO 8327** (protocolo de sesión OSI).
- **RPC** (llamada a procedimiento remoto) y sus sucesores, como **gRPC**.
- **NetBIOS** (sesiones en redes Windows antiguas).
- **SIP** (establecimiento de sesiones multimedia), PPTP, y la reanudación de sesiones de **TLS**.
- **WebSocket**: mantiene abierta una sesión bidireccional entre navegador y servidor.

## 3. Nivel de presentación

### 3.1. Funciones y servicios

El **nivel de presentación** (nivel 6) se ocupa de la **sintaxis y la semántica** de los datos, para que equipos con representaciones internas distintas se entiendan.

- **Traducción y representación común**: codificación de caracteres (ASCII, Unicode, UTF-8), orden de los bytes (*big endian* y *little endian*) y estructuras de datos.
- **Serialización**: convertir estructuras en una secuencia de bytes para transmitirlas.
- **Compresión**, para reducir el volumen.
- **Cifrado** y descifrado, para la confidencialidad.

### 3.2. Protocolos y formatos

- **ASN.1** con las reglas **BER** y **DER** (usadas en los certificados X.509 y en SNMP) y **XDR** (RPC de Sun).
- **TLS** (*Transport Layer Security*, versión 1.3, RFC 8446), heredero de SSL: autenticación con certificados, cifrado y integridad. Se sitúa entre el transporte y la aplicación.
- **MIME**: tipos de contenido en el correo y la web (text/html, application/json, image/png).
- **Formatos de intercambio**: **XML**, **JSON**, YAML y Protocol Buffers.
- **Formatos multimedia**: JPEG, PNG, MP3, MPEG-4 y los códecs de vídeo (tema 1).

En el ejemplo: la respuesta del servidor es `{"modulo": "Programación", "nota": 8}` en JSON, en UTF-8, comprimida con gzip y cifrada con TLS 1.3.

## 4. Nivel de aplicación

### 4.1. Funciones y modelos

El **nivel de aplicación** (nivel 7) ofrece los servicios de red directamente a las aplicaciones y a las personas usuarias. Modelos de funcionamiento:

- **Cliente-servidor**: el cliente pide y el servidor responde (web, correo).
- **Entre iguales** (P2P): todos los nodos son clientes y servidores (BitTorrent).
- **Publicación-suscripción**: los clientes se suscriben a temas y reciben los mensajes (MQTT en IoT, notificaciones *push*).
- **Servicios web y API**: **REST** (recursos identificados por URL y métodos HTTP), SOAP (mensajes XML) y GraphQL.

### 4.2. Servicios y protocolos

#### 4.2.1. Servicios de archivos

- **FTP** (puertos 20 y 21): transferencia de ficheros con conexiones de control y de datos, en modo activo o pasivo; sin cifrar. **SFTP** (sobre SSH) y **FTPS** (con TLS) son sus versiones seguras. **TFTP** (sobre UDP), sencillo, para arranque por red.
- **Sistemas de ficheros en red**: **SMB/CIFS** (Windows, Samba) y **NFS** (Linux).
- **WebDAV** y almacenamiento en la nube.

#### 4.2.2. Servicios web

- **HTTP** (puerto 80) y **HTTPS** (443): protocolo sin estado de petición y respuesta. **Métodos**: GET, POST, PUT, PATCH, DELETE. **Códigos de estado**: 1xx informativos, 2xx correctos (200 OK, 201 Created), 3xx redirecciones (301, 304), 4xx errores del cliente (400, 401, 403, 404) y 5xx del servidor (500, 503).
- Versiones: HTTP/1.1 (conexiones persistentes), **HTTP/2** (multiplexación y compresión de cabeceras) y **HTTP/3** (sobre QUIC).
- Elementos: **URL**, cabeceras, *cookies*, caché, servidores web (Apache, Nginx), proxies y CDN.

#### 4.2.3. Servicios de nombres

El **DNS** (puerto 53, RFC 1034 y 1035) traduce nombres de dominio a direcciones IP con una base de datos **jerárquica y distribuida**: raíz, dominios de primer nivel (.es, .com, .org), de segundo nivel y subdominios.

- **Resolución recursiva** e **iterativa**, con caché y tiempo de vida (TTL).
- **Registros**: A (IPv4), AAAA (IPv6), CNAME (alias), MX (correo), NS (servidores de nombres), PTR (resolución inversa), TXT (SPF y verificaciones) y SOA.
- Seguridad con **DNSSEC**, y privacidad con DNS sobre HTTPS (DoH) y sobre TLS (DoT).

#### 4.2.4. Servicios de directorio

Bases de datos jerárquicas de usuarios, equipos y recursos para la **autenticación centralizada**: **LDAP** (puerto 389; LDAPS 636), basado en el estándar **X.500**; implementaciones como **Active Directory** de Microsoft (con Kerberos) y OpenLDAP.

#### 4.2.5. Servicios de correo electrónico y mensajería

- **SMTP** (puertos 25 y 587): envío y transferencia entre servidores.
- **POP3** (110; 995 con TLS): descarga y, normalmente, borrado del servidor.
- **IMAP** (143; 993 con TLS): gestión del correo en el servidor, sincronizado entre dispositivos.
- **MIME**, y autenticidad con **SPF**, **DKIM** y **DMARC**.
- **Mensajería instantánea**: XMPP y protocolos propios; notificaciones *push* de los sistemas móviles.

#### 4.2.6. Servicios de conexión remota y configuración

- **Telnet** (23, sin cifrar, obsoleto) y **SSH** (22, cifrado, también para túneles y transferencia).
- **Escritorio remoto**: RDP y VNC.
- **DHCP** (puertos 67 y 68): configuración automática de los equipos (proceso DORA: Discover, Offer, Request, Acknowledge).
- **SNMP** (161 y 162): supervisión y gestión de los dispositivos de red.
- **NTP** (123): sincronización de la hora.

#### 4.2.7. Servicios de transmisión en tiempo real

- **RTP** y **RTCP**: transporte de audio y vídeo sobre UDP con marcas de tiempo.
- **SIP**: establecimiento de llamadas de voz sobre IP.
- **WebRTC**: videollamadas directamente en el navegador.
- **Streaming** adaptativo sobre HTTP: HLS y MPEG-DASH, que ajustan la calidad al ancho de banda.

## 5. Estándares

- **ISO/IEC**: modelo OSI (ISO/IEC 7498), protocolos de sesión y presentación (ISO 8327, ASN.1 de la serie X.680 de la UIT-T).
- **IETF**: los protocolos de aplicación de Internet se publican como **RFC**: HTTP/1.1 (RFC 9112), HTTP/2 (RFC 9113), HTTP/3 (RFC 9114), DNS (RFC 1034/1035), SMTP (RFC 5321), IMAP (RFC 9051), TLS 1.3 (RFC 8446), SSH (RFC 4251).
- **UIT-T**: X.500 (directorio) y X.509 (certificados).
- **W3C**: HTML, CSS, XML, accesibilidad web (**WCAG**).
- **ECMA**: JSON (ECMA-404) y JavaScript (ECMAScript).
- **IANA**: asignación de puertos y tipos MIME.
- En el sector público español, el **Esquema Nacional de Interoperabilidad** (RD 4/2010) fija los estándares que deben usar las administraciones.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0227 Servicios en Red de SMR, 0375 Servicios de Red e Internet de ASIR, 0614 Despliegue de Aplicaciones Web de DAW y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado pone en marcha los servicios que necesita la aplicación en una red virtual: DHCP para los equipos, un servidor DNS con el nombre `notas.instituto.test`, un servidor web Nginx con HTTPS y certificado, una API REST que devuelve las notas en JSON, un servidor de correo para los avisos y acceso de administración por SSH, comprobando cada servicio con `dig`, `curl` y Wireshark. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: guías de configuración por servicio, reparto de servicios por parejas y ampliación con un directorio LDAP o con WebSocket.

## 7. Conclusión

Como hemos visto, el nivel de sesión organiza y sincroniza el diálogo, el nivel de presentación garantiza una representación común, cifrada y comprimida de los datos, y el nivel de aplicación ofrece los servicios que usan las personas: archivos, web, nombres, directorio, correo, conexión remota y tiempo real, definidos por estándares de ISO, IETF, UIT-T y W3C. Este tema no puede entenderse de forma aislada: es la cima de la arquitectura por niveles (tema 62); sus mensajes viajan sobre TCP, UDP o QUIC (tema 65) por la red local y extensa (temas 67 y 69), se protegen con la seguridad en red (tema 72) y son el punto en el que la aplicación programada en el aula (temas 23 a 30) entrega por fin la nota de la alumna al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de servicios en red y despliegue de aplicaciones de SMR, ASIR y DAW, porque instalar y mantener estos servicios es el trabajo diario de cualquier departamento de sistemas. Como reflexión personal, montar toda la cadena de servicios de una aplicación real, desde el DNS hasta el correo, ayuda al alumnado a ver la informática como un sistema completo y no como piezas sueltas.

## 8. Bibliografía, webgrafía y normativa

- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Fielding, R. T. (2000). *Architectural Styles and the Design of Network-based Software Architectures* (tesis doctoral sobre REST). Universidad de California.
- RFC 9110–9114 (HTTP), RFC 1034 y 1035 (DNS), RFC 5321 (SMTP), RFC 9051 (IMAP), RFC 8446 (TLS 1.3), RFC 4251 (SSH), RFC 4511 (LDAP), RFC 2131 (DHCP); ECMA-404 (JSON).
- MDN Web Docs (developer.mozilla.org).
- Real Decreto 4/2010, por el que se regula el Esquema Nacional de Interoperabilidad.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; la red se ve como servicios · E: DNS, sesión TLS, JSON en UTF-8 por HTTPS, correo y push · S: S-P-A-E.
2. **Sesión**: establecer, mantener, liberar · control del diálogo y testigo · puntos de control · en TCP/IP lo hacen las aplicaciones: cookies, JWT · ISO 8327, RPC/gRPC, NetBIOS, SIP, WebSocket.
3. **Presentación**: sintaxis común, Unicode, endianness, serialización, compresión, cifrado · ASN.1 (BER, DER), XDR, TLS 1.3, MIME, XML, JSON, YAML, Protocol Buffers, JPEG, MP3.
4. **Aplicación**: cliente-servidor, P2P, publicación-suscripción (MQTT), REST, SOAP, GraphQL · archivos: FTP (20/21), SFTP, FTPS, TFTP, SMB, NFS · web: HTTP 80 / HTTPS 443, métodos, códigos 1xx–5xx, HTTP/2 y /3, Nginx, CDN · DNS 53: jerarquía, recursiva/iterativa, A, AAAA, CNAME, MX, NS, PTR, TXT, DNSSEC, DoH · LDAP 389, X.500, Active Directory · correo: SMTP 25/587, POP3 110, IMAP 143, SPF/DKIM/DMARC · SSH 22, RDP, DHCP DORA, SNMP, NTP · RTP, SIP, WebRTC, HLS, DASH.
5. **Estándares**: ISO/IEC, IETF (RFC), UIT-T (X.500, X.509), W3C (HTML, WCAG), ECMA (JSON), IANA · ENI (RD 4/2010).
6. **Aplicación en el aula**: 0227, 0375, 0614, 0483 · servicios de la aplicación de notas: DHCP, DNS, Nginx con HTTPS, API REST JSON, correo, SSH · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: diálogo, representación, servicios, estándares · I: 62 → 65 → 67/69 → 72 → 23–30 · N: instalar servicios, trabajo diario + reflexión: la informática como sistema completo.
