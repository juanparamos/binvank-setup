# Auditoría · Binvank Wallet España (3 páginas, 3 correos y mapa de flujos)

8-dic-2026 · Interno MAT. Nada se publicó, envió ni cargó en Go High Level.

**Fuentes**
- **[A2]** Alejandro, 2-dic-2026, hilo 1a2302366e8a44f5. Es la respuesta más reciente y manda.
- **[A1]** Alejandro, 1-dic-2026, hilo 1a21e86bf0cd5726.
- **[COPY]** Copy de JP del 1-dic, revisado por Alejandro en [A2].
- **[ID]** PDF "Branding BINVANK Wallet · Identidad de marca". **[BRIEF]** Brief de kickoff. **[BB]** Brandbook. El PDF "Benchmark y Públicos Objetivos" se consultó solo por búsqueda de términos (emisor, EEE); no se leyó completo.
- **[WEB]** binvank.io, renderizada el 8-dic. Solo sirve para detectar diferencias.
- **[INT]** Brief interno MAT. **[ALC]** Documento de alcance.

**Veredictos:** coincide · corregido · sin respaldo · contradice · por decidir.

## Resultado por pieza

| Pieza | Veredicto | Motivo |
|---|---|---|
| wallet.html | Lista con validaciones | Sigue [A2]. Faltan dos preguntas del copy y chocan varios datos con la web |
| tarjeta.html | Lista con validaciones | Sigue [A2]. Falta el visto bueno de Gnosis Pay |
| wallet-freelancers.html | Lista con validaciones | Los textos propios de la variante no aparecen en ninguno de los dos hilos: Alejandro no los ha validado ahí |
| W1 Confirmación | Lista con validaciones | Falta remitente, buzón y logo alojado |
| W2 Documentos, recarga y costes | No lista para enviar | Falta permiso comercial, URL final y validar recarga y costes |
| W3 Reactivación | No lista para enviar | Falta permiso comercial y URL final |
| Mapa de flujos | Lista con validaciones | Coherente con formulario y correos. Depende de las decisiones de consentimiento y etapas |

"Lista con validaciones" quiere decir que el director la puede revisar y mandar a Alejandro. Ninguna se puede publicar todavía.

## Correcciones aplicadas

| Archivo | Antes | Ahora | Razón |
|---|---|---|---|
| Las 3 páginas (pregunta visible y JSON-LD) | "(DNI, NIE/ o pasaporte)" | "(DNI, NIE o pasaporte)" | Errata del correo [A2]. No coincidía con W2 ni con el bloque "Ten esto a mano" de freelancers. Queda la duda de si faltaba "TIE" tras la barra |
| wallet-freelancers.html (description, og:description y JSON-LD) | "...que cobran del exterior. Margen de cambio del 0,05 %." | "...que cobran del exterior. Próximamente. Únete a la lista." | [A2]: "deben trabajar bajo el enfoque de Lista de espera 'Próximamente'". Era la única descripción sin ese aviso y daba el margen sin mencionar las tasas de red |
| W2 (.html, .txt y vista previa del mapa) | "Consulta los costes y condiciones antes de confirmar." | "Consulta los costes y condiciones aplicables antes de confirmar." | Redacción aprobada en [ID], usada igual en las páginas |
| W1, W2, W3 (.html, .txt y vistas previas del mapa) | "Binvank Wallet España S.L." | "BINVANK Wallet España, S.L." | El mismo pie usaba dos formas del nombre legal |
| Mapa, definición y etapa "KYC enviado" | "envió su verificación en Sumsub" | Añade documento de identidad, declaración de fuente de fondos y verificación telefónica | [A2]: "documento de identidad + declaración de fuente de fondos + verificación telefónica" |

**Ojo:** `plantillas-ghl.json` contiene identificadores para los tres correos de Wallet. Si esas plantillas ya están cargadas en Go High Level, tienen la versión anterior y hay que actualizarlas. No se tocaron ni se consultaron.

## Textos comunes a las tres páginas

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Pie legal unificado | [A2], "BINVANK Wallet España, S.L. (NIF B24795155) proporciona exclusivamente...". Comparación automática: idéntico | Coincide |
| Aviso de criptoactivos | [COPY]; [A2]: "Validado mantenerlo en el pie de ambas páginas". Idéntico | Coincide con el correo |
| El mismo aviso frente a la web | [WEB] /riesgos, 2-dic, usa otro texto: "La regulación y las protecciones aplicables dependen del activo, el servicio y el proveedor". Las páginas dicen "no está regulada" | Por decidir |
| Enlace a binvank.io/riesgos | [A2]: "Solo nos aseguraremos internamente de que la URL binvank.io/riesgos esté publicada". Responde 200, pero dice "borrador para revisión Legal" | Por decidir |
| Casilla: "Acepto expresamente los GP Service Terms y la Política de Privacidad en su versión aplicable a España / EEE." | [A2]: "en los flujos de registro/alta debe incluirse la aceptación expresa (casilla sin marcar)". Está sin marcar y es obligatoria | Por decidir: los GP Service Terms no tienen enlace y no está claro si aplica a una lista de espera |
| La casilla como permiso para correos comerciales | [WEB] /privacy, sección 3: "Consentimiento: comunicaciones de marketing". La casilla no los menciona | Por decidir |
| Nota de datos: "Responsable de tus datos: BINVANK Wallet España, S.L. Los usamos para gestionar la lista de espera y avisarte." | Responsable: [WEB] /privacy. La finalidad "lista de espera" no figura en esa política | Por decidir |
| Cookies: "Queremos usar cookies de analítica y publicidad" | [WEB] /cookies, a la que enlaza el aviso: "No instalamos Google Analytics, píxeles publicitarios ni nuevos rastreadores" | Contradice. Hay que actualizar la política antes de activar GTM |
| Aceptar y Rechazar al mismo nivel; todo denegado por defecto | [INT]. Comprobado en código y captura | Coincide |
| Duración de la elección de cookies | [WEB] /cookies: "Guardamos la aceptación y el rechazo durante 365 días". El código la guarda sin vencimiento | Por decidir |
| "Disponible para residentes en España y el EEE... La tarjeta puede utilizarse..." | [A2], literal. Pero el mismo correo pide evitar "presentar el pago con tarjeta como operativo de inmediato". W2 ya dice "Estará disponible" | Por decidir. Propuesta: "Estará disponible para residentes... La tarjeta podrá utilizarse..." |
| Documentos, Sumsub y fuente de fondos | [A2]: "Necesitas ser mayor de 18 años, verificar tu correo y teléfono..." | Corregido (errata) |
| Margen de cambio de 5 bps, 0,05 % | [A2]: "El margen cambiario (spread FX) es de 5 bps (0,05%)". [ID] lo tenía como "Claims en validación (no usar aún)"; el correo es posterior. [WEB]: "no anunciamos una tarifa de cambio" | Coincide con el correo. Por decidir si ya se publica |
| "En operaciones internacionales o en varias divisas aplican tasas de red" | [A2]: "aplican tasas de red en operaciones internacionales o multidivisa (ISA/CBSA)" | Coincide |
| Cuadro de tarifas: "Lo verás aquí en cuanto esté aprobado" | [A2]: "Les compartiremos el cuadro final de tarifas en cuanto quede aprobado" | Coincide; pendiente del cliente |
| UAB Monavate emite; entidad de dinero electrónico autorizada por el Banco de Lituania | [A2]: "Debe figurar UAB Monavate (entidad de dinero electrónico autorizada por el Banco de Lituania...)". [WEB] /terms: "Identidad del emisor europeo pendiente de confirmación contractual" | Coincide con el correo. La web contradice |
| Gnosis Pay Co Ltd aporta la infraestructura y gestiona el programa | [A2]: "Gnosis Pay Co Ltd como gestor tecnológico del programa" | Coincide |
| Monavate Limited o FCA | [A2]: "no debe usarse en España". No aparece en ninguna pieza | Coincide |
| Activos en un Spending Safe autocustodiado asociado a la wallet | [COPY] e [ID], "Redacciones aprobadas". [WEB]: "La wallet y la futura cuenta de gasto de la tarjeta son independientes: recibir fondos no activa ni recarga una tarjeta" | Coincide con el copy. Por decidir por el choque |
| "Ningún miembro del equipo te pedirá tu frase de recuperación" | [ID], "Redacciones aprobadas" | Coincide |
| Países del formulario: España y los otros 29 del EEE | [A2]: "residentes en España y el Espacio Económico Europeo". [WEB] /terms: "latinos residentes en España" | Coincide con el correo. La web difiere |
| Campos: nombre, correo, país y una casilla | [COPY] pedía también teléfono, idioma, canal preferido y "Casillas de consentimiento separadas por canal y sin marcar". [INT] fija los campos actuales; [BRIEF] 12.3 pide evitar fricción | Por decidir |
| Mensajes de error y confirmación | Textos de MAT, sin promesas de producto. Probados | Coincide con el funcionamiento |

## wallet.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Title y description: "Tarjeta Visa virtual, próximamente. Únete a la lista." | [A2], lista de espera | Coincide |
| Antetítulo, titular, bajada y línea bajo el botón | [COPY], literal. Se añadió "Próximamente" | Coincide |
| Botón "Avísame cuando esté disponible" en lugar de "Crea tu cuenta" | [A2]: lista de espera en "ambas páginas" | Coincide |
| La wallet también va en lista de espera | [A2]. [WEB]: "WALLET DISPONIBLE EN ESPAÑA", con botón "Crea tu Wallet" | Coincide con el correo. La web contradice |
| Apertura: "Aquí construyes tu futuro, allá tus sueños." | [COPY], literal | Coincide |
| Cuatro promesas | [COPY], con el emisor de [A2]. "Conexión" lleva "Próximamente" | Coincide |
| Glosario: autocustodia, stablecoins, KYC y rampas | [COPY] e [ID], literal | Coincide |
| Pasos 1 a 4, con "Así será cuando te avisemos" | [COPY]. Paso 4 marcado "Próximamente" | Coincide |
| "Tarjeta virtual, desde el móvil o en compras online" | [A2]: "pagar desde el móvil en comercios físicos y compras online" | Coincide |
| "Te explicamos tu método de recuperación..." | [COPY]. [WEB]: la recuperación "no está garantizada" y "No se ha verificado un procedimiento externo" | Coincide con el copy. Por decidir |
| Título "Cuánto cuesta cambiar de moneda" sobre 0,05 % | El margen no es el coste total: [A2] añade tasas de red. La tabla de al lado lo aclara | Por decidir. Alternativa: "Margen al cambiar de moneda" |
| "El cajero no aplica: en la Fase 1 la tarjeta es 100 % virtual" | [A2]: "no hay comisiones de cajero en Fase 1 al ser tarjeta 100% virtual" | Coincide |
| "Para ti que..." | [COPY], literal | Coincide |
| "¿Es un banco y está protegido mi dinero...?" | Pregunta de [A1]. "No prometemos fondos asegurados" sale de la nota de [A1] sobre el FGD | Por decidir: no contesta de frente. [WEB] /riesgos sí: "no están cubiertos por el Fondo de Garantía de Depósitos" |
| Autocustodia frente a stablecoins | [COPY]. "USDC sigue al dólar y EURe, al euro": [WEB], guía de stablecoins. Falta la parte "bajo la ley MiCA" de [A1] | Coincide; incompleta |
| Recarga por SEPA, EURe, USDC, USDC.e, GBPe o rampas | [A2], paso 5. [WEB]: solo USDC.e y EURe V2, sin transferencias bancarias; "No recomendamos depositar durante el prelanzamiento" | Coincide con el correo. La web contradice |
| "¿Es cripto? ¿No es una estafa?" | [COPY], con el nombre del emisor | Coincide |
| Omitida: "¿Y si me bloquean la cuenta, como me pasó en otra plataforma?" | Está en [COPY] para esta página; [A2] no pidió quitarla. Sí está en freelancers | Por decidir. Se recomienda recuperarla con el texto del copy |
| Omitida: "¿Cuánto me pagan por guardar mi dinero?" | [COPY]: "BINVANK no ofrece ni promete rendimientos. Lo que te damos es control y uso cotidiano." [A2] no pidió quitarla | Por decidir: usa "rendimientos" en negativo, como autoriza [ID] |

## tarjeta.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Title, description y antetítulo "Tarjeta Visa débito virtual" | [A2]: "tarjeta Visa débito virtual". [COPY] decía solo "Tarjeta Visa". [WEB]: "Visa Debit prepago" | Coincide con el correo. La web difiere |
| Titular, bajada y línea bajo el botón | [COPY], literal. "Próximamente" va justo encima | Coincide |
| Apertura, tres pasos y "Cómo obtenerla" | [COPY]. Paso 3 marcado y segunda lista en futuro | Coincide |
| "Tu saldo está en tu wallet." | [COPY] y [BRIEF] 4.5: "opera directamente sobre el saldo de la Wallet". [WEB]: wallet y cuenta de gasto "son independientes" | Por decidir |
| Apple Pay y Google Pay, "Cuando esté disponible" | [A2]: "compatible con Apple Pay y Google Pay (tokenización incluida en el programa)" | Coincide |
| "Ves las condiciones antes de pagar" | [COPY], literal | Coincide |
| "¿Ya puedo pedir la tarjeta?" Todavía no | [A2], Cláusula 11.3 | Coincide |
| "Virtual. Por ahora no hay tarjeta física." | [COPY] y [A2] | Coincide |
| "¿Es una tarjeta de banco?", límites y pérdida de acceso | [COPY], con el emisor de [A2] | Coincide |
| "¿Dónde la puedo usar?" | Integrada en la pregunta de países | Coincide |
| Imagen de la app con logo Visa y "Imagen ilustrativa" | [A1]: "cumplimiento del manual de marca Visa" | Por decidir: lo revisa Gnosis Pay. La imagen dice "¡Hola Pedro!"; lo correcto es "¡Hola, Pedro!". No se tocó |

## wallet-freelancers.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Segmento | [A2]: "la variante a freelancers y trabajadores remotos que cobran del exterior" | Coincide |
| Description | Ver correcciones | Corregido |
| "Cobras del exterior. Tú decides desde tu wallet." y los demás titulares propios | Parte de ideas de [ID] ("Cobrar del exterior", "Tú decides cuándo operar", "Una sola herramienta"), pero el texto no está en los dos hilos. [ALC] exige "copy de las 3 variantes aprobado" | Por decidir |
| "El camino de lo que cobras" y "¿Cómo paso a la wallet lo que cobro?" | Vías de carga de [A2]. No consta que un cliente del exterior pueda pagar directo a la wallet; la página no lo afirma, pero se puede entender. [WEB]: "Binvank no ofrece... cobro mediante cuentas bancarias" | Por decidir |
| "Tu próximo cobro, con las cuentas claras." | Sin fuente. Puede sugerir disponibilidad inmediata, y la web dice "sin fecha confirmada" | Sin respaldo. Alternativa con copy revisado: "Tu dinero digital, bajo tu control." |
| 500 € = 0,25 €; 1.000 € = 0,50 €; 3.000 € = 1,50 € | Cálculo correcto sobre 0,05 % de [A2]. La nota aclara que es solo el margen | Por decidir: los ejemplos son de MAT |
| "Ten esto a mano para verificarte" | [A2], documentos | Coincide |
| "...trabajas desde España o Europa para clientes de otros países." | Adaptación del segmento de [A2] | Por decidir, con el resto del copy |
| Pregunta sobre bloqueo | [COPY], literal. No promete que nadie pueda bloquear | Coincide |
| Apple Pay y Google Pay | [A2] | Coincide |

## Correos

| Pieza | Afirmación | Fuente y cita | Veredicto |
|---|---|---|---|
| Los 3 | Pie legal y aviso de criptoactivos | [A2] y [COPY]. Idénticos en .html y .txt | Coincide |
| Los 3 | Avenida de la Hispanidad 6, 28042 Madrid | Firma de [A2] y [WEB] /aviso-legal. [BRIEF] 1.2 decía Torrejón de Ardoz; es anterior | Coincide |
| Los 3 | Nombre legal junto a la dirección | Pie de [A2] | Corregido |
| Los 3 | Logo en LOGO-POR-SUBIR.example | Marcador declarado en el mapa | Por decidir: falta alojarlo |
| W1 | "La tarjeta... Llegará próximamente. Todavía no se puede solicitar." | [A2], Cláusula 11.3 | Coincide |
| W1 | "Te escribiremos a este correo cuando esté disponible" | [A2]. [WEB] presenta la wallet como disponible | Coincide con el correo. La web contradice |
| W1, W2, W3 | "Responde a este correo" | No hay buzón ni responsable definidos | Por decidir |
| W2 | Requisitos y residencia | [A2]. Usa futuro, a diferencia de las páginas | Coincide |
| W2 | Recarga por SEPA, stablecoins o proveedores | [A2], paso 5. [WEB] no ofrece transferencias bancarias | Coincide con el correo. Por decidir |
| W2 | Margen de 0,05 % y tasas de red | [A2] | Coincide; frase de costes corregida |
| W2, W3 | Botones a DOMINIO-PENDIENTE/wallet/wallet.html | Los UTM coinciden con la guía de Wallet. Todos los segmentos llegan a wallet.html, al inicio y no a #preguntas o #como | Por decidir: falta la URL final |
| W3 | "Si no respondes, sigues en la lista" | Mapa, flujo 02B, día 44 | Coincide |

Los tres .html, los tres .txt y las vistas previas del mapa dicen lo mismo.

## Mapa de flujos

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Bienvenida, nurturing, reactivación y aviso interno, con disparadores, esperas y salidas | [ALC], criterio de "Mapa de flujos" | Coincide |
| Tres correos en Wallet | [ALC]: "5 a 7 correos" para todo el setup. Con los 4 de Broker son 7. [BRIEF] 12.6 habla de "5 a 7 puntos de contacto" en el brief de Wallet | Coincide con el alcance. Conviene tener lista la explicación |
| Asuntos, preencabezados y orden | Iguales a los archivos | Coincide |
| Campos y valores de segmento | Iguales al formulario: latino_europa, freelancer, tarjeta; país en dos letras | Coincide |
| Etiqueta "no contactar - país restringido" | [INT], literal | Coincide |
| Etapas 1 a 6 | [A2], sección 3. Los nombres cortos son de MAT | Coincide; nombres por validar. El plan de medición llama "Alta básica" a lo que aquí es "Registro" |
| "KYC enviado" | [A2]: "Este punto exacto dispara el estado" | Corregido |
| Aviso técnico y ventana de contacto, a cargo de Juan Osorio y Compliance | [A1]: "Requerimos la confirmación de Juan Osorio (CTO) y Compliance". [A2] definió el momento, no la señal ni la ventana | Coincide; sigue abierto |
| El aviso de apertura espera la Go-Live Letter | [A2] | Coincide |
| W2 y W3 no salen sin permiso comercial | [WEB] /privacy: marketing por consentimiento | Coincide |
| Esperas de 2, 28 y 14 días; respuesta en 1 día hábil | Propuesta de MAT | Por decidir |
| "binvank.io/riesgos publicada" | Ya responde, pero en borrador. Lo que falta es la versión final | Por decidir |
| 16 enlaces de ayuda de HighLevel | Todos responden 200. No se comprobó cada paso dentro de la herramienta | Coincide |

## Marca

| Punto | [BB] | Veredicto |
|---|---|---|
| Paleta #011A34, #00A9AF, #F9F9F9 | Página 07 | Coincide |
| Logo | Colores del SVG oficial (#011331 y #04b1aa). Mide 108 px o más; mínimo, 100 px. Negativo sobre azul | Coincide |
| Tipografía | Red Hat Display, Poppins y JetBrains Mono, incrustadas en páginas y mapa. En los correos no van incrustadas y se ven en Arial si el lector no tiene las fuentes | Coincide |
| Azul profundo | "no debe usarse para fondos enteros". Páginas: no se usa así. Correos y mapa: franja de cabecera | Por decidir; riesgo bajo |
| Ícono de tarjeta con chip en tarjeta.html | Es del brandbook, pero puede sugerir una tarjeta física | Por decidir; imagen no tocada |

## Palabras prohibidas

No aparecen "gratis", "sin comisiones", "cero comisiones", "nadie puede bloquearte" ni promesas de rendimiento. "Banco" solo sale para negar que BINVANK lo sea, en "tarjeta de banco" (respuesta: no) y en "Banco de Lituania". No se usa el bono de 5 €: [BRIEF] lo condiciona al aval de Visa y legal.

## Preguntas reales de [A1] sin respuesta completa

1. Tarjeta sin cuenta bancaria.
2. Wallet y stablecoins bajo MiCA.
3. Tiempo de acreditación de la recarga.
4. Pasos para añadir la tarjeta a Apple Pay o Google Pay.
5. Por qué la tarjeta tiene dos números, y qué hacer si pierdes el móvil o te roban los datos.
6. Envíos entre España y Latinoamérica más rápidos y baratos. [WEB]: "Binvank no ofrece envíos desde la app".

No se deben completar sin datos del cliente.

## Comparación con pendientes-wallet.md

Coincide en los choques con la web, el enlace a los GP Service Terms, los correos comerciales y las preguntas sin responder. Esta auditoría añade:
- Las dos preguntas del copy omitidas en wallet.html.
- La política de cookies niega expresamente Google Analytics y píxeles.
- El aviso de criptoactivos de la web cambió el 2-dic.
- La descripción de freelancers no decía "Próximamente".
- El cierre "Tu próximo cobro..." no tiene respaldo.

Ese archivo quedó desactualizado en dos puntos: la errata "NIE/" ya está corregida y el GTM_ID ya es el de Wallet (GTM-5VWL83NJ, desactivado).

## Comprobaciones

- Las siete piezas HTML se renderizaron en Chrome a 1440 y 390 px, antes y después de corregir: sin desborde horizontal. La única imagen que falla es el logo marcador de los correos.
- Se miraron capturas de las tres páginas en escritorio, de tarjeta.html y los tres correos en móvil, y del mapa en escritorio. Las versiones móviles de wallet.html, freelancers y el mapa solo tienen la comprobación automática.
- En las tres páginas: anclas correctas, JSON-LD idéntico a las preguntas visibles y formulario probado en vista previa con errores y confirmación. No se probó un envío real: no hay ENDPOINT.
- Los UTM pasan al formulario y a los enlaces entre páginas (probado en freelancers; el código es el mismo en las tres).
- /privacy, /cookies, /riesgos y /aviso-legal responden 200. Las tres primeras dicen "borrador para revisión Legal".
