# Pendientes · 3 landings de Binvank Wallet España

8-dic-2026 · Interno MAT · Estado: vista previa, para revisión de JP. Nada está publicado ni aprobado.

Páginas: `wallet.html`, `tarjeta.html` y `wallet-freelancers.html`, en `C:\Users\PERSONAL\OneDrive\Desktop\ai-os-main\Mat web\Binvank\Setup entrega\wallet\`

Fuentes citadas:
- **[C1]** Correo de Alejandro, 2-dic-2026, hilo 1a2302366e8a44f5 (validaciones del copy). Es el último y manda.
- **[C2]** Correo de Alejandro, 1-dic-2026, hilo 1a21e86bf0cd5726 (preguntas reales y etapas).
- **[COPY]** Copy que envió JP el 1-dic, hilo 1a2302366e8a44f5. Alejandro lo revisó y solo pidió los cambios de [C1].
- **[WEB]** binvank.io, consultado el 8-dic-2026.
- **[KW]** Keyword research España, oct-2026 (PDF y xlsx).

## 1. Resolver antes de publicar: el correo y binvank.io no dicen lo mismo

Las páginas siguen el correo. Quien compare las dos webs verá estas diferencias, así que Alejandro debe decidir cuál se corrige.

| Tema | En las páginas (correo) | En binvank.io hoy |
|---|---|---|
| Margen de cambio | 5 bps (0,05 %) [C1] | "No anunciamos una tarifa de cambio"; la conversión aún no está disponible |
| Emisor | UAB Monavate, autorizada por el Banco de Lituania [C1] | En /riesgos y /privacy, la identidad del emisor europeo está "pendiente de confirmación" |
| Carga | SEPA, EURe, USDC, USDC.e, GBPe y rampas [C1], siempre como "cuando esté disponible" | Solo USDC.e y EURe V2 en Gnosis Chain; sin transferencias bancarias; "no recomendamos depositar durante el prelanzamiento" |
| Disponibilidad de la wallet | Lista de espera para todo [C1] | "Wallet disponible en España" con botón "Crea tu Wallet" |
| Países | España y EEE [C1] | La oferta se enfoca en latinos residentes en España |
| Tipo de tarjeta | Visa débito virtual [C1] | /riesgos dice "Visa Debit prepago" |
| Saldo y tarjeta | "Tu saldo está en tu wallet" y Spending Safe asociado [COPY] | "La wallet y la futura cuenta de gasto son independientes"; recibir fondos no recarga la tarjeta |
| Recuperación | "Te explicamos tu método de recuperación" [COPY] | La recuperación "no está garantizada" |

Además, /riesgos y /privacy ya responden, pero las dos dicen "borrador para revisión Legal". El aviso de la CNMV enlaza a /riesgos y la casilla enlaza a /privacy: deben estar en versión final antes de enviar tráfico.

## 2. Fuente de cada afirmación numérica o legal

| Afirmación | Dónde | Fuente | Valida |
|---|---|---|---|
| Margen de cambio de 5 bps = 0,05 % | Las tres | [C1], [C2] | Alejandro y Gnosis Pay, por el choque con la web |
| 500 € → 0,25 €; 1.000 € → 0,50 €; 3.000 € → 1,50 € | Freelancers | Cálculo de MAT: importe × 0,0005. Solo el margen | Alejandro |
| Aplican tasas de red en operaciones internacionales o multidivisa | Las tres | [C1] | Gnosis Pay |
| El cajero no aplica; tarjeta 100 % virtual en Fase 1 | Wallet y tarjeta | [C1] | Gnosis Pay |
| NIF B24795155; no es entidad de crédito ni de dinero electrónico | Las tres, pie | [C1], literal | Validado por Alejandro |
| UAB Monavate emite; Gnosis Pay Co Ltd gestiona el programa y aporta la infraestructura | Las tres | [C1] | Gnosis Pay y Monavate |
| Aviso de criptoactivos, Circular 1/2022 de la CNMV | Las tres, pie | Texto de [COPY], mantenido por [C1] | Validado; falta /riesgos en versión final |
| España y EEE, mayores de 18 años, jurisdicciones sancionadas | Las tres, preguntas | [C1], literal | Validado por Alejandro |
| Documentos, Sumsub y fuente de fondos | Las tres, preguntas | [C1], literal | Validado por Alejandro |
| Compatible con Apple Pay y Google Pay | Tarjeta y freelancers | [C1] | Gnosis Pay y Monavate |
| Carga por SEPA, EURe, USDC, USDC.e, GBPe o rampas | Wallet y freelancers | [C1]. [C2] decía "EUROe"; se usó la lista más reciente | Alejandro y Gnosis Pay |
| Los activos se mantienen en un Spending Safe autocustodiado; tú autorizas | Las tres | [COPY] | Gnosis Pay |
| No prometemos fondos asegurados | Wallet y freelancers | [C2], nota sobre el FGD | Legal de Binvank |
| USDC sigue al dólar y EURe al euro | Wallet y freelancers | [WEB] | Alejandro |
| No hace falta un depósito previo para crear la cuenta | Wallet | [COPY] | Alejandro |
| No hay tarjeta física por ahora | Tarjeta | [COPY], [C1] | Gnosis Pay |

## 3. Textos que necesitan una decisión de Alejandro o Legal

1. **Casilla de consentimiento.** El correo da la instrucción, pero no una frase cerrada. Quedó con sus palabras: "Acepto expresamente los GP Service Terms y la Política de Privacidad en su versión aplicable a España / EEE."
   - Falta la URL de los GP Service Terms. Hoy es texto sin enlace, y no se puede pedir que alguien acepte algo que no puede leer.
   - El correo la pide para "flujos de registro/alta". Confirmar si también aplica a una lista de espera.
   - No autoriza correos comerciales. Si la lista recibirá una secuencia de marketing, Legal debe decidir si hace falta una casilla aparte. El contrato actual de campos solo tiene `consent`.
2. **Aviso bajo el formulario** (responsable y finalidad de los datos): lo redactó MAT. Lo valida Legal.
3. **Aviso de cookies:** texto de MAT. Confirmar que /cookies cubre Google Tag Manager, GA4 y los píxeles que se usen en estas páginas.
4. **Errata en el texto literal de documentos.** El correo dice "(DNI, NIE/ o pasaporte)". Se dejó igual en las preguntas. Sugerencia: "DNI, NIE o pasaporte".
5. **"Disponible para residentes en España y el EEE"** es literal, pero convive con "Próximamente". Sugerencia: "Estará disponible para...".

## 4. Preguntas reales que quedaron sin responder

| Pregunta [C2] | Qué falta |
|---|---|
| ¿Puedo conseguir y usar una tarjeta sin tener cuenta bancaria? | Un sí o un no expreso. Es la oportunidad SEO más clara: "tarjeta prepago sin cuenta bancaria", 1.000 búsquedas/mes, dificultad 29 [KW]. La tarjeta es débito, así que no se usó "prepago" |
| Diferencia entre autocustodia y stablecoins **bajo la ley MiCA** | Se respondió la diferencia; falta el texto legal sobre MiCA |
| ¿Cuánto tarda en acreditarse el saldo? | Tiempos por SEPA, stablecoins y rampas. Solo se respondió cómo se recarga |
| ¿Cómo se añade a Apple Pay o Google Pay? | Pasos reales en la app. Solo se respondió la compatibilidad |
| ¿Por qué la tarjeta virtual tiene dos números? ¿Qué pasa si pierdo el móvil o me roban los datos? | Explicación técnica, proceso de bloqueo y canal de soporte. Solo se respondió la pérdida de acceso |
| ¿Cómo enviar dinero entre España y Latinoamérica más rápido y barato que en una remesadora? | Confirmar si habrá envíos, y un dato que respalde la comparación. La web dice que hoy no hay |

Para la página de freelancers faltan también:
- Si un cliente del exterior puede pagar directamente a la wallet.
- Qué sirve como prueba de fuente de fondos para un autónomo.
- Si habrá un historial descargable para declarar.

## 5. Lo que se dejó fuera a propósito

- **Bono de 5 € con carga de 20 €.** Aparece en [C1], pero el brief de kickoff lo condiciona al aval de Visa y de legal.
- **Fotos de la tarjeta física del brandbook.** La Fase 1 es solo virtual. Se usó la tarjeta dentro de la pantalla de la app, con "Imagen ilustrativa".
- **Cifras de límites, fecha de lanzamiento, testimonios y calificaciones.** No hay fuente publicable.
- **"Sin que BINVANK pueda retenerlos ni congelarlos"** [C2]. Choca con la regla de marca de no prometer que nadie puede bloquear.

## 6. Revisión de Gnosis Pay y Monavate

Alejandro envía los enlaces de staging a Gnosis Pay y ellos lo validan con Monavate y Visa. Plazo estimado: 24 a 48 horas hábiles [C1]. Que revisen en especial:
- El logo de Visa en la pantalla de la app de `tarjeta.html`, según el manual de marca de Visa.
- La mención de Apple Pay y Google Pay (solo texto, sin logos).
- La descripción de quién hace qué y de las vías de carga.
- El margen de 0,05 % y los ejemplos en euros.

## 7. Para publicar

- [ ] Cuadro final de tarifas (Alejandro lo enviará). Va en el bloque de costes de las tres páginas.
- [ ] URL finales: añadir `canonical` y quitar `noindex`.
- [ ] `ENDPOINT` del formulario, en el bloque de configuración al inicio de cada archivo. El destino debe aceptar POST JSON desde el dominio de la página (CORS). `country` viaja como código de dos letras (ES, FR...).
- [ ] Contenedor GTM propio de Wallet: cambiar `GTM_ID` y poner `GTM_ENABLED=true`. GTM solo carga después de "Aceptar"; quien rechaza no genera datos en GA4.
- [ ] Consentimiento por escrito de Gnosis Pay.
- [ ] Google Ads: la verificación de servicios financieros sigue en trámite [C1].

## 8. Decisiones de MAT que JP debe conocer

- **Paleta.** El brief interno dice #0A1B33, #8081FF y #F4F4F4, que es la propuesta del PDF de identidad. El brandbook usa #011A34, aguamarina #00A9AF y #F9F9F9, igual que los logos. Se siguió el brandbook. Conviene revisar que las demás piezas de Wallet usen la misma.
- **Formulario.** El copy del 1-dic pedía también teléfono, idioma y canal preferido. Se usaron solo los campos del contrato común.
- **País.** La lista solo incluye España y el EEE, porque nadie más puede usar el servicio.
- **Titulares de la variante.** "Cobras del exterior. Tú decides desde tu wallet." y el resto de sus textos propios son nuevos: Alejandro no los ha visto.
- **SEO.** `tarjeta.html` apunta a "tarjeta virtual" (1.900 búsquedas/mes, dificultad 54) y `wallet.html` a la familia "wallet" (27.100, dificultad 62) desde la autocustodia en español [KW]. El estudio no trae búsquedas de wallet para freelancers; esa página depende más de la pauta que del orgánico.
