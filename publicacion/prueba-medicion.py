import sys,re,collections
from urllib.parse import urlparse,parse_qs
from playwright.sync_api import sync_playwright
VIVO='vivo' in sys.argv
K=dict(zip(('broker','wallet'),(l.strip().split('=',1)[1] for l in open('.claves')))) # .claves: PB= y PW=
P={'broker':['traders','ib','inversionistas'],'wallet':['wallet','tarjeta','wallet-freelancers']}
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
def prender(route):
    r=route.fetch(); h=r.text()
    h=h.replace("GTM_ENABLED:false","GTM_ENABLED:true").replace("GTM_ENABLED=false","GTM_ENABLED=true")
    route.fulfill(response=r,body=h)
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    for m,L in P.items():
        for s in L:
            for modo in('Rechazar','Aceptar'):
                cx=b.new_context(http_credentials={'username':'Binvank','password':K[m]},viewport={'width':1280,'height':800},user_agent=UA,locale='es-ES')
                p=cx.new_page(); ga=collections.Counter(); me=collections.Counter(); ter=set(); er=[]; det=[]; pii=[]
                def req(q):
                    u=q.url; h=urlparse(u).hostname or ''
                    if h.endswith('matmarketing.co') or not h: return
                    ter.add(h)
                    full=u+' '+(q.post_data or '' if q.method=='POST' else '')
                    if 'qa-medicion' in full or 'Prueba%20MAT' in full or 'Prueba MAT' in full: pii.append(h)
                    if '/g/collect' in u:
                        base=parse_qs(urlparse(u).query); ls=[l for l in (q.post_data or '').split('\r\n') if 'en=' in l] or ['']
                        for l in ls:
                            d={**base,**parse_qs(l)}; n=d.get('en',['?'])[0]; ga[(d['tid'][0],n)]+=1
                            if n=='generate_lead': det.append({k:v[0] for k,v in d.items() if k.startswith('ep')})
                    if 'facebook.com/tr' in u:
                        d={**parse_qs(urlparse(u).query),**(parse_qs(q.post_data) if q.post_data and 'ev=' in q.post_data and 'form-data' not in q.headers.get('content-type','') else {})}
                        n=d.get('ev',[None])[0]
                        if not n: x=re.search(r'name="ev"\r\n\r\n(\w+)',q.post_data or ''); n=x.group(1) if x else '?'
                        i=d.get('id',['?'])[0]; me[(i,n)]+=1
                p.on('request',req); p.on('pageerror',lambda x:er.append(str(x)))
                if not VIVO: p.route(re.compile(r'binvank-\w+/[\w-]+\.html'),prender)
                p.route('**/lead.php',lambda r:r.fulfill(status=200,content_type='application/json',body='{"ok":true}'))
                p.goto(f'https://matmarketing.co/binvank-{m}/{s}.html?utm_source=prueba&utm_medium=interna&utm_campaign=qa'); p.wait_for_timeout(800)
                p.get_by_role('button',name=modo).first.click(); p.wait_for_timeout(4000)
                p.evaluate("document.addEventListener('click',e=>{const a=e.target.closest('a');if(a)e.preventDefault()})")
                a=p.locator('a[data-signup]:visible, a[data-cta]:visible').first; a.click(); p.wait_for_timeout(500)
                d=p.locator('details summary').first
                if d.count(): d.click(); p.wait_for_timeout(500)
                p.fill('#first_name','Prueba MAT'); p.fill('#email','qa-medicion@matmarketing.co'); p.select_option('#country','CO' if m=='broker' else 'ES'); p.check('#consent')
                p.locator('form [type=submit]').click(); p.locator('#ok').wait_for(state='visible'); p.wait_for_timeout(500)
                p.mouse.wheel(0,30000); p.wait_for_timeout(9000)
                print(f'\n== {m}/{s} {modo} | errores {er} | datos personales enviados {pii}'); print('  terceros',sorted(ter))
                if modo=='Aceptar':
                    print('  GA4',dict(ga)); print('  Meta',dict(me)); print('  lead',det)
                    print('  dataLayer',p.evaluate("dataLayer.filter(x=>x.event&&!x.event.startsWith('gtm.')).map(x=>x.event+(x.percent||''))"))
                cx.close()
