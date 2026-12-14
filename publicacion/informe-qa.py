"""Informe de pruebas (QA) por marca: HTML + PDF vertical. Usa vel.json y caps/ de la carpeta de trabajo (argumento 1)."""
import sys,os,re,json,html,base64
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import checklist as C
from playwright.sync_api import sync_playwright
W=sys.argv[1]; V=json.load(open(W+'/vel.json')); e=html.escape; OK=C.IC[C.S]; PE=C.IC[C.F]
NOM={'traders':'Traders','ib':'IB','inversionistas':'Inversionistas','wallet':'Wallet','tarjeta':'Tarjeta','wallet-freelancers':'Wallet para freelancers'}
def img(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def seg(x): return f'{x/1000:.1f}'.replace('.',',')+' s'
def lista(L,ic,c): return '<ul>'+''.join(f'<li class="{c}">{ic}<div><b>{e(a)}</b><p>{e(b)}</p></div></li>' for a,b in L)+'</ul>'
def tabla(h,F): return '<table><tr>'+''.join(f'<th>{e(x)}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{e(str(x))}</td>' for x in f)+'</tr>' for f in F)+'</table>'
for_b={'broker':dict(pg=['traders','ib','inversionistas'],n=9),'wallet':dict(pg=['wallet','tarjeta','wallet-freelancers'],n=8)}
def hacer(b):
    B=b=='broker'; o=for_b[b]; _,ck=C.hacer(b); css=re.search(r'(?s)<style>.*?</style>',ck).group(0); lg=re.search(r'(?s)<div class="lg">.*?</div>',ck).group(0)
    ln,su,ac=('#2b4261','#b4c0d0','#9A9BFF') if B else ('#d5dae0','#4a5a6b','#007F84')
    css=css.replace('</style>',f'table{{width:100%;border-collapse:collapse;margin:8px 0 6px;font-size:14px}}th,td{{text-align:left;padding:9px 8px 9px 0;border-bottom:1px solid {ln};vertical-align:top}}th{{font-weight:600;color:{su}}}p.t{{margin:0 0 10px;color:{su}}}figure{{margin:18px 0 26px;break-inside:avoid}}figcaption{{font-weight:600;margin-bottom:8px}}.ca{{display:grid;grid-template-columns:1fr 23%;gap:10px;align-items:start}}.ca img{{width:100%;height:auto;display:block;border:1px solid {ln};border-radius:6px}}section li{{grid-template-columns:22px 1fr}}</style>')
    v={(x['pagina'].split('/')[1],x['disp']):x for x in V if x['pagina'].startswith(b+'/')}
    vel=tabla(['Página','Celular','Computador','Peso'],[(NOM[p],seg(v[p,'celular']['lcp']),seg(v[p,'escritorio']['lcp']),f"{v[p,'celular']['kb']}00a0KB") for p in o['pg']])
    ev=[('Visita a la página','page_view','PageView'),('Clic en un botón','cta_click','CTAClick')]+([('Clic en Abrir cuenta','sign_up_click','OpenAccountClick')] if B else [])+[('Empieza el formulario','form_start','FormStart'),('Envía el formulario','generate_lead','Lead'),('Abre una pregunta','faq_open','No aplica'),('Avance por la página','scroll_depth','ViewContent, a la mitad')]
    pag=[('Se ven bien en celular y computador','Sin textos cortados, imágenes rotas ni desplazamiento lateral'),('Todos los enlaces abren','Documentos legales'+(', solicitud de IB y apertura de cuenta' if B else ' y páginas de binvank.io')),('Formularios conectados','Un contacto de prueba desde cada página llegó al CRM con su país, segmento y campaña de origen'),('Sin errores','Las tres páginas cargan completas y sin saltos en el contenido')]
    med=[('Cada acción se cuenta una vez','Comprobado en las tres páginas, en Google Analytics y en Meta'),('El formulario enviado cuenta como conversión','Evento clave generate_lead en Google Analytics'),('Las cookies se respetan','Si la persona las rechaza, Google y Meta no se cargan'),('Datos personales protegidos','El nombre y el correo no se envían a Google ni a Meta')]
    flu=([('Serie completa','Llegaron los 4 correos en orden'),('Aliados (IB)','Reciben la bienvenida y el equipo recibe un aviso para contactarlos'),('Clic o respuesta','El contacto pasa a lead calificado y el equipo recibe un aviso'),('Registro','Al registrarse, el contacto deja de recibir la serie')] if B else
         [('Serie completa','Llegaron los 3 correos en orden'),('Sin permiso comercial','El contacto recibe solo la confirmación de la lista de espera'),('Clic o respuesta','El contacto queda marcado como interesado. Si responde, el equipo recibe un aviso'),('Registro','Al registrarse, el contacto deja de recibir la confirmación')])+[('Quién no recibe correos','Contactos importados, sin consentimiento o de países '+('restringidos' if B else 'fuera de cobertura'))]+([('Baja','Quien se da de baja deja de recibir correos')] if B else [])
    pen=[('Tareas para el equipo en el CRM','Se prueban cuando nos confirmen quién las recibe')]+([] if B else [('Correo de confirmación','Repetimos el envío en la misma prueba, para confirmar que sea constante'),('Enlaces de los correos 2 y 3','Se completan con el dominio definitivo')])+[('Envío desde su dominio','Se prueba al configurar el DNS'),('Revisión sobre las páginas publicadas','Repetimos velocidad, medición y formularios en el dominio final')]
    caps=''.join(f'<figure><figcaption>{NOM[p]}</figcaption><div class="ca"><img src="{img(f"{W}/caps/{b}-{p}-esc.jpg")}" alt="{NOM[p]} en computador"><img src="{img(f"{W}/caps/{b}-{p}-cel.jpg")}" alt="{NOM[p]} en celular"></div></figure>' for p in o['pg'])
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Binvank {b.title()} | Informe de pruebas</title>{css}</head><body><main>{lg}<h1>Informe de pruebas de {b.title()}</h1><p class="su">Pruebas del 8 de diciembre de 2026 sobre las páginas en vista previa. La versión final se hace con las páginas publicadas.</p>
<section><h2>Páginas</h2>{lista(pag,OK,"s")}</section>
<section><h2>Velocidad</h2><p class="t">Tiempo hasta que aparece el contenido principal. En celular se simuló una conexión 4G lenta. La referencia de Google es 2,5 segundos.</p>{vel}<p class="t">Valor central de tres mediciones. La clave de la vista previa suma tiempo de respuesta, por eso se vuelve a medir al publicar.</p></section>
<section><h2>Medición</h2>{lista(med,OK,"s")}<h2>Eventos comprobados</h2>{tabla(["Acción","Google Analytics","Meta"],ev)}<p class="t">Los datos del 8 de diciembre son de prueba. Los reportes empiezan desde la publicación.</p></section>
<section><h2>Correos automáticos</h2><p class="t">Probados con {o["n"]} contactos internos y esperas cortas. Después volvieron a borrador, con sus tiempos reales.</p>{lista(flu,OK,"s")}</section>
<section><h2>Lo que falta probar</h2>{lista(pen,PE,"f")}</section>
<h2>Capturas</h2>{caps}</main></body></html>'''
O=C.E+'informe-qa/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(channel='chrome')
    for b in for_b:
        f=f'{O}Binvank {b.title()} - Informe de pruebas'; open(f+'.html','w',encoding='utf-8').write(hacer(b))
        p=br.new_page(viewport={'width':430,'height':900}); p.emulate_media(media='print'); p.goto('file:///'+f+'.html'); p.wait_for_timeout(700)
        H=p.evaluate('document.documentElement.scrollHeight'); p.pdf(path=f+'.pdf',width='430px',height=f'{H+4}px',print_background=True,margin={k:'0' for k in('top','bottom','left','right')})
        p.screenshot(path=f'{W}/qa_{b}.png',full_page=True); print(b,H,p.evaluate('document.documentElement.scrollWidth'))
