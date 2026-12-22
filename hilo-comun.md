# Hilo común de los temas – Informática (254)

Actualizado: 22/12/2026

Los 30 temas cuentan la misma historia: el viaje de un dato por el sistema informático de un instituto. Todos empiezan con la misma entrada en tres pasos (IES) y acaban con la misma conclusión en tres pasos (FIN), y solo cambia la pieza del viaje de la que habla cada tema.

## El hilo conductor: el viaje de la nota de Lucía

Todos los temas usan el mismo ejemplo: **una profesora pone un 8 a Lucía, alumna de 1.º de DAM, y esa nota viaja por el sistema informático del instituto** hasta que la familia la ve en el móvil. Cada tema explica un tramo del viaje, así que solo tienes que preguntarte: *¿en qué parada del viaje estoy?*

El viaje tiene seis paradas, y cada una es un lugar del instituto (te servirá de «palacio de la memoria», ver el apartado de trucos):

1. **Conserjería: el ordenador.** La profesora teclea el 8; el hardware lo convierte en bits y lo guarda en memoria.
2. **Sala de servidores: el sistema operativo.** El SO reparte la CPU, la memoria y los discos entre los programas que tocan la nota.
3. **Aula de programación: el programa.** Una aplicación escrita por programadores recoge la nota, la valida y la procesa.
4. **Secretaría: la base de datos.** La nota se guarda de forma segura y consultable junto a las de todo el alumnado.
5. **Despacho de dirección: el proyecto.** Alguien analizó, diseñó, probó y gestionó ese sistema antes de que existiera.
6. **Pasillos y cableado: la red.** La nota sale del servidor del centro y viaja por Internet hasta el móvil de la familia.

Con este hilo, todos los temas comparten personaje (Lucía y su nota), escenario (el instituto) y frase de enlace. Además, el mismo ejemplo sirve para la parte de aplicación en el aula, porque tu alumnado de FP construye justamente este tipo de sistemas.

## Mapa: dónde encaja cada tema

Cada tema tiene una frase de la nota de Lucía que usarás en la entrada. Aprende primero esta tabla: es el índice de toda tu oposición.

| Parada | Tema | Qué le pasa a la nota de Lucía |
| --- | --- | --- |
| 1. Conserjería | 1 Representación de la información | El 8 se convierte en bits (00001000) para que el ordenador lo entienda |
| 2. Sala de servidores | 15 Sistemas operativos | El SO decide qué programa usa el ordenador para registrar la nota |
| 2. Sala de servidores | 16 Gestión de procesos | La aplicación de notas es un proceso que compite por la CPU con otros |
| 2. Sala de servidores | 17 Gestión de memoria | El 8 ocupa un hueco de memoria que el SO asigna y protege |
| 2. Sala de servidores | 20 Administración de SO | El administrador crea el usuario de la profesora y le da permisos |
| 3. Aula de programación | 11 Estructuras estáticas | Las notas de Lucía se guardan en un array de tamaño fijo |
| 3. Aula de programación | 12 Estructuras dinámicas | La lista de alumnado del grupo crece con cada matrícula |
| 3. Aula de programación | 23 Algoritmos | «Si la nota está entre 0 y 10, guárdala; si no, avisa» es un algoritmo |
| 3. Aula de programación | 24 Lenguajes | La aplicación está escrita en Java en el servidor y JavaScript en el navegador |
| 3. Aula de programación | 25 Programación estructurada | Calcular la media de Lucía usa secuencia, selección e iteración |
| 3. Aula de programación | 26 Programación modular | La función calcularMedia() se reutiliza para todo el grupo |
| 3. Aula de programación | 27 POO | Lucía es un objeto de la clase Alumno, con atributos y métodos |
| 3. Aula de programación | 29 Utilidades de desarrollo | El compilador y el depurador encuentran el fallo que ponía un 80 |
| 3. Aula de programación | 30 Prueba y documentación | Una prueba comprueba que un 10,5 se rechaza |
| 5. Despacho de dirección | 48 Ingeniería del software | El sistema de notas se desarrolló con una metodología, por ejemplo Scrum |
| 5. Despacho de dirección | 50 Modelo conceptual | En el diagrama entidad-relación, Alumno se relaciona con Módulo mediante Matrícula |
| 5. Despacho de dirección | 52 Diseño lógico de funciones | «Poner nota» se descompone en módulos: validar, guardar, avisar |
| 5. Despacho de dirección | 56 Análisis y diseño OO | El diagrama de clases UML define Alumno, Nota y Módulo |
| 5. Despacho de dirección | 57 Calidad del software | Métricas y pruebas garantizan que ninguna nota se pierde |
| 5. Despacho de dirección | 59 Gestión de proyectos | Alguien planificó y estimó cuánto costaba hacer la aplicación |
| 6. Pasillos y cableado | 61 Redes y servicios | La nota necesita una red y un servicio para llegar a la familia |
| 6. Pasillos y cableado | 62 Arquitecturas por niveles | La nota baja por las capas OSI/TCP-IP y sube en el móvil |
| 6. Pasillos y cableado | 63 Nivel físico | La nota viaja como señal por cable, fibra o wifi |
| 6. Pasillos y cableado | 64 Nivel de enlace | La trama con la nota cruza el switch del instituto sin errores |
| 6. Pasillos y cableado | 65 Red y transporte | IP encuentra el camino hasta el móvil; TCP asegura que llega entera |
| 6. Pasillos y cableado | 66 Sesión, presentación y aplicación | HTTPS cifra la nota y la web la muestra |
| 6. Pasillos y cableado | 67 Redes de área local | La red del instituto une la sala de profesores con el servidor |
| 6. Pasillos y cableado | 68 Software de sistemas en red | El servidor del centro comparte la aplicación con todos los equipos |
| 6. Pasillos y cableado | 69 Integración de sistemas | El router une la LAN del centro con Internet |
| 6. Pasillos y cableado | 72 Seguridad en red | Cortafuegos y VPN impiden que alguien cambie la nota |

La parada 4, la secretaría (la base de datos), no tiene temas porque no preparas los de bases de datos. Sigue en la historia como parada de paso: la nombras en la I de la conclusión («la nota se guarda en la base de datos del centro») sin desarrollarla. Los temas de reserva también encajan: 19 y 22 en la parada 2, y 53 y 54 en la 5.

## Entrada común (IES) y conclusión común (FIN)

La entrada se recuerda como **IES** y la conclusión como **FIN**: empiezas en el instituto y acabas. Las frases en cursiva son fijas y las memorizas una sola vez; lo demás cambia en cada tema.

### Entrada: IES (unas 150–200 palabras)

1. **I – Importancia hoy.** Una frase de actualidad con un dato.
   - Fija: *«Vivimos en una sociedad digital en la que los datos son el activo más valioso de cualquier organización, también de un centro educativo.»*
   - Variable: un dato del tema sacado de una fuente que puedas citar (INE, ONTSI, INCIBE), que te prepararé tema a tema.
2. **E – El viaje del dato.** Sitúa el tema en el viaje.
   - Fija: *«Pensemos en algo tan cotidiano como una nota: cuando una profesora pone un 8 a Lucía, alumna de 1.º de DAM, ese dato inicia un viaje por el sistema informático del instituto hasta llegar al móvil de su familia.»*
   - Variable: la frase del mapa («En este tema nos detenemos en la secretaría: la base de datos que guarda esa nota…»).
3. **S – Secciones.** La hoja de ruta.
   - Fija: *«Para ello, el tema se estructura en los siguientes apartados:»* y enumeras el índice.

### Conclusión: FIN (unas 120–150 palabras)

1. **F – Fundamental.** La idea clave del tema en una frase.
   - Fija: *«Como hemos visto, …»* + la idea («SQL es el lenguaje que permite definir, consultar y proteger los datos de cualquier organización»).
2. **I – Interrelación.** La parada anterior y la siguiente del viaje.
   - Fija: *«Este tema no puede entenderse de forma aislada: la nota de Lucía llega aquí desde… y continúa su viaje hacia…»*. Citas uno o dos temas por número («la programación, tema 25, y la red, tema 65»). Al tribunal le demuestra visión de conjunto.
3. **N – Nuestro alumnado.** Cierre docente.
   - Fija: *«Para nuestro alumnado de Formación Profesional, dominar estos contenidos es una competencia clave para su empleabilidad en un sector en constante evolución»* + el módulo concreto («como se trabaja en el módulo de Bases de Datos de DAM y DAW»).

### Aplicación en el aula: siempre el mismo reto

Todos los temas usan una situación de aprendizaje con el mismo esqueleto: **«el instituto necesita una aplicación de notas»**. Solo cambia la parte que construye el alumnado: el script que da de alta usuarios (SO), el programa que valida notas (programación), la base de datos (BBDD), el diagrama UML (ingeniería del software) o la red del aula con Packet Tracer (redes). Siempre con la misma estructura: reto, equipos con roles, producto final, rúbrica y coevaluación.

### Bibliografía: base fija más dos del tema

Una línea fija para todos los temas: la LO 3/2022 de FP, el RD 659/2023 y el real decreto del ciclo. Añade dos o tres libros o normas propias de cada bloque, por ejemplo Tanenbaum para redes y Silberschatz para BBDD y sistemas operativos.

## Trucos de memoria y rutina de repaso

### Para que se quede

1. **Palacio de la memoria: el instituto.** Cada bloque es un lugar por el que pasas cada día en tu centro. Cuando te salga un tema, «entra» en ese lugar y recorre los apartados como si fueran objetos de la sala. Por ejemplo, en la sala de servidores el armario es el SO, los cables que salen de él son los procesos y las baldas, la memoria.
2. **Una sigla por tema para el índice.** Con las iniciales de los apartados formas una palabra. Tema 25: **S-S-I-F** (Secuencia, Selección, Iteración, Funciones) → «Sin Saber Inglés Funciona». Te las propongo en cada tema.
3. **Siempre la misma estructura.** Entrada IES, 4–6 apartados, aula con el reto de la aplicación de notas y conclusión FIN. Al ser igual en los 30, solo memorizas el desarrollo de cada uno.
4. **Un dibujo por tema.** Un esquema, tabla o diagrama que puedas reproducir de memoria en 3 minutos (la pila OSI, el diagrama de estados de un proceso, un E-R). Si recuerdas el dibujo, recuerdas el apartado.
5. **La nota de Lucía como ejemplo en cada apartado.** Cuando expliques un concepto, explícalo con la nota. Un ejemplo que se repite es más fácil de recuperar que treinta distintos.
6. **Esquema de una página.** Cada tema tiene su esquema con el mismo formato en todos los temas. Es lo que repasas, no el tema completo.

### Rutina de repaso (dentro de tus 10 horas semanales)

- **Repaso espaciado**: cada tema se repasa al día siguiente de estudiarlo, a los 7 días, a los 21 días y una vez al mes. Lo apuntas en la columna Estado del [listado](eleccion-temas.md).
- **Folio en blanco**: repasar no es releer. Coge un folio, escribe de memoria el índice, la sigla y el dibujo, y después compara con el esquema. Lo que falle es lo que repasas.
- **Escuchar**: grábate leyendo el esquema y escúchalo en el coche o andando.
- **Simulacro mensual**: un tema completo a mano en 2 horas, cronometrado, desde febrero.
- **Tarjetas**: las definiciones y siglas en tarjetas (papel o Anki) para los ratos muertos; sirven también para el test del práctico.
