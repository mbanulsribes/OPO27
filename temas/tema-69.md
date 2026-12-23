# Tema 69. Integración de sistemas. Medios de interconexión. Estándares. Protocolos de acceso a redes de área extensa

**Parada 6 · Pasillos y cableado** · Sigla del índice: **I-M-E-P** («Internet Mueve El Planeta»): Integración, Medios, Estándares, Protocolos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-69.pdf)

## Índice

- 1\. Introducción
- 2\. Integración de sistemas
    - 2.1. Integración de arquitecturas de red
    - 2.2. Integración de sistemas en redes de área local
        - 2.2.1. Equipos finales en redes de área local
        - 2.2.2. Equipos intermedios en redes de área local
    - 2.3. Integración de sistemas en redes de área extensa e Internet
- 3\. Medios de interconexión
    - 3.1. Medios guiados
    - 3.2. Medios no guiados
- 4\. Estándares
- 5\. Protocolos de acceso a redes de área extensa
    - 5.1. Protocolos de nivel de enlace
    - 5.2. Protocolos de nivel de red
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Ninguna red está sola: la red del instituto tiene que integrarse con la de la Conselleria, con Internet y con las redes de los operadores móviles, aunque usen tecnologías, medios y protocolos distintos. Integrar sistemas heterogéneos y conectarlos a través de redes de área extensa es lo que hace posible que un dato llegue a cualquier lugar.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, el 8 sale de la red local por el router del instituto, que hace NAT y cifra el tráfico con la sede de la Conselleria por una VPN; viaja por la fibra del operador, que lo transporta por su red MPLS; cruza Internet de sistema autónomo en sistema autónomo con BGP y llega por 5G al móvil de la familia.

Para ello, el tema se estructura en los siguientes apartados: la integración de sistemas en redes locales y extensas; los medios de interconexión; los estándares; los protocolos de acceso a redes de área extensa; y, por último, su aplicación en el aula.

## 2. Integración de sistemas

La **integración de sistemas** consiste en conseguir que equipos, redes y aplicaciones de distintos fabricantes, tecnologías y épocas funcionen como un conjunto, compartiendo información y servicios.

### 2.1. Integración de arquitecturas de red

- Se apoya en **arquitecturas por niveles** y en **estándares abiertos** (tema 62): TCP/IP es hoy el lenguaje común que permite integrar casi cualquier red.
- La interconexión puede hacerse en distintos niveles: **física** (repetidores, conversores de medio), **de enlace** (puentes y conmutadores), **de red** (routers) y **de aplicación** (pasarelas o *gateways* que traducen protocolos, como de VoIP a telefonía clásica).
- Se integran también **sistemas operativos heterogéneos** (Windows, Linux, macOS) con protocolos comunes: SMB mediante Samba, NFS, LDAP, Kerberos, SSH y servicios web.
- Coexistencia de **IPv4 e IPv6** mediante doble pila, túneles y traducción (NAT64).

### 2.2. Integración de sistemas en redes de área local

#### 2.2.1. Equipos finales en redes de área local

- Ordenadores, servidores, impresoras, teléfonos IP, cámaras y dispositivos IoT se integran mediante su **tarjeta de red** y la configuración IP, normalmente automática por **DHCP**.
- **Integración en el dominio** o directorio para la autenticación centralizada (tema 68).
- **Dispositivos personales** (BYOD) y de invitados, aislados en sus propias VLAN y controlados con **802.1X**.

#### 2.2.2. Equipos intermedios en redes de área local

- **Conmutadores** (con VLAN, enlaces troncales 802.1Q y agregación), **puntos de acceso** con controladora, **conmutadores de nivel 3** y **routers** (tema 67).
- **Cortafuegos** perimetrales y **proxies**.
- **Pasarelas** entre redes de distinta tecnología (por ejemplo, de Zigbee a IP en los sistemas domóticos).

### 2.3. Integración de sistemas en redes de área extensa e Internet

Una **red de área extensa** (WAN) conecta redes situadas a gran distancia, normalmente a través de las infraestructuras de un **operador de telecomunicaciones**.

- **Conmutación de circuitos** (se reserva un camino durante toda la comunicación: telefonía clásica, RDSI) frente a **conmutación de paquetes** (los datos se dividen en paquetes que comparten los enlaces: X.25, Frame Relay, IP).
- **Líneas dedicadas** punto a punto y **redes de operador** compartidas (MPLS).
- **Acceso a Internet**: el router frontera, a menudo con **NAT**, une la LAN con la red del proveedor (ISP); Internet es una red de redes de sistemas autónomos unidos con **BGP** en puntos neutros de intercambio (como ESPANIX en España).
- **Redes privadas virtuales** (VPN): túneles cifrados sobre Internet para unir sedes (*site-to-site*) o dar acceso remoto a personas usuarias (IPsec, SSL/TLS, WireGuard).
- **SD-WAN**: gestión por software de varios enlaces WAN (fibra, 4G y 5G) para elegir el mejor camino en cada momento.

## 3. Medios de interconexión

### 3.1. Medios guiados

- **Par de cobre** de la red telefónica: tecnologías **xDSL** (ADSL, VDSL), hoy sustituidas por la fibra.
- **Cable coaxial** en redes híbridas fibra-coaxial (**HFC**) con DOCSIS.
- **Fibra óptica**: base de las troncales y del acceso **FTTH** con redes ópticas pasivas (**GPON**, XGS-PON); enlaces dedicados y cables submarinos que unen continentes.
- **Ethernet metropolitana** (*Metro Ethernet*) para unir sedes con fibra.

### 3.2. Medios no guiados

- **Redes móviles**: 4G (LTE) y **5G** (más velocidad, latencia de pocos milisegundos y conexión masiva de dispositivos).
- **Radioenlaces de microondas** punto a punto entre edificios o como acceso fijo inalámbrico.
- **Satélite**: geoestacionario y constelaciones de órbita baja (LEO), útiles en zonas rurales.
- **Wi-Fi** de exterior y **WiMAX** (en desuso) para enlaces metropolitanos.

## 4. Estándares

| Organización | Estándares relevantes en WAN e interconexión |
| --- | --- |
| **UIT-T** | X.25, serie G (G.992 ADSL, G.993 VDSL, G.984 GPON, G.9807 XGS-PON), SDH |
| **IETF** | RFC de IP, BGP, PPP, MPLS, IPsec, L2TP |
| **IEEE** | 802.3 (Ethernet, también en larga distancia por fibra), 802.1Q (VLAN), 802.1ad (QinQ), 802.11 |
| **3GPP** | Telefonía móvil: LTE (4G) y 5G NR |
| **ETSI** | Normas europeas de telecomunicaciones |
| **MEF** | Servicios Carrier Ethernet |
| **CableLabs** | DOCSIS para redes de cable |

En España, la **Ley 11/2022, General de Telecomunicaciones**, regula los servicios de los operadores y el uso del espectro.

## 5. Protocolos de acceso a redes de área extensa

### 5.1. Protocolos de nivel de enlace

- **HDLC**: protocolo orientado a bit, base de muchos protocolos WAN (tema 64).
- **PPP**: enlaces punto a punto con negociación del enlace (LCP), configuración del nivel de red (NCP) y autenticación PAP o **CHAP**. Su variante **PPPoE** encapsula PPP sobre Ethernet en el acceso a Internet de los operadores.
- **X.25**: red pública de paquetes con circuitos virtuales y control de errores en cada nodo; histórica.
- **Frame Relay**: evolución de X.25 sin control de errores en los nodos, con circuitos virtuales permanentes (DLCI); en desuso.
- **ATM**: celdas de tamaño fijo (53 bytes) con calidad de servicio; usado en las primeras redes ADSL.
- **Ethernet de operador** (Carrier Ethernet) y **SDH/SONET** para el transporte sobre fibra.

### 5.2. Protocolos de nivel de red

- **IP** (IPv4 e IPv6), con **NAT** en la frontera.
- **MPLS**: conmuta los paquetes por **etiquetas** en lugar de mirar la dirección IP en cada salto; permite ingeniería de tráfico, calidad de servicio y **VPN de operador** que unen las sedes de una organización. Es la base de las redes corporativas actuales.
- **BGP**: encaminamiento entre sistemas autónomos en Internet (tema 65).
- **Protocolos de túnel y VPN**: **IPsec** (cabeceras AH y ESP, intercambio de claves IKE, modos túnel y transporte), **GRE**, **L2TP** (con IPsec) y **WireGuard**; y VPN de acceso remoto sobre TLS.
- **DHCP** y la autoconfiguración de IPv6 en el acceso del cliente.

En el ejemplo: la sede del instituto se une al centro de datos de la Conselleria con una VPN IPsec sobre la fibra; el operador transporta el tráfico por su red MPLS y el router del instituto anuncia sus rutas por OSPF dentro de la red educativa.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales y 0227 Servicios en Red de SMR, 0370 Planificación y Administración de Redes y 0378 Seguridad y Alta Disponibilidad de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado integra el servidor de notas con una segunda sede: simula en Packet Tracer o GNS3 dos sedes unidas por un enlace PPP con CHAP y por una VPN IPsec sobre Internet, configura NAT para publicar la aplicación, integra en la red un cliente Windows y uno Linux que acceden a la carpeta compartida con Samba y compara las tecnologías de acceso de los operadores de la zona. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: topologías de partida ya montadas, guías de comandos y ampliación con WireGuard o con una red MPLS simulada.

## 7. Conclusión

Como hemos visto, integrar sistemas es lograr que equipos y redes heterogéneos funcionen juntos gracias a arquitecturas por niveles y estándares abiertos, tanto en la red local como en las redes de área extensa; estas usan medios guiados como la fibra y no guiados como el 5G, se rigen por estándares de la UIT-T, el IETF, el IEEE o el 3GPP, y emplean protocolos de enlace como PPP y de red como IP, MPLS e IPsec. Este tema no puede entenderse de forma aislada: es el tramo final del viaje de la nota de la alumna, que sale de la red local (tema 67) con el direccionamiento y el encaminamiento del tema 65, sobre medios del nivel físico (tema 63) y de enlace (tema 64), protegida por las VPN y la seguridad del tema 72, hasta llegar al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes y de seguridad de SMR, ASIR y DAM y DAW, porque conectar sedes, publicar servicios y configurar VPN son tareas habituales en cualquier empresa con varias oficinas o teletrabajo. Como reflexión personal, este tema muestra al alumnado que la informática real es casi siempre integración de piezas distintas, y que saber hacerlas convivir es tan valioso como dominar una sola tecnología.

## 8. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- RFC 1661 (PPP), RFC 1994 (CHAP), RFC 2516 (PPPoE), RFC 3031 (MPLS), RFC 4271 (BGP-4), RFC 4301 (IPsec); UIT-T G.984 y G.9807.
- Cisco Networking Academy (netacad.com); 3GPP (3gpp.org).
- Ley 11/2022, General de Telecomunicaciones.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; ninguna red está sola · E: router con NAT, VPN con la Conselleria, MPLS del operador, BGP en Internet, 5G · S: I-M-E-P.
2. **Integración**: equipos y redes heterogéneos como un conjunto · TCP/IP lenguaje común · interconexión física, enlace, red, aplicación (pasarelas) · Samba, NFS, LDAP, Kerberos · IPv4/IPv6: doble pila, túneles, NAT64 · LAN: finales con DHCP, dominio, BYOD y 802.1X; intermedios: switches, AP, L3, routers, cortafuegos, pasarelas · WAN: circuitos frente a paquetes, líneas dedicadas, MPLS, ISP, NAT, BGP, ESPANIX, VPN, SD-WAN.
3. **Medios**: cobre xDSL, HFC/DOCSIS, fibra FTTH (GPON, XGS-PON), submarinos, Metro Ethernet · 4G/5G, radioenlaces, satélite GEO/LEO, Wi-Fi exterior.
4. **Estándares**: UIT-T (X.25, G.992, G.984, SDH), IETF, IEEE (802.3, 802.1Q, QinQ), 3GPP, ETSI, MEF, CableLabs · Ley 11/2022.
5. **Protocolos de acceso a WAN**: enlace: HDLC, PPP (LCP, NCP, CHAP), PPPoE, X.25, Frame Relay, ATM, Carrier Ethernet, SDH · red: IP y NAT, MPLS (etiquetas, VPN de operador), BGP, IPsec (AH, ESP, IKE), GRE, L2TP, WireGuard, VPN TLS.
6. **Aplicación en el aula**: 0225, 0227, 0370, 0378, 0483 · dos sedes con PPP/CHAP y VPN IPsec, NAT para publicar la aplicación, clientes Windows y Linux con Samba · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: integración, medios, estándares, protocolos WAN · I: 67 → 65 → 63/64 → 72 · N: conectar sedes y VPN, tarea habitual + reflexión: la informática real es integración.
