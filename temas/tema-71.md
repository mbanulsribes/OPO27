# Tema 71. Explotación y administración de sistemas en red local. Facilidades de gestión

**Parada 6 · Pasillos y cableado** · Sigla del índice: **E-A-G-H** («En Activo, Gestiono con Herramientas»): Explotación, Administración, Gestión (modelos y protocolos), Herramientas.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-71.pdf)

## Índice

- 1\. Introducción
- 2\. Explotación de sistemas en red local
    - 2.1. Concepto y funciones
    - 2.2. Gestión de servicios: ITIL e ISO/IEC 20000
    - 2.3. Procedimientos de operación
- 3\. Administración de sistemas en red local
    - 3.1. Usuarios, grupos y directorio
    - 3.2. Recursos compartidos y permisos
    - 3.3. Despliegue y actualización de equipos y software
    - 3.4. Copias de seguridad y recuperación
    - 3.5. Seguridad en la explotación
- 4\. Facilidades de gestión
    - 4.1. El modelo de gestión de red FCAPS
    - 4.2. Arquitectura de la gestión de red
    - 4.3. Protocolos de gestión
- 5\. Herramientas de gestión
    - 5.1. Monitorización y alertas
    - 5.2. Análisis del tráfico y diagnóstico
    - 5.3. Inventario, documentación y automatización
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Una red bien diseñada no sirve de nada si después nadie la vigila, la actualiza, gestiona sus usuarios o hace copias de seguridad: la mayor parte de la vida de un sistema es su explotación. Administrar una red es mantenerla disponible, segura y eficiente cada día, y las facilidades de gestión son las herramientas y protocolos que lo hacen posible sin recorrer el edificio equipo por equipo.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Por los pasillos y el cableado, el equipo de coordinación TIC se asegura de que la profesora pueda iniciar sesión con su cuenta, de que el conmutador que transporta la nota no esté saturado, de que una alerta avise si el servidor se cae y de que la copia de seguridad de esa noche incluya el 8.

Para ello, el tema se estructura en los siguientes apartados: la explotación de sistemas en red local; su administración; las facilidades de gestión, con sus modelos y protocolos; las herramientas de gestión; y, por último, su aplicación en el aula.

## 2. Explotación de sistemas en red local

### 2.1. Concepto y funciones

La **explotación** es el conjunto de actividades para mantener en **funcionamiento** los sistemas y servicios de la red con los niveles de **calidad**, **disponibilidad** y **seguridad** acordados, una vez implantados (tema 70). Funciones principales:

- **Operación** diaria: arranque y parada de servicios, tareas programadas, supervisión.
- **Atención a las personas usuarias**: centro de atención o *service desk*, altas, bajas y dudas.
- **Gestión de incidencias** y problemas.
- **Mantenimiento** preventivo, correctivo, adaptativo y evolutivo.
- **Gestión de la capacidad** y del **rendimiento**.
- **Copias de seguridad** y continuidad.
- **Seguridad** de la explotación.
- **Documentación** e **informes**.

### 2.2. Gestión de servicios: ITIL e ISO/IEC 20000

- **ITIL** (*IT Infrastructure Library*, versión 4 de 2019) es un marco de buenas prácticas de **gestión de servicios de TI** basado en la **cadena de valor del servicio** y en **34 prácticas**, entre ellas:
  - **Gestión de incidentes**: restaurar el servicio lo antes posible.
  - **Gestión de problemas**: encontrar y eliminar la **causa raíz** de los incidentes repetidos.
  - **Gestión de cambios** (habilitación de cambios): evaluar, aprobar y planificar los cambios para reducir los riesgos.
  - **Gestión de la configuración** con una base de datos de la configuración (**CMDB**).
  - **Gestión de peticiones**, de **niveles de servicio** (**SLA**), de la **capacidad**, de la **disponibilidad** y de la **continuidad**.
- **ISO/IEC 20000-1**: norma certificable de sistemas de gestión de servicios.
- **ISO/IEC 27001**: sistema de gestión de la seguridad de la información (tema 72).
- En los centros educativos valencianos, la Conselleria ofrece sus propios servicios centralizados (como el directorio de usuarios, las aplicaciones de gestión ITACA y la plataforma de soporte), y el centro tiene una **coordinación TIC** que gestiona sus recursos locales.

### 2.3. Procedimientos de operación

- **Procedimientos documentados** para las tareas repetitivas: alta de usuarios, puesta en marcha de un aula, restauración de una copia.
- **Calendario de tareas programadas** (cron en GNU/Linux, Programador de tareas en Windows).
- **Ventanas de mantenimiento** acordadas para no interrumpir las clases.
- **Registro de incidencias** con su prioridad (impacto y urgencia), su resolución y el tiempo empleado.
- **Escalado** a niveles superiores de soporte cuando hace falta.
- **Informes** periódicos de disponibilidad, uso y rendimiento.

## 3. Administración de sistemas en red local

### 3.1. Usuarios, grupos y directorio

- **Cuentas de usuario** y **grupos**, con el principio del **mínimo privilegio**: cada persona solo tiene los permisos que necesita.
- **Servicio de directorio** centralizado: **LDAP** (OpenLDAP, 389 Directory Server), **Active Directory** de Microsoft o **Samba** como controlador de dominio, con autenticación **Kerberos** y **inicio de sesión único**.
- Estructura en **unidades organizativas** (profesorado, alumnado por curso, administración) y **directivas de grupo** (GPO) que aplican configuraciones a usuarios y equipos.
- **Políticas de contraseñas**, **autenticación multifactor** para las cuentas con privilegios y **ciclo de vida** de las cuentas (alta al matricularse, baja al terminar).
- **Perfiles** móviles o carpetas redirigidas y **cuotas** de disco.

```bash
# Alta de una cuenta de alumnado en Samba AD (GNU/Linux)
samba-tool user create alu1dam01 --given-name="Alumna" --surname="1DAM" --must-change-at-next-login
samba-tool group addmembers "Alumnado-1DAM" alu1dam01
```

### 3.2. Recursos compartidos y permisos

- **Carpetas compartidas** con **SMB/CIFS** (Samba y Windows) y **NFS** en entornos GNU/Linux.
- **Permisos** de **recurso compartido** y del **sistema de ficheros** (NTFS con listas de control de acceso; en GNU/Linux, permisos rwx, propietario, grupo y ACL POSIX); el permiso efectivo es el más restrictivo.
- **Impresoras** de red compartidas, con colas y cuotas (CUPS, servidor de impresión de Windows).
- **Almacenamiento en red** (NAS, SAN) y servicios en la nube del entorno educativo.

### 3.3. Despliegue y actualización de equipos y software

- **Clonación** e **imágenes** de los equipos de las aulas (Clonezilla, FOG, WDS o MDT) y arranque por red (**PXE**).
- **Instalación desatendida** y **gestión de paquetes** (apt, winget) y **gestión centralizada de actualizaciones** (WSUS, repositorios locales), primero en un grupo piloto.
- **Gestión de la configuración** de los equipos con **Ansible**, Puppet o directivas de grupo, y **congelación** de los equipos de aula.
- **Inventario** de hardware y software y control de **licencias** (GLPI, OCS Inventory).
- **Gestión de dispositivos móviles** (MDM) para tabletas y portátiles del alumnado.
- En los centros públicos valencianos, la distribución **LliureX** de la Conselleria incluye herramientas propias para gestionar las aulas y los servidores del centro.

### 3.4. Copias de seguridad y recuperación

- **Tipos**: **completa**, **incremental** (cambios desde la última copia de cualquier tipo) y **diferencial** (cambios desde la última completa), e **instantáneas** (*snapshots*).
- **Regla 3-2-1**: tres copias de los datos, en dos soportes distintos y una fuera del centro; hoy se añade una copia **inmutable** o desconectada frente al *ransomware* (3-2-1-1-0).
- **Política de copias**: qué se copia, con qué **frecuencia**, cuánto tiempo se **conserva** y dónde, a partir del **RPO** (máxima pérdida de datos admisible) y del **RTO** (tiempo máximo de recuperación).
- **Pruebas de restauración** periódicas: una copia que no se ha probado no es una copia.
- Herramientas: rsync, Bacula, BorgBackup, Restic, Veeam o Copias de seguridad de Windows Server.
- **Plan de continuidad** y de **recuperación ante desastres**, con **sistemas redundantes** (RAID, clústeres, SAI) (tema 70).

### 3.5. Seguridad en la explotación

- **Actualizaciones** y **parches** de seguridad al día.
- **Antivirus** y protección de los puestos (EDR), **cortafuegos** de los equipos y del perímetro.
- **Registro** y **auditoría** de los accesos y de los eventos, con la hora sincronizada por **NTP** y centralización en un servidor syslog o un SIEM.
- **Gestión de vulnerabilidades** (escaneos autorizados con OpenVAS) y **respuesta a incidentes** de seguridad, con notificación al CSIRT competente y, si afectan a datos personales, a la autoridad de protección de datos en 72 horas.
- Cumplimiento del **Esquema Nacional de Seguridad** y del **RGPD** y la **LOPDGDD**, especialmente con los datos del alumnado menor de edad (tema 72).

## 4. Facilidades de gestión

### 4.1. El modelo de gestión de red FCAPS

El modelo de gestión de red de la **ISO** (marco OSI, ISO/IEC 7498-4) y de la **UIT-T** (M.3400, TMN) define cinco áreas funcionales, conocidas como **FCAPS**:

- **Fallos** (*Fault*): detectar, aislar, diagnosticar y corregir los fallos; alarmas y registros.
- **Configuración** (*Configuration*): inventario, configuración de los equipos, cambios y versiones.
- **Contabilidad** (*Accounting*): uso de los recursos por usuario o servicio, cuotas y costes.
- **Prestaciones** (*Performance*): medir el rendimiento (utilización, latencia, errores), detectar cuellos de botella y planificar la capacidad (tema 73).
- **Seguridad** (*Security*): control de acceso a los recursos y a la propia gestión, claves y registros de seguridad.

Truco: «**F**altan **C**inco **A**ulas **P**or **S**ecurizar».

### 4.2. Arquitectura de la gestión de red

- **Gestor** o **estación de gestión** (NMS): consulta y configura los dispositivos y presenta la información.
- **Agentes**: procesos en cada dispositivo gestionado (conmutadores, enrutadores, servidores, impresoras) que responden al gestor y envían avisos.
- **Base de información de gestión** (**MIB**): estructura jerárquica de **objetos gestionados** identificados por un **OID** (por ejemplo, el contador de bytes de entrada de una interfaz), descrita con la **SMI**.
- **Protocolo de gestión** entre gestor y agentes.
- Modos de gestión **en banda** (por la propia red de datos) o **fuera de banda** (red o VLAN de gestión dedicada o puerto de consola), **centralizada**, **distribuida** o **jerárquica**.

### 4.3. Protocolos de gestión

- **SNMP** (*Simple Network Management Protocol*), sobre UDP en los puertos **161** (consultas) y **162** (avisos):
  - Operaciones **Get**, **GetNext**, **GetBulk** y **Set**, y notificaciones asíncronas **Trap** e **Inform**.
  - **SNMPv1** y **v2c**: autenticación débil mediante **comunidades** en texto claro.
  - **SNMPv3**: modelo de seguridad basado en usuarios con **autenticación** y **cifrado**; es la versión recomendada.
- **RMON** (*Remote Monitoring*): sondas que recogen estadísticas del tráfico de un segmento.
- **Syslog** (RFC 5424): envío centralizado de los mensajes de registro con niveles de gravedad del 0 (emergencia) al 7 (depuración).
- **NetFlow**, **IPFIX** y **sFlow**: exportan información de los **flujos** de tráfico (quién habla con quién, cuánto y con qué protocolo).
- **NETCONF** con modelos **YANG**, **RESTCONF** y la **telemetría** en tiempo real (gNMI): gestión programable de la configuración en los equipos modernos.
- **Acceso remoto seguro** para administrar: **SSH**, escritorio remoto (RDP con NLA) y consolas web con HTTPS; nunca Telnet.
- Otros: **LLDP** y CDP para descubrir los vecinos, **ICMP** para el diagnóstico y **WMI** o **WinRM** para gestionar equipos Windows.

## 5. Herramientas de gestión

### 5.1. Monitorización y alertas

- Plataformas de **monitorización**: **Zabbix**, **Nagios** y **Icinga**, **PRTG**, **LibreNMS** y **Prometheus** con **Grafana** para los paneles.
- Supervisan la **disponibilidad** de los equipos y servicios, el uso de **CPU**, **memoria**, **disco** y **ancho de banda**, la temperatura y el estado de los SAI.
- **Umbrales** y **alertas** por correo o mensajería, con escalado.
- **Paneles** y **mapas** de la red, e **informes** de disponibilidad y tendencias para planificar la capacidad.

### 5.2. Análisis del tráfico y diagnóstico

- **Analizadores de protocolos**: **Wireshark** y **tcpdump**, mediante **puertos espejo** (SPAN) o *taps* de red.
- **Herramientas de diagnóstico**: ping, traceroute o tracert, **mtr**, nslookup y dig, arp, ip o ipconfig, ss o netstat, iperf3 y **nmap** (en la red propia y con autorización).
- **Analizadores de flujos** (ntopng, recolectores NetFlow) y **analizadores wifi**.
- **Método de diagnóstico** por capas del modelo OSI, de abajo arriba (cable, enlace, IP, servicio) o de arriba abajo, y por **divide y vencerás**.

```python
# Comprobación rápida de la disponibilidad de los servicios de la aplicación de notas
import socket
servicios = {"web notas": ("10.10.20.10", 443), "base de datos": ("10.10.20.11", 5432)}
for nombre, (host, puerto) in servicios.items():
    with socket.socket() as s:
        s.settimeout(2)
        estado = "OK" if s.connect_ex((host, puerto)) == 0 else "CAÍDO"
    print(f"{nombre}: {estado}")
```

### 5.3. Inventario, documentación y automatización

- **Inventario** y **gestión de activos**: **GLPI**, OCS Inventory, **NetBox** como fuente de verdad de la red.
- **Gestión de incidencias**: GLPI, osTicket o la plataforma de soporte de la Conselleria.
- **Copias y control de versiones de las configuraciones** de la electrónica (Oxidized, RANCID, Git).
- **Automatización** con **Ansible**, **PowerShell** y *scripts* de **Bash** y **Python** (Netmiko, NAPALM), y gestión centralizada de la wifi con su controladora.
- **Documentación** viva: esquemas de la red, procedimientos, wiki interna y **base de conocimiento** de incidencias resueltas.

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0226 Seguridad Informática y 0224 Sistemas Operativos en Red de SMR, y 0370 Planificación y Administración de Redes y 0374 Administración de Sistemas Operativos de ASIR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado administra la infraestructura que sostiene la aplicación: crea las cuentas y los grupos del profesorado y del alumnado en un dominio Samba, comparte carpetas con los permisos adecuados, configura SNMPv3 en los conmutadores y monitoriza con Zabbix y Grafana los servidores de la aplicación con sus alertas, analiza con Wireshark el tráfico de una consulta, programa copias de seguridad con la regla 3-2-1 y practica una restauración, y registra en GLPI las incidencias que se provocan en clase. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: guías paso a paso, máquinas virtuales preparadas y ampliación con la automatización de altas mediante Ansible o Python.

## 7. Conclusión

Como hemos visto, la explotación mantiene en marcha los servicios de la red con procedimientos y marcos como ITIL e ISO/IEC 20000; la administración gestiona los usuarios y el directorio, los recursos compartidos y sus permisos, el despliegue y la actualización de los equipos, las copias de seguridad y la seguridad diaria; las facilidades de gestión se organizan con el modelo FCAPS y la arquitectura de gestores, agentes y MIB, con protocolos como SNMPv3, syslog, NetFlow o NETCONF; y todo se apoya en herramientas de monitorización, análisis del tráfico, inventario y automatización. Este tema no puede entenderse de forma aislada: continúa el diseño y la instalación de la red del tema 70, se apoya en las redes locales y el software de sistemas en red (temas 67 y 68), en la seguridad del tema 72 y en la evaluación de prestaciones del tema 73, y es lo que garantiza que la nota de la alumna esté disponible cada día y a salvo cada noche. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Sistemas Operativos en Red y Seguridad Informática de SMR y en Planificación y Administración de Redes de ASIR, porque la administración de sistemas y el soporte técnico son de los puestos con más ofertas de empleo para estas titulaciones. Como reflexión personal, cuando el alumnado vive en clase una caída provocada y la resuelve con su monitorización y sus copias aprende que el buen trabajo de administración casi nunca se ve, porque consiste en que nada falle.

## 8. Bibliografía, webgrafía y normativa

- Limoncelli, T. A.; Hogan, C. J.; Chalup, S. R. *The Practice of System and Network Administration*. Addison-Wesley.
- Stallings, W. *SNMP, SNMPv2, SNMPv3 and RMON 1 and 2*. Addison-Wesley.
- Kurose, J. F.; Ross, K. W. *Redes de computadoras: un enfoque descendente*. Pearson.
- AXELOS, *ITIL 4 Foundation*; ISO/IEC 20000-1 e ISO/IEC 27001.
- ISO/IEC 7498-4 y UIT-T M.3400 (FCAPS); RFC 3411 a 3418 (SNMPv3), RFC 5424 (syslog), RFC 7011 (IPFIX), RFC 6241 (NETCONF).
- Documentación de Zabbix, Samba y Wireshark; Portal de LliureX (Conselleria de Educación).
- Real Decreto 311/2022, Esquema Nacional de Seguridad; Reglamento (UE) 2016/679 (RGPD) y Ley Orgánica 3/2018 (LOPDGDD).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; la vida del sistema es su explotación · E: la profesora inicia sesión, el conmutador no se satura, una alerta avisa si el servidor cae, la copia de la noche incluye el 8 · S: E-A-G-H.
2. **Explotación**: operación, atención, incidencias, mantenimiento, capacidad, copias, seguridad, documentación · ITIL 4 (34 prácticas: incidentes, problemas y causa raíz, cambios, configuración y CMDB, peticiones, SLA) · ISO/IEC 20000-1, 27001 · coordinación TIC e ITACA · procedimientos, cron, ventanas de mantenimiento, prioridad = impacto × urgencia, escalado, informes.
3. **Administración**: mínimo privilegio, LDAP, Active Directory, Samba, Kerberos, unidades organizativas y GPO, contraseñas y MFA, ciclo de vida de las cuentas · SMB y NFS, permisos de recurso y de ficheros (el más restrictivo), impresión · clonación, PXE, actualizaciones con piloto, Ansible, GLPI, MDM, LliureX · copias completa, incremental, diferencial; 3-2-1(-1-0); RPO y RTO; probar restauraciones · parches, EDR, logs con NTP, SIEM, ENS y RGPD (72 h).
4. **Gestión**: FCAPS: fallos, configuración, contabilidad, prestaciones, seguridad («Faltan Cinco Aulas Por Securizar») · gestor, agentes, MIB, OID, SMI; en banda y fuera de banda · SNMP UDP 161/162, Get, GetNext, GetBulk, Set, Trap, Inform; v1/v2c comunidades, v3 autenticación y cifrado · RMON, syslog 0–7, NetFlow/IPFIX/sFlow, NETCONF/YANG, RESTCONF, telemetría · SSH, RDP, nunca Telnet · LLDP, ICMP, WinRM.
5. **Herramientas**: Zabbix, Nagios, Icinga, PRTG, LibreNMS, Prometheus + Grafana; umbrales y alertas · Wireshark, tcpdump, SPAN; ping, traceroute, mtr, dig, ss, iperf3, nmap; diagnóstico por capas · GLPI, NetBox, osTicket, Oxidized y Git, Ansible, PowerShell, Python, wiki y base de conocimiento.
6. **Aplicación en el aula**: 0224, 0226, 0370, 0374 · dominio Samba, carpetas y permisos, SNMPv3 + Zabbix/Grafana, Wireshark, copias 3-2-1 y restauración, incidencias en GLPI · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: explotación, administración, FCAPS y protocolos, herramientas · I: 70 → 67/68 → 72 → 73 · N: administración y soporte, muchas ofertas + reflexión: el buen trabajo no se ve porque nada falla.
