# Tema 67. Redes de área local. Componentes. Topologías. Estándares. Protocolos

**Parada 6 · Pasillos y cableado** · Sigla del índice: **R-C-T-E-P** («Red Conectada, Todos En Pasillos»): Redes de área local, Componentes, Topologías, Estándares, Protocolos.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-67.pdf)

## Índice

- 1\. Introducción
- 2\. Redes de área local
    - 2.1. Concepto y características
    - 2.2. Evolución y tipos
- 3\. Componentes
    - 3.1. Dispositivos finales y tarjetas de red
    - 3.2. Dispositivos intermedios
    - 3.3. Medios de transmisión y cableado estructurado
    - 3.4. Componentes software de red
- 4\. Topologías
    - 4.1. Topologías físicas
    - 4.2. Topologías lógicas y diseño jerárquico
- 5\. Estándares
    - 5.1. IEEE 802.3 (Ethernet)
    - 5.2. IEEE 802.11 (Wi-Fi)
    - 5.3. IEEE 802.15 (redes personales)
    - 5.4. Otros estándares IEEE 802
- 6\. Protocolos
    - 6.1. Nivel de acceso a la red
    - 6.2. Nivel de Internet
    - 6.3. Nivel de transporte
    - 6.4. Nivel de aplicación
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. La red de área local es la red que tenemos más cerca: la del aula, la del departamento, la de casa. En un instituto conecta ordenadores, servidores, impresoras, pizarras digitales y los dispositivos del alumnado, y de su buen diseño depende que todo lo demás funcione.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, el 8 sale del ordenador de la profesora por la red Wi-Fi del profesorado, pasa al conmutador de la planta por cable de cobre, sube por fibra al conmutador central del armario de comunicaciones, llega al servidor de notas en su VLAN y, desde allí, al router que da salida a Internet.

Para ello, el tema se estructura en los siguientes apartados: el concepto de red de área local; sus componentes; sus topologías; los estándares; los protocolos; y, por último, su aplicación en el aula.

## 2. Redes de área local

### 2.1. Concepto y características

Una **red de área local** (LAN) es una red privada que conecta equipos en un área geográfica limitada (un edificio o un campus), bajo una única administración. Características:

- Alcance de metros a pocos kilómetros.
- **Alta velocidad** (de 1 a 100 Gbit/s) y **baja tasa de errores**.
- Propiedad y gestión de la propia organización.
- Uso compartido de recursos: ficheros, impresoras, aplicaciones y acceso a Internet.
- Medio compartido o conmutado, con **difusión** dentro del mismo segmento.

Una **WLAN** es una LAN inalámbrica, y una **VLAN**, una LAN lógica definida sobre la misma infraestructura física.

### 2.2. Evolución y tipos

- Años setenta: **Ethernet** (Metcalfe, Xerox PARC, 1973) sobre cable coaxial.
- Años ochenta y noventa: Token Ring, FDDI, par trenzado y concentradores.
- Desde finales de los noventa: **Ethernet conmutada** y **Wi-Fi**, que se imponen.
- Hoy: velocidades multigigabit, Wi-Fi 6 y 7, redes definidas por software (SDN) y redes convergentes de datos, voz, vídeo e IoT.

Según su arquitectura, las LAN pueden ser **cliente-servidor** (con servidores dedicados) o **entre iguales**.

## 3. Componentes

### 3.1. Dispositivos finales y tarjetas de red

- **Dispositivos finales**: ordenadores, servidores, impresoras, teléfonos IP, cámaras, móviles y dispositivos IoT.
- **Tarjeta de red** (NIC): conecta el equipo al medio y tiene una **dirección MAC** única. Puede ser cableada (RJ-45, fibra) o inalámbrica.

### 3.2. Dispositivos intermedios

| Dispositivo | Nivel | Función |
| --- | --- | --- |
| **Repetidor** y **concentrador** (*hub*) | 1 | Regeneran y repiten la señal por todos los puertos; un solo dominio de colisión. En desuso |
| **Puente** (*bridge*) | 2 | Separa segmentos filtrando por dirección MAC |
| **Conmutador** (*switch*) | 2 | Reenvía cada trama solo por el puerto de destino gracias a su tabla de direcciones MAC; cada puerto es un dominio de colisión. Gestionables con VLAN, PoE y enlaces agregados |
| **Conmutador de nivel 3** | 3 | Conmutación y encaminamiento entre VLAN a alta velocidad |
| **Encaminador** (*router*) | 3 | Conecta la LAN con otras redes e Internet; separa dominios de difusión |
| **Punto de acceso** (AP) | 2 | Conecta los dispositivos inalámbricos a la red cableada; gestionables con controladora |
| **Cortafuegos** | 3 a 7 | Filtra el tráfico entre la LAN y el exterior (tema 72) |

### 3.3. Medios de transmisión y cableado estructurado

- **Medios guiados**: par trenzado (categorías 6 y 6A para el puesto de trabajo) y **fibra óptica** para las troncales entre plantas y edificios (tema 63).
- **Medios no guiados**: Wi-Fi en las bandas de 2,4, 5 y 6 GHz.
- **Cableado estructurado** (ISO/IEC 11801, TIA-568): sistema organizado en subsistemas: **cableado horizontal** (de la roseta al armario, máximo 90 m más 10 m de latiguillos), **cableado vertical** o troncal, **armarios de comunicaciones** (*racks*) con paneles de parcheo, **cuarto de equipos** y **campus**. Se etiqueta y se documenta.

### 3.4. Componentes software de red

- **Sistemas operativos de red** y de servidor: Windows Server, distribuciones Linux (tema 68).
- **Controladores** de las tarjetas y **pila de protocolos** TCP/IP.
- **Servicios de red**: DHCP, DNS, directorio, ficheros e impresión.
- **Software de gestión**: consolas de los conmutadores, controladoras Wi-Fi, monitorización con SNMP.
- **Software de seguridad**: cortafuegos, antimalware, control de acceso a la red.

## 4. Topologías

### 4.1. Topologías físicas

- **Bus**: medio común; la Ethernet original sobre coaxial.
- **Anillo**: Token Ring y FDDI (doble anillo).
- **Estrella**: todos los equipos a un nodo central (conmutador). Es la topología de las LAN actuales: fácil de ampliar y de diagnosticar.
- **Estrella extendida** o **árbol**: estrellas unidas jerárquicamente, típica de un edificio con un conmutador por planta.
- **Malla**: enlaces redundantes entre conmutadores del núcleo, para alta disponibilidad.

### 4.2. Topologías lógicas y diseño jerárquico

- La **topología lógica** describe cómo circulan los datos: **difusión** (Ethernet: todas las estaciones reciben la trama) o **paso de testigo** (Token Ring).
- **Diseño jerárquico** de Cisco en tres capas: **acceso** (conmutadores a los que se conectan los equipos), **distribución** (agrega el acceso, aplica políticas y encamina entre VLAN) y **núcleo** (troncal de alta velocidad). En redes pequeñas, distribución y núcleo se unen (**núcleo contraído**).
- **Redundancia**: enlaces dobles con **STP** para evitar bucles y **agregación de enlaces** (LACP).

En el ejemplo: el instituto tiene un conmutador de acceso por planta, unidos por fibra a un conmutador central de nivel 3 que encamina entre las VLAN de profesorado, alumnado, servidores e invitados.

## 5. Estándares

El comité **IEEE 802** define los estándares de las redes locales y metropolitanas en los niveles físico y de enlace.

### 5.1. IEEE 802.3 (Ethernet)

| Estándar | Nombre | Velocidad | Medio |
| --- | --- | --- | --- |
| 802.3i | 10BASE-T | 10 Mbit/s | Par trenzado cat 3 |
| 802.3u | 100BASE-TX (Fast Ethernet) | 100 Mbit/s | Par trenzado cat 5 |
| 802.3ab | 1000BASE-T (Gigabit) | 1 Gbit/s | Par trenzado cat 5e/6 |
| 802.3z | 1000BASE-SX/LX | 1 Gbit/s | Fibra multimodo/monomodo |
| 802.3an | 10GBASE-T | 10 Gbit/s | Par trenzado cat 6A |
| 802.3ae | 10GBASE-SR/LR | 10 Gbit/s | Fibra |
| 802.3bz | 2.5GBASE-T y 5GBASE-T | 2,5 y 5 Gbit/s | Cat 5e/6, para Wi-Fi rápido |
| 802.3ba y siguientes | 40G, 100G, 400G | 40–400 Gbit/s | Fibra, centros de datos |

Trama Ethernet: preámbulo, MAC de destino y de origen, EtherType, datos (46–1.500 bytes) y FCS (tema 64). Complementos: **PoE** (802.3af/at/bt) y control de flujo (802.3x).

### 5.2. IEEE 802.11 (Wi-Fi)

| Estándar | Nombre comercial | Bandas | Velocidad máxima teórica |
| --- | --- | --- | --- |
| 802.11b/a/g | — | 2,4 y 5 GHz | 11 y 54 Mbit/s |
| 802.11n | Wi-Fi 4 | 2,4 y 5 GHz | 600 Mbit/s (MIMO) |
| 802.11ac | Wi-Fi 5 | 5 GHz | Unos 3,5 Gbit/s (MU-MIMO) |
| 802.11ax | Wi-Fi 6 y 6E | 2,4, 5 y 6 GHz | Unos 9,6 Gbit/s (OFDMA) |
| 802.11be | Wi-Fi 7 | 2,4, 5 y 6 GHz | Más de 40 Gbit/s (canales de 320 MHz, MLO) |

Modos **infraestructura** (con punto de acceso) y **ad hoc**; identificación por **SSID**; acceso CSMA/CA; seguridad con **WPA2** y **WPA3**, personal (clave compartida) o empresarial (802.1X con RADIUS). Itinerancia entre puntos de acceso (802.11r/k/v).

### 5.3. IEEE 802.15 (redes personales)

- **802.15.1**: Bluetooth (hoy mantenido por el Bluetooth SIG), para periféricos y audio; Bluetooth Low Energy para IoT.
- **802.15.4**: base de **Zigbee** y Thread, redes de sensores de bajo consumo.

### 5.4. Otros estándares IEEE 802

- **802.1**: puentes y gestión: 802.1Q (VLAN), 802.1D/w/s (árbol de expansión STP, RSTP, MSTP), 802.1AX (agregación de enlaces), 802.1X (autenticación de puertos).
- **802.2**: LLC.
- **802.16**: WiMAX, acceso inalámbrico metropolitano, hoy superado por 4G y 5G.
- **802.5** (Token Ring), ya en desuso.

## 6. Protocolos

Siguiendo la arquitectura TCP/IP, en una LAN intervienen protocolos de todos los niveles.

### 6.1. Nivel de acceso a la red

Ethernet y Wi-Fi, **ARP** (de IP a MAC), VLAN 802.1Q, STP y RSTP, LACP, 802.1X y, para descubrir vecinos, LLDP.

### 6.2. Nivel de Internet

**IPv4** con direccionamiento privado y subredes, **IPv6**, **ICMP** para el diagnóstico y encaminamiento entre VLAN en los conmutadores de nivel 3 (tema 65).

### 6.3. Nivel de transporte

**TCP** para los servicios fiables (web, ficheros, correo) y **UDP** para los que necesitan rapidez (DNS, DHCP, voz IP, vídeo).

### 6.4. Nivel de aplicación

**DHCP** (configuración automática), **DNS** (nombres), **SMB** y **NFS** (ficheros compartidos), **IPP** (impresión), **LDAP** y Kerberos (directorio y autenticación), **SNMP** (gestión) y **HTTP/HTTPS** (aplicaciones internas como la de notas) (tema 66).

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales de SMR, 0370 Planificación y Administración de Redes de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado diseña la red local del instituto que la usará: dibuja el plano del cableado estructurado con su armario y sus rosetas, elige conmutadores, puntos de acceso y estándares, crea en Packet Tracer y en equipos reales las VLAN de profesorado, alumnado, servidores e invitados con encaminamiento entre ellas, configura una red Wi-Fi con WPA3 y comprueba la conectividad con el servidor de notas. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas del plano de red, roles rotativos en el equipo y ampliación con redundancia mediante STP y LACP.

## 8. Conclusión

Como hemos visto, una red de área local conecta los equipos de una organización a alta velocidad mediante dispositivos finales, conmutadores, routers, puntos de acceso y un cableado estructurado; se organiza en topología de estrella extendida con un diseño jerárquico, se basa en los estándares IEEE 802.3 y 802.11 y funciona con los protocolos de todos los niveles de TCP/IP. Este tema no puede entenderse de forma aislada: la LAN es el camino por el que la nota de la alumna sale del instituto, construida sobre el nivel físico (tema 63) y el de enlace (tema 64), con el direccionamiento del tema 65 y los servicios del tema 66; se gestiona con software de red (tema 68), se conecta a las redes de área extensa (tema 69) y se protege con la seguridad en red (tema 72). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes de SMR, ASIR y DAM y DAW, porque instalar y mantener redes locales es una de las salidas más directas de estos ciclos. Como reflexión personal, diseñar la red del propio instituto, recorriendo sus armarios y sus pasillos, convierte el centro en un laboratorio real y da sentido a cada estándar que se estudia.

## 9. Bibliografía, webgrafía y normativa

- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Oppenheimer, P. *Top-Down Network Design*. Cisco Press.
- IEEE 802.3, 802.11, 802.15, 802.1Q, 802.1X; ISO/IEC 11801 y TIA-568 (cableado estructurado).
- Cisco Networking Academy (netacad.com); Wi-Fi Alliance (wi-fi.org).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; la red más cercana · E: Wi-Fi del profesorado, switch de planta, fibra al central, VLAN del servidor, router · S: R-C-T-E-P.
2. **Redes de área local**: privada, limitada, una administración · alta velocidad, pocos errores, recursos compartidos, difusión · WLAN, VLAN · Ethernet 1973, Token Ring, FDDI, conmutada, Wi-Fi, SDN.
3. **Componentes**: finales y NIC (MAC) · hub, puente, switch (tabla MAC, gestionable), switch L3, router, AP, cortafuegos · par trenzado cat 6/6A, fibra troncal, Wi-Fi · cableado estructurado: horizontal 90 + 10 m, vertical, armario, cuarto de equipos, campus · SO de red, drivers, servicios, gestión, seguridad.
4. **Topologías**: bus, anillo, estrella, estrella extendida, malla · lógica: difusión, testigo · jerárquico: acceso, distribución, núcleo (contraído) · STP, LACP.
5. **Estándares**: 802.3: 10BASE-T, 100BASE-TX, 1000BASE-T, 10GBASE-T, 2.5/5GBASE-T, 40–400G, PoE · 802.11: Wi-Fi 4 (n), 5 (ac), 6/6E (ax), 7 (be); SSID, WPA2/WPA3, 802.1X · 802.15.1 Bluetooth, 802.15.4 Zigbee · 802.1Q, STP, 802.1X, 802.2, 802.16 WiMAX.
6. **Protocolos**: acceso: Ethernet, Wi-Fi, ARP, VLAN, STP, LLDP · Internet: IPv4/IPv6, ICMP · transporte: TCP, UDP · aplicación: DHCP, DNS, SMB, NFS, IPP, LDAP, SNMP, HTTPS.
7. **Aplicación en el aula**: 0225, 0370, 0483 · diseñar la LAN del instituto: plano de cableado, VLAN, Wi-Fi WPA3, conectividad con el servidor de notas · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: componentes, estrella jerárquica, 802.3/802.11, protocolos · I: 63 → 64 → 65 → 66 → 68 → 69 → 72 · N: salida directa de los ciclos + reflexión: el instituto como laboratorio.
