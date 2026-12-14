"""Checklist de estado por marca: HTML + PDF vertical en Setup entrega/checklist/."""
import re,html,os
from playwright.sync_api import sync_playwright
E='C:/Users/PERSONAL/OneDrive/Desktop/ai-os-main/Mat web/Binvank/Setup entrega/'
S,M,F='Listo para revisar','En montaje','Por hacer'
def datos(b):
    B=b=='broker'
    return [
    ('Páginas',[
      (S,('Traders, IB e Inversionistas' if B else 'Wallet, Tarjeta y Wallet para freelancers'),'Textos con los ajustes que nos enviaron y diseño con la nueva marca, para computador y celular'),
      (S,'Formularios conectados a Go High Level','Cada contacto llega con su país, segmento, página y campaña de origen'),
      (S,'Textos legales sugeridos','Casillas, avisos y pie legal, para validación de su equipo legal'),
      (M,'Eventos de medición en cada página','Ya están incluidos. Se activan con Tag Manager'),
      (F,'Prueba de velocidad y revisión final','Queda documentada en el informe de pruebas'),
      (F,'Publicación','Con sus aprobaciones y el subdominio')]),
    ('CRM en Go High Level',([
      (S,'Embudo de Broker con 8 etapas','De lead captado a cliente activo'),
      (S,'Información de DataCRM cargada','960 contactos y 935 negocios'),
      (S,'Contactos de países restringidos protegidos','47 personas marcadas para no recibir mensajes')] if B else [
      (S,'Cuenta propia de Wallet','Separada de Broker, con sus campos y etiquetas'),
      (S,'Embudo de Wallet con 7 etapas','De la lista de espera al primer uso')])+[
      (F,'Perfiles de usuario','Uno operativo y uno gerencial'),
      (F,'Sesión para aprender a usarlo','Con su equipo')]),
    ('Correos y automatizaciones',[
      (S,'Mapa de flujos','Bienvenida, seguimiento, reactivación y aviso al equipo'),
      (S,('4' if B else '3')+' correos escritos y diseñados','Cargados en Go High Level como plantillas'),
      (M,'Segmentación y etiquetas','Reglas definidas. Se configuran junto con los flujos'),
      (F,'Montaje y prueba de los flujos','Con contactos internos, antes de escribirle a un cliente'),
      (F,'Medición de aperturas, clics y oportunidades','Se comprueba en la misma prueba')]),
    ('Medición',[
      (S,'Plan de medición','Qué se mide, qué cuenta como lead y el recorrido completo'),
      (S,'Guía y constructor de enlaces UTM','Para saber de qué canal llega cada contacto'),
      (S,'Píxel de Meta','Creado solo para estas páginas'),
      (M,'Tag Manager y Google Analytics 4','Cuentas creadas y configuración armada. Falta activarla'),
      (F,'Tablero de adquisición','Origen, contactos y conversión por etapa'),
      (F,'Informe de pruebas','Evidencia de cada evento')]),
    ('Contenido',[
      (S,'Banco de preguntas y respuestas','Para soporte, ventas y redes'),
      (S,f'Calendario de {"13" if B else "12"} piezas','Del 4 de enero al 19 de febrero de 2027'),
      (S,'Un brief por pieza','Listos para entregar a producción')]),
    ('Cierre',[(F,'Entrega de cuentas y accesos','Todo queda a nombre y bajo control de Binvank')]),
    ]
N={'broker':['Lo que diga su asesor sobre publicar la licencia y mencionar el registro de la FSC','Confirmar el envío de las piezas a la FSC','Concepto legal para pautar en Argentina, Colombia y México','La frase oficial sobre la ejecución de órdenes','Medios de depósito y retiro activos en cada país','Estado del seguro de capital y el texto de legal, para incluirlo','Fotografías reales del equipo','Contacto que maneja el DNS de binvank.com, para las páginas y los correos'],
   'wallet':['Revisar que binvank.io diga lo mismo que las páginas: lista de espera, emisor, países y margen de cambio','El cuadro final de tarifas, cuando esté aprobado','El enlace oficial a los GP Service Terms','Estado legal de Riesgos, Privacidad, Términos y Cookies','Actualizar la política de cookies antes de medir','Aprobación escrita de Gnosis Pay','Contacto que maneja el DNS de binvank.io, para las páginas y los correos']}
IC={S:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="currentColor"/><path d="M7 12.4l3.4 3.4L17 9" fill="none" stroke="var(--bg)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    M:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2a10 10 0 0 1 0 20z" fill="currentColor"/></svg>',
    F:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/></svg>'}
def hacer(b):
    h=open(f'{E}{b}/{"ib" if b=="broker" else "wallet"}.html',encoding='utf-8').read()
    ff=''.join(re.findall(r'@font-face\s*\{[^}]*\}',h)); lg=re.search(r'(?s)<header.*?(<img[^>]*>|<svg.*?</svg>)',h).group(1)
    bg,tx,su,ln,ac=('#011A34','#F9F9F9','#b4c0d0','#2b4261','#9A9BFF') if b=='broker' else ('#F9F9F9','#011A34','#4a5a6b','#d5dae0','#007F84')
    D=datos(b); e=html.escape; c={k:sum(x[0]==k for _,l in D for x in l) for k in(S,M,F)}
    sec=''.join(f'<section><h2>{e(t)}</h2><ul>'+''.join(f'<li class="{"s" if s==S else "m" if s==M else "f"}">{IC[s]}<div><b>{e(n)}</b><p>{e(d)}</p></div><em>{s}</em></li>' for s,n,d in l)+'</ul></section>' for t,l in D)
    nec=''.join(f'<li>{e(x)}</li>' for x in N[b])
    return c,f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Binvank {b.title()} | Checklist del setup</title><style>{ff}
:root{{--bg:{bg}}}*{{box-sizing:border-box;margin:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact;background:{bg}}}body{{background:{bg};color:{tx};font:400 16px/1.5 Poppins,sans-serif;padding:40px 24px 48px}}main{{max-width:720px;margin:auto}}
.lg img,.lg svg{{display:block;width:180px;height:auto}}h1{{font:700 34px/1.12 'Red Hat Display',sans-serif;margin:36px 0 10px}}.su,li p{{color:{su}}}.r{{display:flex;flex-wrap:wrap;gap:8px 26px;margin:24px 0 0;font-weight:500}}.r span{{display:flex;align-items:center;gap:9px}}
h2{{font:700 22px/1.3 'Red Hat Display',sans-serif;margin:38px 0 10px;break-after:avoid}}ul{{list-style:none;padding:0;border-top:1px solid {ln}}}section li{{display:grid;grid-template-columns:22px 1fr auto;gap:13px;padding:14px 0;border-bottom:1px solid {ln};break-inside:avoid}}svg{{width:22px;height:22px;margin-top:1px;color:{ac};flex:none}}.f svg{{color:{su}}}
li b{{font-weight:600}}li p{{font-size:14.5px}}em{{font-style:normal;font-size:13.5px;color:{su};white-space:nowrap;padding-top:2px}}.s em{{color:{ac}}}ol{{padding-left:24px}}ol li{{padding:6px 0 6px 5px}}ol li::marker{{color:{ac};font-weight:600}}
@media(max-width:520px){{section li{{grid-template-columns:22px 1fr}}em{{grid-column:2;margin-top:-8px}}}}</style></head><body><main><div class="lg">{lg}</div><h1>Checklist del setup de {b.title()}</h1><p class="su">Estado al 8 de diciembre de 2026</p>
<div class="r"><span>{IC[S]}{c[S]} listos para revisar</span><span>{IC[M]}{c[M]} en montaje</span><span class="f">{IC[F]}{c[F]} por hacer</span></div>{sec}
<h2>Lo que necesitamos de ustedes</h2><ol>{nec}</ol><p class="su" style="margin-top:14px">El detalle está en el documento «Puntos por confirmar y textos legales».</p></main></body></html>'''
if __name__=='__main__':
    O=E+'checklist/'; os.makedirs(O,exist_ok=True)
    with sync_playwright() as pw:
        br=pw.chromium.launch(channel='chrome')
        for b in N:
            c,t=hacer(b); f=f'{O}Binvank {b.title()} - Checklist del setup'; open(f+'.html','w',encoding='utf-8').write(t)
            p=br.new_page(viewport={'width':430,'height':900}); p.emulate_media(media='print'); p.goto('file:///'+f+'.html'); p.wait_for_timeout(500)
            H=p.evaluate('document.documentElement.scrollHeight'); p.pdf(path=f+'.pdf',width='430px',height=f'{H+4}px',print_background=True,margin={k:'0' for k in('top','bottom','left','right')})
            p.screenshot(path=f'C:/Users/PERSONAL/AppData/Local/Temp/claude/s/236245766688/scratchpad/ck_{b}.png',full_page=True); print(b,c,H,p.evaluate('document.documentElement.scrollWidth'))
