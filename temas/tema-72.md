# Tema 72. La seguridad en sistemas en red. Servicios de seguridad. Técnicas y sistemas de protección. Estándares

**Parada 6 · Pasillos y cableado** · Sigla del índice: **A-S-T-E** («Antes Siempre Tu Escudo»): Amenazas, Servicios, Técnicas, Estándares.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-72.pdf)

## Índice

- 1\. Introducción
- 2\. La seguridad en sistemas en red
    - 2.1. Conceptos básicos
    - 2.2. Vulnerabilidades, amenazas y ataques
    - 2.3. Análisis y gestión de riesgos
- 3\. Servicios de seguridad
    - 3.1. Confidencialidad, integridad y disponibilidad
    - 3.2. Autenticación, autorización y no repudio
- 4\. Técnicas de protección
    - 4.1. Criptografía simétrica y asimétrica
    - 4.2. Funciones resumen y firma digital
    - 4.3. Certificados e infraestructura de clave pública
    - 4.4. Protocolos seguros
- 5\. Sistemas de protección
    - 5.1. Cortafuegos y segmentación
    - 5.2. Detección y prevención de intrusiones
    - 5.3. Redes privadas virtuales y acceso seguro
    - 5.4. Protección de equipos, copias y alta disponibilidad
- 6\. Estándares y normativa
    - 6.1. Estándares de seguridad
    - 6.2. Normativa legal
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Precisamente por eso son también un objetivo: el *ransomware*, la suplantación de identidad y las fugas de datos afectan cada año a empresas, hospitales y centros educativos. La seguridad ya no es un añadido, sino una condición para que cualquier sistema en red pueda funcionar.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En todo el recorrido hay que protegerlo: que nadie lo lea por el camino (confidencialidad), que nadie lo cambie por un 3 (integridad), que la aplicación esté disponible el día de la evaluación (disponibilidad), y que solo la profesora pueda ponerlo y solo la familia pueda verlo (autenticación y autorización). Además, son datos personales de una menor que la ley obliga a proteger.

Para ello, el tema se estructura en los siguientes apartados: los conceptos de seguridad en sistemas en red; los servicios de seguridad; las técnicas de protección; los sistemas de protección; los estándares y la normativa; y, por último, su aplicación en el aula.

## 2. La seguridad en sistemas en red

### 2.1. Conceptos básicos

- **Seguridad de la información**: preservar la confidencialidad, la integridad y la disponibilidad de la información (tríada **CIA**), junto a otras propiedades como la autenticidad y la trazabilidad.
- **Activo**: todo lo que tiene valor para la organización (datos, equipos, servicios, personas, reputación).
- **Seguridad física** (acceso a los equipos, suministro eléctrico, incendios) y **lógica** (software, datos, comunicaciones).
- **Seguridad activa** (evita incidentes: contraseñas, cifrado, cortafuegos) y **pasiva** (reduce sus efectos: copias, redundancia).
- **Defensa en profundidad**: varias capas de protección, de modo que si falla una actúe la siguiente.

### 2.2. Vulnerabilidades, amenazas y ataques

- **Vulnerabilidad**: debilidad de un sistema (fallo de software, mala configuración, contraseña débil). Se catalogan como CVE.
- **Amenaza**: posible causa de un incidente que aprovecha una vulnerabilidad.
- **Ataque**: materialización intencionada de una amenaza. Tipos según su efecto: **interrupción** (contra la disponibilidad), **interceptación** (confidencialidad), **modificación** (integridad) y **fabricación** (autenticidad). **Pasivos** (escuchar) o **activos** (alterar).

Ataques habituales:

| Tipo | Ejemplos |
| --- | --- |
| **Malware** | Virus, gusanos, troyanos, *ransomware*, *spyware*, *rootkits*, *botnets* |
| **Ingeniería social** | *Phishing*, *smishing*, suplantación de identidad, fraude del CEO |
| **Ataques a la red** | Escucha (*sniffing*), suplantación ARP, IP o DNS (*spoofing*), intermediario (*man-in-the-middle*), denegación de servicio (DoS y DDoS) |
| **Ataques a credenciales** | Fuerza bruta, diccionario, relleno de credenciales |
| **Ataques a aplicaciones web** | Inyección SQL, *cross-site scripting* (XSS), falsificación de peticiones (CSRF) (lista OWASP Top 10) |
| **Amenazas internas y errores humanos** | Pérdida de dispositivos, permisos excesivos |

### 2.3. Análisis y gestión de riesgos

- **Riesgo** = probabilidad de que una amenaza se materialice × **impacto**.
- El **análisis de riesgos** identifica los activos, sus amenazas y vulnerabilidades, y estima el riesgo. En España se usa la metodología **MAGERIT** con la herramienta **PILAR**, del Centro Criptológico Nacional (CCN).
- La **gestión de riesgos** decide qué hacer con cada uno: **reducirlo** con salvaguardas, **transferirlo** (seguros), **evitarlo** o **aceptarlo**. El resultado se recoge en un **plan de seguridad** y un **plan de continuidad del negocio**.

## 3. Servicios de seguridad

Según la arquitectura de seguridad de OSI (ISO 7498-2 y UIT-T X.800), los servicios de seguridad son:

### 3.1. Confidencialidad, integridad y disponibilidad

- **Confidencialidad**: la información solo la conocen las personas autorizadas. Se consigue con **cifrado** y control de acceso.
- **Integridad**: la información no se modifica sin autorización. Se comprueba con **funciones resumen**, códigos de autenticación de mensajes (MAC, HMAC) y firmas.
- **Disponibilidad**: los sistemas y los datos están accesibles cuando se necesitan. Se garantiza con **redundancia**, copias de seguridad, protección frente a DoS y planes de recuperación.

### 3.2. Autenticación, autorización y no repudio

- **Autenticación**: comprobar la identidad de una persona o un equipo mediante algo que **sabe** (contraseña), algo que **tiene** (tarjeta, móvil, llave FIDO2) o algo que **es** (biometría). La **autenticación multifactor** (MFA) combina varios.
- **Autorización** o **control de acceso**: decidir qué puede hacer cada identidad, con modelos como el discrecional (DAC), el obligatorio (MAC) y el basado en roles (**RBAC**), siempre con **mínimo privilegio**.
- **No repudio**: impedir que el emisor niegue haber enviado un mensaje (de origen) o el receptor haberlo recibido (de destino); se consigue con **firma digital**.
- **Trazabilidad** o **auditoría**: registro de quién hizo qué y cuándo.

El modelo **AAA** (autenticación, autorización y contabilidad) reúne estas funciones, con servidores como **RADIUS** o TACACS+.

## 4. Técnicas de protección

### 4.1. Criptografía simétrica y asimétrica

| | Simétrica (clave secreta) | Asimétrica (clave pública) |
| --- | --- | --- |
| Claves | Una sola, compartida | Un par: pública y privada |
| Velocidad | Muy rápida | Lenta |
| Problema | Distribuir la clave de forma segura | Garantizar a quién pertenece la clave pública |
| Algoritmos | **AES** (estándar actual), ChaCha20; antes DES y 3DES | **RSA**, criptografía de curva elíptica (**ECC**), Diffie-Hellman para el intercambio de claves |
| Uso | Cifrar grandes volúmenes de datos | Intercambiar claves, firmar, autenticar |

En la práctica se usan **sistemas híbridos**: la criptografía asimétrica intercambia una clave de sesión simétrica, que cifra los datos (como en TLS). Ante la amenaza de los ordenadores cuánticos, el NIST publicó en 2024 los primeros estándares de **criptografía poscuántica**.

### 4.2. Funciones resumen y firma digital

- Una **función resumen** (*hash*) obtiene de cualquier mensaje un valor de longitud fija; es de un solo sentido y resistente a colisiones. **SHA-256** y SHA-3 son las actuales; MD5 y SHA-1 están rotas. Usos: integridad, almacenamiento de contraseñas (con sal y algoritmos lentos como bcrypt o Argon2).
- La **firma digital** se obtiene cifrando el resumen del mensaje con la **clave privada** del emisor; cualquiera puede verificarla con su **clave pública**. Garantiza autenticidad, integridad y no repudio.

### 4.3. Certificados e infraestructura de clave pública

- Un **certificado digital** (formato **X.509**) vincula una clave pública con una identidad y está firmado por una **autoridad de certificación** (CA).
- La **infraestructura de clave pública** (PKI) incluye las autoridades de certificación y de registro, los repositorios y las listas de revocación (CRL, OCSP).
- Ejemplos: los certificados de los servidores web (como los gratuitos de Let's Encrypt), el certificado digital de la FNMT o de la ACCV en la Comunitat Valenciana, el DNI electrónico, y la firma electrónica regulada por el reglamento europeo **eIDAS**.

### 4.4. Protocolos seguros

- **TLS 1.3**: confidencialidad, integridad y autenticación del servidor para HTTPS, correo seguro (SMTPS, IMAPS) y otros servicios.
- **SSH**: acceso remoto y transferencia cifrados, con autenticación por clave pública.
- **IPsec**: seguridad en el nivel de red, base de muchas VPN (tema 69).
- **DNSSEC**, **WPA3** en Wi-Fi, **802.1X** con EAP para el control de acceso a la red, y **S/MIME** o PGP para el correo cifrado y firmado.

## 5. Sistemas de protección

### 5.1. Cortafuegos y segmentación

- Un **cortafuegos** filtra el tráfico entre redes según unas reglas. Tipos: de **filtrado de paquetes** (direcciones, puertos y protocolo), **con estado** (sigue las conexiones), **de aplicación** o *proxy*, y de **nueva generación** (NGFW, que inspeccionan el contenido e identifican aplicaciones). También los hay en cada equipo (`iptables`/`nftables`, `ufw`, Firewall de Windows) y para aplicaciones web (**WAF**).
- **Política por defecto restrictiva**: se deniega todo lo que no está expresamente permitido.
- **Zona desmilitarizada** (DMZ): red intermedia en la que se colocan los servidores accesibles desde Internet, aislados de la red interna.
- **Segmentación** con VLAN y subredes, y modelo de **confianza cero** (*zero trust*): no se confía en nada por estar dentro de la red; se verifica cada acceso.

En el ejemplo: el servidor de notas está en la DMZ detrás de un WAF; solo acepta HTTPS (puerto 443) desde Internet y solo habla con la base de datos de la red interna por su puerto concreto.

### 5.2. Detección y prevención de intrusiones

- **IDS** (sistemas de detección) e **IPS** (de prevención, que además bloquean): de red (NIDS, como Snort o Suricata) o de equipo (HIDS, como Wazuh), por firmas o por anomalías.
- **SIEM**: recoge y correlaciona los registros de toda la organización para detectar incidentes (Wazuh, Splunk, Elastic).
- **Señuelos** (*honeypots*) y centros de operaciones de seguridad (SOC).
- **Gestión de incidentes**: detección, contención, erradicación, recuperación y lecciones aprendidas; en España se notifican al **INCIBE-CERT** o al **CCN-CERT**.

### 5.3. Redes privadas virtuales y acceso seguro

- **VPN** de sede a sede y de acceso remoto con IPsec, TLS o WireGuard (tema 69).
- **Control de acceso a la red** (NAC) con 802.1X y RADIUS.
- **Proxies** y filtrado de contenidos, especialmente en centros educativos.
- **Gestión de identidades** con inicio de sesión único y MFA.

### 5.4. Protección de equipos, copias y alta disponibilidad

- **Bastionado** de sistemas, **actualizaciones** y parches, antimalware y **EDR** (detección y respuesta en los equipos).
- **Cifrado** de discos y de copias.
- **Copias de seguridad** siguiendo la regla **3-2-1**, con una copia aislada o inmutable frente al *ransomware*, y pruebas de restauración (tema 20).
- **Alta disponibilidad**: RAID, sistemas de alimentación ininterrumpida (SAI), redundancia de enlaces y equipos, clústeres y balanceo de carga, y un **plan de recuperación ante desastres**.
- **Concienciación y formación** de las personas usuarias, el eslabón más atacado.

## 6. Estándares y normativa

### 6.1. Estándares de seguridad

- **ISO/IEC 27001** (requisitos de un sistema de gestión de la seguridad de la información, SGSI, certificable) e **ISO/IEC 27002** (controles); el resto de la familia 27000, e ISO 22301 (continuidad del negocio).
- **ISO/IEC 15408** (Criterios Comunes) para evaluar la seguridad de productos.
- Arquitectura de seguridad OSI: **ISO 7498-2** y **UIT-T X.800**.
- **NIST Cybersecurity Framework** (identificar, proteger, detectar, responder y recuperar) y las publicaciones del NIST (AES, SHA, criptografía poscuántica).
- **OWASP** para la seguridad de las aplicaciones web, y las guías **CCN-STIC** del Centro Criptológico Nacional.
- Estándares técnicos del IETF: TLS (RFC 8446), IPsec (RFC 4301), SSH; IEEE 802.1X y 802.11i (WPA2).

### 6.2. Normativa legal

- **Reglamento General de Protección de Datos** (RGPD, Reglamento (UE) 2016/679) y **Ley Orgánica 3/2018**, de Protección de Datos Personales y garantía de los derechos digitales (LOPDGDD). Los centros educativos tratan datos de menores, incluidas las calificaciones, y deben aplicar medidas de seguridad, informar a las familias y contar con un delegado de protección de datos.
- **Esquema Nacional de Seguridad** (Real Decreto 311/2022), obligatorio para el sector público, con medidas según la categoría del sistema.
- **Directiva NIS2** (Directiva (UE) 2022/2555) sobre ciberseguridad de entidades esenciales e importantes.
- **Reglamento eIDAS** sobre identificación y firma electrónica.
- **Código Penal**: delitos informáticos como el acceso ilícito a sistemas o los daños informáticos.

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0226 Seguridad Informática de SMR, 0378 Seguridad y Alta Disponibilidad de ASIR, 0483 Sistemas Informáticos de DAM y DAW y en los cursos de especialización en ciberseguridad. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado protege la aplicación en un laboratorio virtual aislado: hace un análisis de riesgos sencillo con MAGERIT, coloca el servidor en una DMZ con un cortafuegos de política restrictiva, le instala un certificado para HTTPS, obliga a usar doble factor, comprueba con un escáner de vulnerabilidades y con la guía OWASP que la aplicación resiste la inyección SQL, programa copias cifradas y revisa con Wazuh las alertas de un ataque de fuerza bruta simulado, todo ello aplicando las exigencias del RGPD a los datos del alumnado. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: retos graduados por niveles, guías de laboratorio y ampliación con un reto de captura de la bandera (CTF), siempre en un entorno controlado y con un código ético de hacking.

## 8. Conclusión

Como hemos visto, la seguridad en sistemas en red protege los activos frente a vulnerabilidades, amenazas y ataques a partir de un análisis de riesgos; ofrece servicios de confidencialidad, integridad, disponibilidad, autenticación, autorización y no repudio; se apoya en técnicas criptográficas, certificados y protocolos seguros, y en sistemas como cortafuegos, IDS, VPN, copias y alta disponibilidad, siguiendo estándares como ISO/IEC 27001 y normas como el RGPD y el Esquema Nacional de Seguridad. Este tema no puede entenderse de forma aislada: protege la nota de la alumna en todas las paradas de su viaje, desde la aplicación programada y probada en el aula (temas 23 a 30) y el sistema operativo bien administrado (tema 20), hasta la red local (tema 67), los protocolos de cada nivel (temas 64 a 66) y las conexiones con las redes de área extensa (tema 69), para que llegue intacta y solo a su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de seguridad de SMR y ASIR y en los cursos de especialización en ciberseguridad, porque la ciberseguridad es uno de los perfiles con más demanda y menos profesionales disponibles. Como reflexión personal, más allá de la técnica, este tema permite educar al alumnado en el uso ético y responsable de la tecnología, y en el respeto a los datos de las demás personas.

## 9. Bibliografía, webgrafía y normativa

- Stallings, W. *Network Security Essentials: Applications and Standards*. Pearson.
- Stallings, W.; Brown, L. *Computer Security: Principles and Practice*. Pearson.
- Anderson, R. *Security Engineering*. Wiley.
- ISO/IEC 27001:2022 e ISO/IEC 27002:2022; UIT-T X.800; NIST Cybersecurity Framework 2.0; OWASP Top 10; MAGERIT v3 y guías CCN-STIC (ccn-cert.cni.es).
- INCIBE (incibe.es); RFC 8446 (TLS 1.3), RFC 4301 (IPsec).
- Reglamento (UE) 2016/679 (RGPD) y Ley Orgánica 3/2018 (LOPDGDD); Real Decreto 311/2022 (Esquema Nacional de Seguridad); Directiva (UE) 2022/2555 (NIS2); Reglamento (UE) 910/2014 (eIDAS).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo, y por eso objetivo · E: que nadie lea el 8, que no lo cambien por un 3, que la aplicación funcione, que solo la profesora lo ponga y la familia lo vea; datos de una menor · S: A-S-T-E.
2. **Seguridad en red**: tríada CIA, activo, física/lógica, activa/pasiva, defensa en profundidad · vulnerabilidad (CVE), amenaza, ataque: interrupción, interceptación, modificación, fabricación; pasivos/activos · malware, ransomware, phishing, sniffing, spoofing, MITM, DDoS, fuerza bruta, inyección SQL, XSS (OWASP) · riesgo = probabilidad × impacto, MAGERIT y PILAR, reducir, transferir, evitar, aceptar.
3. **Servicios**: confidencialidad (cifrado), integridad (hash, HMAC), disponibilidad (redundancia, copias) · autenticación (sabe, tiene, es; MFA), autorización (DAC, MAC, RBAC, mínimo privilegio), no repudio (firma), auditoría · AAA, RADIUS · ISO 7498-2, X.800.
4. **Técnicas**: simétrica (AES, ChaCha20) / asimétrica (RSA, ECC, Diffie-Hellman), híbrida, poscuántica · hash SHA-256, sal, bcrypt/Argon2 · firma = resumen cifrado con la privada · X.509, CA, PKI, CRL/OCSP, Let's Encrypt, FNMT, ACCV, eIDAS · TLS 1.3, SSH, IPsec, DNSSEC, WPA3, 802.1X, S/MIME.
5. **Sistemas**: cortafuegos de paquetes, con estado, de aplicación, NGFW, WAF; política restrictiva, DMZ, VLAN, zero trust · IDS/IPS (Snort, Suricata), SIEM (Wazuh), honeypots, SOC, gestión de incidentes, INCIBE-CERT, CCN-CERT · VPN, NAC, proxies, MFA · bastionado, parches, EDR, cifrado, copias 3-2-1 inmutables, RAID, SAI, clústeres, plan de recuperación, concienciación.
6. **Estándares y normativa**: ISO/IEC 27001 y 27002, 22301, 15408, NIST CSF, OWASP, CCN-STIC · RGPD y LOPDGDD (datos de menores, delegado de protección de datos), ENS (RD 311/2022), NIS2, eIDAS, Código Penal.
7. **Aplicación en el aula**: 0226, 0378, 0483, cursos de ciberseguridad · proteger la aplicación de notas: MAGERIT, DMZ, HTTPS, MFA, OWASP, copias cifradas, Wazuh, RGPD · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019) · código ético.
8. **FIN** · F: amenazas, servicios, técnicas, sistemas, estándares · I: 23–30 → 20 → 67 → 64–66 → 69 · N: perfil con más demanda + reflexión: uso ético y respeto a los datos ajenos.
