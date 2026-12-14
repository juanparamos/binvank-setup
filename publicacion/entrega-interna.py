# Genera el documento de traspaso interno de Binvank (para Eunice y Auricel)
import html, os, subprocess, sys

OUT = r"C:\Users\PERSONAL\OneDrive\Desktop\ai-os-main\Mat web\Binvank\Entrega interna"
NAME = "Binvank - Traspaso a Eunice y Auricel"
os.makedirs(OUT, exist_ok=True)
e = html.escape

OK, AJ, CL, MT = "ok", "aj", "cl", "mt"
LBL = {OK: "Hecho", AJ: "Hecho con ajuste", CL: "Depende del cliente", MT: "Pendiente MAT"}

def tabla(filas):
    h = []
    for frente, items in filas:
        h.append(f'<h4>{e(frente)}</h4>')
        for item, plan, st, nota in items:
            h.append(f'<div class="row"><div class="rt"><span class="it">{e(item)}</span>'
                     f'<span class="pl">{e(plan)}</span></div>'
                     f'<span class="st {st}">{LBL[st]}</span>'
                     + (f'<p class="nt">{nota}</p>' if nota else '') + '</div>')
    return "\n".join(h)

wallet = [
 ("01 Medir", [
  ("Accesos y cuentas de medición", "listo", OK, ""),
  ("Plan de medición", "30 nov", OK, "medicion-y-contenido/wallet/binvank-wallet-plan-medicion.html"),
  ("Estructura de UTMs", "1 dic", OK, "Guía y constructor en xlsx."),
  ("GTM de Wallet publicado", "2 dic", OK, "GTM-5VWL83NJ, encendido en la vista previa."),
  ("GA4 con eventos y conversiones", "3 dic", OK, "G-B3W288BK6C. <b>generate_lead</b> es evento clave. Consentimiento en denegado por defecto."),
  ("Tablero de adquisición", "9 dic", OK, "En Go High Level: «Adquisición Wallet», con datos de prueba."),
  ("Documento de QA", "10 dic", OK, "Informe de pruebas enviado el 9-dic. Alejandro lo recibió el 11-dic."),
  ("QA final sobre la página publicada", "11 dic", CL, "Se hace cuando publiquen en go.binvank.io."),
 ]),
 ("02 Capturar", [
  ("Arquitectura, segmento y wireframes", "30 nov – 2 dic", OK, "Segmento aprobado por Alejandro: latinos en España/Europa; variante freelancers."),
  ("Copy de página y variante", "2 dic", AJ, "Alcance final: <b>3 páginas</b> (Wallet, Tarjeta y Freelancers). El 11-dic se quitaron todas las tarifas por pedido de Alejandro."),
  ("Aprobación del copy", "4 dic", CL, "Hubo correcciones el 1, 2 y 9-dic, todas aplicadas. Falta el visto bueno escrito y el de Gnosis Pay."),
  ("Maquetación móvil y escritorio", "7 dic", OK, ""),
  ("Formulario a Go High Level + eventos", "7 dic", OK, "Probado: cada contacto llega con país, segmento, página y UTM."),
  ("QA móvil, escritorio y velocidad", "9 dic", OK, "En el informe de pruebas."),
  ("Visto bueno y publicación", "10 – 11 dic", CL, "Falta hosting de go.binvank.io (lo maneja tech@) y aprobación de Gnosis Pay."),
 ]),
 ("03 Sostener", [
  ("Subcuenta Binvank Wallet", "30 nov", OK, "Subcuenta propia, separada de Broker. Alejandro pide más separación: ver paso 2."),
  ("Etapas y mapa de flujos", "1 dic", OK, "Embudo de 7 etapas. Mapa en automatizaciones/wallet."),
  ("Perfiles de usuario del CRM", "2 dic", OK, "11-dic: Alejandro (admin, responsable de tareas) y Juan Osorio, tech@ (usuario). Invitados, crean su clave."),
  ("Copy de los correos", "2 dic", OK, "7 plantillas en GHL. Sin tarifas."),
  ("Dominio de envío verificado", "3 dic", CL, "mail.binvank.io agregado en GHL el 11-dic. Faltan los registros DNS (los carga Binvank)."),
  ("Configuración de flujos", "9 dic", OK, "7 flujos montados y probados el 8-dic. Quedan en <b>borrador</b>."),
  ("Prueba de punta a punta", "10 dic", AJ, "Hecha el 8-dic con contactos internos. Falta repetir la tarea ahora que tiene responsable."),
  ("Flujos activos", "11 dic", CL, "Se activan con dominio verificado y páginas publicadas."),
  ("Traspaso de accesos", "11 dic", MT, "Ver paso 9."),
 ]),
 ("04 Alimentar", [
  ("Banco de preguntas y objeciones", "2 dic", OK, "Sin tarifas desde el 11-dic."),
  ("Calendario y briefs", "4 – 7 dic", AJ, "12 piezas, 4-ene a 19-feb-2027 (publica desde el 15-ene). <b>Falta corregir el brief W07</b> y la regla del 0,05 %: ver paso 7."),
 ]),
]

broker = [
 ("01 Medir", [
  ("Plan de medición y UTMs", "25 – 26 nov", OK, ""),
  ("GTM y GA4", "1 – 4 dic", OK, "GTM-TTLT2CX2 + G-BZFJ2DJM0Q, encendidos en la vista previa."),
  ("Tablero de adquisición", "9 dic", OK, "«Adquisición Broker» en GHL; excluye los 935 negocios importados."),
  ("Documento de QA", "10 dic", OK, "Informe enviado a Philippe el 9-dic. Sin respuesta."),
  ("QA final sobre páginas publicadas", "11 dic", CL, ""),
 ]),
 ("02 Capturar", [
  ("Arquitectura y segmentos", "25 – 26 nov", OK, "Traders, IB e Inversionistas (Philippe, 25-nov)."),
  ("Copy, diseño y maquetación", "30 nov – 7 dic", AJ, "3 páginas, una por segmento, con la marca DOZ. Correcciones de Philippe del 1-dic aplicadas."),
  ("Formularios a Go High Level", "7 dic", OK, ""),
  ("QA y velocidad", "9 dic", OK, ""),
  ("Visto bueno y publicación", "10 – 11 dic", CL, "Falta visto bueno de Philippe, revisión de la FSC (mín. 10 días) y subdominio/DNS de binvank.com."),
 ]),
 ("03 Sostener", [
  ("Subcuenta, embudo y migración", "25 nov", OK, "Embudo de 8 etapas. DataCRM migrado: 960 contactos y 935 negocios; 47 en DND por país."),
  ("Mapa de flujos y correos", "27 nov – 2 dic", OK, "5 flujos y sus plantillas. Remitente aprobado: coo@binvank.com."),
  ("Perfiles de usuario del CRM", "27 nov", CL, "Se le pidió a Philippe el 8 y el 11-dic. Sin respuesta."),
  ("Dominio de envío", "3 dic", CL, "Falta el contacto que maneja el DNS de binvank.com."),
  ("Configuración y prueba de flujos", "9 – 10 dic", OK, "Probados el 8-dic, en borrador. Las tareas no tienen responsable."),
  ("Flujos activos y traspaso", "11 dic", CL, ""),
 ]),
 ("04 Alimentar", [
  ("Banco de preguntas, calendario y briefs", "27 nov – 4 dic", OK, "13 piezas, 4-ene a 19-feb-2027 (publica desde el 28-ene)."),
 ]),
]

pasos = [
 ("1", "Sesión de Go High Level con Wallet", "Eunice, con Auricel",
  "Lunes 14-dic. Alejandro dijo «10:00 a. m.» sin zona: confirmen si es Madrid (4:00 a. m. Colombia) o Colombia. La invitación aún <b>no está enviada</b>.",
  ["Enviar invitación de Meet de 60 min a alejandro.amezquita@binvank.io y tech@binvank.io. <b>Nunca</b> copiar a coo@binvank.com.",
   "Usar la guía «Binvank Wallet - Guía de Go High Level» (carpeta sesion-ghl): recorrido + ejercicio con los contactos de prueba.",
   "Grabar con notas de Gemini y mandarles el resumen."]),
 ("2", "Decisión de la cuenta madre", "Auricel",
  "Alejandro objetó que la invitación diga «BINVANK (MAURITIUS)» y pidió separación total. JP decidió <b>no</b> cambiar el nombre de la cuenta madre. El 11-dic se le ofreció: quedarse con la subcuenta actual (ya aislada) o trasladarla a una cuenta madre propia de Wallet (costo mensual de GHL a cargo de Wallet). Esperamos su respuesta.",
  ["Si se quedan: seguir con el paso 3.",
   "Si eligen traslado: Wallet contrata su cuenta madre; se pide a soporte de GHL el traslado de la subcuenta (conserva flujos, plantillas y contactos). Después hay que volver a invitar usuarios y volver a agregar mail.binvank.io, porque los registros DNS pueden cambiar."]),
 ("3", "Dominio de envío mail.binvank.io", "Eunice",
  "Ya está agregado en GHL Wallet. En Gmail de JP hay un <b>borrador sin enviar</b> para tech@ con los 5 registros (SPF, DKIM, CNAME y 2 MX). Esperar la decisión del paso 2 antes de enviarlo.",
  ["Enviar los registros a tech@ con copia a Alejandro. En Cloudflare deben ir con la nube gris (solo DNS).",
   "Cuando confirmen: GHL Wallet › Settings › Email services › Dedicated domains › Verify.",
   "Poner marketing@binvank.io como remitente con ese dominio."]),
 ("4", "Publicar en go.binvank.io", "Eunice, con apoyo técnico",
  "Binvank quiere las páginas en su hosting. El 11-dic se le preguntó a tech@ qué hosting usarán (necesita PHP 8: HTML + lead.php) y si dan acceso o prefieren el paquete. Sin respuesta.",
  ["Con la respuesta: subir las páginas y lead.php, con la conf de tokens fuera de la carpeta pública.",
   "Poner <code>vista_previa</code> en false (deja de marcar «prueba-mat»), autorizar el dominio nuevo en lead.php y agregar antispam y límite de envíos.",
   "Correr la revisión de medición y repetir el QA sobre las páginas publicadas.",
   "Antes de publicar: aprobación escrita de Gnosis Pay (la canaliza Alejandro, 24–48 h)."]),
 ("5", "Activar los 7 flujos de Wallet", "Eunice",
  "Solo con el dominio verificado y las páginas publicadas. Están en borrador y <b>no se publican sin acordarlo</b>.",
  ["Quitar del flujo 01 el control de «prueba-mat».",
   "Publicar los flujos 01 a 05 y hacer una prueba con un contacto interno.",
   "Avisarle antes a Alejandro: la prueba le crea una tarea y le llega la notificación."]),
 ("6", "Broker: destrabar a Philippe", "Auricel",
  "Sin respuesta desde comienzos de diciembre (páginas 8-dic, informe 9-dic, usuarios 8 y 11-dic).",
  ["Escribirle por el grupo de trabajo para pedir: usuarios y responsable de tareas, fecha de sesión, contacto de DNS de binvank.com, estado de la FSC y visto bueno de las páginas.",
   "Con eso, repetir los pasos 1, 3, 4 y 5 para Broker (guía «Binvank Broker - Guía de Go High Level»).",
   "Pendiente de él también: la decisión sobre DataCRM (ya migrado a GHL)."]),
 ("7", "Corregir el brief W07 de Wallet", "Auricel (contenido)",
  "El W07 trata «Qué significa 0,05 % de margen cambiario» y la regla general de los briefs aún menciona el 0,05 %. Binvank prohibió publicar tarifas hasta tener el cuadro aprobado.",
  ["Cambiar el W07 por otro tema del banco de preguntas y quitar el 0,05 % de las reglas.",
   "Actualizar el calendario xlsx y reenviarlo a Alejandro."]),
 ("8", "Borrar los contactos de prueba", "Eunice, con OK de JP",
  "Se usan en el ejercicio de la sesión. Se borran después.",
  ["Filtrar por etiqueta «prueba-mat» en cada subcuenta y revisar que ninguno tenga «datacrm» antes de borrar."]),
 ("9", "Traspaso de cuentas y accesos", "Auricel",
  "Compromiso del Gantt: todo queda bajo control de Binvank y MAT retira sus accesos.",
  ["GTM (GTM-5VWL83NJ y GTM-TTLT2CX2) y GA4 (G-B3W288BK6C y G-BZFJ2DJM0Q) se crearon en cuentas de MAT: dar admin a Binvank y luego salir.",
   "Go High Level: retirar el usuario de JP y borrar la integración privada «MAT Setup» de cada subcuenta.",
   "Correo marketing@: retirar el Authenticator de JP del 2FA.",
   "Documento de entrega de accesos por marca, firmado como recibo a satisfacción."]),
]

def pasos_html():
    h = []
    for n, t, quien, ctx, acciones in pasos:
        li = "".join(f"<li>{a}</li>" for a in acciones)
        h.append(f'<div class="paso"><div class="ph"><span class="pn">{n}</span><div><h3>{e(t)}</h3>'
                 f'<span class="who">{e(quien)}</span></div></div><p>{ctx}</p><ol>{li}</ol></div>')
    return "\n".join(h)

def cuenta(filas):
    c = {OK: 0, AJ: 0, CL: 0, MT: 0}
    for _, items in filas:
        for it in items: c[it[2]] += 1
    return c

cw, cb = cuenta(wallet), cuenta(broker)
def chips(c):
    return "".join(f'<span class="st {k}">{c[k]} {LBL[k].lower().replace("mat","MAT")}</span>' for k in (OK, AJ, CL, MT) if c[k])

doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAME}</title>
<style>
:root{{--ink:#0B1324;--mut:#5B6475;--line:#E3E6EC;--bg:#F6F7F9;--lima:#C8F545;--noche:#020E28}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 "Segoe UI",Inter,Arial,sans-serif}}
.wrap{{max-width:430px;margin:0 auto;padding:0 18px 40px}}
header{{background:var(--noche);color:#fff;padding:34px 0 26px}} .hin{{max-width:430px;margin:0 auto;padding:0 20px}}
header small{{letter-spacing:.14em;font-size:11px;color:#9FB0C8;text-transform:uppercase}}
header h1{{font-size:27px;line-height:1.15;margin:10px 0 10px;font-weight:700}}
header p{{color:#C9D3E2;margin:0;font-size:14px}}
.bar{{height:3px;width:44px;background:var(--lima);margin-top:16px}}
h2{{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin:34px 0 10px;border-top:1px solid var(--line);padding-top:16px}}
h2 b{{color:var(--ink)}}
h3{{margin:0;font-size:16px}}
h4{{margin:18px 0 6px;font-size:13px;color:var(--mut);font-weight:600}}
.card{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0}}
.card p{{margin:6px 0}}
.row{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:6px 0;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:flex-start;justify-content:space-between}}
.rt{{flex:1 1 60%;min-width:0}}
.it{{display:block;font-weight:600;font-size:14px}}
.pl{{font-size:12px;color:var(--mut)}}
.nt{{flex-basis:100%;margin:0;font-size:13px;color:#2B3445}}
.st{{font-size:11px;font-weight:700;padding:3px 8px;border-radius:20px;white-space:nowrap;display:inline-block}}
.st.ok{{background:#E7F7D2;color:#2F5D06}} .st.aj{{background:#E6F0FF;color:#1D4C9A}}
.st.cl{{background:#FFF1D6;color:#8A5300}} .st.mt{{background:#FFE1E1;color:#A01C1C}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}}
.paso{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0;page-break-inside:avoid}}
.ph{{display:flex;gap:12px;align-items:flex-start}}
.pn{{background:var(--noche);color:var(--lima);font-weight:700;border-radius:6px;min-width:28px;height:28px;display:grid;place-items:center;font-size:14px}}
.who{{font-size:12px;color:var(--mut)}}
.paso p{{font-size:14px;margin:10px 0 6px}}
.paso ol{{margin:0;padding-left:20px;font-size:14px}} .paso li{{margin:4px 0}}
ul.r{{padding-left:18px;margin:6px 0}} ul.r li{{margin:5px 0}}
code{{font-size:12px;background:#EEF0F4;padding:1px 4px;border-radius:4px}}
.kv{{font-size:13px}} .kv div{{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid var(--line);padding:6px 0}}
.kv span:first-child{{color:var(--mut)}} .kv span:last-child{{text-align:right;font-weight:600}}
.path{{font-size:12px;color:var(--mut);word-break:break-all}}
@media print{{body{{background:#fff}} .wrap{{max-width:none}}}}
</style></head><body><header><div class="hin"><small>MAT Marketing · Uso interno · 13 dic 2026</small>
<h1>Binvank: traspaso del Setup de adquisición</h1>
<p>Para Eunice y Auricel. El Gantt que enviamos, cómo se cumplió y qué falta para cerrar, paso a paso.</p><div class="bar"></div></div></header><div class="wrap">

<h2><b>En 30 segundos</b></h2>
<div class="card">
<p><b>Entrega comprometida:</b> 11-dic-2026. MAT terminó todo lo que podía construir. Lo que falta depende del cliente: dominio, hosting, aprobaciones y usuarios de Broker. Después vienen la activación y el traspaso de accesos.</p>
<p><b>Wallet</b> avanza y responde rápido. <b>Broker</b> está frenado: Philippe no responde desde comienzos de diciembre.</p>
</div>

<h2><b>Dos empresas, nunca juntas</b></h2>
<div class="card">
<p><b>Binvank Wallet</b> · BINVANK WALLET ESPAÑA S.L. (Madrid)<br>
Alejandro Amézquita, director: alejandro.amezquita@binvank.io (con punto)<br>
Juan Osorio, técnico: tech@binvank.io. Lo técnico va a tech@ con Alejandro en copia.</p>
<p><b>Binvank Broker</b> · BINVANK (MAURITIUS) LTD, regulado por la FSC de Mauricio<br>
Philippe Grosjean: coo@binvank.com. Coordina Broker y pagó la cuenta de Go High Level.</p>
</div>
<div class="card"><b>Reglas que no se rompen</b>
<ul class="r">
<li>Nada de Broker en Wallet ni al revés: correos, copias, piezas, configuración. <b>Nunca</b> copiar a Philippe en temas de Wallet.</li>
<li>Wallet: <b>no publicar porcentajes ni tarifas</b> hasta que aprueben el cuadro. Nunca «banco», «gratis», «rendimiento», «sin comisiones».</li>
<li>Wallet: medición solo en páginas de marketing. Nada de píxeles en la app ni datos de KYC o financieros a Google o Meta.</li>
<li>Los 12 flujos de GHL están en borrador: no se publican sin acordarlo.</li>
<li>Broker: toda pieza pasa por la FSC (mínimo 10 días) y no se pauta en España/UE, EE. UU., Canadá, Reino Unido, Cuba ni Venezuela.</li>
</ul></div>

<h2><b>Gantt vs. realidad · Wallet</b></h2>
<p class="pl">Gantt enviado a Alejandro el 27-nov: 27-nov → 11-dic.</p>
<div class="chips">{chips(cw)}</div>
{tabla(wallet)}

<h2><b>Gantt vs. realidad · Broker</b></h2>
<p class="pl">Gantt v2 enviado a Philippe el 23-nov: 23-nov → 11-dic.</p>
<div class="chips">{chips(cb)}</div>
{tabla(broker)}

<h2><b>Qué falta y cómo ejecutarlo</b></h2>
<p class="pl">En orden. Cada paso dice quién lo lleva.</p>
{pasos_html()}

<h2><b>Dónde está todo</b></h2>
<div class="card kv">
<div><span>Vista previa Wallet</span><span>matmarketing.co/binvank-wallet/</span></div>
<div><span>Vista previa Broker</span><span>matmarketing.co/binvank-broker/</span></div>
<div><span>Usuario vista previa</span><span>Binvank · clave en el correo a cada cliente</span></div>
<div><span>GHL Wallet (subcuenta)</span><span>U9JK8Yjom0NyDWmutW79</span></div>
<div><span>GHL Broker (subcuenta)</span><span>OL6P1NdQ09YMQu9y6HQz</span></div>
<div><span>Embudo Wallet / Broker</span><span>7 etapas / 8 etapas</span></div>
<div><span>Tableros GHL</span><span>Adquisición Wallet · Adquisición Broker</span></div>
<div><span>Medición Wallet</span><span>GTM-5VWL83NJ · G-B3W288BK6C · píxel 1172278635167406</span></div>
<div><span>Medición Broker</span><span>GTM-TTLT2CX2 · G-BZFJ2DJM0Q</span></div>
<div><span>Remitentes</span><span>marketing@binvank.io · coo@binvank.com</span></div>
</div>
<div class="card"><b>Archivos</b>
<p>Todo está en el repositorio privado <b>github.com/juanparamos/binvank-setup</b>: páginas, versión para subir, automatizaciones, medición, contenido, informes, guías de GHL y scripts de publicación. Empiecen por el README.</p>
<p class="path">Los tokens de GHL, la configuración de lead.php y las claves de la vista previa no están en el repositorio. Los tokens se generan de nuevo en cada subcuenta (Settings › Private Integrations).</p></div>
<div class="card"><b>Hilos de Gmail (cuenta de JP)</b>
<ul class="r">
<li>«Binvank Wallet | Usuarios y tareas de Go High Level»: usuarios, sesión, cuenta madre</li>
<li>«Binvank Wallet | Páginas y setup para tu revisión»: tarifas, cookies, hosting y DNS</li>
<li>«Binvank Wallet | Informe de pruebas» y «Binvank Broker | Informe de pruebas»</li>
<li>«Binvank Broker | Usuarios y tareas de Go High Level»: sin respuesta</li>
</ul></div>
</div></body></html>"""

html_path = os.path.join(OUT, NAME + ".html")
open(html_path, "w", encoding="utf-8").write(doc)
pdf = os.path.join(OUT, NAME + ".pdf")
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
# PDF vertical de celular: 430px de ancho
tmp = html_path.replace(".html", "._print.html")
open(tmp, "w", encoding="utf-8").write(doc.replace("<style>", "<style>@page{size:430px 932px;margin:0}"))
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", "file:///" + tmp.replace("\\", "/")], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.remove(tmp)
if len(sys.argv) > 1:
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--window-size=430,6000",
                    f"--screenshot={sys.argv[1]}", "file:///" + html_path.replace("\\", "/")],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(html_path); print(pdf)
