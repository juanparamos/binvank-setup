"""Inventario de medición y cookies de las páginas de Wallet (pedido de Alejandro, 9-dic). HTML + PDF vertical en Setup entrega/medicion-y-contenido/wallet/. Argumento 1: carpeta para la captura de revisión."""
import sys,os,re
A=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,A)
import importlib.util as U
s=U.spec_from_file_location('g',A+'/guia-ghl.py'); G=U.module_from_spec(s); s.loader.exec_module(G)
C=G.C; tabla,pasos,rico=G.tabla,G.pasos,G.rico
def fichas(h,F): return ''.join('<div class="fi"><p class="ft">'+rico(r[0])+'</p>'+''.join(f'<p class="fl"><span>{h[i]}</span>{rico(v)}</p>' for i,v in enumerate(r) if i)+'</div>' for r in F)
from PIL import Image
from playwright.sync_api import sync_playwright

def hacer():
    _,ck=C.hacer('wallet'); css=re.search(r'(?s)<style>.*?</style>',ck).group(0); lg=re.search(r'(?s)<div class="lg">.*?</div>',ck).group(0)
    css=css.replace('</style>','table{width:100%;border-collapse:collapse;margin:10px 0 6px;font-size:13.5px}th,td{text-align:left;padding:9px 8px 9px 0;border-bottom:1px solid #d5dae0;vertical-align:top}th{font-weight:600;color:#4a5a6b}tr{break-inside:avoid}p.t{margin:0 0 10px}ol{border:0}section ol li{display:list-item;border:0;padding:6px 0 6px 5px}h3{font:700 17px/1.35 "Red Hat Display",sans-serif;margin:22px 0 6px}code{font:500 .88em/1.3 "JetBrains Mono",monospace;background:#e8ecef;padding:1px 5px;border-radius:4px;word-break:break-all}td b{font-weight:600}.fi{border-bottom:1px solid #d5dae0;padding:12px 0;break-inside:avoid}.ft{font:700 16px/1.35 "Red Hat Display",sans-serif;margin:0 0 6px}.fl{margin:2px 0;font-size:14px;line-height:1.45}.fl span{display:inline-block;min-width:74px;color:#4a5a6b;font-weight:600}</style>')
    her=[('Google Tag Manager','`GTM-5VWL83NJ`','Carga las etiquetas de medición. No guarda cookies propias','Solo se carga si la persona acepta'),
         ('Google Analytics 4','`G-B3W288BK6C`','Medir visitas, clics, preguntas abiertas y envíos del formulario','Analítica'),
         ('Píxel de Meta','`1172278635167406`','Medir qué anuncios traen visitas y registros a la lista de espera','Publicidad'),
         ('Go High Level (CRM)','Subcuenta Binvank Wallet','Recibir el formulario y enviar los correos de la lista de espera','No usa cookies en las páginas'),
         ('Hosting de la vista previa','matmarketing.co','Servir las páginas mientras están en privado','Necesaria')]
    ck_=[('`bvk_wallet_consent`','Almacenamiento local del navegador','Guarda si la persona aceptó o rechazó','Hasta que la borre','Necesaria'),
         ('`_ga`','Google Analytics','Distingue visitantes de forma anónima','2 años','Analítica'),
         ('`_ga_B3W288BK6C`','Google Analytics','Mantiene el estado de la sesión','2 años','Analítica'),
         ('`_fbp`','Meta','Identifica el navegador para medir anuncios','90 días','Publicidad'),
         ('`_fbc`','Meta','Guarda el clic del anuncio, solo si llega desde uno','90 días','Publicidad')]
    ev=[('GA4','`page_view`, `cta_click`, `form_start`, `faq_open`, `scroll_depth` y `generate_lead`'),('Meta','`PageView`, `ViewContent`, `CTAClick`, `FormStart` y `Lead`')]
    cons=['Las páginas arrancan con Consent Mode v2 y todo en **denegado**.','El aviso muestra **Aceptar** y **Rechazar** al mismo nivel. No hay casillas marcadas por defecto.','Si la persona rechaza o no responde, **GTM no se carga**: no sale nada hacia Google ni hacia Meta.','Si acepta, se conceden analítica y publicidad y luego se carga GTM. Cada etiqueta revisa además su propio permiso: GA4 exige `analytics_storage` y Meta exige `ad_storage`.','La decisión se puede cambiar en cualquier momento desde el enlace del pie de página.']
    no=['Ningún píxel ni etiqueta dentro de la aplicación financiera. La medición vive solo en las páginas de marketing.','Ningún dato de KYC, saldo, fondeo ni movimiento viaja a Google, Meta ni otra plataforma publicitaria.','Los eventos no llevan nombre, correo, teléfono ni dirección de wallet, tampoco dentro de la URL.','Las fuentes van dentro de la página. No hay llamadas a Google Fonts ni a otros servicios externos.','Google Ads no está instalado. Si se agrega más adelante, se suma a este inventario antes de publicarlo.']
    gh=['El formulario envía nombre, correo, país, segmento, página de origen, UTM y la casilla de términos y privacidad.','El envío va del servidor a Go High Level. No pasa por Google ni por Meta.','Los correos de la lista de espera miden aperturas y clics con la función propia de Go High Level, con un píxel en el correo y enlaces de redirección. Conviene mencionarlo en la política de privacidad.','Las etapas del embudo (registro, KYC enviado, fondeo) quedan solo dentro del CRM, para el equipo de Binvank.']
    dec=['**Separar analítica y publicidad en el aviso.** Hoy un solo botón concede las dos. Si legal prefiere elegirlas por separado, lo ajustamos.','**Conservación en GA4.** Proponemos 14 meses.','**Envíos de etapas a GA4 o Meta.** El plan de medición los dejaba como propuesta. Con su indicación, quedan descartados.']
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Binvank Wallet | Inventario de medición y cookies</title>{css}</head><body><main>{lg}<h1>Inventario de medición y cookies</h1><p class="su">Páginas de marketing de BINVANK Wallet: Wallet, Tarjeta y Wallet para freelancers. Para actualizar la política de cookies y la de privacidad. Corte: 11 de diciembre de 2026.</p>
<section><h2>Herramientas</h2>{fichas(["","ID","Para qué","Tipo"],her)}</section>
<section><h2>Cookies y almacenamiento</h2>{fichas(["","De quién","Para qué","Dura","Tipo"],ck_)}<p class="t" style="margin-top:12px">Las cookies de analítica y de publicidad solo se crean si la persona acepta.</p></section>
<section><h2>Eventos que se envían</h2>{fichas(["","Eventos"],ev)}<p class="t" style="margin-top:12px">Cada evento lleva solo el producto, la página y el segmento.</p></section>
<section><h2>Consentimiento</h2>{pasos(cons)}</section>
<section><h2>Lo que no se hace</h2>{pasos(no)}</section>
<section><h2>Go High Level</h2>{pasos(gh)}</section>
<section><h2>Para que decida su equipo</h2>{pasos(dec)}</section></main></body></html>'''

if __name__=='__main__':
    W=sys.argv[1]; f=C.E+'medicion-y-contenido/wallet/Binvank Wallet - Inventario de medición y cookies'
    open(f+'.html','w',encoding='utf-8').write(hacer())
    with sync_playwright() as pw:
        br=pw.chromium.launch(channel='chrome'); p=br.new_page(viewport={'width':430,'height':900}); p.emulate_media(media='print'); p.goto('file:///'+f+'.html'); p.wait_for_timeout(700)
        H=p.evaluate('document.documentElement.scrollHeight'); p.pdf(path=f+'.pdf',width='430px',height=f'{H+4}px',print_background=True,margin={k:'0' for k in('top','bottom','left','right')})
        p.screenshot(path=f'{W}/inv.png',full_page=True); print(H,p.evaluate('document.documentElement.scrollWidth'))
        n=-(-H//1900); im=Image.open(f'{W}/inv.png'); h=Image.new('RGB',(440*n,1900),'gray')
        for i in range(n): h.paste(im.crop((0,i*1900,430,min(H,(i+1)*1900))),(440*i,0))
        h.save(f'{W}/inv.png')
