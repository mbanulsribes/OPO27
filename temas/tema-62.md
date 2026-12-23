# Tema 62. Arquitectura de sistemas de comunicaciones. Arquitecturas basadas en niveles. Estándares

**Parada 6 · Pasillos y cableado** · Sigla del índice: **S-N-E** («Sin Niveles, Error»): Sistemas de comunicaciones, Niveles, Estándares.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-62.pdf)

## Índice

- 1\. Introducción
- 2\. Arquitecturas de sistemas de comunicaciones
    - 2.1. Sistema de comunicaciones
    - 2.2. Funciones y servicios
- 3\. Arquitecturas basadas en niveles
    - 3.1. Modelo OSI
        - 3.1.1. Niveles y funciones
        - 3.1.2. Servicios, interfaces y protocolos
        - 3.1.3. Unidades de información
    - 3.2. Arquitectura TCP/IP
        - 3.2.1. Niveles y funciones
        - 3.2.2. Protocolos
        - 3.2.3. Unidades de información
    - 3.3. Comparativa entre OSI y TCP/IP
- 4\. Estándares
    - 4.1. Tipos de estándares
    - 4.2. Organizaciones de normalización
- 5\. Aplicación en el aula
- 6\. Conclusión
- 7\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Que un móvil de cualquier marca pueda recibir datos de un servidor de cualquier otra a través de redes de operadores distintos solo es posible porque todos siguen la misma arquitectura por niveles y los mismos estándares.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, el 8 baja por los niveles del servidor: la aplicación lo pone en un mensaje HTTPS, el transporte lo trocea en segmentos TCP, la red les pone la dirección IP del móvil y el enlace los convierte en tramas que viajan como bits. En el móvil, el proceso se repite al revés.

Para ello, el tema se estructura en los siguientes apartados: las arquitecturas de sistemas de comunicaciones; las arquitecturas basadas en niveles, OSI y TCP/IP; los estándares; y, por último, su aplicación en el aula.

## 2. Arquitecturas de sistemas de comunicaciones

### 2.1. Sistema de comunicaciones

Un **sistema de comunicaciones** permite intercambiar información entre equipos a través de un medio. Sus elementos (tema 1) son el emisor, el receptor, el mensaje, el medio, el codificador y el decodificador, y el protocolo.

Una **arquitectura de comunicaciones** es el conjunto organizado de niveles, protocolos e interfaces que define cómo se comunican los equipos. Dividir el problema en niveles aporta:

- **Modularidad**: cada nivel resuelve una parte del problema.
- **Independencia**: se puede cambiar la implementación de un nivel sin afectar a los demás (por ejemplo, pasar de cable a Wi-Fi sin cambiar el navegador).
- **Interoperabilidad** entre fabricantes y **facilidad para estandarizar**.

### 2.2. Funciones y servicios

Funciones que debe resolver cualquier arquitectura: **direccionamiento**, **segmentación y reensamblado**, **encapsulación**, **control de errores**, **control de flujo**, **control de congestión**, **encaminamiento**, **multiplexación**, **sincronización** y **seguridad**.

Los servicios que un nivel da al superior pueden ser:

- **Orientados a conexión**: se establece la conexión, se transmiten los datos y se libera (como una llamada telefónica). Ejemplo: TCP.
- **No orientados a conexión**: cada mensaje viaja de forma independiente (como una carta). Ejemplo: UDP e IP.
- **Con o sin confirmación** de la recepción.

## 3. Arquitecturas basadas en niveles

### 3.1. Modelo OSI

El modelo de **interconexión de sistemas abiertos** (OSI) fue publicado por la ISO en 1984 (ISO/IEC 7498-1) como modelo de referencia. No es una arquitectura implantada, sino un marco para describir y comparar protocolos.

#### 3.1.1. Niveles y funciones

| Nivel | Funciones | Ejemplos |
| --- | --- | --- |
| 7 Aplicación | Servicios a las aplicaciones | HTTP, SMTP, DNS |
| 6 Presentación | Representación, cifrado y compresión de los datos | TLS, JPEG, UTF-8 |
| 5 Sesión | Establecimiento, mantenimiento y sincronización del diálogo | RPC, NetBIOS |
| 4 Transporte | Comunicación extremo a extremo, fiabilidad, control de flujo, puertos | TCP, UDP |
| 3 Red | Direccionamiento lógico y encaminamiento entre redes | IP, ICMP |
| 2 Enlace | Tramas, direcciones físicas, control de errores y acceso al medio | Ethernet, Wi-Fi |
| 1 Físico | Transmisión de bits: señales, conectores, medios | Cables, fibra, radio |

Los niveles 1 a 3 forman la **subred de comunicaciones** (se ejecutan en cada nodo del camino) y los niveles 4 a 7 son **extremo a extremo**. Los temas 63 a 66 desarrollan cada nivel.

#### 3.1.2. Servicios, interfaces y protocolos

- **Entidad**: elemento activo de un nivel. Las entidades del mismo nivel en equipos distintos son **entidades pares**.
- **Protocolo**: reglas de comunicación entre entidades pares (comunicación **horizontal** y virtual).
- **Servicio**: lo que un nivel ofrece al superior (comunicación **vertical** y real), a través de un **punto de acceso al servicio** (SAP).
- **Interfaz**: frontera entre dos niveles contiguos.
- **Primitivas de servicio**: solicitud, indicación, respuesta y confirmación.

#### 3.1.3. Unidades de información

Cada nivel recibe del superior una **unidad de datos de servicio** (SDU), le añade su **información de control** (PCI, normalmente una cabecera) y forma su **unidad de datos de protocolo** (PDU): **bits** en el físico, **tramas** en el enlace, **paquetes** en la red, **segmentos** en el transporte y **datos** en los niveles superiores. Este proceso es la **encapsulación**, y el inverso, la **desencapsulación**.

### 3.2. Arquitectura TCP/IP

Nació de la red **ARPANET** del Departamento de Defensa de EE. UU. Cerf y Kahn diseñaron TCP/IP en 1974, y en 1983 se convirtió en el protocolo de ARPANET. Es la base de Internet y sus normas se publican como **RFC**.

#### 3.2.1. Niveles y funciones

| Nivel TCP/IP | Funciones | Equivalencia OSI |
| --- | --- | --- |
| Aplicación | Servicios para las aplicaciones | 5, 6 y 7 |
| Transporte | Comunicación entre procesos mediante puertos | 4 |
| Internet | Direccionamiento IP y encaminamiento | 3 |
| Acceso a la red | Envío por la red física concreta | 1 y 2 |

#### 3.2.2. Protocolos

- **Aplicación**: HTTP/HTTPS, DNS, DHCP, SMTP, IMAP, FTP, SSH, SNMP.
- **Transporte**: **TCP** (fiable, orientado a conexión) y **UDP** (rápido, sin conexión); QUIC sobre UDP en HTTP/3.
- **Internet**: **IPv4** e **IPv6**, ICMP, y protocolos de encaminamiento como OSPF y BGP.
- **Acceso a la red**: Ethernet (IEEE 802.3), Wi-Fi (IEEE 802.11), ARP, PPP.

#### 3.2.3. Unidades de información

Mensaje o datos en aplicación; **segmento** (TCP) o **datagrama** (UDP) en transporte; **paquete** o datagrama IP en Internet; **trama** en acceso a la red.

### 3.3. Comparativa entre OSI y TCP/IP

| Aspecto | OSI | TCP/IP |
| --- | --- | --- |
| Naturaleza | Modelo de referencia teórico | Arquitectura práctica e implantada |
| Origen | ISO, 1984 | ARPANET, 1974–1983 |
| Niveles | 7 | 4 |
| Diseño | Primero el modelo, después los protocolos | Primero los protocolos, después el modelo |
| Servicio de red | Con y sin conexión | Solo sin conexión (IP) |
| Uso actual | Enseñanza y vocabulario técnico («switch de nivel 2») | Internet y casi todas las redes |

Muchos autores usan un **modelo híbrido de cinco niveles** (físico, enlace, red, transporte y aplicación), que es el que sigue este temario.

## 4. Estándares

### 4.1. Tipos de estándares

Un **estándar** es una especificación técnica aceptada que garantiza la compatibilidad entre productos.

- **De iure**: aprobados por un organismo oficial (ISO/IEC 7498, IEEE 802.3).
- **De facto**: se imponen por su uso sin aprobación formal inicial (TCP/IP en sus orígenes, PDF).
- **Abiertos** (cualquiera puede implementarlos) o **propietarios** (controlados por una empresa).

### 4.2. Organizaciones de normalización

| Organización | Ámbito | Ejemplos |
| --- | --- | --- |
| **ISO** | Internacional | Modelo OSI, ISO/IEC 27001 |
| **UIT-T** (ITU-T) | Telecomunicaciones, Naciones Unidas | Recomendaciones de la serie V y X, G.652 (fibra) |
| **IEEE** | Ingeniería eléctrica y electrónica | Familia 802: 802.3 Ethernet, 802.11 Wi-Fi, 802.1Q VLAN |
| **IETF** | Protocolos de Internet | RFC: IP (RFC 791), TCP (RFC 9293), HTTP |
| **W3C** | Web | HTML, CSS, accesibilidad (WCAG) |
| **ICANN** e **IANA** | Gestión de Internet | Nombres de dominio, direcciones IP y puertos |
| **ETSI** y **CEN/CENELEC** | Europa | GSM, normas europeas |
| **ANSI**, **TIA/EIA** | EE. UU. | Cableado estructurado TIA-568 |
| **UNE** (Asociación Española de Normalización) | España | Adopción de normas europeas e internacionales |

## 5. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales de SMR, 0370 Planificación y Administración de Redes de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado captura con Wireshark la petición que envía el 8 al servidor y la desmonta nivel a nivel, identificando la cabecera, la unidad de datos y el protocolo de cada capa, y busca el RFC o la norma que define cada uno. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: una plantilla de las capas para rellenar y ampliación con el análisis de una conexión HTTP/3.

## 6. Conclusión

Como hemos visto, las arquitecturas de comunicaciones dividen la comunicación en niveles con funciones, servicios y protocolos propios; el modelo OSI ofrece el marco de referencia de siete niveles y TCP/IP la arquitectura real de Internet de cuatro, y los estándares de organismos como ISO, IEEE o IETF garantizan que todo funcione junto. Este tema no puede entenderse de forma aislada: la nota de la alumna baja y sube por estos niveles, que se desarrollan uno a uno en el nivel físico (tema 63), de enlace (tema 64), de red y transporte (tema 65) y superiores (tema 66), y que dan forma a la red local (tema 67) y a la seguridad (tema 72). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes de SMR, ASIR y DAM y DAW, porque pensar por niveles es la forma profesional de diagnosticar cualquier problema de red. Como reflexión personal, ver el propio mensaje dentro de Wireshark, con sus cabeceras una dentro de otra, convierte un modelo abstracto en algo que el alumnado puede comprobar con sus propios ojos.

## 7. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Cerf, V.; Kahn, R. (1974). «A Protocol for Packet Network Intercommunication». *IEEE Transactions on Communications*.
- ISO/IEC 7498-1 (modelo OSI); RFC 791 (IP), RFC 9293 (TCP), RFC 1122.
- Ley 11/2022, General de Telecomunicaciones.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; cualquier marca se entiende con cualquier otra · E: el 8 baja por los niveles: HTTPS, TCP, IP, tramas, bits; y sube en el móvil · S: S-N-E.
2. **Sistemas de comunicaciones**: elementos del tema 1 · arquitectura = niveles + protocolos + interfaces · modularidad, independencia, interoperabilidad · funciones: direccionamiento, segmentación, encapsulación, errores, flujo, congestión, encaminamiento, multiplexación · servicios con/sin conexión, con/sin confirmación.
3. **Niveles**: OSI ISO 1984, 7 niveles, subred 1–3 y extremo a extremo 4–7 · entidad, entidades pares, protocolo horizontal, servicio vertical, SAP, interfaz, primitivas · SDU + PCI = PDU: bit, trama, paquete, segmento, datos · TCP/IP: ARPANET, Cerf y Kahn 1974, RFC; aplicación, transporte, Internet, acceso; protocolos de cada nivel · comparativa y modelo híbrido de 5.
4. **Estándares**: de iure, de facto, abiertos, propietarios · ISO, UIT-T, IEEE 802, IETF y RFC, W3C, ICANN/IANA, ETSI, TIA/EIA, UNE.
5. **Aplicación en el aula**: 0225, 0370, 0483 · desmontar en Wireshark la petición del 8, capa a capa, con su norma · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
6. **FIN** · F: niveles, OSI y TCP/IP, estándares · I: 63 → 64 → 65 → 66 → 67 → 72 · N: pensar por niveles para diagnosticar + reflexión: el mensaje en Wireshark.
