# Binvank · Setup de adquisición

Repositorio privado de MAT Marketing con todo lo que se construyó para Binvank Wallet y Binvank Broker.

**Empieza aquí:** `00-traspaso/Binvank - Traspaso a Eunice y Auricel.pdf`. Ahí está el Gantt comparado con lo que se hizo y los 9 pasos que faltan, cada uno con su responsable.

## Dos empresas, nunca juntas

| | Wallet | Broker |
|---|---|---|
| Entidad | BINVANK WALLET ESPAÑA S.L. | BINVANK (MAURITIUS) LTD |
| Contacto | Alejandro Amézquita (alejandro.amezquita@binvank.io) | Philippe Grosjean (coo@binvank.com) |
| Técnico | Juan Osorio (tech@binvank.io) | por definir |
| Subcuenta GHL | U9JK8Yjom0NyDWmutW79 | OL6P1NdQ09YMQu9y6HQz |
| GTM / GA4 | GTM-5VWL83NJ / G-B3W288BK6C | GTM-TTLT2CX2 / G-BZFJ2DJM0Q |

Nunca copiar a Philippe en temas de Wallet ni mezclar piezas o configuración entre las dos.

## Carpetas

- `00-traspaso/`: documento de traspaso (HTML y PDF).
- `01-gantt/`: los dos Gantt que se enviaron al cliente.
- `wallet/` y `broker/`, cada una con:
  - `paginas/`: originales de las landings (GTM apagado y sin endpoint).
  - `para-subir/`: la versión que está en la vista previa, con GTM encendido y el formulario apuntando a `lead.php`.
  - `automatizaciones/`: mapa de flujos, banco de preguntas y correos.
  - `medicion-y-contenido/`: plan de medición, contenedor GTM, guía UTM, calendario y briefs.
  - `documentos/`: informe de pruebas, guía de Go High Level para la sesión, checklist, textos legales, pendientes y auditoría del copy.
- `publicacion/`: `lead.php` y los scripts para armar, probar y publicar. Lee `publicacion/LEEME.md` antes de tocar nada.

## Lo que no está aquí, a propósito

- Tokens de Go High Level y el archivo de configuración de `lead.php`. Se generan de nuevo en cada subcuenta (Settings › Private Integrations).
- Claves de las vistas previas (matmarketing.co/binvank-wallet y /binvank-broker).
- Datos personales de la migración de DataCRM. Ya están dentro de Go High Level.

## Vistas previas

- https://matmarketing.co/binvank-wallet/
- https://matmarketing.co/binvank-broker/

Usuario `Binvank`. La clave se pide por chat interno.
