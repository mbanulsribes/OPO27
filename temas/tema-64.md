# Tema 64. Funciones y servicios del nivel de enlace. Técnicas. Protocolos

**Parada 6 · Pasillos y cableado** · Sigla del índice: **N-F-S-P** («Nuestra Familia Siempre Pregunta»): Nivel de enlace, Funciones y técnicas, Servicios, Protocolos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-64.pdf)

## Índice

- 1\. Introducción
- 2\. El nivel de enlace
    - 2.1. Características
    - 2.2. Subniveles de la capa de enlace
        - 2.2.1. Subcapa de control del enlace lógico (LLC)
        - 2.2.2. Subcapa de control de acceso al medio (MAC)
- 3\. Funciones y técnicas
    - 3.1. Entramado
    - 3.2. Control de errores
    - 3.3. Control de flujo
    - 3.4. Control de acceso al medio
- 4\. Servicios
    - 4.1. Servicio orientado a conexión con confirmación
    - 4.2. Servicio no orientado a conexión sin confirmación
    - 4.3. Servicio no orientado a conexión con confirmación
- 5\. Ejemplos de protocolos
    - 5.1. Protocolos de control de tramas
    - 5.2. Protocolos de enlace en Internet
    - 5.3. Protocolos de acceso al medio
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. El nivel físico transmite bits, pero no sabe dónde empieza un mensaje, si ha llegado alterado ni quién puede usar el medio en cada momento. El nivel de enlace convierte ese canal de bits poco fiable en un enlace ordenado entre dos equipos vecinos, y es el nivel en el que trabajan Ethernet, Wi-Fi y los conmutadores de cualquier red.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, el paquete que lleva el 8 se mete en una trama Ethernet con la dirección MAC del router del instituto y un código CRC; el conmutador la reenvía por el puerto correcto y, en el último tramo, otra trama Wi-Fi la lleva hasta el móvil, después de esperar su turno para usar el aire.

Para ello, el tema se estructura en los siguientes apartados: el nivel de enlace y sus subniveles; sus funciones y técnicas; los servicios que ofrece; ejemplos de protocolos; y, por último, su aplicación en el aula.

## 2. El nivel de enlace

### 2.1. Características

El **nivel de enlace** (nivel 2 de OSI) se ocupa de la transferencia fiable de datos entre **dos nodos directamente conectados**. Recibe paquetes del nivel de red, los encapsula en **tramas** y los entrega al nivel físico como bits.

- Usa **direcciones físicas** o **MAC** de 48 bits, únicas por tarjeta de red y escritas en hexadecimal (por ejemplo, 00:1A:2B:3C:4D:5E). Los primeros 24 bits identifican al fabricante (OUI).
- Su ámbito es local: cada salto entre routers es un enlace distinto.
- Se implementa en la **tarjeta de red** (hardware y firmware) y en su controlador.
- Equipos de este nivel: **conmutadores** (*switches*), **puentes** (*bridges*) y **puntos de acceso** inalámbricos.

### 2.2. Subniveles de la capa de enlace

El comité **IEEE 802** dividió el nivel de enlace de las redes locales en dos subniveles.

#### 2.2.1. Subcapa de control del enlace lógico (LLC)

Definida en **IEEE 802.2**. Es la parte superior: ofrece una interfaz común al nivel de red independientemente del medio, identifica el protocolo de red transportado y, si se pide, gestiona el control de errores y de flujo. En Ethernet II, la mayoría de las veces su papel lo cumple el campo **EtherType**.

#### 2.2.2. Subcapa de control de acceso al medio (MAC)

Es la parte inferior, específica de cada tecnología (802.3 para Ethernet, 802.11 para Wi-Fi). Se encarga del direccionamiento físico, del **entramado** y del **acceso al medio compartido**.

## 3. Funciones y técnicas

### 3.1. Entramado

El **entramado** delimita dónde empieza y dónde termina cada trama dentro del flujo de bits. Técnicas:

- **Recuento de caracteres**: un campo indica la longitud de la trama. Si se corrompe, se pierde la sincronización.
- **Caracteres de inicio y fin con relleno de caracteres** (*byte stuffing*): marcas especiales (como FLAG) y un carácter de escape cuando aparecen en los datos. Lo usa PPP.
- **Indicadores de inicio y fin con relleno de bits** (*bit stuffing*): la secuencia 01111110 delimita la trama y, tras cinco unos seguidos en los datos, se inserta un cero. Lo usa HDLC.
- **Violación de la codificación física**: señales no válidas como marcas, o un preámbulo, como en Ethernet.

Estructura típica de una trama: cabecera (direcciones y control), datos y cola (código de detección de errores).

### 3.2. Control de errores

- **Detección**: paridad, sumas de comprobación y, sobre todo, **CRC** (tema 1). Ethernet añade un **FCS** con CRC-32 al final de cada trama.
- **Corrección**: códigos correctores como Hamming (corrección hacia delante, FEC), usados en medios con muchos errores, como el inalámbrico.
- **Retransmisión**: el receptor confirma las tramas correctas con un **ACK**; si el emisor no lo recibe en un tiempo (temporizador), retransmite. Son las técnicas **ARQ**:
    - **Parada y espera**: se envía una trama y se espera su confirmación. Sencilla y poco eficiente.
    - **Retroceso N** (*Go-Back-N*): ventana de envío de N tramas; ante un error se retransmiten esa trama y todas las siguientes.
    - **Rechazo selectivo** (*Selective Repeat*): solo se retransmite la trama errónea; el receptor necesita almacenar las que llegan fuera de orden.
- Las tramas se **numeran** para detectar duplicados y pérdidas.

### 3.3. Control de flujo

Evita que un emisor rápido sature a un receptor lento.

- **Parada y espera**: el emisor no envía hasta recibir la confirmación.
- **Ventana deslizante**: el emisor puede enviar varias tramas sin confirmar, hasta el tamaño de la ventana, que avanza con cada confirmación. Las confirmaciones pueden viajar en las tramas de datos de vuelta (*piggybacking*).
- En Ethernet dúplex se usan **tramas de pausa** (IEEE 802.3x).

### 3.4. Control de acceso al medio

Cuando varios equipos comparten un medio, hay que decidir quién transmite:

- **Reparto estático**: por tiempo (TDMA) o por frecuencia (FDMA).
- **Acceso aleatorio o por contienda**: ALOHA, ALOHA ranurado, **CSMA/CD** (detección de colisiones, Ethernet clásica) y **CSMA/CA** (evitación de colisiones, Wi-Fi).
- **Acceso controlado**: paso de testigo (*token passing*) y sondeo (*polling*).

Hoy, con conmutadores y enlaces dúplex, en Ethernet ya no hay colisiones; en Wi-Fi el medio sigue siendo compartido.

## 4. Servicios

### 4.1. Servicio orientado a conexión con confirmación

Se establece una conexión, las tramas se numeran y se confirman, y se garantiza que llegan una sola vez y en orden. Después se libera la conexión. Es el servicio más fiable, útil en enlaces con muchos errores o de larga distancia (HDLC en modo equilibrado).

### 4.2. Servicio no orientado a conexión sin confirmación

Cada trama se envía de forma independiente, sin conexión ni confirmación. Si hay errores, la trama se descarta y la recuperación queda para niveles superiores (TCP). Es el servicio de **Ethernet**, adecuado para medios con muy pocos errores.

### 4.3. Servicio no orientado a conexión con confirmación

No hay conexión, pero cada trama se confirma individualmente. Es útil en medios poco fiables, como el inalámbrico: **Wi-Fi** confirma cada trama de datos con un ACK.

## 5. Ejemplos de protocolos

### 5.1. Protocolos de control de tramas

- **HDLC** (*High-Level Data Link Control*, ISO): orientado a bit, con relleno de bits, tramas de información, supervisión y no numeradas, y modos de respuesta normal, asíncrono y equilibrado. Es la base de muchos otros.
- **LAPB** (X.25), **LAPD** (RDSI) y **LAPF** (Frame Relay), derivados de HDLC.
- **IEEE 802.2 LLC**.

### 5.2. Protocolos de enlace en Internet

- **PPP** (*Point-to-Point Protocol*, RFC 1661): enlaces punto a punto; entramado con relleno de caracteres, **LCP** para establecer el enlace, **NCP** para configurar el nivel de red y autenticación **PAP** o **CHAP**. Variante **PPPoE**, muy usada en el acceso a Internet por fibra y ADSL.
- **ARP** (*Address Resolution Protocol*): obtiene la dirección MAC a partir de la dirección IP dentro de la red local (en IPv6, el protocolo de descubrimiento de vecinos, NDP).
- **VLAN** con **IEEE 802.1Q**: añade una etiqueta a la trama para separar redes lógicas en el mismo conmutador.
- **STP** y **RSTP** (IEEE 802.1D y 802.1w): evitan los bucles entre conmutadores.
- **IEEE 802.1X**: autenticación de los equipos antes de dar acceso a la red.

### 5.3. Protocolos de acceso al medio

- **Ethernet** (IEEE 802.3): trama con preámbulo, MAC de destino y origen, EtherType o longitud, datos (46 a 1.500 bytes) y FCS. Originalmente CSMA/CD; hoy, conmutada y dúplex.
- **Wi-Fi** (IEEE 802.11): **CSMA/CA** con espera aleatoria, confirmaciones y, opcionalmente, reserva del medio con **RTS/CTS** para el problema del nodo oculto. Seguridad con **WPA2** y **WPA3**.
- **Bluetooth** (IEEE 802.15.1) y **Zigbee** (802.15.4).
- **Token Ring** (IEEE 802.5) y **FDDI**, con paso de testigo, ya en desuso.

En el ejemplo: el conmutador del instituto aprende en qué puerto está cada MAC y reenvía la trama del 8 solo por el puerto del router; en la red del profesorado, una VLAN la separa de la red del alumnado.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales de SMR, 0370 Planificación y Administración de Redes de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado configura en Packet Tracer y en un conmutador real la red del servidor de notas: separa en VLAN la red del profesorado y la del alumnado, observa la tabla de direcciones MAC del conmutador, captura con Wireshark tramas Ethernet y peticiones ARP, y simula con un pequeño programa en Python los protocolos de parada y espera y de ventana deslizante. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: esquemas de la trama para completar y ampliación con la configuración de STP o de 802.1X.

## 7. Conclusión

Como hemos visto, el nivel de enlace, dividido en las subcapas LLC y MAC, organiza los bits en tramas, detecta y corrige errores, controla el flujo y regula el acceso al medio compartido, ofrece servicios con o sin conexión y confirmación, y se materializa en protocolos como HDLC, PPP, Ethernet y Wi-Fi. Este tema no puede entenderse de forma aislada: la nota de la alumna llega como bits desde el nivel físico (tema 63), viaja en tramas dentro de la red local (tema 67), y el nivel de red (tema 65) decide el camino que seguirá hasta el móvil de su familia, con una arquitectura por niveles que explica el tema 62. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes de SMR, ASIR y DAM y DAW, porque configurar conmutadores, VLAN y redes inalámbricas es una de las tareas más habituales de un técnico de redes. Como reflexión personal, simular las tramas y las ventanas antes de verlas en Wireshark ayuda mucho a que el alumnado entienda que detrás de cada conexión hay un diálogo ordenado entre máquinas.

## 8. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Forouzan, B. A. *Transmisión de datos y redes de comunicaciones*. McGraw-Hill.
- IEEE 802.2, 802.3, 802.11, 802.1Q, 802.1D/w y 802.1X; ISO/IEC 13239 (HDLC); RFC 1661 (PPP), RFC 826 (ARP).
- Cisco Networking Academy (netacad.com).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; de canal de bits a enlace ordenado · E: trama Ethernet con la MAC del router y CRC, el switch la reenvía, Wi-Fi espera su turno · S: N-F-S-P.
2. **El nivel de enlace**: nodos vecinos, tramas · MAC 48 bits, OUI · NIC, switch, puente, punto de acceso · IEEE 802: LLC (802.2, interfaz común, EtherType) y MAC (direccionamiento, entramado, acceso).
3. **Funciones y técnicas**: entramado (recuento, byte stuffing PPP, bit stuffing 01111110 HDLC, violación de código) · errores: CRC/FCS, FEC, ACK y temporizador, ARQ parada y espera, Go-Back-N, rechazo selectivo · flujo: ventana deslizante, piggybacking, pausa 802.3x · acceso: TDMA/FDMA, ALOHA, CSMA/CD, CSMA/CA, testigo, sondeo.
4. **Servicios**: orientado a conexión con confirmación (HDLC) · sin conexión sin confirmación (Ethernet) · sin conexión con confirmación (Wi-Fi).
5. **Protocolos**: HDLC, LAPB/LAPD/LAPF, LLC · PPP (LCP, NCP, PAP/CHAP, PPPoE), ARP/NDP, VLAN 802.1Q, STP/RSTP, 802.1X · Ethernet (trama 46–1.500 bytes), Wi-Fi CSMA/CA, RTS/CTS, WPA3, Bluetooth, Token Ring.
6. **Aplicación en el aula**: 0225, 0370, 0483 · VLAN de profesorado y alumnado, tabla MAC, Wireshark con ARP, simulación de ventana en Python · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: tramas, errores, flujo, acceso, servicios, protocolos · I: 63 → 67 → 65, 62 · N: switches, VLAN y Wi-Fi, tarea diaria + reflexión: diálogo ordenado entre máquinas.
