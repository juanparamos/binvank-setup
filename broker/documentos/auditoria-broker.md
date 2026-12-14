# Auditoría de las piezas de Binvank Broker

Interno MAT, 8-dic-2026. Las piezas siguen en vista previa, para revisión de JP. Nada se publicó ni se envió.

**Fuentes**
- **PG 1-dic**: respuesta de Philippe del 1-dic-2026, hilo 1a2301f7840a4c48. Es la más reciente y manda.
- **PG 25-nov**: respuesta de Philippe del 25-nov-2026, hilo 1a209f01d46b48ac.
- **Copy**: copy que JP envió a Philippe el 1-dic.
- **Brief**: Brief de Kickoff Broker (Drive), con número de pregunta.
- **Web**: binvank.com/es, leída el 8-dic.
- **FSC**: registro público opr.fscmauritius.org, consultado el 8-dic.
- **Brandbook**: manual de marca de Broker.

**Veredictos:** coincide · corregido · sin respaldo · contradice · por decidir (falta criterio o decisión del cliente; no se cambió).

| Pieza | Veredicto |
|---|---|
| traders.html | No lista |
| ib.html | No lista |
| inversionistas.html | No lista |
| B1 Bienvenida | Lista con validaciones |
| B2 Costos y ejecución | Lista con validaciones |
| B3 Retiros | No lista |
| B4 Reactivación | Lista con validaciones |
| Mapa de flujos | Lista con validaciones, como documento de revisión |

Todas comparten un bloqueo: falta constancia del visto bueno de la FSC y de Compliance.

## 1. Afirmaciones comunes a las tres páginas

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Binvank (Mauritius) Ltd, Investment Dealer, 26 de junio de 2026 | FSC: «BINVANK (MAURITIUS) LTD · 26/06/2026 · SEC-2.1B Investment Dealer (Full Service Dealer excluding Underwriting)» | Coincide |
| «Investment Dealer, N.º GB26206273» | Brief 1.2: «bajo la Licencia Nº GB26206273». Web: «El número de la Investment Dealer Licence es GB26206273». Pero la tabla de licencias del Brief 8 dice: «GLOBAL BUSINESS LICENCE Licence No: GB26206273 Code: FS-4.1», y la licencia de Investment Dealer es SEC-2.1B. La ficha de la FSC no muestra números | Contradice una de sus propias fuentes: bloquea hasta ver los certificados |
| Mostrar la licencia | Brief 8: «si, pero primero con el VoBo de la FSC» | Por decidir: bloquea |
| Domicilio | FSC: «4th Floor, The Docks 4, The Docks, Caudan C/o Renark Management Solutions Ltd Port Louis, Mauritius». La página decía «The Docks 4, Caudan, Port Louis, Mauricio» | Corregido, en la ficha visible y en el JSON-LD |
| «abre "Register of Licensees" y busca Binvank por nombre. Ahí ves el tipo de licencia, la fecha y el domicilio» | FSC: la búsqueda por nombre devuelve la ficha; el domicilio está en el detalle de la fila | Coincide |
| Remitir al registro de la FSC | PG 1-dic: «voy a preguntar al asesor si pordemos hacer ese tipo de enlace con la FSC. Ellos son muy complicados». Las páginas dan la instrucción, sin enlace directo | Por decidir |
| Enlace «Información regulatoria de Binvank» | Carga bien, pero el botón al registro dentro de esa página de Binvank abre «404 – Page Not Found» | Por decidir: lo corrige Binvank en su web |
| La licencia no equivale a una autorización local en AR, CO o MX | Web, inicio: «Esta licencia no equivale a una autorización local en México, Argentina o Colombia» | Coincide |
| Director de Operaciones: Philippe Grosjean | Brief, datos de quien diligencia: «Director Operaciones». No hay autorización expresa para publicar nombre y cargo | Por decidir |
| Retiros: cripto 1 a 24 h, banco 2 a 5 días hábiles, tarjeta 3 a 7 días hábiles | PG 1-dic: «Criptomonedas: Entre 1 y 24 horas», «Transferencia bancaria: De 2 a 5 días hábiles», «Tarjeta de crédito/débito: De 3 a 7 días hábiles» | Coincide con PG 1-dic |
| Los mismos tiempos frente a su web | Web, client-funds-policy: «1–3 días hábiles»; crypto-funding-policy: «1-24 horas hábiles»; inicio: «generalmente en un día hábil» | Contradice la web: Binvank debe igualarla |
| KYC completo y posible revisión | PG 1-dic: «pueden estar sujetas a revisiones de seguridad» | Coincide |
| Retiros por banco y tarjeta | Brief 2.3: «por el momento solo depósito en cripto USDC, USDT, BTC», con retiro por la misma vía. La web sí lista transferencia y tarjeta | Por decidir: bloquea |
| No se garantizan ganancias | PG 25-nov y Brief 8 | Coincide |
| Advertencia de riesgo completa | Brief 8.4. Texto literal; el «usted» es del texto legal | Coincide |
| Porcentaje de cuentas que pierden | Brief 6.4: «Entre el 70% y el 80% de las cuentas de inversores minoristas pierden dinero». No aparece en ninguna pieza | Por decidir |
| Países restringidos del pie | Brief 5.3 y web, restricted-jurisdictions. La lista completa va enlazada | Coincide |
| Países del formulario: AR, CO, MX y 14 más | Ninguno figura por nombre en la lista restringida. Brief 6.7 excluye países en «listas negras/grises del GAFI»; Bolivia requiere revisión | Por decidir |
| Mayores de 18 años | Brief 8.6 | Coincide |
| Casilla única y obligatoria: responder más correos comerciales | Brief 13.3: «mediante casillas opcionales, separadas por canal y no premarcadas» | Contradice el brief; por decidir con legal |
| Aviso de cookies: Aceptar o Rechazar | Brief 8.12: «aceptar, rechazar o configurar… por categoría», con registro de preferencias | Contradice el brief; por decidir |
| Botones sobre fondo claro | Brandbook p. 14: fondo blanco, botón azul profundo. Eran lavanda | Corregido |
| Títulos en peso 500 | Brandbook: Red Hat Display Bold. El home de referencia usa 500 y 600 | Por decidir (diseño) |

## 2. traders.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Raw, 20 USD por millón | PG 1-dic: «podemos dejar 20usd por millón». Web igual | Coincide |
| «2 USD por cada 100.000 USD operados» | Cálculo correcto. Brief 1.4: comisión «en cada apertura y cierre», así que abrir y cerrar costaría 4 USD | Por decidir: confirmar si es por lado |
| Elite, 12 USD por millón | Brief 2.8: «12 USD por millón en Elite». Web agrega descuentos por volumen | Coincide |
| Spread desde 0,0 pips en Raw y Elite | Brief 2.8 y copy | Coincide |
| Start sin comisión | PG 25-nov: «cuentas Estándar donde no pagas comisión». Web: Start, 0 USD | Coincide |
| Pro: «Spread reducido más comisión por volumen» | Web: «10 USD/million + small markup» | Por decidir: falta la cifra |
| Stocks: «Comisión desde 0,05 %» | Web: «Variable, with markup», US 0.05 %, EU 0.08 %, Asia 0.10 %, ETF 0.05 % | Por decidir: cifra correcta, pero omite que el spread lleva markup |
| Pro BTC: «Funciona como las demás cuentas. Cambia la divisa» | PG 1-dic: «La BTC funciona como las otros, solo que es un cambio de divisa». Web: raw más 10 USD por millón | Coincide; falta la cifra |
| «Una sola tabla con el costo de cada tipo de cuenta» | Pro y Pro BTC no tienen cifra | Por decidir: se resuelve al completar la tabla |
| «Las condiciones que ves son las que aplican» | Web, /trading: «CONDICIONES INDICATIVAS. LA DISPONIBILIDAD PUEDE VARIAR SEGÚN JURISDICCIÓN Y CLASIFICACIÓN DEL CLIENTE» | Contradice la web; por decidir |
| Sin depósito mínimo | Copy y web: desde 100 USD. PG 25-nov: «[50 / 100 USD]». Se omitió por regla interna | Por decidir |
| 80 a 85 ms de latencia | PG 1-dic: «La latencia esta de 80ms/85ms». Su captura: proxy 80 ms y servidor 90 ms, solo ida | Coincide con el texto y contradice la captura; por decidir |
| «Las órdenes se transmiten y cubren con proveedores de liquidez institucionales» | Web, order-execution-policy §3: «La Compañía… actúa como contraparte del cliente. Las órdenes se transmiten y cubren…». La página omite la primera parte | Por decidir: bloquea |
| Deslizamiento simétrico | Web, política de ejecución; Brief 2.8: «slippage positivo/negativo simétrico» | Coincide |
| Level II y marca de tiempo al milisegundo | Brief 2.8: «registra la marca de tiempo exacta al milisegundo» | Coincide |
| Sin comisión interna por depositar o retirar | PG 25-nov y Brief 2.3. Client Agreement: los costos «Pueden incluir… comisiones de retiro y comisiones de inactividad» | Coincide con PG; contradice el contrato publicado |
| El capital sale por la misma vía | PG 25-nov; Brief 2.3; web, /deposits | Coincide |
| Fondeo en USDT, USDC o BTC | Brief 2.3 | Coincide |
| «webinars en vivo» | Brief 2.5: «periódicos». Brief 10.5: «Hoy no se esta produciendo… el objetivo es hacer webinars». La web solo muestra fechas de mar-abr 2026 | Contradice parte del brief; por decidir |
| Referidos de un solo nivel | Copy y web. Brief 9.6: «IB de nivel 1, en validación» | Coincide |
| Mismas cuentas; cambian los medios de pago | Brief 5.5 | Coincide, con la salvedad «indicativas» de la web |
| Documentos para verificarse | Copy y Brief 2.2 | Coincide |
| Contacto por WhatsApp después del registro | Brief 11.4: menos de 24 h. La página no promete plazo | Coincide; falta el número oficial |
| Demo gratuita; la real puede diferir | Web, términos de la demo | Coincide |

## 3. ib.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Programa abierto a solicitudes | Brief 9.1: «esta en construcción/validación». La web ya recibe solicitudes en /partners/apply | Por decidir: bloquea |
| Comisión recurrente, panel en tiempo real, apoyo comercial | PG 25-nov: «comisiones muy competitivas y recurrentes por el volumen…, pagos puntuales, un panel… en tiempo real y el apoyo directo de nuestro equipo comercial» | Coincide |
| Un solo nivel | Web, Direct IB. También existe Hybrid IB, con CPA | Coincide; por decidir si se menciona Hybrid |
| Sin participar en las pérdidas | Web: «No representa una participación en pérdidas de clientes» | Coincide |
| Revisión comercial y de Compliance | Web, /partners/apply | Coincide |
| Reglas básicas del IB | Web, conflicts-of-interest §6: «Los Introducing Brokers deben divulgar su relación comercial… a los clientes referidos». No está entre las reglas | Por decidir: conviene agregarla |
| Costos de Start y Raw, y tiempos de retiro | Igual que en traders | Coincide |
| Depósito sin acreditar, KYC sin activar, acceso a cTrader | PG 25-nov | Coincide |
| Sin sucursales físicas, soporte en español | PG 25-nov | Coincide |
| Solicitud de IB (enlace) | Carga y su formulario incluye los 17 países | Coincide |

## 4. inversionistas.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Qué pagas en PAMM | Web, PAMM: «Comisión de éxito, cualquier comisión de gestión y los costes de trading». La página solo nombraba la comisión de éxito | Corregido |
| «revisa los costos… publicados en esta página» | Esta página no tiene tabla de costos | Corregido: «revisa qué pagas en cada opción…», en la pregunta visible y en el JSON-LD |
| PAMM disponible | Brief: en fase de despliegue. Web: se ofrece a clientes verificados | Por decidir |
| Comisión de Binvank en copy y PAMM | Brief 1.4: «percibe un porcentaje operativo administrativo». La página no lo menciona | Por decidir |
| Copy: decides, detienes cuando quieras, comisión de éxito | Web, /copy-trading/follower | Coincide |
| PAMM: ciclos de reembolso y preavisos | Web, /pamm/investor | Coincide |
| Binvank no gestiona capital ni asesora | Web: «régimen solo de ejecución: Binvank no gestiona fondos…» | Coincide |
| Retiro a cualquier hora con margen libre | PG 25-nov: «siempre que tengas margen libre» | Coincide |
| Definiciones de CFD y drawdown | Redacción de MAT, correcta | Sin respaldo del cliente; que la lea Compliance |

## 5. Correos (.html y .txt)

| Pieza | Afirmación | Fuente y cita | Veredicto |
|---|---|---|---|
| B1 | «accedes a forex, oro, índices… y criptomonedas» | El producto es CFD; las páginas dicen «mediante CFD» | Corregido: «operas CFD sobre…» |
| B1 | Entidad, regulador, licencia | Sección 1 | Coincide, sujeto al visto bueno de la FSC |
| B2 | «cuenta estándar» | La cuenta publicada se llama Start | Corregido |
| B2 | «0.0 pips» | Las páginas dicen «0,0 pips» | Corregido |
| B2 | Raw 20 USD por millón; latencia 80–85 ms | PG 1-dic | Coincide; mismas dudas que en traders |
| B3 | Tiempos, KYC y revisión | PG 1-dic: «requerirá una revisión manual por parte del equipo de cumplimiento» | Coincide |
| B3 | Retiros por banco y tarjeta; sin comisión interna | Brief 2.3 y Client Agreement | Por decidir: bloquea |
| B4 | Último correo de la serie, contesta una persona | El flujo termina ahí. Falta asignar a quien responde | Coincide; depende del buzón |
| Los 4 | Botón lavanda sobre blanco | Brandbook p. 14 | Corregido: azul profundo con texto claro |
| Los 4 | Logo | URL marcadora `LOGO-POR-SUBIR.example` | Pendiente de montaje |
| Los 4 | «BINVANK» | Las páginas escriben «Binvank»; el brandbook, «BINVANK» | Por decidir |
| Los 4 | Enlaces de registro, privacidad y jurisdicciones | Cargan bien | Coincide |

## 6. mapa-de-flujos-broker.html

| Afirmación | Fuente y cita | Veredicto |
|---|---|---|
| Ocho etapas | PG 25-nov, imagen | Coincide |
| Etapa 8: definición que «fije BINVANK» | Brief 11.1: «genera una operación al menos una vez en los últimos 30 dias» | Corregido, marcada por confirmar |
| Dirección legal por confirmar | Ya consta en la FSC | Corregido: se incluye |
| Los contactos entran por «un formulario de GHL» | Las páginas traen formulario propio, sin conectar | Corregido en el resumen y en el disparador |
| Parte G: solo describe entrada manual, formulario de GHL o plataforma | El formulario propio envía JSON a una URL por definir | Por decidir: falta el paso técnico |
| Flujo 02 con dos nombres | «Bienvenida, nurturing y reactivación» y «Bienvenida Broker» | Corregido: «02 · Bienvenida Broker» |
| Vistas previas B1 a B4 | Comparadas con los .html: iguales, salvo el logo | Corregido junto con los correos |
| Quien deja datos entra como «Lead captado» | PG 25-nov: MQL es quien «solicita información» | Por decidir |
| Fuera de AR, CO y MX espera validación hasta 14 días | La página promete «te escribirá» a los 17 países | Contradice; por decidir |
| Tareas de KYC y bienvenida | Brief 13.6: ya existen un recordatorio de KYC y un WhatsApp de bienvenida | Por decidir: evitar duplicados |

## 7. Comprobaciones técnicas después de corregir

- Las 3 páginas, los 4 correos y el mapa se abrieron en Chrome a 1440 y 390 px: sin desbordes ni anclas rotas, y sin errores de JavaScript.
- Las 11 preguntas visibles de cada página son idénticas a las del JSON-LD.
- El formulario valida los cuatro campos, muestra la confirmación de vista previa y no envía datos. El rechazo de cookies y el paso de UTM funcionan.
- En vista previa también se emite `generate_lead`. No debe contarse ni activarse GTM hasta conectar el formulario.
- Las imágenes quedaron intactas: mismas huellas antes y después de mis cambios.
- No se probó el envío real, GTM activo ni la vista en Gmail u Outlook.

## 8. Comparación con pendientes-broker.md

Se leyó al final. Coincide en lo principal. Esta auditoría agrega:
- El contrato publicado que admite comisiones de retiro e inactividad.
- La casilla y las cookies frente a lo que pide el brief.
- «Webinars en vivo» sin producción actual.
- El deber del IB de divulgar su relación comercial.
- La comisión de Binvank en copy y PAMM.
- El dato del 70 al 80 % de cuentas que pierden.
- El choque entre los 17 países del formulario y los tres que pasan el flujo.

De ese archivo tomé dos datos que no verifiqué por mi cuenta: que las fotos de Philippe llevan marca de IA en sus metadatos y que el formulario de IB admite países restringidos en el pie de la web.

## 9. Fuera del alcance, sin tocar

- `banco-preguntas-broker.html` todavía dice «cuenta estándar» y «0.0 pips».
- Las plantillas de GHL broker-01 a broker-04 conservan la versión anterior si se cargaron antes de las 12:00 del 8-dic.

## Revisión de material DOZ, 8-dic-2026 (tarde)
- Broker: capa de marca aplicada a las 3 páginas (texturas 02, 03, 04 y 06, iconos 3D, tarjetas de vidrio, luz índigo en fotos, fecha de corte 1-dic en datos principales y retiros). Respaldo: respaldo-broker-antes-marca-doz.
- Píxel creado: 1353187346880037 "Binvank Broker - Landings" (cuenta 2224491851433011). Wallet: 1172278635167406, creado por JP el 8-dic y conectado en el contenedor.
- Reunión 27-nov: Alejandro dijo que Wallet arranca solo en España y que su partner tecnológico debe revisar las piezas antes de lanzar.
- DOZ lista «Margen de cambio del 0,05 %» como claim en validación (no usar aún); está en las 3 páginas de Wallet.
