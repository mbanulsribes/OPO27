# Tema 1. Representación y comunicación de la información

**Parada 1 · Conserjería** · Sigla del índice: **N-D-E-C** («Nunca Dejes Escapar Conocimiento»): Numeración, Datos, Errores, Comunicación.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-1.pdf)

## Índice

- 1\. Introducción
- 2\. Información, datos y su medida
    - 2.1. Información y datos
    - 2.2. Unidades de medida
- 3\. Sistemas de numeración
    - 3.1. Sistemas posicionales
    - 3.2. Binario, octal y hexadecimal
    - 3.3. Conversiones y aritmética binaria
- 4\. Representación de los datos
    - 4.1. Números enteros
    - 4.2. Números reales
    - 4.3. Caracteres
    - 4.4. Datos multimedia y compresión
- 5\. Detección y corrección de errores
    - 5.1. Paridad y sumas de comprobación
    - 5.2. Códigos de redundancia cíclica
    - 5.3. Código de Hamming
- 6\. Comunicación de la información
    - 6.1. Elementos de un sistema de comunicación
    - 6.2. Transmisión de datos
    - 6.3. Codificación y modulación
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Pero un ordenador no entiende de notas, nombres ni fotografías: solo distingue dos estados, que representamos con ceros y unos. Todo lo que hace un sistema informático empieza por representar la información en binario y por transmitirla sin que se pierda ni se altere por el camino.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. Es la primera parada del viaje, la conserjería, donde todo se traduce: el 8 se convierte en el binario 1000, un 7,5 se guarda en coma flotante, la palabra «Aprobado» se codifica en UTF-8 y, al salir por la red, se añaden bits de control para comprobar que llega intacto.

Para ello, el tema se estructura en los siguientes apartados: la información, los datos y su medida; los sistemas de numeración; la representación de los datos; la detección y corrección de errores; la comunicación de la información; y, por último, su aplicación en el aula.

## 2. Información, datos y su medida

### 2.1. Información y datos

- Un **dato** es la representación de un hecho, sin interpretar (el número 8).
- La **información** es el dato interpretado en un contexto, que reduce la incertidumbre (la alumna ha sacado un 8 en Programación).
- La **informática** es la ciencia que estudia el tratamiento automático de la información.
- Los datos pueden ser **analógicos** (valores continuos, como la voz) o **digitales** (valores discretos). Para tratarlos con un ordenador, los analógicos se **digitalizan** mediante muestreo, cuantificación y codificación.

### 2.2. Unidades de medida

- El **bit** (*binary digit*) es la unidad mínima de información: un 0 o un 1. Shannon definió la cantidad de información de un mensaje como log₂ del número de posibilidades equiprobables.
- **Nibble**: 4 bits. **Byte** (u octeto): 8 bits. **Palabra**: número de bits que el procesador maneja de una vez (32 o 64).
- **Múltiplos**: la norma IEC 80000-13 distingue los prefijos decimales del Sistema Internacional (kilobyte, kB = 1.000 bytes; megabyte, MB; gigabyte, GB; terabyte, TB) de los binarios (kibibyte, KiB = 1.024 bytes; MiB; GiB; TiB). Por eso un disco de 1 TB aparece como unos 931 GiB en el sistema operativo.
- **Velocidad de transmisión**: bits por segundo (bit/s, Mbit/s, Gbit/s); no confundir con bytes por segundo.

## 3. Sistemas de numeración

### 3.1. Sistemas posicionales

En un sistema de numeración **posicional** de base *b*, cada cifra tiene un valor que depende de su posición: N = Σ dᵢ · bⁱ. El decimal es de base 10. Los sistemas no posicionales, como el romano, no sirven para calcular de forma eficiente.

### 3.2. Binario, octal y hexadecimal

| Sistema | Base | Cifras | Uso |
| --- | --- | --- | --- |
| **Binario** | 2 | 0, 1 | Representación interna del ordenador |
| **Octal** | 8 | 0–7 | Permisos de Linux (`chmod 640`) |
| **Decimal** | 10 | 0–9 | Uso humano |
| **Hexadecimal** | 16 | 0–9, A–F | Direcciones de memoria, colores web (`#126278`), direcciones MAC e IPv6 |

El octal y el hexadecimal son formas compactas de escribir binario: cada cifra octal equivale a 3 bits y cada cifra hexadecimal a 4 bits.

### 3.3. Conversiones y aritmética binaria

- **De base *b* a decimal**: suma de cada cifra por la base elevada a su posición. 1000₂ = 1·2³ = 8.
- **De decimal a base *b***: divisiones sucesivas entre la base para la parte entera (los restos, de abajo arriba) y multiplicaciones sucesivas para la parte fraccionaria. 8 = 1000₂; 0,5 = 0,1₂.
- **Entre binario, octal y hexadecimal**: agrupar de 3 en 3 o de 4 en 4 bits. 1111 0101₂ = F5₁₆.
- **Aritmética binaria**: suma (1 + 1 = 10, con acarreo), resta, multiplicación y división; y operaciones lógicas AND, OR, NOT y XOR, base del álgebra de Boole y de los circuitos digitales.

## 4. Representación de los datos

### 4.1. Números enteros

| Método | Idea | Rango con n bits | Observaciones |
| --- | --- | --- | --- |
| **Sin signo** | Binario natural | 0 a 2ⁿ − 1 | Solo positivos |
| **Signo-magnitud** | Primer bit = signo | −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹ − 1 | Dos ceros; suma compleja |
| **Complemento a uno** | Negativo = invertir los bits | Igual que signo-magnitud | Dos ceros |
| **Complemento a dos** | Negativo = complemento a uno + 1 | −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1 | Un solo cero; la resta es una suma. **El más usado** |
| **Exceso a 2ⁿ⁻¹** | Se suma un sesgo | −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1 | Exponente de IEEE 754 |
| **BCD** | Cada cifra decimal en 4 bits | — | Calculadoras, aplicaciones financieras |

Con 8 bits en complemento a dos: 8 = 0000 1000 y −8 = 1111 1000. Si una operación se sale del rango se produce **desbordamiento** (*overflow*). En Java, un `byte` va de −128 a 127 y un `int` (32 bits) de −2.147.483.648 a 2.147.483.647.

### 4.2. Números reales

- **Coma fija**: número fijo de bits para la parte entera y la fraccionaria. Sencilla, pero con poco rango.
- **Coma flotante**: N = (−1)ˢ · M · 2ᴱ, con signo, mantisa y exponente. La norma **IEEE 754** define la precisión **simple** (32 bits: 1 de signo, 8 de exponente en exceso a 127 y 23 de mantisa normalizada con bit implícito) y **doble** (64 bits: 1, 11 y 52). Define también valores especiales: ±0, ±infinito y NaN (*not a number*).
- Muchos decimales no tienen representación exacta en binario: en Java o Python, 0,1 + 0,2 da 0,30000000000000004. Por eso las cantidades de dinero se guardan con tipos decimales exactos (`BigDecimal` en Java, `Decimal` en Python).

En el ejemplo: un 7,5 se representa exactamente en IEEE 754 porque es 111,1₂, pero una media de 7,1 no.

### 4.3. Caracteres

| Código | Bits | Caracteres | Observaciones |
| --- | --- | --- | --- |
| **ASCII** | 7 | 128 | Inglés; base de los demás |
| **ASCII extendido / ISO 8859-1** (Latin-1) | 8 | 256 | Añade ñ y vocales con tilde; varias páginas de códigos incompatibles |
| **EBCDIC** | 8 | 256 | Grandes sistemas de IBM |
| **Unicode** | Hasta 21 | Más de 150.000 | Un número (punto de código) para cada carácter de todos los sistemas de escritura y los emojis |

Unicode se almacena con distintas **codificaciones**: **UTF-8** (de 1 a 4 bytes, compatible con ASCII y dominante en la web), UTF-16 (usada internamente por Java y Windows) y UTF-32. Cuando se mezclan codificaciones aparecen caracteres extraños, como «Ã±» en lugar de «ñ».

### 4.4. Datos multimedia y compresión

- **Imagen**: **mapa de bits** (píxeles con resolución y profundidad de color, como 24 bits RGB) o **vectorial** (figuras geométricas, como SVG).
- **Sonido**: digitalización por muestreo (teorema de **Nyquist-Shannon**: frecuencia de muestreo al menos el doble de la máxima de la señal; 44,1 kHz en el CD) y cuantificación (16 bits).
- **Vídeo**: secuencia de imágenes con sonido, codificada con códecs como H.264 o AV1.
- **Compresión**: **sin pérdida** (se recupera el original: ZIP, PNG, FLAC; algoritmos de Huffman o LZ77) y **con pérdida** (descarta lo que menos se percibe: JPEG, MP3, MP4).

## 5. Detección y corrección de errores

En el almacenamiento y la transmisión pueden cambiar bits por ruido o interferencias. Para detectarlo se añaden **bits redundantes**.

### 5.1. Paridad y sumas de comprobación

- **Bit de paridad**: se añade un bit para que el número de unos sea par (o impar). Detecta errores en un número impar de bits, pero no los corrige. La **paridad bidimensional** (por filas y columnas) puede corregir un error simple.
- **Sumas de comprobación** (*checksum*): se suman los datos y se envía el resultado; las usan las cabeceras IP y TCP.

### 5.2. Códigos de redundancia cíclica

El **CRC** trata los bits como un polinomio, lo divide entre un **polinomio generador** acordado y envía el resto junto a los datos. Quien recibe repite la división: si el resto no es cero, ha habido un error. Detecta muy bien las ráfagas de errores y lo usan Ethernet (CRC-32), Wi-Fi y los formatos ZIP y PNG.

### 5.3. Código de Hamming

El **código de Hamming** (1950) añade varios bits de paridad en las posiciones que son potencias de dos, de forma que cada uno controla un grupo distinto de bits. Al recibir, el **síndrome** indica la posición exacta del bit erróneo, así que **detecta y corrige** errores de un bit. Con la distancia de Hamming se mide la capacidad de un código: para corregir *t* errores hace falta una distancia mínima de 2*t* + 1. Se usa en la memoria **ECC** de los servidores; en comunicaciones se emplean códigos más potentes, como Reed-Solomon o LDPC.

## 6. Comunicación de la información

### 6.1. Elementos de un sistema de comunicación

Según el modelo de **Shannon y Weaver** (1949), un sistema de comunicación tiene:

- **Emisor** (o fuente) y **receptor** (o destino).
- **Mensaje**: la información que se transmite.
- **Canal** o **medio**: el camino físico (cable, fibra, aire).
- **Codificador** y **decodificador**: adaptan el mensaje al canal.
- **Ruido**: perturbaciones que alteran la señal.
- **Protocolo**: reglas que emisor y receptor comparten, organizadas en niveles en los modelos **OSI** y **TCP/IP** (temas 61 a 66).

### 6.2. Transmisión de datos

- **Señal analógica o digital**, caracterizada por su amplitud, frecuencia y fase.
- **Ancho de banda** (en hercios), **velocidad de transmisión** (bit/s) y **velocidad de modulación** (baudios). El **teorema de Shannon-Hartley** fija la capacidad máxima de un canal con ruido: C = B · log₂(1 + S/N).
- **Perturbaciones**: atenuación, distorsión, ruido e interferencias.
- **Modos**: **símplex** (en un sentido), **semidúplex** (en ambos, alternativamente) y **dúplex** (en ambos a la vez); transmisión en **serie** o en **paralelo**; **síncrona** o **asíncrona**.
- **Medios**: guiados (par trenzado, coaxial, fibra óptica) y no guiados (radio, microondas, satélite, Wi-Fi, 5G), que se estudian en los temas de redes.
- **Multiplexación**: por división de frecuencia (FDM), de tiempo (TDM) o de longitud de onda (WDM, en fibra).

### 6.3. Codificación y modulación

- **Codificación digital** (datos digitales en señal digital): NRZ, Manchester (Ethernet clásica), 4B/5B.
- **Modulación** (datos digitales en señal analógica): por amplitud (ASK), frecuencia (FSK), fase (PSK) y combinada (**QAM**, usada en Wi-Fi, 4G y 5G).
- **Digitalización** (datos analógicos en señal digital): modulación por impulsos codificados (PCM), con muestreo, cuantificación y codificación.

En el ejemplo: el aviso con el 8 sale del servidor como señal eléctrica Manchester o PAM por el cable de la red del instituto, viaja por fibra con luz y llega al móvil de la familia por radio modulada en QAM.

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0483 Sistemas Informáticos de DAM y DAW, 0221 Montaje y Mantenimiento de Equipos y 0225 Redes Locales de SMR y 0370 Planificación y Administración de Redes de ASIR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado sigue el viaje binario de una nota: la convierte entre bases, representa una nota negativa en complemento a dos y una media en IEEE 754, comprueba con un programa en Python por qué 0,1 + 0,2 no da 0,3, detecta en un fichero de notas los caracteres estropeados por una mala codificación y calcula el código de Hamming de un dato para corregir un error simulado. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: tablas de conversión y calculadora de programador para quien lo necesite, y ampliación con el cálculo de un CRC.

## 8. Conclusión

Como hemos visto, toda la información se representa en binario: los números enteros en complemento a dos, los reales en coma flotante IEEE 754, los caracteres en Unicode y los datos multimedia digitalizados y comprimidos; al transmitirse por un canal con ruido se protege con códigos de detección y corrección de errores. Este tema no puede entenderse de forma aislada: es la primera parada del viaje de la nota de la alumna, porque la representación binaria es la base de los tipos de datos (tema 11) y de los lenguajes (tema 24), de cómo el sistema operativo guarda y gestiona la información (temas 15 a 17) y de la transmisión por la red (temas 61 a 66) hasta el móvil de su familia. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en los módulos de Sistemas Informáticos, Montaje y Mantenimiento de Equipos y redes, porque entender qué hay debajo de cada dato es lo que permite diagnosticar errores que de otra forma parecen inexplicables. Como reflexión personal, temas como este se valoran más cuando el alumnado descubre en un caso real, como una media mal redondeada o una «ñ» estropeada, que la teoría explica problemas que encontrará en su trabajo.

## 9. Bibliografía, webgrafía y normativa

- Prieto Espinosa, A.; Lloris Ruiz, A.; Torres Cantero, J. C. *Introducción a la informática*. McGraw-Hill.
- Tanenbaum, A. S.; Austin, T. *Organización de computadoras: un enfoque estructurado*. Pearson.
- Stallings, W. *Comunicaciones y redes de computadores*. Pearson.
- Shannon, C. E. (1948). «A Mathematical Theory of Communication». *Bell System Technical Journal*.
- Hamming, R. W. (1950). «Error Detecting and Error Correcting Codes». *Bell System Technical Journal*.
- IEEE 754-2019, *Standard for Floating-Point Arithmetic*; The Unicode Standard (unicode.org); IEC 80000-13.
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 1629/2009 (ASIR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el ordenador solo entiende 0 y 1 · E: conserjería: el 8 = 1000, 7,5 en coma flotante, «Aprobado» en UTF-8, bits de control al salir · S: N-D-E-C.
2. **Información y medida**: dato frente a información · analógico/digital, digitalizar · bit (Shannon, log₂), nibble, byte, palabra · kB = 1.000 frente a KiB = 1.024 (IEC 80000-13) · bit/s.
3. **Numeración**: posicional N = Σ d·bⁱ · binario, octal (chmod), hexadecimal (memoria, colores, MAC) · conversiones: divisiones y multiplicaciones sucesivas, grupos de 3 y 4 bits · suma con acarreo, AND, OR, NOT, XOR.
4. **Representación**: enteros sin signo, signo-magnitud, C1, C2 (el usado: 8 = 0000 1000, −8 = 1111 1000), exceso, BCD, overflow · reales: coma fija, IEEE 754 simple (1-8-23) y doble (1-11-52), NaN, 0,1 + 0,2 · ASCII, Latin-1, Unicode, UTF-8/16/32 · imagen bitmap/vectorial, Nyquist, compresión con y sin pérdida.
5. **Errores**: paridad (detecta), bidimensional, checksum · CRC (polinomio generador, Ethernet) · Hamming (posiciones 2ⁿ, síndrome, corrige 1 bit, distancia 2t + 1, memoria ECC).
6. **Comunicación**: Shannon y Weaver: emisor, receptor, mensaje, canal, codificador, ruido, protocolo · ancho de banda, bit/s, baudios, Shannon-Hartley · símplex, semidúplex, dúplex · serie/paralelo, síncrona/asíncrona · FDM, TDM, WDM · NRZ, Manchester · ASK, FSK, PSK, QAM · PCM.
7. **Aplicación en el aula**: 0483, 0221, 0225, 0370 · el viaje binario de una nota: bases, C2, IEEE 754, 0,1 + 0,2 en Python, codificación, Hamming · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: todo en binario y protegido · I: 11 → 24 → 15–17 → 61–66 · N: diagnosticar lo inexplicable + reflexión: la media mal redondeada y la «ñ» estropeada.
