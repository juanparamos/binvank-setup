import html
T={'broker':dict(n='Broker',a='#7F82FF',h='#0B1A33'),'wallet':dict(n='Wallet',a='#007F84',h='#011A34')}
def hacer(m,o):
    t=T[m]; import re
    css=re.sub(r'\s+',' ',o['ff'])
    li=''.join(f'<li><a href="{s}.html"><span><b>{html.escape(n)}</b><small>{html.escape(d)}</small></span><i aria-hidden="true">Abrir</i></a></li>' for s,n,d in o['p'])
    doc=''.join(f'<li><a href="{f}"><span><b>{html.escape(n)}</b><small>{html.escape(d)}</small></span><i aria-hidden="true">{"Abrir" if f.endswith("html") else "Descargar"}</i></a></li>' for f,n,d in o['docs'])
    claro=m=='wallet'
    bg,tx,su,ln=('#F9F9F9','#011A34','#4a5a6b','#d5dae0') if claro else ('#011A34','#FFFFFF','#b4c0d0','#2b4261')
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Binvank {t['n']} | Setup para revisión</title><style>{css}
*{{box-sizing:border-box;margin:0}}body{{background:{bg};color:{tx};font:400 17px/1.55 Poppins,system-ui,sans-serif;padding:clamp(28px,7vw,88px) 22px}}main{{max-width:760px;margin:auto}}
.lg img,.lg svg{{display:block;width:190px;height:auto}}h1{{font:700 clamp(30px,6vw,46px)/1.12 'Red Hat Display',Poppins,sans-serif;margin:52px 0 14px;text-wrap:balance}}p{{color:{su};max-width:60ch}}
h2{{font:700 24px/1.3 'Red Hat Display',Poppins,sans-serif;margin:48px 0 0}}ul{{list-style:none;padding:0;margin:16px 0 38px;border-top:1px solid {ln}}}li{{border-bottom:1px solid {ln}}}li a{{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 0;color:inherit;text-decoration:none}}
li b{{display:block;font:600 21px/1.3 'Red Hat Display',Poppins,sans-serif}}small{{font-size:15px;color:{su}}}li i{{font-style:normal;font-weight:500;color:{t['a']}}}li a:hover i{{text-decoration:underline}}a:focus-visible{{outline:2px solid {t['a']};outline-offset:4px}}</style></head>
<body><main><div class="lg">{o['lg']}</div><h1>Setup de {t['n']} para revisión</h1><p>Las páginas se pueden ver en computador y en celular. El formulario está conectado al CRM: lo que envíes desde aquí queda marcado como prueba.</p><h2>Páginas</h2><ul>{li}</ul><h2>Documentos</h2><ul>{doc}</ul></main></body></html>'''
