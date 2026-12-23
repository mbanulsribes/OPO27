# Tema 63. Funciones y servicios del nivel físico. Tipos y medios de transmisión. Adaptación al medio de transmisión. Limitaciones a la transmisión. Estándares

**Parada 6 · Pasillos y cableado** · Sigla del índice: **B-F-T-M-A-L-E** («Bits Fluyen Tranquilos Mientras Ahorramos Luz y Energía»): Bases, Funciones, Tipos, Medios, Adaptación, Limitaciones, Estándares.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-63.pdf)

## Índice

- 1\. Introducción
- 2\. Capa física: bases teóricas
    - 2.1. Señales y su análisis
    - 2.2. Ancho de banda y capacidad del canal
- 3\. Funciones y servicios del nivel físico
- 4\. Tipos de transmisión
    - 4.1. Según su naturaleza
    - 4.2. Según su sincronización
    - 4.3. Según su dirección
    - 4.4. Según el número de señales simultáneas
- 5\. Medios de transmisión
    - 5.1. Medios guiados
        - 5.1.1. Cable de par trenzado
        - 5.1.2. Cable coaxial
        - 5.1.3. Fibra óptica
    - 5.2. Medios no guiados
        - 5.2.1. Ondas de radio
        - 5.2.2. Microondas terrestres y por satélite
        - 5.2.3. Infrarrojos y luz visible
- 6\. Adaptación al medio de transmisión
    - 6.1. Técnicas de codificación
    - 6.2. Técnicas de modulación
    - 6.3. Multiplexación
- 7\. Limitaciones en la transmisión
- 8\. Estándares
- 9\. Aplicación en el aula
- 10\. Conclusión
- 11\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Por mucho que avancen las aplicaciones, al final todo dato viaja como una señal física: impulsos eléctricos en un cable, luz en una fibra o una onda de radio. El nivel físico es el cimiento de cualquier red, y de él dependen la velocidad, el alcance y la fiabilidad de la comunicación.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En los pasillos y el cableado, los bits del 8 salen del servidor como señales eléctricas por un cable de par trenzado de categoría 6, recorren la fibra óptica entre edificios y llegan al móvil de la familia como ondas de radio moduladas.

Para ello, el tema se estructura en los siguientes apartados: las bases teóricas de la capa física; sus funciones y servicios; los tipos de transmisión; los medios de transmisión; la adaptación al medio; las limitaciones de la transmisión; los estándares; y, por último, su aplicación en el aula.

## 2. Capa física: bases teóricas

### 2.1. Señales y su análisis

- Una **señal** es la representación física de los datos que varía en el tiempo. Puede ser **analógica** (continua) o **digital** (valores discretos).
- Una señal periódica se caracteriza por su **amplitud** (voltios), **frecuencia** (hercios; inversa del periodo) y **fase**.
- Según el **análisis de Fourier**, toda señal periódica se descompone en una suma de senoides de distintas frecuencias (armónicos). Su **espectro** es el rango de frecuencias que contiene.

### 2.2. Ancho de banda y capacidad del canal

- **Ancho de banda** de un canal: rango de frecuencias que deja pasar sin atenuación apreciable (Hz).
- **Velocidad de transmisión**: bits por segundo. **Velocidad de modulación**: cambios de señal por segundo (baudios). Si cada símbolo transporta *n* bits, Vt = Vm · n.
- **Teorema de Nyquist** (canal sin ruido): C = 2B · log₂ M, con *M* niveles de señal.
- **Teorema de Shannon-Hartley** (canal con ruido): C = B · log₂(1 + S/N). Por ejemplo, un canal de 3.000 Hz con una relación señal/ruido de 30 dB (S/N = 1.000) tiene una capacidad máxima de unos 30 kbit/s.

## 3. Funciones y servicios del nivel físico

El nivel físico transmite una secuencia de **bits** por un medio, sin interpretarlos. Sus funciones son:

- Definir las **características mecánicas** (conectores, como RJ-45 o LC), **eléctricas** u ópticas (niveles de tensión, potencia), **funcionales** (función de cada pin) y **de procedimiento** (secuencia de acciones).
- **Codificar** o **modular** los bits en señales adaptadas al medio.
- **Sincronizar** emisor y receptor a nivel de bit.
- **Activar, mantener y desactivar** la conexión física.
- Gestionar el **modo de transmisión** y la **multiplexación**.

Su servicio al nivel de enlace es transmitir y recibir bits, sin garantizar que lleguen sin errores (eso corresponde al tema 64). Equipos de este nivel: repetidores, concentradores (*hubs*), módems, transceptores y conversores de medio.

## 4. Tipos de transmisión

### 4.1. Según su naturaleza

- **Analógica**: señales continuas; necesita amplificadores, que también amplifican el ruido.
- **Digital**: señales discretas; usa repetidores que regeneran la señal, por lo que es más inmune al ruido.

### 4.2. Según su sincronización

- **Asíncrona**: cada carácter lleva bits de inicio y de parada; sencilla, con poca eficiencia (puerto serie RS-232).
- **Síncrona**: emisor y receptor comparten reloj (por una línea aparte o incluido en la señal); transmite bloques largos con más eficiencia (Ethernet).

### 4.3. Según su dirección

- **Símplex**: en un solo sentido (radio, televisión).
- **Semidúplex** (*half-duplex*): en los dos sentidos, pero no a la vez (walkie-talkie, Wi-Fi en un canal).
- **Dúplex** (*full-duplex*): en los dos sentidos a la vez (Ethernet conmutada, telefonía).

### 4.4. Según el número de señales simultáneas

- **Serie**: un bit tras otro por un solo canal; la habitual en redes (USB, Ethernet).
- **Paralelo**: varios bits a la vez por varias líneas; solo en distancias muy cortas por los problemas de desfase.
- **Banda base** (la señal ocupa todo el medio) frente a **banda ancha** (varias señales en distintas frecuencias).

## 5. Medios de transmisión

### 5.1. Medios guiados

#### 5.1.1. Cable de par trenzado

Pares de hilos de cobre trenzados para reducir las interferencias electromagnéticas y la diafonía. Tipos según el apantallamiento: **UTP** (sin apantallar), **FTP** y **STP**, con la nomenclatura ISO U/UTP, F/UTP o S/FTP. **Categorías** principales:

| Categoría | Frecuencia | Uso típico |
| --- | --- | --- |
| 5e | 100 MHz | 1 Gbit/s (1000BASE-T) |
| 6 | 250 MHz | 1 Gbit/s; 10 Gbit/s hasta 55 m |
| 6A | 500 MHz | 10 Gbit/s hasta 100 m |
| 8 | 2.000 MHz | 25 o 40 Gbit/s hasta 30 m, en centros de datos |

Conector **RJ-45**, cableado según **T568A** o **T568B**, y longitud máxima de 100 m por enlace. Permite alimentar dispositivos con **PoE** (IEEE 802.3af/at/bt).

#### 5.1.2. Cable coaxial

Conductor central rodeado de un aislante, una malla y una cubierta. Buena protección frente a interferencias; hoy se usa sobre todo en televisión y en las redes de cable (HFC, DOCSIS).

#### 5.1.3. Fibra óptica

Transmite **luz** por un núcleo de vidrio o plástico rodeado de un revestimiento con menor índice de refracción, de forma que la luz avanza por **reflexión total interna**.

- **Monomodo** (SMF): núcleo de unos 9 µm, láser, grandes distancias (decenas de kilómetros).
- **Multimodo** (MMF): núcleo de 50 o 62,5 µm, LED o láser VCSEL, distancias cortas (categorías OM3, OM4, OM5).
- **Ventajas**: enorme ancho de banda, poca atenuación, inmunidad a las interferencias electromagnéticas, seguridad y ligereza. **Inconvenientes**: instalación y empalmes más delicados.
- Conectores LC, SC y ST. Es la base de las troncales, de los enlaces entre edificios y del **FTTH**.

### 5.2. Medios no guiados

La señal viaja por el aire mediante ondas electromagnéticas emitidas por **antenas**, que pueden ser **omnidireccionales** o **direccionales**. El espectro radioeléctrico es un bien público regulado.

#### 5.2.1. Ondas de radio

De 3 kHz a 1 GHz aproximadamente; omnidireccionales y capaces de atravesar obstáculos. Usos: radio, televisión, redes móviles en bandas bajas. **Wi-Fi** usa las bandas sin licencia de 2,4, 5 y 6 GHz.

#### 5.2.2. Microondas terrestres y por satélite

- **Terrestres**: de 1 a 40 GHz, haces muy direccionales con **visión directa** entre antenas parabólicas; radioenlaces entre edificios y de operadores.
- **Por satélite**: el satélite actúa como repetidor. Los **geoestacionarios** (36.000 km) tienen gran retardo; las constelaciones de **órbita baja** (LEO) reducen mucho la latencia.

#### 5.2.3. Infrarrojos y luz visible

Corto alcance y visión directa; no atraviesan paredes. Usos: mandos a distancia y comunicaciones ópticas como **Li-Fi**, que transmite datos con iluminación LED.

## 6. Adaptación al medio de transmisión

### 6.1. Técnicas de codificación

Convierten datos digitales en señales digitales, buscando sincronización, ausencia de componente continua y detección de errores:

- **NRZ** (sin retorno a cero) y **NRZI**: sencillas, pero pierden la sincronización con secuencias largas de ceros o unos.
- **Manchester** (Ethernet de 10 Mbit/s) y **Manchester diferencial**: una transición en cada bit, lo que facilita la sincronización a costa de doblar la velocidad de modulación.
- **Codificación de bloques**: 4B/5B, 8B/10B y 64B/66B, que añaden bits para asegurar transiciones.
- **Multinivel**: PAM-5 (1000BASE-T) y PAM-4, varios bits por símbolo.

### 6.2. Técnicas de modulación

Convierten datos digitales en señales analógicas modificando una portadora:

- **ASK**: modulación por desplazamiento de amplitud.
- **FSK**: de frecuencia.
- **PSK**: de fase (BPSK, QPSK).
- **QAM**: amplitud y fase combinadas (16-QAM, 256-QAM, 1024-QAM en Wi-Fi 6 y 4096-QAM en Wi-Fi 7), que transporta muchos bits por símbolo.
- **OFDM**: reparte los datos entre muchas subportadoras ortogonales; la usan Wi-Fi, 4G y 5G.

Para datos analógicos en señal digital se usa **PCM** (muestreo, cuantificación y codificación, tema 1).

### 6.3. Multiplexación

Permite compartir un medio entre varias comunicaciones:

- **FDM**: por división de frecuencia (radio, ADSL).
- **TDM**: por división de tiempo, síncrona o estadística.
- **WDM** y **DWDM**: por longitud de onda en la fibra óptica.
- **CDM** (CDMA): por códigos.

## 7. Limitaciones en la transmisión

- **Atenuación**: pérdida de potencia con la distancia, medida en decibelios (dB). Se compensa con repetidores o amplificadores, y obliga a limitar la longitud del cable.
- **Distorsión de retardo**: las distintas frecuencias llegan en momentos distintos y los bits se solapan (interferencia entre símbolos).
- **Ruido**: térmico (inevitable), de intermodulación, **diafonía** (*crosstalk*, interferencia entre pares cercanos, NEXT y FEXT) e impulsivo (picos de motores o tormentas).
- **Interferencias** en los medios inalámbricos, desvanecimiento y trayectos múltiples.
- **Dispersión** en la fibra óptica (modal y cromática).
- **Latencia**: tiempo que tarda la señal en propagarse.

Todo ello se resume en la **relación señal/ruido** y en la **tasa de error de bit** (BER), y limita la capacidad máxima según Shannon.

## 8. Estándares

- **Cableado estructurado**: ISO/IEC 11801, TIA/EIA-568 y, en Europa, EN 50173; y la normativa española de **infraestructuras comunes de telecomunicaciones** (ICT) en edificios.
- **Ethernet** (IEEE 802.3): 10BASE-T, 100BASE-TX, 1000BASE-T, 10GBASE-T, y variantes de fibra como 1000BASE-SX o 10GBASE-LR (tema 67).
- **Wi-Fi** (IEEE 802.11): 802.11n (Wi-Fi 4), 802.11ac (Wi-Fi 5), 802.11ax (Wi-Fi 6 y 6E) y 802.11be (Wi-Fi 7).
- **Redes personales y de sensores**: Bluetooth (IEEE 802.15.1), Zigbee (IEEE 802.15.4).
- **Fibra**: recomendaciones de la UIT-T, como G.652 (monomodo) y G.984 (GPON para FTTH).
- **Telefonía móvil**: normas 3GPP para 4G LTE y 5G NR.
- **Interfaces serie**: RS-232 y USB.

## 9. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0225 Redes Locales y 0221 Montaje y Mantenimiento de Equipos de SMR, 0370 Planificación y Administración de Redes de ASIR y 0483 Sistemas Informáticos de DAM y DAW. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado cablea el punto de red del servidor que la aloja: elige el medio y la categoría adecuados, crimpa latiguillos según T568B, los certifica con un comprobador, compara la velocidad real con cable y por Wi-Fi y analiza el espectro Wi-Fi del aula para elegir el canal con menos interferencias. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: fichas visuales del código de colores, trabajo en parejas y ampliación con la fusión de fibra óptica.

## 10. Conclusión

Como hemos visto, el nivel físico transmite bits como señales adaptadas a medios guiados, como el par trenzado y la fibra, o no guiados, como la radio y las microondas, con distintos tipos de transmisión, técnicas de codificación, modulación y multiplexación, y con unas limitaciones de atenuación, ruido y distorsión que fijan la capacidad del canal y que los estándares ayudan a controlar. Este tema no puede entenderse de forma aislada: es el primer nivel de la arquitectura (tema 62), sobre el que el nivel de enlace forma las tramas (tema 64) y se construye la red local (tema 67), y se apoya en la representación binaria y los fundamentos de la comunicación (tema 1) para que los bits de la nota de la alumna lleguen al móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de redes de SMR, ASIR y DAM y DAW, porque muchas incidencias de red son, en realidad, un cable mal crimpado o una interferencia. Como reflexión personal, este tema permite trabajar con las manos, crimpando y certificando cables, y esa parte práctica motiva especialmente al alumnado que aprende mejor haciendo.

## 11. Bibliografía, webgrafía y normativa

- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Tanenbaum, A. S.; Wetherall, D. J. *Redes de computadoras*. Pearson.
- Forouzan, B. A. *Transmisión de datos y redes de comunicaciones*. McGraw-Hill.
- Shannon, C. E. (1948). «A Mathematical Theory of Communication». *Bell System Technical Journal*.
- ISO/IEC 11801, TIA/EIA-568, EN 50173; IEEE 802.3 y 802.11; UIT-T G.652 y G.984.
- Real Decreto 346/2011, Reglamento regulador de las infraestructuras comunes de telecomunicaciones; Ley 11/2022, General de Telecomunicaciones.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; todo viaja como señal física · E: el 8 sale por par trenzado cat 6, cruza la fibra y llega por radio · S: B-F-T-M-A-L-E.
2. **Bases teóricas**: señal analógica/digital, amplitud, frecuencia, fase, Fourier, espectro · ancho de banda, bit/s y baudios · Nyquist C = 2B·log₂M · Shannon C = B·log₂(1 + S/N).
3. **Funciones**: transmitir bits sin interpretarlos · características mecánicas, eléctricas, funcionales, de procedimiento · codificar, sincronizar, activar · repetidores, hubs, módems.
4. **Tipos**: analógica/digital · asíncrona/síncrona · símplex, semidúplex, dúplex · serie/paralelo · banda base/banda ancha.
5. **Medios**: par trenzado UTP/FTP/STP, cat 5e, 6, 6A, 8, RJ-45, T568A/B, 100 m, PoE · coaxial · fibra: reflexión total, monomodo (9 µm, láser, km) y multimodo (50/62,5 µm, OM3–OM5), LC/SC, FTTH · radio, Wi-Fi 2,4/5/6 GHz · microondas terrestres y satélite (GEO, LEO) · infrarrojos, Li-Fi.
6. **Adaptación**: NRZ, Manchester, 4B/5B, 8B/10B, PAM · ASK, FSK, PSK, QAM, OFDM · PCM · FDM, TDM, WDM, CDM.
7. **Limitaciones**: atenuación (dB), distorsión, ruido térmico, diafonía (NEXT, FEXT), impulsivo, interferencias, dispersión, latencia · S/N y BER.
8. **Estándares**: ISO/IEC 11801, TIA-568, EN 50173, ICT · IEEE 802.3 y 802.11 (Wi-Fi 4 a 7) · Bluetooth, Zigbee · UIT-T G.652, GPON · 3GPP.
9. **Aplicación en el aula**: 0225, 0221, 0370, 0483 · cablear el punto de red del servidor: crimpar, certificar, comparar cable y Wi-Fi, espectro · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
10. **FIN** · F: bits, medios, adaptación, limitaciones, estándares · I: 62 → 64 → 67, tema 1 · N: muchas incidencias son un cable + reflexión: aprender con las manos.
