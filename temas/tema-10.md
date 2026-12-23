# Tema 10. Representación interna de los datos

**Parada 1 · Conserjería** · Sigla del índice: **T-E-R-C-M** («Todo En Ram Cabe Medido»): Tipos, Enteros, Reales, Caracteres, Multimedia.

*Truco: «Lucía» es solo para recordar la historia; en el examen escribe «una alumna» y ningún nombre (anonimato, base 7.1.1.1).*

[← Todos los temas](../) · [Descargar en PDF](pdf/tema-10.pdf)

## Índice

- 1\. Introducción
- 2\. Datos y tipos de datos
    - 2.1. Dato, información y bit
    - 2.2. Clasificación de los tipos de datos
    - 2.3. Organización en memoria
- 3\. Representación de números enteros
    - 3.1. Enteros sin signo
    - 3.2. Signo y magnitud
    - 3.3. Complemento a uno y complemento a dos
    - 3.4. Exceso a 2^(n−1)
    - 3.5. Decimal codificado en binario (BCD)
- 4\. Representación de números reales
    - 4.1. Coma fija
    - 4.2. Coma flotante: norma IEEE 754
    - 4.3. Precisión, redondeo y errores
- 5\. Representación de caracteres y datos lógicos
    - 5.1. Códigos de caracteres: ASCII e ISO 8859
    - 5.2. Unicode: UTF-8, UTF-16 y UTF-32
    - 5.3. Datos lógicos
- 6\. Representación de datos multimedia y estructurados
    - 6.1. Imagen
    - 6.2. Sonido y vídeo
    - 6.3. Datos estructurados y formatos de intercambio
- 7\. Aplicación en el aula
- 8\. Conclusión
- 9\. Bibliografía, webgrafía y normativa

## 1. Introducción

Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo. Pero un ordenador solo entiende dos estados, el 0 y el 1: números, textos, imágenes y sonidos tienen que traducirse a secuencias de bits. Cómo se haga esa traducción decide cuánto ocupa un dato, qué valores puede tomar y qué errores pueden aparecer, y por eso conocerla es la base de toda la informática.

Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a una alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia. En la conserjería, en el ordenador que la recibe, ese 8 se guarda como un entero en complemento a dos, la media de 7,25 como un número en coma flotante IEEE 754, el nombre de la alumna, con su tilde, en UTF-8, y la foto de su ficha como una matriz de píxeles.

Para ello, el tema se estructura en los siguientes apartados: los datos y sus tipos; la representación de los números enteros; la de los números reales; la de los caracteres y los datos lógicos; la de los datos multimedia y estructurados; y, por último, su aplicación en el aula.

## 2. Datos y tipos de datos

### 2.1. Dato, información y bit

Un **dato** es la representación simbólica de un hecho; la **información** es el dato interpretado en un contexto (tema 1). El **bit** (*binary digit*) es la unidad mínima, con dos valores; un **byte** son 8 bits y una **palabra** es el número de bits que la CPU procesa a la vez (32 o 64 bits). Los múltiplos del sistema internacional son decimales (1 kB = 1000 B) y los de la norma IEC 80000-13, binarios (1 KiB = 1024 B).

Con **n bits** se pueden representar **2^n** combinaciones distintas: 8 bits dan 256 valores.

### 2.2. Clasificación de los tipos de datos

- **Simples** o primitivos: **numéricos** (enteros y reales), **caracteres** y **lógicos**.
- **Compuestos** o estructurados: cadenas, vectores, registros, objetos (temas 11 y 12).
- **Definidos por el usuario**: enumerados, clases.

Cada lenguaje fija el tamaño de sus tipos. En **Java**: `byte` (8 bits), `short` (16), `int` (32), `long` (64), `float` (32), `double` (64), `char` (16, UTF-16) y `boolean`. En **Python** los enteros tienen **precisión arbitraria** y `float` es un doble IEEE 754.

### 2.3. Organización en memoria

- **Orden de los bytes** (*endianness*): ***big-endian*** guarda primero el byte más significativo (orden de red) y ***little-endian***, el menos significativo (procesadores x86 y la mayoría de ARM).
- **Alineación**: los datos se colocan en direcciones múltiplo de su tamaño para acceder más rápido, lo que puede dejar huecos de relleno en los registros.
- **Desbordamiento** (*overflow*): el resultado no cabe en los bits disponibles.

## 3. Representación de números enteros

### 3.1. Enteros sin signo

Se usa el **binario natural**: con n bits, el rango es **[0, 2^n − 1]**. Con 8 bits, de 0 a 255. El 8 de la nota es `00001000`.

### 3.2. Signo y magnitud

El bit más significativo indica el **signo** (0 positivo, 1 negativo) y el resto, el **valor absoluto**. Rango: **[−(2^(n−1) − 1), 2^(n−1) − 1]**. Con 8 bits, −8 es `10001000`. Inconvenientes: **dos ceros** (+0 y −0) y una aritmética más compleja.

### 3.3. Complemento a uno y complemento a dos

- **Complemento a uno** (C1): los negativos se obtienen **invirtiendo todos los bits** del positivo. Mantiene dos ceros y el mismo rango que signo y magnitud.
- **Complemento a dos** (C2): los negativos son el C1 **más uno**. Rango: **[−2^(n−1), 2^(n−1) − 1]**, con 8 bits de −128 a 127. Tiene **un solo cero** y permite **restar sumando**, por lo que es la representación de los enteros con signo en todos los procesadores actuales. −8 en C2 es `11111000`.
- El **desbordamiento** en C2 se detecta cuando dos operandos del mismo signo dan un resultado de signo contrario.

```java
byte b = 127;
b++;                       // desbordamiento: b vale -128
System.out.println(Integer.toBinaryString(-8 & 0xFF)); // 11111000
```

### 3.4. Exceso a 2^(n−1)

Se suma un **sesgo** de 2^(n−1) al número y se guarda en binario natural: con 8 bits, el sesgo es 128 y el 0 se guarda como `10000000`. Tiene un solo cero, el orden de los códigos coincide con el de los valores y se usa para el **exponente** de la coma flotante.

### 3.5. Decimal codificado en binario (BCD)

Cada **dígito decimal** se codifica con 4 bits (8421): 25 es `0010 0101`. Puede ser **desempaquetado** (un dígito por byte) o **empaquetado** (dos por byte, con el signo en el último medio byte). Evita errores de conversión en aplicaciones **financieras** y en dispositivos como relojes y calculadoras. Otros códigos decimales: **exceso a 3** y **Aiken**; y el código **Gray**, en el que dos valores consecutivos difieren en un solo bit.

## 4. Representación de números reales

### 4.1. Coma fija

Se reserva un número fijo de bits para la parte entera y otro para la fraccionaria. Es simple y exacta para cantidades con decimales fijos (como los céntimos), pero tiene un rango muy limitado. Se usa en procesadores de señal y en tipos como `BigDecimal` de Java o `decimal` de Python.

### 4.2. Coma flotante: norma IEEE 754

El número se expresa en **notación científica binaria**: **(−1)^S · 1,M · 2^(E − sesgo)**, con un bit de **signo** S, un **exponente** E en exceso y una **mantisa** M normalizada con un **bit implícito** a 1.

| Formato | Bits | Signo | Exponente | Mantisa | Sesgo | Decimales aprox. |
| --- | --- | --- | --- | --- | --- | --- |
| Simple (`float`) | 32 | 1 | 8 | 23 | 127 | 7 |
| Doble (`double`) | 64 | 1 | 11 | 52 | 1023 | 15–16 |

**Valores especiales**: el **cero** (exponente y mantisa a cero, con +0 y −0), los **infinitos** (exponente todo a unos y mantisa cero), los **NaN** (*not a number*, exponente todo a unos y mantisa distinta de cero, como 0/0) y los **números desnormalizados** (exponente cero), que cubren los valores muy próximos a cero.

Ejemplo: la media 7,25 = 111,01 en binario = 1,1101 · 2^2. En simple precisión: S = 0, E = 2 + 127 = 129 = `10000001`, M = `1101000…0`. La revisión de 2008 añadió la **media precisión** (16 bits) y los formatos **decimales**, y hoy la inteligencia artificial usa formatos reducidos como **bfloat16**.

### 4.3. Precisión, redondeo y errores

Muchos decimales no tienen representación exacta en binario: 0,1 es periódico. Por eso `0.1 + 0.2` no da exactamente `0.3`. Errores típicos: de **redondeo**, de **truncamiento**, **desbordamiento** y **subdesbordamiento** y **cancelación** al restar números muy parecidos. Buenas prácticas: no comparar reales con `==`, sino con una tolerancia; usar **tipos decimales** para el dinero; y conocer los modos de redondeo de la norma (al par más cercano, por defecto).

```python
from decimal import Decimal
print(0.1 + 0.2 == 0.3)                                   # False
print(abs((0.1 + 0.2) - 0.3) < 1e-9)                      # True
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))  # True
```

## 5. Representación de caracteres y datos lógicos

### 5.1. Códigos de caracteres: ASCII e ISO 8859

- **ASCII** (1963): 7 bits, 128 caracteres: 33 de **control** y 95 imprimibles. La «A» es 65 y el «0», 48.
- **EBCDIC**: código de 8 bits de los grandes sistemas de IBM.
- **ASCII extendido** de 8 bits: **ISO 8859** (ISO 8859-1 o Latin-1 y ISO 8859-15 con el símbolo del euro) y las páginas de código de Windows (Windows-1252). Cada una sirve para un grupo de idiomas, y mezclarlas produce el conocido texto con caracteres extraños (*mojibake*).

### 5.2. Unicode: UTF-8, UTF-16 y UTF-32

**Unicode** asigna un **punto de código** único (U+0000 a U+10FFFF) a cada carácter de todos los sistemas de escritura y a los emojis. Se codifica de varias formas:

- **UTF-8**: longitud variable de **1 a 4 bytes**, compatible con ASCII. Es la codificación de la web y la recomendada para todo; la «ñ» (U+00F1) ocupa 2 bytes: `C3 B1`.
- **UTF-16**: 2 o 4 bytes (pares sustitutos); la usan Java, JavaScript y Windows internamente. Puede llevar una marca de orden de bytes (BOM).
- **UTF-32**: 4 bytes fijos.

Unicode también define la **normalización** (una «á» puede ser un carácter o una «a» más una tilde combinable), algo que importa al comparar o buscar nombres.

### 5.3. Datos lógicos

Tienen dos valores, **verdadero** y **falso**, y teóricamente necesitan un bit, aunque suelen ocupar un byte o una palabra. Con ellos se aplica el **álgebra de Boole** (y, o, no, o exclusivo), y se usan también como **máscaras de bits** para guardar varios indicadores en un solo entero, como los permisos de Unix (tema 20).

## 6. Representación de datos multimedia y estructurados

### 6.1. Imagen

- **Mapa de bits** (*raster*): matriz de **píxeles**; cada píxel con una **profundidad de color** (1 bit, 8 bits con paleta, 24 bits RGB o 32 con transparencia). Tamaño sin comprimir = ancho · alto · profundidad. Formatos: BMP, PNG (sin pérdida), JPEG (con pérdida), GIF, WebP y AVIF.
- **Vectorial**: figuras geométricas descritas matemáticamente, escalables sin pérdida: SVG, PDF.
- Modelos de color: **RGB** (pantallas), **CMYK** (imprenta), **HSL**.

### 6.2. Sonido y vídeo

- **Sonido**: la señal analógica se **muestrea** (frecuencia de muestreo, al menos el doble de la frecuencia máxima según el **teorema de Nyquist-Shannon**; 44,1 kHz en el CD) y se **cuantifica** (profundidad de 16 o 24 bits), lo que da la modulación **PCM**. Formatos: WAV, FLAC (sin pérdida), MP3, AAC y Opus.
- **Vídeo**: secuencia de fotogramas (resolución y fotogramas por segundo) con **compresión espacial y temporal**; códecs H.264, H.265, VP9 y AV1 en contenedores MP4, MKV o WebM.
- **Compresión sin pérdida** (Huffman, LZ77, RLE) y **con pérdida** (transformada del coseno en JPEG y MP3) (tema 74).

### 6.3. Datos estructurados y formatos de intercambio

- En memoria: **vectores** en posiciones contiguas, **registros** con sus campos y **punteros** o referencias (temas 11 y 12).
- Para intercambiar o guardar: formatos **de texto** como **CSV**, **XML**, **JSON** y **YAML**, y **binarios** como Protocol Buffers. La **serialización** convierte un objeto en una secuencia de bytes o de texto.

```json
{ "estudiante": "Alumna 1.º DAM", "modulo": "0485", "nota": 8, "media": 7.25 }
```

## 7. Aplicación en el aula

Estos contenidos se trabajan en los módulos 0485 Programación de DAM y DAW y 0221 Montaje y Mantenimiento de Equipos de SMR. Los llevo al aula con la situación de aprendizaje que recorre todo el temario, «El instituto necesita una aplicación de notas», en la que el alumnado elige los tipos de datos de cada campo de la aplicación justificando su tamaño y su rango, comprueba en Java y en Python el desbordamiento de un entero, el error de redondeo de las medias y la solución con tipos decimales, analiza los bytes de un nombre con tilde en UTF-8 y en Latin-1 para entender por qué a veces sale mal escrito, y exporta las notas en JSON. La evaluación es continua y formativa, con rúbrica, autoevaluación y coevaluación a partir de los resultados de aprendizaje y criterios de evaluación del módulo, y la inclusión se atiende con los principios del Diseño Universal para el Aprendizaje (DUA) y las medidas del Decreto 104/2018 y la Orden 20/2019: tablas de conversión, simuladores en línea de IEEE 754 y ampliación con la lectura de un fichero binario byte a byte.

## 8. Conclusión

Como hemos visto, el ordenador representa todos los datos con bits: los enteros en binario natural, signo y magnitud, complemento a uno, complemento a dos, exceso o BCD; los reales en coma fija o en coma flotante según la norma IEEE 754, con sus límites de precisión; los caracteres con ASCII, ISO 8859 y Unicode en UTF-8, UTF-16 o UTF-32; los valores lógicos con el álgebra de Boole; y las imágenes, los sonidos, los vídeos y los datos estructurados con sus formatos y técnicas de compresión. Este tema no puede entenderse de forma aislada: amplía la representación y comunicación de la información del tema 1, explica lo que guardan las estructuras de datos y los ficheros (temas 11, 12 y 13) y fundamenta los tipos de los lenguajes de programación (temas 24 y 25), de modo que la nota de la alumna es, en cada parada de su viaje, una secuencia concreta de bits. Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución, como se trabaja en Programación de DAM y DAW y en Montaje y Mantenimiento de Equipos de SMR, porque muchos errores reales, como un importe mal redondeado o un nombre con caracteres extraños, solo se resuelven sabiendo cómo se guardan los datos. Como reflexión personal, cuando el alumnado ve que 0,1 más 0,2 no da 0,3 descubre que entender lo que hay debajo del código es lo que convierte a quien programa en profesional.

## 9. Bibliografía, webgrafía y normativa

- Prieto, A.; Lloris, A.; Torres, J. C. *Introducción a la informática*. McGraw-Hill.
- Stallings, W. *Organización y arquitectura de computadores*. Pearson.
- Tanenbaum, A. S.; Austin, T. *Organización de computadoras: un enfoque estructurado*. Pearson.
- Goldberg, D. (1991). «What Every Computer Scientist Should Know About Floating-Point Arithmetic». *ACM Computing Surveys*.
- IEEE 754-2019, *Standard for Floating-Point Arithmetic*; The Unicode Standard (unicode.org); RFC 3629 (UTF-8); RFC 8259 (JSON).
- Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020 (LOMLOE).
- Ley Orgánica 3/2022, de ordenación e integración de la Formación Profesional; RD 659/2023.
- Decreto 104/2018, de equidad e inclusión en el sistema educativo valenciano, y Orden 20/2019, de organización de la respuesta educativa para la inclusión.
- RD 1691/2007 (SMR), RD 450/2010 (DAM), RD 686/2010 (DAW) y RD 405/2023; currículos de la Comunitat Valenciana.

## Esquema para memorizar

1. **IES** · I: datos = activo; el ordenador solo entiende 0 y 1 · E: el 8 en C2, la media 7,25 en IEEE 754, el nombre con tilde en UTF-8, la foto en píxeles · S: T-E-R-C-M.
2. **Tipos**: dato e información, bit, byte, palabra, kB y KiB, 2^n combinaciones · simples, compuestos, definidos por el usuario · tamaños de Java, enteros de precisión arbitraria en Python · big-endian y little-endian, alineación, desbordamiento.
3. **Enteros**: sin signo [0, 2^n − 1] · signo y magnitud (dos ceros) · C1 (invertir) y C2 (invertir + 1; [−2^(n−1), 2^(n−1) − 1]; un cero; restar sumando) · exceso 2^(n−1) (exponentes) · BCD empaquetado y desempaquetado, exceso a 3, Aiken, Gray.
4. **Reales**: coma fija (BigDecimal, decimal) · IEEE 754: (−1)^S · 1,M · 2^(E − sesgo); simple 1-8-23 sesgo 127; doble 1-11-52 sesgo 1023 · cero, infinitos, NaN, desnormalizados · 7,25 = 1,1101 · 2^2 · media precisión, bfloat16 · 0,1 + 0,2 ≠ 0,3: tolerancia y decimales.
5. **Caracteres y lógicos**: ASCII 7 bits (A = 65), EBCDIC, ISO 8859-1 y -15, Windows-1252, mojibake · Unicode U+0000–U+10FFFF: UTF-8 (1–4 bytes, ñ = C3 B1), UTF-16 (Java), UTF-32, normalización · lógicos: Boole y máscaras de bits.
6. **Multimedia y estructurados**: raster (píxeles, profundidad; PNG, JPEG, WebP) y vectorial (SVG); RGB, CMYK · sonido: muestreo (Nyquist, 44,1 kHz), cuantificación, PCM; MP3, FLAC · vídeo: H.264, AV1 · compresión con y sin pérdida · vectores, registros, punteros · CSV, XML, JSON, YAML, serialización.
7. **Aplicación en el aula**: 0485 y 0221 · tipos de los campos de la aplicación de notas, desbordamiento, redondeo y decimales, UTF-8 frente a Latin-1, exportar en JSON · rúbrica, autoevaluación y coevaluación · DUA (Decreto 104/2018, Orden 20/2019).
8. **FIN** · F: enteros, reales, caracteres, lógicos, multimedia · I: 1 → 11/12/13 → 24/25 · N: errores reales de redondeo y codificación + reflexión: entender lo de debajo hace profesional.
