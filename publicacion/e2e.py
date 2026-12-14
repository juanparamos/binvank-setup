import sys,time,json
sys.path.insert(0,'C:/Users/PERSONAL/AppData/Local/Temp'); import ghl
from playwright.sync_api import sync_playwright
K=dict(l.strip().split('=',1) for l in open('.claves'))
P={'broker':['traders','ib','inversionistas'],'wallet':['wallet','tarjeta','wallet-freelancers']}
ids=[]
def buscar(m,e):
    s,r=ghl.call(m,'GET','/contacts/search/duplicate?locationId={L}&email='+e.replace('@','%40').replace('+','%2B')); return (r.get('contact') or {}) if s==200 else {'err':s,'r':r}
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    for m,L in P.items():
        s,r=ghl.call(m,'GET','/locations/{L}/customFields?model=contact'); N={f['id']:f['name'] for f in r['customFields']}
        cx=b.new_context(http_credentials={'username':'Binvank','password':K['PB' if m=='broker' else 'PW']},viewport={'width':390,'height':844})
        for s in L:
            e=f'prueba-binvank-{s}@matmarketing.co'
            for vez in (1,2) if s==L[0] else (1,):
                p=cx.new_page(); er=[]; p.on('pageerror',lambda x:er.append(str(x))); st=[]
                p.on('response',lambda x:st.append(x.status) if 'lead.php' in x.url else None)
                p.goto(f'https://matmarketing.co/binvank-{m}/{s}.html?utm_source=prueba&utm_medium=interna&utm_campaign=qa' if vez==1 else f'https://matmarketing.co/binvank-{m}/{s}.html'); p.wait_for_timeout(700)
                q=p.get_by_role('button',name='Rechazar')
                if q.count() and q.first.is_visible(): q.first.click()
                p.fill('#first_name','Prueba MAT'); p.fill('#email',e); p.select_option('#country','CO' if m=='broker' else 'ES'); p.check('#consent')
                p.locator('form [type=submit]').click(); p.locator('#ok').wait_for(state='visible',timeout=40000); p.wait_for_timeout(500)
                if s==L[0] and vez==1: p.screenshot(path=f'ok_{m}.png')
                print(m,s,'envío',vez,st,'nota de vista previa:',p.locator('#pv').is_visible(),'errores',er)
                c=buscar(m,e)
                if vez==1 and c.get('id'): ids.append((m,c['id']))
                if s==L[0] and vez==1: ghl.call(m,'POST',f"/contacts/{c['id']}/tags",{'tags':['follow-up']})
            _,g=ghl.call(m,'GET','/contacts/'+ids[-1][1]); g=g['contact']
            print('   CRM:',g.get('firstName'),g.get('lastName'),g.get('country'),g['tags'],{N.get(f['id']):f.get('value') for f in g['customFields']})
for m,i in ids: print('borrado',m,ghl.call(m,'DELETE','/contacts/'+i)[0])
