# Tema 70. Diseño de sistemas en red local. Parámetros de diseño. Instalación y configuración de sistemas en red local

**Parada 6 · Pasillos y cableado** · Sigla del índice: **D-P-I-C** («Diseño Pasillos, Instalo y Configuro»): Diseño, Parámetros, Instalación, Configuración.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-70.pdf)

## Índice

- 1\. Introducción
- 2\. El diseño de sistemas en red local
    - 2.1. Metodología de diseño
    - 2.2. Análisis de requisitos
    - 2.3. Diseño jerárquico y modular
- 3\. Parámetros de diseño
    - 3.1. Rendimiento y capacidad
    - 3.2. Disponibilidad y redundancia
    - 3.3. Escalabilidad y segmentación
    - 3.4. Seguridad
    - 3.5. Coste, gestión y normativa
- 4\. Diseño lógico de la red
    - 4.1. Direccionamiento IP y subredes
    - 4.2. Redes virtuales (VLAN)
    - 4.3. Servicios de red
- 5\. Diseño físico e instalación
    - 5.1. Cableado estructurado
    - 5.2. Electrónica de red
    - 5.3. Red inalámbrica
    - 5.4. Instalación y certificación
- 6\. Configuración de sistemas en red local
    - 6.1. Configuración de la electrónica de red
    - 6.2. Configuración de los equipos y servicios
    - 6.3. Pruebas y documentación
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Ninguno de esos datos llega a su destino sin una red local bien diseñada: si la red se queda corta, se cae o no separa bien el tráfico, el resto del sistema deja de servir. Diseñar una red es decidir, antes de tirar un solo cable, qué necesidades debe cubrir, qué parámetros debe cumplir y cómo se va a instalar, configurar y documentar.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Por los pasillos y el cableado, la nota sale del portátil de la profesora por la wifi de la sala de profesorado, pasa a la VLAN de gestión, cruza el conmutador de distribución y llega al servidor de la aplicación, separada del tráfico de las aulas y del de la wifi de invitados.

Para ello, el tema se estructura en los siguientes apartados: la metodología de diseño de redes locales; los parámetros de diseño; el diseño lógico; el diseño físico y la instalación; la configuración; y, por último, su aplicación en el aula.

## 2. El diseño de sistemas en red local

### 2.1. Metodología de diseño

El diseño sigue un enfoque **descendente** (*top-down*, Oppenheimer): primero los **objetivos** de la organización y las aplicaciones, después la red lógica y por último la física. El ciclo de vida de la red de Cisco, **PPDIOO**, distingue las fases de **preparar**, **planificar**, **diseñar**, **implementar**, **operar** y **optimizar**. Fases prácticas:

1. Análisis de **requisitos** y de la red existente.
2. **Diseño lógico**: topología, direccionamiento, VLAN, protocolos y seguridad.
3. **Diseño físico**: cableado, ubicación de los armarios, electrónica y wifi.
4. **Instalación** y **configuración**.
5. **Pruebas**, **documentación** y puesta en marcha.
6. **Explotación** y mejora continua (tema 71).

### 2.2. Análisis de requisitos

- **Requisitos de negocio**: objetivos, presupuesto, plazos y crecimiento previsto.
- **Requisitos técnicos**: número de **usuarios** y de **puestos**, **aplicaciones** y su tráfico (gestión académica, aulas de informática, videoconferencias, acceso a internet), **ubicaciones** y **distancias**, disponibilidad, seguridad y movilidad.
- **Inventario** de la red existente: planos del edificio, cableado, equipos, servicios.
- **Caracterización del tráfico**: flujos entre clientes y servidores, picos (el inicio de las clases, las evaluaciones) y tráfico sensible al retardo (voz y vídeo).
- **Restricciones**: arquitectura del edificio, normativa y políticas de la organización (en los centros públicos valencianos, la red y los servicios de la Conselleria).

### 2.3. Diseño jerárquico y modular

El **modelo jerárquico de tres capas** divide la red en:

- **Acceso**: conecta los equipos finales; conmutadores con muchos puertos, **PoE** para puntos de acceso y teléfonos IP, VLAN y seguridad de puertos.
- **Distribución**: agrega el acceso, aplica **políticas**, **enruta entre VLAN** y filtra; aporta redundancia.
- **Núcleo**: conmutación rápida y fiable entre las distribuciones; sin filtrados que lo ralenticen.

En redes pequeñas o medianas como las de un instituto, el núcleo y la distribución se fusionan en un **núcleo contraído** (*collapsed core*). Los **centros de datos** usan la topología **hoja-columna** (*leaf-spine*). El diseño **modular** separa bloques: campus, centro de datos o sala de servidores, borde de internet, wifi y gestión.

## 3. Parámetros de diseño

### 3.1. Rendimiento y capacidad

- **Ancho de banda** necesario por puesto y por enlace, y **sobresuscripción** aceptable entre capas (por ejemplo, 20:1 en el acceso y 4:1 en la distribución).
- **Latencia** (retardo), **jitter** (variación del retardo) y **pérdida de paquetes**, críticos para voz y vídeo.
- **Caudal** (*throughput*) real frente al nominal.
- **Calidad de servicio** (QoS): clasificar y priorizar el tráfico (DSCP, 802.1p).
- Tamaño de los **dominios de difusión** y de **colisión**.

### 3.2. Disponibilidad y redundancia

- **Disponibilidad** como porcentaje de tiempo en servicio (99,9 % son unas 8,8 horas de caída al año).
- **Redundancia** de enlaces, de equipos y de alimentación, evitando **puntos únicos de fallo**.
- **Protocolos de árbol de expansión** (STP, RSTP, MSTP) para evitar bucles en las redes redundantes.
- **Agregación de enlaces** (LACP, 802.3ad).
- **Redundancia de la puerta de enlace** (VRRP, HSRP).
- **Sistemas de alimentación ininterrumpida** (SAI) y doble fuente en los equipos críticos.

### 3.3. Escalabilidad y segmentación

- La red debe poder **crecer** sin rediseñarse: reserva de puertos (un 20-30 %), de direcciones y de espacio en los armarios.
- **Segmentación** en **VLAN** y **subredes** para limitar la difusión, mejorar el rendimiento y aplicar políticas: profesorado, alumnado por aulas, administración, servidores, wifi, invitados, telefonía, videovigilancia y gestión.
- **Direccionamiento jerárquico** que permita **resumir rutas**.

### 3.4. Seguridad

- **Seguridad por capas** (defensa en profundidad) y **segmentación** con cortafuegos entre zonas.
- **Zona desmilitarizada** (DMZ) para los servicios publicados.
- **Control de acceso a la red**: **802.1X** con RADIUS, seguridad de puertos y filtrado de direcciones MAC.
- Wifi con **WPA3**, separación de la red de invitados y portal cautivo.
- Seguridad física de los armarios y de la electrónica.
- Cumplimiento del **Esquema Nacional de Seguridad** y protección de los datos personales del alumnado (RGPD y LOPDGDD) (tema 72).

### 3.5. Coste, gestión y normativa

- **Coste total de propiedad**: compra, instalación, mantenimiento, energía y formación.
- **Gestionabilidad**: equipos gestionables con SNMP, red de gestión separada y documentación (tema 71).
- **Normativa**: normas de cableado **ISO/IEC 11801**, **EN 50173** y **ANSI/TIA-568**, de administración **TIA-606** y de instalación **EN 50174**; en España, el **Reglamento Electrotécnico para Baja Tensión** y la normativa de prevención de riesgos laborales; y la **eficiencia energética** de los equipos.

## 4. Diseño lógico de la red

### 4.1. Direccionamiento IP y subredes

- Uso de **direcciones privadas** (RFC 1918: 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16) con **NAT** en la salida a internet.
- **Subnetting** con máscaras de longitud variable (**VLSM**): por ejemplo, con 10.10.0.0/16, la VLAN del profesorado 10.10.10.0/24 (254 equipos) y la de gestión 10.10.99.0/27 (30 equipos). El número de direcciones útiles de una subred con h bits de equipo es **2^h − 2**.
- **Plan de direccionamiento** documentado: direcciones fijas para servidores, impresoras y electrónica, y dinámicas por **DHCP** para el resto.
- **IPv6**: direcciones globales y locales únicas, autoconfiguración (SLAAC) o DHCPv6, y planificación de la **doble pila**.

### 4.2. Redes virtuales (VLAN)

- Una **VLAN** (IEEE **802.1Q**) es un dominio de difusión lógico independiente de la ubicación física.
- **Puertos de acceso** (una VLAN, tráfico sin etiquetar) y **troncales** (varias VLAN etiquetadas).
- **Enrutamiento entre VLAN** en un conmutador de capa 3 (interfaces virtuales SVI) o en un enrutador con subinterfaces (*router-on-a-stick*), con listas de control de acceso entre ellas.
- Buenas prácticas: no usar la VLAN 1 para datos, VLAN de gestión dedicada y VLAN nativa cambiada.

### 4.3. Servicios de red

- **DHCP** con reservas y **retransmisión** (*relay*) entre subredes.
- **DNS** interno y reenviadores.
- **Directorio** y autenticación centralizada (LDAP, Active Directory, Samba) (tema 68).
- **Enrutamiento**: rutas estáticas o protocolos dinámicos (**OSPF**) y ruta por defecto hacia el cortafuegos.
- **Cortafuegos** perimetral, **proxy** y filtrado de contenidos, y **VPN** para el acceso remoto (tema 69).
- **NTP** para sincronizar la hora, servidores de ficheros e impresión y monitorización (tema 71).

## 5. Diseño físico e instalación

### 5.1. Cableado estructurado

El **sistema de cableado estructurado** (ISO/IEC 11801, EN 50173, TIA-568) es una infraestructura genérica, independiente de las aplicaciones, organizada en subsistemas:

- **Campus** o troncal entre edificios: normalmente **fibra óptica**.
- **Vertical** o troncal del edificio: entre el **distribuidor del edificio** (armario principal) y los **distribuidores de planta**, con fibra o cobre.
- **Horizontal**: del distribuidor de planta a cada **toma de usuario**, con **cobre de par trenzado** y un máximo de **90 m** de enlace permanente más 10 m de latiguillos (100 m de canal).
- **Áreas de trabajo**, con las tomas RJ45, y **salas de equipos** y de **entrada de servicios**.

Medios: par trenzado **categoría 6** o **6A** (10 Gb/s hasta 100 m), con apantallamiento U/UTP, F/UTP o S/FTP según las interferencias; **fibra multimodo** (OM3, OM4, hasta unos cientos de metros a 10 Gb/s) y **monomodo** (OS2, kilómetros). Elementos: **armarios** (*racks*) de 19 pulgadas, **paneles de parcheo**, latiguillos, canaletas y bandejas, con la norma de colores **T568A** o **T568B** y el **etiquetado** según TIA-606.

### 5.2. Electrónica de red

- **Conmutadores** (*switches*) de acceso, distribución y núcleo: número y velocidad de puertos (1, 2,5 y 10 Gb/s), puertos de enlace ascendente SFP+, **PoE** y su presupuesto de potencia (802.3af, at y bt), gestión, apilamiento y capa 2 o 3.
- **Enrutadores** y **cortafuegos** de nueva generación en el borde.
- **Puntos de acceso** inalámbricos y **controladora** wifi.
- **Servidores**, sistemas de almacenamiento y **SAI**.
- Dimensionado de los armarios: unidades de rack, ventilación, alimentación y espacio para crecer.

### 5.3. Red inalámbrica

- Estándares **IEEE 802.11**: **Wi-Fi 5** (802.11ac, 5 GHz), **Wi-Fi 6** y **6E** (802.11ax, 2,4, 5 y 6 GHz) y **Wi-Fi 7** (802.11be).
- **Estudio de cobertura** (*site survey*) previo y posterior, teniendo en cuenta paredes y materiales; diseño por **capacidad** (número de dispositivos por aula, unos 30 o más) y no solo por cobertura.
- **Planificación de canales** sin solapamiento (1, 6 y 11 en 2,4 GHz) y ajuste de potencia.
- Varios **SSID** asociados a VLAN (profesorado, alumnado, invitados) y seguridad con **WPA3-Enterprise** y 802.1X; **itinerancia** entre puntos de acceso.

### 5.4. Instalación y certificación

1. **Replanteo** sobre los planos y ubicación de armarios y tomas.
2. Tendido del cableado respetando los **radios de curvatura**, la separación de las líneas eléctricas y la longitud máxima.
3. **Conectorizado** y montaje en los paneles de parcheo.
4. **Etiquetado** de tomas, cables, paneles y puertos.
5. **Certificación** del cableado con un certificador: mapa de cableado, longitud, **atenuación** o pérdida de inserción, **diafonía** (NEXT, PS-NEXT), pérdida de retorno y retardo; en fibra, la atenuación con un medidor de potencia o un reflectómetro (OTDR).
6. Instalación de la electrónica y de los SAI, con la **toma de tierra** adecuada.

## 6. Configuración de sistemas en red local

### 6.1. Configuración de la electrónica de red

- Configuración básica: nombre, contraseñas seguras, acceso de gestión solo por **SSH** desde la VLAN de gestión, banner y copia de la configuración.
- **VLAN**, puertos de acceso y troncales, **STP** con el puente raíz elegido, **agregación de enlaces** y **PoE**.
- **Seguridad de puertos**, 802.1X, *DHCP snooping* y protección frente a suplantaciones ARP.
- **Enrutamiento entre VLAN**, rutas y listas de control de acceso.
- **QoS** para voz y vídeo, **SNMPv3**, **syslog** y **NTP**.

```text
! Conmutador de acceso de la sala de profesorado (sintaxis tipo Cisco IOS)
vlan 10
 name PROFESORADO
interface range GigabitEthernet1/0/1-24
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface GigabitEthernet1/0/48
 switchport mode trunk
 switchport trunk allowed vlan 10,20,99
```

### 6.2. Configuración de los equipos y servicios

- **Equipos finales**: dirección por DHCP o estática, puerta de enlace, DNS y pertenencia al dominio (Windows y GNU/Linux con NetworkManager o netplan).
- **Servidores**: DHCP, DNS, directorio, ficheros e impresión, con direcciones fijas.
- **Cortafuegos**: zonas, NAT, reglas mínimas y VPN.
- **Wifi**: SSID, VLAN, autenticación y canales en la controladora.
- **Automatización** de la configuración con plantillas, **Ansible** o *scripts* en **Python** (Netmiko, NAPALM) para evitar errores y repetir configuraciones, y **redes definidas por software** (SDN).

### 6.3. Pruebas y documentación

- **Pruebas** de conectividad (ping, traceroute), de resolución de nombres (nslookup, dig), de rendimiento (**iperf3**), de cobertura wifi y de seguridad (escaneo con nmap autorizado), y de **conmutación por error** desconectando enlaces redundantes.
- **Documentación**: **planos** con las tomas y los armarios, **esquemas** lógico y físico de la red, **plan de direccionamiento** y de VLAN, **inventario** de equipos con su número de serie y firmware, **copias de las configuraciones**, informes de **certificación** del cableado, contraseñas en un gestor seguro y **procedimientos** de operación. Herramientas: draw.io, NetBox (fuente de verdad de la red) y control de versiones de las configuraciones.

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales de SMR y 0370 Planificación y Administración de Redes de ASIR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado diseña la red del instituto que dará servicio a la aplicación: analiza los requisitos de cada zona, elabora el plan de direccionamiento con VLSM y las VLAN del profesorado, las aulas, la wifi y los servidores, dibuja el esquema lógico y físico con el cableado estructurado, monta y certifica un pequeño tramo de cableado en el taller, y configura los conmutadores y el enrutamiento entre VLAN en Packet Tracer y en equipos reales, documentándolo todo. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: plantillas del plan de direccionamiento, calculadoras de subredes y ampliación con la redundancia y la automatización con Ansible.

## 8. Conclusión

Como hemos visto, diseñar una red local exige seguir una metodología descendente que parte de los requisitos y aplica el modelo jerárquico; cumplir unos parámetros de rendimiento, disponibilidad, escalabilidad, seguridad, coste y normativa; elaborar el diseño lógico con el direccionamiento, las VLAN y los servicios; realizar el diseño físico con el cableado estructurado, la electrónica y la wifi; e instalar, certificar, configurar, probar y documentar el resultado. Este tema no puede entenderse de forma aislada: aplica los fundamentos de las redes y de la arquitectura por niveles (temas 61 a 66), las redes de área local (tema 67), el software de sistemas en red (tema 68) y la interconexión (tema 69), se protege con la seguridad del tema 72 y continúa con la explotación y administración del tema 71, porque es el camino físico y lógico por el que viaja la nota de la alumna. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Redes Locales de SMR y en Planificación y Administración de Redes de ASIR, porque instalar y configurar redes es una de las salidas más directas de estos ciclos. Como reflexión personal, cuando el alumnado diseña la red de su propio instituto descubre que una red bien documentada es un regalo para quien tenga que mantenerla después, aunque nunca llegue a conocerlo.

## 9. Bibliografía, webgrafía y normativa

- Oppenheimer, P. *Top-Down Network Design*. Cisco Press.
- Tanenbaum, A. S.; Feamster, N.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- Cisco Networking Academy, *CCNA: Enterprise Networking* (netacad.com).
- ISO/IEC 11801, EN 50173, EN 50174, ANSI/TIA-568 y TIA-606 (cableado estructurado); IEEE 802.1Q, 802.3 y 802.11; RFC 1918.
- Real Decreto 842/2002, Reglamento Electrotécnico para Baja Tensión; Real Decreto 311/2022, Esquema Nacional de Seguridad.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; sin red no llega nada; decidir antes de tirar un cable · E: la nota sale por la wifi del profesorado, VLAN de gestión, distribución y servidor, separada de aulas e invitados · S: D-P-I-C.
2. **Diseño**: descendente (Oppenheimer), PPDIOO · requisitos, lógico, físico, instalación, pruebas, explotación · requisitos de negocio y técnicos, inventario, tráfico, restricciones · jerárquico: acceso (PoE, VLAN), distribución (políticas, inter-VLAN), núcleo; núcleo contraído; leaf-spine; modular.
3. **Parámetros**: ancho de banda, sobresuscripción, latencia, jitter, pérdida, QoS · disponibilidad (99,9 % ≈ 8,8 h), redundancia, STP/RSTP, LACP, VRRP, SAI · escalabilidad (20-30 % de reserva), segmentación en VLAN · seguridad: capas, DMZ, 802.1X, WPA3, ENS, RGPD · coste, gestión, ISO/IEC 11801, EN 50173, TIA-568, REBT.
4. **Lógico**: RFC 1918 + NAT, VLSM, 2^h − 2, plan de direcciones, DHCP, IPv6 y doble pila · VLAN 802.1Q, acceso y troncal, inter-VLAN (SVI, router-on-a-stick), no VLAN 1 · DHCP relay, DNS, directorio, OSPF, cortafuegos, proxy, VPN, NTP.
5. **Físico**: campus, vertical, horizontal (90 + 10 m), áreas de trabajo, salas · Cat 6/6A, U/UTP, F/UTP, S/FTP, fibra OM3/OM4 y OS2, racks, paneles, T568A/B, TIA-606 · conmutadores (puertos, SFP+, PoE af/at/bt, capa 3), cortafuegos, AP y controladora · Wi-Fi 5, 6, 6E, 7, site survey, capacidad, canales 1-6-11, SSID por VLAN · replanteo, tendido, etiquetado, certificación (atenuación, NEXT, OTDR), tierra.
6. **Configuración**: SSH, VLAN, troncales, STP raíz, LACP, PoE, seguridad de puertos, DHCP snooping, ACL, QoS, SNMPv3, syslog, NTP · equipos, servidores, cortafuegos, wifi · Ansible, Python (Netmiko), SDN · ping, traceroute, dig, iperf3, failover · planos, esquemas, plan IP, inventario, configuraciones, certificación, NetBox.
7. **Aplicación en el aula**: 0225 y 0370 · red del instituto para la aplicación de notas: VLSM y VLAN, esquemas, certificar un tramo, Packet Tracer y equipos reales · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: metodología, parámetros, lógico, físico, configuración · I: 61–66 → 67 → 68/69 → 72 → 71 · N: instalar redes, salida directa de SMR y ASIR + reflexión: documentar es un regalo para quien mantiene.
