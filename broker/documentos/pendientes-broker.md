# Binvank Broker · Pendientes y fuentes de las 3 landing pages

Interno MAT, 8-dic-2026. Páginas en vista previa, PARA REVISIÓN de JP: `traders.html`, `ib.html`, `inversionistas.html`.

Fuentes citadas:
- **[COPY]** correo de JP a Philippe, 1-dic (hilo 1a2301f7840a4c48)
- **[PG 1-dic]** respuesta de Philippe en ese hilo. Es la más reciente y manda sobre las demás
- **[PG 25-nov]** respuesta de Philippe con las preguntas reales (hilo 1a209f01d46b48ac)
- **[BRIEF]** Brief de Kickoff Broker (Drive), con el número de pregunta
- **[WEB]** binvank.com en español, leída el 8-dic
- **[FSC]** registro público de la FSC (opr.fscmauritius.org), consultado el 8-dic
- **[DOZ]** brandbook de Broker y home de referencia

## 1. Lo que frena la publicación

1. **Visto bueno de la FSC.** El brief pide su aprobación mínimo 10 días antes de publicar ([BRIEF] 8.5) y antes de mostrar la licencia (tabla de la sección 8). No hay constancia en los hilos de que las piezas se hayan enviado. Con ese plazo, el 11-dic no alcanza.
2. **Modelo de ejecución.** El copy y el brandbook dicen "NDD/ECN", "sin mesa de dinero" y "tu orden va al mercado". La política de ejecución publicada dice que la compañía "actúa como contraparte del cliente", es el "único centro de ejecución" y cubre las órdenes con proveedores de liquidez ([WEB] /legal/order-execution-policy, sección 3). **Las páginas usan solo lo que dice la política.** Philippe y legal deben definir la frase oficial.
3. **Fotos del equipo.** Los dos PNG que envió Philippe traen en sus metadatos (C2PA) la marca de imagen generada con IA de OpenAI. No se usaron: la página promete que todo se puede comprobar. Hace falta una foto real, mínimo de Philippe. Las personas que aparecen hoy son las fotos de marca del brandbook y no se presentan como equipo ni como clientes.

## 2. Lo que debe validar Philippe

| # | Tema | Qué dice la página | Qué confirmar |
|---|---|---|---|
| 1 | Latencia | "80 a 85 ms de latencia. Varía según tu conexión y ubicación" | Su texto dice 80/85; su captura muestra 80 ms (proxy London-103) y 90 ms (servidor), solo ida. Confirmar la cifra. La página no la presenta como tiempo de ejecución |
| 2 | Comisión Raw | "20 USD por millón, es decir, 2 USD por cada 100.000 USD operados" | El equivalente es un cálculo de MAT. Confirmar si la apertura y el cierre suman por separado |
| 3 | Pro | "Spread reducido más comisión por volumen" | La web publica 10 USD por millón. ¿La mostramos? |
| 4 | Pro BTC | "Funciona como las demás cuentas. Cambia la divisa" | Es su respuesta. La web agrega 10 USD por millón, spread sin markup y retiros solo por la red Bitcoin |
| 5 | Depósitos y retiros | Fondeo en USDT, USDC o BTC. Retiros por cripto, banco y tarjeta | El brief dice que hoy solo se deposita en cripto. Con la regla de la misma vía, confirmar qué métodos de retiro están activos en AR, CO y MX |
| 6 | Tiempos de retiro en la web | Los del 1-dic | El 25-nov eran otros (banco, 1 a 3 días) y binvank.com dice "generalmente en un día hábil". Conviene igualarlos |
| 7 | Comisión interna | Binvank no cobra por depositar ni por retirar | Confirmar que aplica a todos los métodos. La web lo afirma para depósitos en "métodos estándar" |
| 8 | Programa IB | Un nivel, comisión recurrente por volumen, panel en tiempo real, apoyo comercial, sujeto a aprobación. **Sin montos** | El brief dice que está "en construcción/validación", pero la web ya publica tarifas. Confirmar cuáles siguen vigentes y si se muestran |
| 9 | PAMM | Se presenta como opción, sujeta a país y perfil | El brief lo pone "en fase de despliegue"; la web lo ofrece a clientes verificados. Confirmar que está activo en AR, CO y MX |
| 10 | Condiciones | "Las condiciones que ves son las que aplican" y "Mismas cuentas en cada país admitido" | La web llama a sus condiciones "indicativas" y dice que pueden variar por jurisdicción |
| 11 | Países restringidos | EE. UU., Canadá, Reino Unido, UE, Cuba, Venezuela y "otras de la lista publicada" | La web tiene dos listas distintas: pie de página y /legal/restricted-jurisdictions. Además, el formulario de IB permite elegir países del pie, como China, India, Singapur o Filipinas. Unificar |
| 12 | Saldo | "Puedes perder más del capital invertido" | Sale de la advertencia legal. Si legal confirma la protección de saldo negativo, habría que ajustar ambas |
| 13 | Países del formulario | Argentina, Colombia y México primero, y 14 países más de Latinoamérica (Bolivia, Brasil, Chile, Costa Rica, Ecuador, El Salvador, Guatemala, Honduras, Nicaragua, Panamá, Paraguay, Perú, República Dominicana y Uruguay) | Es una selección de MAT. Ninguno figura por nombre en las dos listas de la web. Confirmar que se atienden todos y cruzarlos con la lista gris vigente del GAFI (revisar Bolivia), porque la web dice que ahí puede restringir servicios |
| 14 | Quién responde el formulario | "Déjanos tu correo y te escribimos", sin prometer un plazo | Definir quién escribe y desde qué buzón. El formulario no tiene campo de mensaje, así que la persona cuenta su duda al responder el primer correo: ese buzón debe recibir respuestas |
| 15 | Cargo | "Philippe Grosjean, Director de Operaciones" | Confirmar cargo y autorización para publicarlo |

**Textos por validar por legal (formulario y cookies):**
- Casilla, sin marcar y obligatoria: "Leí la Política de Privacidad y autorizo a Binvank Broker a usar mis datos para responderme y a enviarme correos sobre sus servicios." Una sola casilla cubre la respuesta y los correos comerciales. Legal debe decir si hay que separarlas y si el texto cumple las normas de datos de Argentina, Colombia y México.
- Nota: "Para mayores de 18 años que residan en los países de la lista. Responsable de tus datos: Binvank (Mauritius) Ltd. Puedes retirar tu autorización en support@binvank.com." La entidad y el correo salen de la Política de Privacidad publicada ([WEB], 1-jul-2026).
- Aviso de cookies: "Usamos cookies de medición y publicidad solo si las aceptas." Redacción de MAT, en línea con la Política de Cookies publicada.

**Enlace al registro de la FSC.** Philippe lo está consultando, así que las páginas explican cómo buscar sin enlazar. Dos datos útiles para él:
- El enlace al registro que tiene hoy el Trust Center de binvank.com abre un error 404. El registro está ahora en opr.fscmauritius.org.
- El registro se busca por nombre y muestra entidad, tipo de licencia, fecha y domicilio. **No muestra el número GB26206273.** El brief describe ese número como "Global Business Licence" (código FS-4.1) y la web como licencia de Investment Dealer (SEC-2.1B). Conviene confirmarlo contra el certificado.

## 3. Preguntas reales que quedan sin publicar

| Pregunta | Por qué falta |
|---|---|
| ¿Cómo sé que mi dinero está seguro con ustedes? | La respuesta se apoya en cuentas segregadas, pendientes de legal |
| ¿Qué pasa si Binvank quiebra? | Sin respuesta en el hilo; depende de segregación y seguro |
| ¿Cuál es el depósito mínimo? / ¿Puedo empezar con 50 o 100 dólares? | Quedó como "[50 / 100 USD]" |
| ¿Qué apalancamiento ofrecen? | Quedó como "[1:500 / 1:1000]". La web muestra 1:100 y 1:500 |
| ¿Trabajan con modelo A-book o B-book? | Sin respuesta en el hilo. Ver punto 2 de la sección 1 |
| ¿Qué diferencia tiene Binvank frente a Exness, HFM o XM? | Sin respuesta. Una comparación necesita evidencia objetiva ([BRIEF] 4.6) |
| ¿Qué hago si envié cripto por una red equivocada? | Sin respuesta en el hilo |

## 4. Fuente de cada afirmación numérica o legal

| Afirmación | Página | Fuente |
|---|---|---|
| Binvank (Mauritius) Ltd, Investment Dealer, 26-jun-2026, domicilio en The Docks 4, Port Louis | Las 3 | [FSC], coincide con [WEB] |
| Licencia N.º GB26206273 | Las 3 | [COPY], [BRIEF] 8, [WEB]. El número no aparece en [FSC] |
| La licencia no equivale a una autorización local en AR, CO o MX | Las 3 | [WEB] inicio |
| Retiros: cripto 1–24 h, banco 2–5 días hábiles, tarjeta 3–7 días hábiles, con KYC y revisión | Las 3 | [PG 1-dic] |
| Revisión manual en primer retiro o monto elevado | Traders | [PG 1-dic] |
| Sin comisión interna por retirar; red o banco pueden cobrar | Traders, inversionistas | [PG 25-nov], [BRIEF] 2.3 |
| Sin comisión interna por depositar | Traders | [COPY], [BRIEF] 2.3, [WEB] /deposits |
| El capital sale por la misma vía; el resto, por otro método a tu nombre | Traders, inversionistas | [PG 25-nov], [WEB] /deposits |
| Solicitud de retiro 24/7 con margen libre | Inversionistas | [PG 25-nov] |
| Raw, 20 USD por millón | Traders, IB | [PG 1-dic], [WEB] /trading |
| Elite, 12 USD por millón | Traders | [COPY], [BRIEF] 2.8, [WEB] /trading |
| Spread desde 0,0 pips en Raw y Elite, variable | Traders, IB (Raw) | [COPY], [BRIEF] 2.8, [WEB] inicio |
| Start sin comisión | Traders, IB | [COPY], [BRIEF] 2.8 |
| Stocks desde 0,05 % | Traders | [COPY], [WEB] /trading (EE. UU. 0,05 %, Europa 0,08 %, Asia 0,10 %) |
| Latencia 80 a 85 ms | Traders | [PG 1-dic] |
| Marca de tiempo al milisegundo, Level II | Traders | [COPY], [BRIEF] 2.8, [WEB] /plataformas (Level II) |
| Órdenes cubiertas con proveedores de liquidez; deslizamiento simétrico | Traders | [WEB] política de ejecución, secciones 3 y 8 |
| Demo gratuita; el real puede diferir | Las 3 (la salvedad, en traders) | [BRIEF] 2.4, [WEB] /trading |
| cBots, Open API, backtesting, web, escritorio y móvil | Traders, IB (plataformas) | [BRIEF] 2.1, [WEB] /plataformas |
| Academia gratuita y webinars | Traders, inversionistas (academia) | [BRIEF] 2.5, [WEB] |
| Documentos para KYC | Traders, inversionistas | [COPY], [BRIEF] 2.2 |
| Contacto por WhatsApp después del registro | Traders | [BRIEF] 11.4 |
| Comisión recurrente por volumen, panel, apoyo comercial | IB | [PG 25-nov] |
| Un solo nivel | Traders, IB | [COPY], [DOZ], [WEB] /partners/direct-ib |
| La comisión no participa en pérdidas; IB no autoriza a gestionar capital ni asesorar; material aprobado | IB | [WEB] /partners/direct-ib |
| Revisión comercial y de Compliance | IB | [WEB] /partners/apply |
| Copy: control del seguidor, comisión de éxito, estadísticas de operaciones ejecutadas | Inversionistas, traders (estadísticas) | [WEB] /copy-trading/follower |
| PAMM: reparto, comisión sobre nuevo beneficio, ciclos, sin garantía | Inversionistas | [WEB] /pamm/investor |
| Binvank no gestiona capital ni asesora | Inversionistas | [WEB] /copy-trading/follower y /pamm/investor |
| Sede en Mauricio, sin sucursales, atención en español | IB, inversionistas | [PG 25-nov] |
| Mayores de 18 años | Las 3 | [BRIEF] 8.6 |
| Advertencia de riesgo completa | Las 3 | [COPY] sección 16, texto exacto; igual en [BRIEF] 8.4 y [WEB] |
| Definiciones de CFD y drawdown | Inversionistas | Conocimiento general, redacción de MAT. Que la lea Compliance |

## 5. Cambios frente al copy del 1-dic

- **Retirado por reglas del brief común:** depósitos mínimos de cada cuenta, bono, cuentas segregadas, saldo negativo y seguro de capital. Philippe quiere hablar del seguro: entra cuando esté contratado y legal tenga la redacción.
- **Retirado por falta de respaldo:** latencia de 15 a 25 ms (corregida), fechas de corte (Philippe no las ve necesarias), "migración en 15 minutos", "sin cambios retroactivos", "aviso proactivo" del retiro (él indica que el estado se consulta en el panel), "PAMM con high-water mark" y "un equipo con cara y nombre".
- **Botón:** "Abrir cuenta", según el contrato entre piezas y el brandbook.
- **Formulario (sección 15):** va como opción secundaria, antes del cierre, para quien todavía tiene dudas. La acción principal sigue siendo "Abrir cuenta". Pide nombre, correo, país y autorización. Emite `form_start` y `generate_lead`, este último solo tras un envío válido.
- **"Para ti que..." (sección 11):** lo reemplazan las variantes por segmento.
- **WhatsApp como segundo botón:** falta el número oficial.

## 6. SEO

| Página | Title | Búsquedas que trabaja (keyword research, nov-2026) |
|---|---|---|
| Traders | Broker regulado con cTrader en español \| Binvank Broker | brokers regulados en Argentina (210/mes), Colombia (390) y México (390); territorio cTrader en español |
| IB | Programa IB para comunidades de trading \| Binvank Broker | El research no trae términos de IB. Página pensada para enlaces directos y alianzas |
| Inversionistas | Copy trading y PAMM en cTrader \| Binvank Broker | copy trading; "cfd que es" (AR 720, CO 590, MX 720) |

- No se usa "regulado en Colombia/México/Argentina" porque la licencia es de Mauricio.
- JSON-LD: entidad, página y preguntas visibles. Sin calificaciones ni reseñas.

## 7. Para publicar (MAT)

- Definir dominio o subdominio y agregar `canonical`, `og:url` e imagen para compartir.
- Quitar `noindex` solo con las aprobaciones completas.
- GTM de Broker ya puesto (GTM-TTLT2CX2), desactivado. Se activa con `GTM_ENABLED:true` en el bloque CONFIG, al final de cada archivo. Aun activado, solo carga después de Aceptar.
- Conectar el formulario: poner la URL en `const ENDPOINT=''`, debajo de CONFIG, en cada archivo. Envía un POST en JSON con `first_name`, `email`, `country` (dos letras), `consent`, `segmento`, `pagina_origen` y los 5 UTM. El receptor debe permitir CORS desde el dominio final y responder 2xx solo si guardó el contacto.
- En vista previa, con ENDPOINT vacío, `generate_lead` también se emite. No contar esos eventos como leads ni activar GTM en pauta antes de conectar el formulario.
- El aviso de cookies ya está: Aceptar y Rechazar iguales, elección recordada y "Cambiar mis cookies" en el pie. Falta probarlo con el contenedor real y sus etiquetas.
- Los UTM llegan hasta /es/auth/sign-up del portal. Falta confirmar con Juan Osorio que B2Core los guarde con el registro.
