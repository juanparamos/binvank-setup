"""Arma las carpetas de subida desde los originales. Uso: armar.py <salida_conf> (el conf lleva tokens: se borra tras subirlo)."""
import re,sys,os,html,shutil,glob
sys.path.insert(0,'C:/Users/PERSONAL/AppData/Local/Temp'); import ghl
E='C:/Users/PERSONAL/OneDrive/Desktop/ai-os-main/Mat web/Binvank/Setup entrega/'
S='C:/Users/PERSONAL/OneDrive/Desktop/ai-os-main/Mat web/_Para subir a la web/SUBIR-binvank-'
AQ=os.path.dirname(os.path.abspath(__file__))
M={'broker':dict(p=[('traders','Traders','Cuentas, costos, ejecución y retiros'),('ib','Aliados (IB)','Programa para comunidades de trading'),('inversionistas','Inversionistas','Copy trading y PAMM')],
     seg={'trader':'Trader','ib':'IB','inversionista':'Inversionista'}),
   'wallet':dict(p=[('wallet','Wallet','Página principal, con lista de espera'),('tarjeta','Tarjeta','Tarjeta Visa virtual'),('wallet-freelancers','Wallet para freelancers','Para quien cobra del exterior')],
     seg={k:k for k in('latino_europa','freelancer','tarjeta')})}
K={'segmento':'segmento','pagina_origen':'pgina_de_origen','consent':'consentimiento_formulario',**{u:u for u in('utm_source','utm_medium','utm_campaign','utm_content','utm_term')}}
q=lambda s:"'"+s.replace('\\','\\\\').replace("'","\\'")+"'"
arr=lambda x:'['+','.join(q(k)+'=>'+q(v) for k,v in x.items())+']' if isinstance(x,dict) else '['+','.join(map(q,x))+']'
conf='<?php\nreturn ['
for m,o in M.items():
    d=S+m; os.makedirs(d,exist_ok=True); paises=None
    for s,_,_ in o['p']:
        h=open(f'{E}{m}/{s}.html',encoding='utf-8').read()
        assert h.count("const ENDPOINT='';")==1; assert 'noindex' in h
        ps=sorted(re.findall(r'<option value="([A-Z]{2})"',h)); assert paises in(None,ps); paises=ps
        open(f'{d}/{s}.html','w',encoding='utf-8',newline='\n').write(h.replace("const ENDPOINT='';","const ENDPOINT='lead.php';").replace('GTM_ENABLED:false','GTM_ENABLED:true').replace('GTM_ENABLED=false','GTM_ENABLED=true'))
    X=f'{E}medicion-y-contenido/{m}/binvank-{m}-'; A=f'{E}automatizaciones/{m}/'
    o['docs']=[]
    for src,dst,n,t in [(f'{E}legal/Binvank {m.title()} - Puntos por confirmar y textos legales.docx','puntos-por-confirmar.docx','Puntos por confirmar y textos legales','Lo que necesitamos que validen. Word'),
      (A+f'mapa-de-flujos-{m}.html',f'mapa-de-flujos-{m}.html','Correos y flujos automáticos','Qué recibe cada contacto y cuándo, con los correos'),
      (A+f'banco-preguntas-{m}.html',f'banco-preguntas-{m}.html','Banco de preguntas y respuestas','Para soporte, ventas y redes'),
      (X+'plan-medicion.html','plan-medicion.html','Plan de medición','Qué medimos y qué cuenta como lead'),
      (X+'utm-guia-y-constructor.xlsx','guia-utm.xlsx','Guía y constructor de UTM','Para marcar cada enlace. Excel'),
      (X+'calendario-contenido.xlsx','calendario-contenido.xlsx','Calendario de contenido','Del 4 de enero al 19 de febrero de 2027. Excel'),
      (X+'briefs-contenido.html','briefs-contenido.html','Briefs de contenido','Uno por pieza, listos para producción')]:
        shutil.copyfile(src,f'{d}/{dst}'); o['docs'].append((dst,n,t))
    open(d+'/lead.php','w',encoding='utf-8',newline='\n').write(open(AQ+'/lead.php',encoding='utf-8').read())
    L,T=ghl.cred(m); st,r=ghl.call(m,'GET','/locations/{L}/customFields?model=contact'); assert st==200
    ids={f['fieldKey'].replace('contact.',''):f['id'] for f in r['customFields']}
    conf+=f"\n{q(m)}=>['token'=>{q(T)},'location'=>{q(L)},'vista_previa'=>true,'paises'=>{arr(paises)},'segmentos'=>{arr(o['seg'])},'paginas'=>{arr([x[0] for x in o['p']])},'campos'=>{arr({k:ids[v] for k,v in K.items()})}],"
    # Portada: logo, fuentes y colores salen de la propia página
    ff=''.join(re.findall(r'@font-face\s*\{[^}]*\}',h)); lg=re.search(r'(?s)<header.*?(<img[^>]*>|<svg.*?</svg>)',h)
    print(m,'fuentes',set(re.findall(r'font-family:\s*["\']?([^;"\']+)',ff)),'logo',re.sub('base64,[^"]*','B64',lg.group(1))[:250] if lg else None, re.findall(r':root\s*\{[^}]*\}',h)[:1])
    o.update(ff=ff,lg=lg and lg.group(1))
    if os.path.exists(AQ+'/portada.py'):
        import portada; open(d+'/index.html','w',encoding='utf-8',newline='\n').write(portada.hacer(m,o))
open(sys.argv[1],'w',encoding='utf-8',newline='\n').write(conf+'\n];\n')
