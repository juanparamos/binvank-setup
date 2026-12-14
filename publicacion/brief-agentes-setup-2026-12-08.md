# Brief común · Setup Binvank (interno MAT, 8-dic-2026)

## Qué es
MAT Marketing entrega a Binvank el Setup de adquisición Mes 1. Todo queda EN VISTA PREVIA, PARA REVISIÓN de JP. Son DOS empresas separadas, sin promoción cruzada entre ellas:
- **Broker** = BINVANK (MAURITIUS) LTD, licencia FSC GB26206273. Lidera Philippe Grosjean.
- **Wallet y Tarjeta** = BINVANK WALLET ESPAÑA, S.L. Lidera Alejandro Amézquita.

## Límites
- Solo archivos locales. No enviar correos, no publicar ni subir nada, no tocar Go High Level (lo maneja la sesión principal; además, el MCP leadconnector es de otro cliente).
- No inventar cifras, testimonios, logos de aliados, calificaciones ni fechas. Dato sin fuente: no va en la pieza y se reporta como pendiente.
- No abrir la carpeta "CRM importacion 2026-12-08" (datos personales).
- Escribir solo en la carpeta propia asignada.

## Fuentes (leer las que toquen)
Gmail, con ToolSearch "select:mcp__claude_ai_Gmail__get_thread" (solo lectura). Manda lo último que respondió el cliente:
- Broker, copy completo + respuestas de Philippe: hilo 1a2301f7840a4c48
- Broker, cronograma, segmentos y preguntas reales: hilo 1a209f01d46b48ac
- Wallet y Tarjeta, copy completo + validaciones de Alejandro (pie legal, CNMV, textos exactos): hilo 1a2302366e8a44f5
- Wallet, plan, 10 preguntas reales y etapas del usuario: hilo 1a21e86bf0cd5726
Archivos en C:\Users\PERSONAL\Downloads:
- "Binvank Broker - Brandbook-20261208T154837Z-1-001\" (PDF, logos, fondos, fotos, íconos y Web\home-binvank-broker.html como referencia visual de la marca)
- "Binvank Wallet - Brandbook-20261208T155137Z-1-001\" (PDF, logos, SVG, fotos, íconos, montajes y Fuentes\ en ttf/otf). No abrir los .psd.
- "SEO-20261208T155612Z-1-001\SEO\" (keyword research: España para Wallet; Argentina, Colombia y México para Broker). No abrir el .mp4.
- "BINVANK Wallet · Benchmark y Públicos Objetivos.pdf", "Branding BINVANK Wallet · Identidad de marca.pdf", "Copy of Brief de Kickoff — BINVANK Wallet.docx.pdf"
Otras: propuesta "C:\Users\PERSONAL\Archivos\01 Clientes MAT\Binvank\Binvank Mes1 Plan Adquisicion USD.pdf"; alcance con criterios de aceptación "C:\Users\PERSONAL\OneDrive\Desktop\ai-os-main\Mat web\Binvank\binvank-setup-alcance.html"; notas del proyecto "C:\Users\PERSONAL\.claude\projects\c--Users-PERSONAL-OneDrive-Desktop-ai-os-main\memory\project_binvank_mat.md" (donde choque con los correos del cliente, mandan los correos). pdftotext está en Git Bash (usar -enc UTF-8).

## Marca
Red Hat Display (títulos), Poppins (texto), JetBrains Mono (cifras).
Broker: #011A34 azul profundo 60 %, #8080FF lavanda para lo que destaca, #F9F9F9. Territorio "Todo a la vista"; tono claro, con datos, de tú, sin velas, neón ni lujo.
Wallet: #0A1B33, #8081FF, #F4F4F4. Territorio "A tu nombre"; mensaje rector "Europa y Latinoamérica, conectadas desde tu wallet".

## Reglas de contenido
Broker: "Broker regulado por la FSC de Mauricio", nunca "banco"; advertencia de riesgo visible; sin prometer ganancias. Raw 20 USD por millón. Retiros: cripto 1–24 h, banco 2–5 días hábiles, tarjeta 3–7 días hábiles, sujetos a KYC y revisión. Latencia 80–85 ms. NO mencionar cuentas segregadas, protección de saldo negativo, seguro de capital, bonos ni depósito mínimo (sin confirmar). No dirigir a España/UE, EE. UU., Canadá, Reino Unido, Cuba ni Venezuela. Prioridad: Argentina, Colombia, México.
Wallet/Tarjeta: nunca "banco", "gratis", "rendimiento", "sin comisiones", "nadie puede bloquearte". FX 5 bps (0,05 %). Emisor UAB Monavate (Banco de Lituania). La tarjeta va como "Próximamente". Pie legal y aviso CNMV EXACTOS del correo de Alejandro. España + EEE, mayores de 18.
Español neutro de tú, frases cortas, sin tono de IA. Tono positivo hacia el cliente en los documentos.

## Contrato entre piezas (usar estos nombres tal cual)
Páginas: broker/traders.html, broker/ib.html, broker/inversionistas.html, wallet/wallet.html, wallet/tarjeta.html, wallet/wallet-freelancers.html
Conversión: Broker = botón "Abrir cuenta" a https://my.binvank.com/es/auth/landing conservando los UTM de la URL. Wallet y Tarjeta = formulario de lista de espera "Avísame cuando esté disponible".
Campos del formulario: first_name, email, country, consent (casilla sin marcar, obligatoria), y ocultos segmento, pagina_origen, utm_source, utm_medium, utm_campaign, utm_content, utm_term. En vista previa no envía a ningún servidor: un const ENDPOINT='' en un solo lugar, y si está vacío muestra la confirmación con el aviso "vista previa".
Valores de segmento: trader, ib, inversionista, latino_europa, freelancer, tarjeta.
Eventos en window.dataLayer: cta_click {cta_text, cta_location}, form_start, generate_lead (solo tras envío válido), sign_up_click (salida al registro de Broker), faq_open {question}, scroll_depth {percent: 25|50|75|90}. Todos llevan product (broker|wallet|card), page_variant (nombre del archivo sin .html) y segmento. Nunca enviar correo ni nombre al dataLayer.
GTM: marcador GTM-XXXXXXX desactivado por configuración; uno por empresa. Consentimiento: Consent Mode v2 con todo en "denied" por defecto; en Wallet, aviso de cookies con Aceptar y Rechazar al mismo nivel.
UTM: minúsculas, sin tildes, guion bajo. utm_campaign = producto_pais_objetivo_segmento_aaaamm.
Etapas CRM Broker: Lead captado, Lead interesado (MQL), Lead calificado (SQL), Oportunidad comercial, Cuenta registrada, KYC aprobado, Primer depósito (FTD), Cliente activo. Wallet: las etapas del hilo 1a21e86bf0cd5726; "KYC enviado" = envío en Sumsub.
Etiqueta "no contactar - país restringido" = nunca entra a ningún flujo.

## Calidad
HTML autocontenido (fuentes, imágenes y logos en base64, imágenes comprimidas a webp/jpg, idealmente < 3 MB), sin CDN. Responsive. Nada de aspecto genérico de IA: sin brillos, sin degradados decorativos, sin rejillas de tarjetas idénticas repetidas. Renderizar con Chrome headless a 1440 y 390 px, MIRAR las capturas con Read y corregir antes de entregar. Capturas y temporales van a %TEMP%, no a la carpeta de entrega.

## Reporte final (corto)
Rutas de los archivos, qué verificaste y cómo, qué quedó pendiente o dudoso, y qué afirmaciones necesitan validación del cliente.
