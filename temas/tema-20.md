# Tema 20. Explotación y administración de sistemas operativos monousuario y multiusuario

**Parada 2 · Sala de servidores** · Sigla del índice: **I-U-A-S-M** («Instalo, Usuarios, Almacenamiento, Seguridad, Mantenimiento»).

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-20.pdf)

## Índice

- 1\. Introducción
- 2\. Explotación y administración de sistemas operativos
    - 2.1. Conceptos y funciones de la administración
    - 2.2. Sistemas monousuario y multiusuario
    - 2.3. Herramientas de administración
- 3\. Instalación y configuración
    - 3.1. Planificación de la instalación
    - 3.2. Proceso de arranque e instalación
    - 3.3. Configuración, software y actualizaciones
- 4\. Gestión de usuarios y del almacenamiento
    - 4.1. Usuarios, grupos y perfiles
    - 4.2. Permisos y control de acceso
    - 4.3. Discos, particiones y sistemas de ficheros
- 5\. Seguridad y mantenimiento
    - 5.1. Seguridad del sistema
    - 5.2. Copias de seguridad
    - 5.3. Supervisión, registros y rendimiento
    - 5.4. Automatización de tareas
- 6\. Aplicación en el aula
- 7\. Conclusión
- 8\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Un sistema operativo recién instalado no sirve por sí solo: hay que configurarlo, crear las cuentas de quienes lo usan, darles los permisos justos, protegerlo, hacer copias de seguridad y vigilar que funcione. Esa es la tarea de la administración de sistemas, de la que depende que los servicios estén disponibles cada día.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En la sala de servidores, alguien tuvo que instalar el servidor de la aplicación de notas, crear la cuenta de la profesora con permiso para poner notas pero no para borrar el sistema, guardar el 8 en un disco con copia de seguridad diaria y revisar los registros para comprobar que nadie más lo ha cambiado.

Para ello, el tema se estructura en los siguientes apartados: los conceptos de explotación y administración; la instalación y configuración; la gestión de usuarios y del almacenamiento; la seguridad y el mantenimiento; y, por último, su aplicación en el aula.

## 2. Explotación y administración de sistemas operativos

### 2.1. Conceptos y funciones de la administración

- **Explotación**: uso diario del sistema para dar servicio a las personas usuarias.
- **Administración**: conjunto de tareas que mantienen el sistema disponible, seguro y con buen rendimiento.

Funciones de la persona administradora: instalar y actualizar el sistema y las aplicaciones; gestionar cuentas y permisos; gestionar el almacenamiento y los sistemas de ficheros; garantizar la seguridad y las copias; supervisar el rendimiento; automatizar tareas; documentar y atender incidencias. Marcos de buenas prácticas como **ITIL** ordenan estas tareas como servicios.

### 2.2. Sistemas monousuario y multiusuario

| | Monousuario | Multiusuario |
| --- | --- | --- |
| Usuarios a la vez | Uno | Varios, local o remotamente |
| Cuentas y permisos | Sencillos o inexistentes | Imprescindibles: separan los datos de cada persona |
| Ejemplos | MS-DOS; un equipo de escritorio de uso personal | Linux, Windows Server, UNIX |
| Administración | La hace quien lo usa | Persona administradora con cuenta privilegiada |

Los sistemas de escritorio actuales (Windows 11, macOS, Linux) son multiusuario en su diseño, aunque a menudo se usen como monousuario. En red, las cuentas se centralizan con un **servicio de directorio**: **Active Directory** en Windows, **LDAP** (OpenLDAP) o Samba en Linux.

### 2.3. Herramientas de administración

- **Interfaz gráfica**: Panel de control y Configuración, Administración de equipos y Administrador del servidor en Windows; Webmin o Cockpit en Linux.
- **Línea de comandos**: Bash en Linux; **PowerShell** y CMD en Windows. Permite trabajar en remoto y automatizar.
- **Administración remota**: SSH en Linux, Escritorio remoto (RDP) y PowerShell Remoting en Windows.
- **Gestión centralizada**: directivas de grupo (GPO) en Windows; herramientas de configuración como código como **Ansible**.

## 3. Instalación y configuración

### 3.1. Planificación de la instalación

Antes de instalar hay que analizar: requisitos de hardware y compatibilidad; tipo de instalación (limpia, actualización, desatendida o clonación de imágenes); **esquema de particiones**; arranque dual o virtualización; licencias; y la documentación de todo el proceso.

### 3.2. Proceso de arranque e instalación

- **Arranque**: el firmware (**BIOS** o, hoy, **UEFI** con arranque seguro) comprueba el hardware y carga el **gestor de arranque** (GRUB en Linux, Windows Boot Manager), que carga el núcleo; después se inician los servicios (**systemd** en Linux).
- **Tablas de particiones**: **MBR** (hasta cuatro primarias y discos de 2 TB) y **GPT** (asociada a UEFI, discos mayores y muchas particiones).
- **Instalación**: desde un medio de arranque o por red (PXE), con instalaciones desatendidas mediante ficheros de respuestas o despliegue de imágenes (Clonezilla, WDS).

### 3.3. Configuración, software y actualizaciones

- Configuración de la red, el nombre del equipo, la zona horaria y los servicios que arrancan.
- **Gestión de software**: gestores de paquetes en Linux (`apt` en Debian y Ubuntu, `dnf` en Red Hat) y en Windows (`winget`, instaladores MSI).
- **Actualizaciones y parches**: imprescindibles para la seguridad; en organizaciones se centralizan (WSUS, repositorios propios).
- **Controladores** de dispositivos.

## 4. Gestión de usuarios y del almacenamiento

### 4.1. Usuarios, grupos y perfiles

- **Cuentas de usuario**: identificador, contraseña, grupo principal, directorio personal y *shell*. En Linux se guardan en `/etc/passwd` y `/etc/shadow`; se gestionan con `useradd`, `usermod`, `passwd`. En Windows, cuentas locales o de dominio, con `net user` o `New-LocalUser`.
- **Cuenta privilegiada**: `root` en Linux (se recomienda `sudo`) y Administrador en Windows (con Control de cuentas de usuario, UAC).
- **Grupos**: facilitan dar permisos a muchas personas a la vez (`/etc/group`, `groupadd`).
- **Perfiles**: locales, móviles u obligatorios en Windows; directorios `/home` en Linux. **Cuotas de disco** para limitar el espacio.
- **Políticas de contraseñas**: longitud, complejidad, caducidad y bloqueo tras intentos fallidos.

### 4.2. Permisos y control de acceso

- **Linux**: permisos de lectura, escritura y ejecución (**rwx**) para propietario, grupo y otros, en notación simbólica u octal (`chmod 640`), con `chown` y `chgrp`; permisos especiales **SUID**, **SGID** y *sticky bit*; listas de control de acceso (ACL) con `setfacl`.
- **Windows**: permisos **NTFS** (control total, modificar, leer y ejecutar, lectura, escritura) con herencia, y permisos de recurso compartido; en red se aplica el más restrictivo.
- **Principio de mínimo privilegio**: cada cuenta solo con los permisos que necesita.

En el ejemplo: el grupo `profesorado` puede escribir en la carpeta de notas, el grupo `familias` solo puede leer las de sus hijos e hijas a través de la aplicación, y nadie más tiene acceso.

### 4.3. Discos, particiones y sistemas de ficheros

- **Sistemas de ficheros**: NTFS y ReFS (Windows), ext4, XFS y Btrfs (Linux), APFS (macOS), FAT32 y exFAT (memorias USB). Se diferencian en tamaño máximo, permisos, registro de transacciones (*journaling*) e instantáneas.
- **Montaje** en Linux con `mount` y el fichero `/etc/fstab`; letras de unidad o puntos de montaje en Windows.
- **Gestión de volúmenes**: LVM en Linux, Espacios de almacenamiento en Windows.
- **RAID**: 0 (rendimiento), 1 (espejo), 5 y 6 (paridad), 10 (espejo y bandas). RAID no sustituye a las copias de seguridad.
- **Almacenamiento en red**: NAS y SAN.
- Herramientas: `fdisk`, `parted`, `lsblk`, `df`, `du`; Administración de discos y `diskpart` en Windows.

## 5. Seguridad y mantenimiento

### 5.1. Seguridad del sistema

- **Bastionado** (*hardening*): desactivar servicios innecesarios, cambiar configuraciones por defecto y aplicar actualizaciones.
- **Cortafuegos** del sistema (`ufw`, `firewalld`, Firewall de Windows Defender) y **antimalware**.
- **Autenticación robusta**: contraseñas seguras y **doble factor**.
- **Cifrado** de discos (BitLocker, LUKS).
- **Normativa**: el **Esquema Nacional de Seguridad** (RD 311/2022) para el sector público y el RGPD con la LOPDGDD (LO 3/2018) cuando se tratan datos personales, como las notas del alumnado.

### 5.2. Copias de seguridad

- Tipos: **completa**, **incremental** (cambios desde la última copia de cualquier tipo) y **diferencial** (cambios desde la última completa).
- **Regla 3-2-1**: tres copias, en dos soportes distintos y una fuera de la organización (o en la nube).
- Planificar la frecuencia y la retención, y **probar la restauración** periódicamente.
- Herramientas: `rsync`, `tar`, Bacula, Copias de seguridad de Windows Server; también **imágenes** del sistema e **instantáneas** de máquinas virtuales.

### 5.3. Supervisión, registros y rendimiento

- **Procesos y servicios**: `ps`, `top`, `htop`, `systemctl`; Administrador de tareas y Servicios en Windows (temas 16 y 17).
- **Registros** (*logs*): `journalctl` y `/var/log` en Linux; **Visor de eventos** en Windows. Permiten detectar fallos e intrusiones.
- **Rendimiento**: uso de procesador, memoria, disco y red con `vmstat`, `iostat` o el Monitor de rendimiento.
- **Monitorización centralizada**: Nagios, Zabbix, Prometheus y Grafana, con alertas.

### 5.4. Automatización de tareas

- **Programación de tareas**: `cron` y `crontab` (y temporizadores de systemd) en Linux; Programador de tareas en Windows.
- **Guiones** (*scripts*) en Bash, PowerShell o Python para altas masivas de usuarios, copias o informes.
- **Infraestructura como código**: Ansible, Puppet o Terraform.

```bash
# copia diaria de la base de datos de notas a las 2:00
0 2 * * * /usr/local/bin/copia_notas.sh >> /var/log/copia_notas.log 2>&1
```

## 6. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0222 Sistemas Operativos Monopuesto y 0224 Sistemas Operativos en Red de SMR, 0369 Implantación de Sistemas Operativos y 0374 Administración de Sistemas Operativos de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado administra el servidor que la aloja: crea los grupos de profesorado y familias con un guion de altas masivas, asigna los permisos con mínimo privilegio, configura el almacenamiento con RAID 1, programa una copia de seguridad diaria con `cron` y comprueba los registros tras simular un acceso no autorizado. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: fichas de comandos y ampliación con Ansible o con un dominio de Active Directory.

## 7. Conclusión

Como hemos visto, administrar un sistema operativo monousuario o multiusuario es instalarlo y configurarlo, gestionar sus cuentas, permisos y almacenamiento, protegerlo, hacer y probar copias de seguridad, supervisarlo y automatizar las tareas repetitivas. Este tema no puede entenderse de forma aislada: la nota de la alumna llega desde la aplicación programada en el aula (temas 25 a 30) a un servidor cuyo sistema operativo (tema 15) gestiona procesos (tema 16) y memoria (tema 17); la administración garantiza que esté disponible, segura y respaldada, y que el aviso salga por una red bien configurada (temas 61 a 69). Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de sistemas operativos de SMR y ASIR y en Sistemas Informáticos de DAM y DAW, porque la administración de sistemas es una de las salidas profesionales con más demanda. Como reflexión personal, administrar el propio servidor de la clase, con sus cuentas, sus permisos y sus copias, enseña al alumnado la responsabilidad de custodiar datos ajenos, algo tan importante como la técnica.

## 8. Bibliografía, webgrafía y normativa

- Nemeth, E.; Snyder, G.; Hein, T. R.; Whaley, B.; Mackin, D. *UNIX and Linux System Administration Handbook*. Addison-Wesley.
- Silberschatz, A.; Galvin, P. B.; Gagne, G. *Fundamentos de sistemas operativos*. McGraw-Hill.
- Documentación oficial de Ubuntu Server, Red Hat Enterprise Linux y Microsoft Learn (Windows Server y PowerShell).
- Real Decreto 311/2022, por el que se regula el Esquema Nacional de Seguridad.
- Reglamento (UE) 2016/679 (RGPD) y Ley Orgánica 3/2018, de Protección de Datos Personales y garantía de los derechos digitales.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; un SO recién instalado no basta · E: instalar el servidor, cuenta de la profesora con permisos justos, disco con copia, revisar registros · S: I-U-A-S-M.
2. **Explotación y administración**: explotación = uso diario; administración = disponible, seguro, rendimiento · funciones · ITIL · monousuario/multiusuario · Active Directory, LDAP · GUI, Bash, PowerShell, SSH, RDP, GPO, Ansible.
3. **Instalación**: planificar (requisitos, tipo, particiones, licencias) · BIOS/UEFI, GRUB, systemd · MBR/GPT · PXE, desatendida, imágenes · red, paquetes (apt, dnf, winget), parches, drivers.
4. **Usuarios y almacenamiento**: cuentas (`/etc/passwd`, `/etc/shadow`, useradd), root y sudo, UAC, grupos, perfiles, cuotas, políticas de contraseñas · rwx, chmod 640, SUID/SGID/sticky, ACL · NTFS y compartidos · mínimo privilegio · NTFS, ext4, XFS, Btrfs · mount, fstab, LVM, RAID 0/1/5/6/10, NAS/SAN.
5. **Seguridad y mantenimiento**: hardening, cortafuegos, antimalware, doble factor, cifrado, ENS (RD 311/2022), RGPD y LOPDGDD · copias completa, incremental, diferencial, 3-2-1, probar restauración · ps, top, systemctl, journalctl, Visor de eventos, Zabbix, Grafana · cron, scripts, Ansible.
6. **Aplicación en el aula**: 0222, 0224, 0369, 0374, 0483 · administrar el servidor de notas: altas masivas, permisos, RAID 1, cron, registros · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
7. **FIN** · F: instalar, usuarios, almacenamiento, seguridad, mantenimiento · I: 25–30 → 15 → 16 → 17 → 61–69 · N: salida profesional con demanda + reflexión: custodiar datos ajenos.
