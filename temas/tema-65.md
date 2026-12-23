# Tema 65. Funciones y servicios del nivel de red y del nivel de transporte. Técnicas. Protocolos

**Parada 6 · Pasillos y cableado** · Sigla del índice: **S-R-T** («Siempre Rumbo al Teléfono»): Servicios, Red, Transporte.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-65.pdf)

## Índice

- 1\. Introducción
- 2\. Servicios
    - 2.1. Servicios no orientados a conexión (CLNS)
    - 2.2. Servicios orientados a conexión (CONS)
- 3\. Nivel de red
    - 3.1. Funciones y técnicas
        - 3.1.1. Encaminamiento
        - 3.1.2. Control de congestión
        - 3.1.3. Calidad de servicio (QoS)
    - 3.2. Protocolos de direccionamiento y encaminamiento
        - 3.2.1. El protocolo IP
        - 3.2.2. Protocolos de pasarela interior (IGP)
        - 3.2.3. Protocolos de pasarela exterior (EGP)
    - 3.3. Protocolos de control de Internet
- 4\. Nivel de transporte
    - 4.1. Funciones
    - 4.2. Protocolos
        - 4.2.1. TCP
        - 4.2.2. UDP
        - 4.2.3. QUIC
- 5\. Aplicación en el aula
- 6\. Conclusión
- 7\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Para que un dato cruce el mundo hacen falta dos cosas: alguien que decida el camino entre miles de redes distintas, y alguien que garantice que llega completo, en orden y a la aplicación correcta. De lo primero se encarga el nivel de red y de lo segundo, el de transporte, el corazón de Internet con IP y TCP.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, TCP trocea el mensaje del 8 en segmentos numerados con el puerto 443 de la aplicación; IP les pone la dirección del móvil y los routers del instituto, del operador y de Internet eligen en cada salto el mejor camino. En el móvil, TCP reordena los segmentos, pide los que faltan y entrega el aviso a la aplicación.

Para ello, el tema se estructura en los siguientes apartados: los servicios con y sin conexión; el nivel de red, con sus funciones, técnicas y protocolos; el nivel de transporte, con sus funciones y protocolos; y, por último, su aplicación en el aula.

## 2. Servicios

Los niveles de red y de transporte pueden ofrecer dos tipos de servicio.

### 2.1. Servicios no orientados a conexión (CLNS)

Cada unidad de datos (**datagrama**) lleva la dirección completa de destino y se encamina de forma independiente: pueden seguir caminos distintos, llegar desordenados o perderse. Es sencillo, robusto ante fallos y no necesita reservar recursos. Es el modelo de **IP** en el nivel de red y de **UDP** en el de transporte.

### 2.2. Servicios orientados a conexión (CONS)

Antes de transmitir se establece una conexión (en el nivel de red, un **circuito virtual**); todos los datos siguen el mismo camino, llegan en orden y después se libera la conexión. Permite garantizar recursos y calidad. Ejemplos: X.25, Frame Relay, ATM y MPLS en el nivel de red, y **TCP** en el de transporte, que ofrece una conexión fiable sobre la red sin conexión de IP.

## 3. Nivel de red

El **nivel de red** (nivel 3 de OSI, Internet en TCP/IP) lleva los **paquetes** desde el origen hasta el destino a través de varias redes. Los equipos de este nivel son los **encaminadores** (*routers*).

### 3.1. Funciones y técnicas

Funciones: **direccionamiento lógico**, **encaminamiento** y **reenvío**, **fragmentación** de paquetes, **control de congestión**, **calidad de servicio** e **interconexión de redes** heterogéneas.

#### 3.1.1. Encaminamiento

El **encaminamiento** (*routing*) decide el camino; el **reenvío** (*forwarding*) envía cada paquete por la interfaz adecuada según la **tabla de encaminamiento**, que asocia redes de destino con la siguiente máquina (*next hop*). Se elige la ruta con el **prefijo más largo** que coincida.

- **Estático**: rutas configuradas a mano. Sencillo y seguro; no se adapta a los cambios.
- **Dinámico**: los routers intercambian información y recalculan las rutas.
    - **Vector distancia** (Bellman-Ford): cada router comparte su tabla con los vecinos; problema de la cuenta al infinito. Ejemplo: RIP.
    - **Estado del enlace** (Dijkstra): cada router conoce la topología completa y calcula el camino más corto. Ejemplo: OSPF.
- Otras técnicas: inundación, encaminamiento jerárquico, **ruta por defecto**, multidifusión y difusión.

#### 3.1.2. Control de congestión

Hay **congestión** cuando llegan más paquetes de los que la red puede atender: crecen los retardos y se pierden paquetes. Técnicas: control de admisión, descarte selectivo (RED), notificación explícita de congestión (**ECN**), conformado del tráfico (algoritmos de **cubo con goteo**, *leaky bucket*, y **cubo de testigos**, *token bucket*) y, en Internet, el control de congestión de TCP en los extremos.

#### 3.1.3. Calidad de servicio (QoS)

La **QoS** garantiza a ciertos tráficos (voz, vídeo) unos valores de **ancho de banda**, **retardo**, **variación del retardo** (*jitter*) y **pérdidas**. Modelos: **servicios integrados** (IntServ, reserva de recursos con RSVP) y **servicios diferenciados** (DiffServ, marcado de los paquetes con el campo DSCP). **MPLS** combina encaminamiento IP y etiquetas para ingeniería de tráfico.

### 3.2. Protocolos de direccionamiento y encaminamiento

#### 3.2.1. El protocolo IP

**IP** (*Internet Protocol*) ofrece un servicio de datagramas **sin conexión y de mejor esfuerzo**: no garantiza la entrega ni el orden.

- **IPv4** (RFC 791): direcciones de **32 bits** en notación decimal con puntos (192.168.10.25). Cabecera con versión, TTL (evita bucles), protocolo, direcciones y suma de comprobación.
    - Clases A, B y C (hoy en desuso) y direccionamiento sin clases **CIDR** con máscara o prefijo (/24).
    - **Subredes** y máscaras de longitud variable (VLSM).
    - **Direcciones privadas** (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, RFC 1918) y **NAT** para salir a Internet con una dirección pública.
    - Especiales: red, difusión, bucle local (127.0.0.1).
- **IPv6** (RFC 8200): direcciones de **128 bits** en hexadecimal (2001:db8::1), cabecera simplificada con extensiones, autoconfiguración (SLAAC), sin difusión y con seguridad (IPsec) integrada. Resuelve el agotamiento de IPv4; convive con él mediante doble pila y túneles.

En el ejemplo: el servidor de notas tiene la dirección privada 10.0.5.20/24; el router hace NAT para salir a Internet; el móvil de la familia usa IPv6 en la red 5G.

#### 3.2.2. Protocolos de pasarela interior (IGP)

Encaminan dentro de un **sistema autónomo** (la red de una organización o un operador):

- **RIP** (v2 y RIPng): vector distancia, métrica de saltos (máximo 15); sencillo, para redes pequeñas.
- **OSPF**: estado del enlace, métrica de coste, áreas jerárquicas, convergencia rápida. El más usado en organizaciones.
- **IS-IS** (estado del enlace, en operadores) y **EIGRP** (Cisco, vector distancia avanzado).

#### 3.2.3. Protocolos de pasarela exterior (EGP)

Encaminan entre sistemas autónomos. **BGP** (v4) es el protocolo que une Internet: es de **vector de caminos**, intercambia rutas entre operadores y aplica políticas comerciales. Los sistemas autónomos se identifican con números (ASN) asignados por los registros regionales.

### 3.3. Protocolos de control de Internet

- **ICMP** (y ICMPv6): mensajes de error y de diagnóstico (destino inalcanzable, tiempo excedido); lo usan `ping` y `traceroute`.
- **ARP** (IPv4) y **NDP** (IPv6): de dirección IP a dirección MAC (tema 64).
- **DHCP**: asignación automática de dirección IP, máscara, puerta de enlace y DNS.
- **IGMP**: gestión de grupos de multidifusión.
- **IPsec**: autenticación y cifrado en el nivel de red, base de muchas VPN (tema 72).

## 4. Nivel de transporte

### 4.1. Funciones

El **nivel de transporte** (nivel 4) ofrece comunicación **extremo a extremo entre procesos**, sin que las aplicaciones conozcan la red. Funciones:

- **Direccionamiento de procesos** mediante **puertos** (16 bits): bien conocidos (0–1023, como 80 para HTTP, 443 para HTTPS, 22 para SSH, 53 para DNS), registrados (1024–49151) y dinámicos. Un **socket** es la combinación de dirección IP y puerto.
- **Multiplexación y demultiplexación** de varias aplicaciones sobre la misma conexión de red.
- **Segmentación** y reensamblado.
- **Establecimiento y liberación de conexiones**, **fiabilidad** (confirmaciones y retransmisiones), **control de flujo** y **control de congestión**.

### 4.2. Protocolos

#### 4.2.1. TCP

**TCP** (*Transmission Control Protocol*, RFC 9293) ofrece un flujo de bytes **fiable, ordenado y orientado a conexión**.

- **Establecimiento en tres pasos** (*three-way handshake*): SYN, SYN-ACK, ACK. Liberación con FIN y ACK en cada sentido.
- **Números de secuencia y de confirmación**, retransmisión tras un temporizador o tras tres ACK duplicados (retransmisión rápida).
- **Control de flujo** con **ventana deslizante** anunciada por el receptor.
- **Control de congestión**: arranque lento, evitación de la congestión, recuperación rápida (Reno, CUBIC) y algoritmos modernos como BBR.
- Cabecera de 20 bytes como mínimo, con puertos, secuencia, confirmación, indicadores (SYN, ACK, FIN, RST, PSH) y ventana.
- Usos: web, correo, transferencia de archivos, SSH.

#### 4.2.2. UDP

**UDP** (*User Datagram Protocol*, RFC 768) ofrece un servicio **sin conexión y sin fiabilidad**: solo añade puertos y una suma de comprobación en una cabecera de 8 bytes. Es rápido y con poco retardo, adecuado cuando importa más la puntualidad que la integridad: DNS, DHCP, voz y vídeo en tiempo real (con RTP), videojuegos en línea y SNMP.

#### 4.2.3. QUIC

**QUIC** (RFC 9000), diseñado por Google y estandarizado por el IETF, funciona sobre UDP y ofrece conexiones fiables, multiplexadas y **cifradas con TLS 1.3** desde el inicio, con un establecimiento más rápido que TCP. Es la base de **HTTP/3**.

| | TCP | UDP | QUIC |
| --- | --- | --- | --- |
| Conexión | Sí | No | Sí |
| Fiabilidad y orden | Sí | No | Sí, por flujo |
| Control de flujo y congestión | Sí | No | Sí |
| Cifrado | Aparte (TLS) | No | Integrado |
| Uso | Web, correo, SSH | DNS, voz, vídeo, juegos | HTTP/3 |

## 5. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales de SMR, 0370 Planificación y Administración de Redes de ASIR, 0483 Sistemas Informáticos de DAM y DAW y 0490 Programación de Servicios y Procesos de DAM. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado diseña el plan de direccionamiento con subredes para el servidor de notas y las aulas, configura el encaminamiento estático y OSPF entre dos sedes en Packet Tracer, sigue con `traceroute` y Wireshark el camino y el saludo en tres pasos de una consulta de notas, y programa en Java o Python un pequeño cliente y servidor con sockets TCP y UDP para comparar ambos. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: calculadoras de subredes y hojas de pasos para quien lo necesite, y ampliación con IPv6 y NAT.

## 6. Conclusión

Como hemos visto, el nivel de red lleva los paquetes de una red a otra con el direccionamiento IPv4 e IPv6, el encaminamiento estático y dinámico con protocolos como OSPF y BGP, y técnicas de control de congestión y calidad de servicio; el nivel de transporte entrega los datos a cada proceso mediante puertos, de forma fiable con TCP, rápida con UDP o moderna con QUIC. Este tema no puede entenderse de forma aislada: los paquetes de la nota de la alumna viajan dentro de las tramas del nivel de enlace (tema 64), transportan los datos de las aplicaciones del tema 66 y atraviesan la red local (tema 67) y las redes de área extensa (tema 69), protegidos por la seguridad en red (tema 72), hasta llegar al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes de SMR, ASIR y DAM y DAW, porque direccionar, encaminar y diagnosticar conexiones es la base de cualquier puesto técnico en redes. Como reflexión personal, el direccionamiento IP suele resultar árido, pero cuando el alumnado diseña las subredes de su propio instituto y ve funcionar el plan, el cálculo cobra sentido.

## 7. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- Comer, D. E. *Redes de computadoras e Internet*. Pearson.
- RFC 791 (IPv4), RFC 8200 (IPv6), RFC 1918, RFC 2328 (OSPFv2), RFC 4271 (BGP-4), RFC 792 (ICMP), RFC 2131 (DHCP), RFC 9293 (TCP), RFC 768 (UDP), RFC 9000 (QUIC).
- Cisco Networking Academy (netacad.com).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; elegir el camino y garantizar que llega · E: TCP trocea con el puerto 443, IP pone la dirección, los routers eligen; el móvil reordena · S: S-R-T.
2. **Servicios**: CLNS, datagramas independientes (IP, UDP) · CONS, circuito virtual, en orden (X.25, ATM, MPLS, TCP).
3. **Nivel de red**: routers, paquetes · encaminamiento y reenvío, tabla, prefijo más largo, estático/dinámico, vector distancia (Bellman-Ford, RIP) y estado del enlace (Dijkstra, OSPF) · congestión: RED, ECN, leaky y token bucket · QoS: ancho de banda, retardo, jitter, pérdidas; IntServ/RSVP, DiffServ/DSCP, MPLS · IPv4 32 bits, CIDR, subredes, VLSM, privadas RFC 1918, NAT · IPv6 128 bits, SLAAC · IGP: RIP, OSPF, IS-IS, EIGRP · EGP: BGP, vector de caminos, ASN · ICMP (ping, traceroute), ARP/NDP, DHCP, IGMP, IPsec.
4. **Nivel de transporte**: procesos, puertos (80, 443, 22, 53), socket = IP + puerto, multiplexación · TCP: three-way handshake, secuencia y ACK, ventana, arranque lento, CUBIC, BBR · UDP: 8 bytes, DNS, voz, juegos · QUIC: sobre UDP, TLS 1.3, HTTP/3.
5. **Aplicación en el aula**: 0225, 0370, 0483, 0490 · plan de subredes, estático y OSPF en Packet Tracer, traceroute y handshake en Wireshark, sockets TCP/UDP · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
6. **FIN** · F: red = camino; transporte = entrega a procesos · I: 64 → 66 → 67 → 69 → 72 · N: direccionar y encaminar, base técnica + reflexión: las subredes de su propio instituto.
