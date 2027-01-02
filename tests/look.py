"""Opens every screen at desktop and phone size, uses every control, reports errors and sideways overflow."""
import pathlib, sys
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[1]; U="file://"+str(R/"docs/index.html"); O=R/"shots"; O.mkdir(exist_ok=True)
def shot(pg,n):
    pg.evaluate("document.querySelector('nav').style.position='static'"); pg.screenshot(path=O/f"{n}.png",full_page=True); pg.evaluate("document.querySelector('nav').style.position=''")
CLASH="""()=>['#pGr','#pGm'].flatMap(i=>{const b=[...document.querySelectorAll(i+' [data-f]')].flatMap(g=>{const t=g.querySelector('text').getBoundingClientRect(),c=g.querySelectorAll('circle')[1].getBoundingClientRect();return[[g.dataset.f,'name',t],[g.dataset.f,'dot',c]]}).concat([...document.querySelectorAll(i+' svg text')].filter(e=>!e.closest('[data-f]')).map(e=>[e.textContent,'axis text',e.getBoundingClientRect()])),o=[];b.forEach((a,n)=>b.slice(n+1).forEach(c=>{if(a[0]!==c[0]&&a[2].left<c[2].right-1&&c[2].left<a[2].right-1&&a[2].top+3<c[2].bottom-3&&c[2].top+3<a[2].bottom-3)o.push(i+' '+a[0]+' '+a[1]+' / '+c[0]+' '+c[1])}));return o})"""
TEXT="""()=>{const o=[];document.querySelectorAll('#case svg').forEach(s=>{const sb=s.getBoundingClientRect(),t=[...s.querySelectorAll('text')].filter(e=>e.textContent.trim()).map(e=>[e.textContent,e.getBoundingClientRect()]);t.forEach((a,i)=>{if(a[1].left<sb.left-2||a[1].right>sb.right+2)o.push('outside: '+a[0]);t.slice(i+1).forEach(c=>{if(a[1].left<c[1].right-1&&c[1].left<a[1].right-1&&a[1].top+3<c[1].bottom-3&&c[1].top+3<a[1].bottom-3)o.push('touch: '+a[0]+' / '+c[0])})})});return o}"""
# the additions: nothing wider than the screen, no text outside its box, no table cut off
FIT="""()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('sideways');document.querySelectorAll('#go20>div,.pg>div,.tr>div,.ev2>div,.mt,#dlg[open]').forEach(b=>{if(!b.getClientRects().length)return;const B=b.getBoundingClientRect();b.querySelectorAll('*').forEach(e=>{if(!e.getClientRects().length||!e.textContent.trim())return;const r=e.getBoundingClientRect();if(r.right>B.right+1||r.left<B.left-1)o.push('outside: '+e.textContent.trim().slice(0,40))})});return[...new Set(o)]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); bad=[]
    for name,w,h,dark in [("d",1280,900,0),("m",375,800,0),("k",1280,900,1)]:
        pg=b.new_page(viewport={"width":w,"height":h},color_scheme="dark" if dark else "light"); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" and "ERR_" not in m.text else None)
        pg.goto(U); pg.wait_for_timeout(250); shot(pg,name+"0"); pg.click('.gbtns [data-n="6"]'); pg.wait_for_timeout(2900)
        for f in ("EPAM","LTM","Coforge"): pg.click(f'#mtr [data-f="{f}"]'); pg.wait_for_timeout(80); pg.screenshot(path=O/f"{name}_rec_{f}.png"); pg.click("#dX")
        assert pg.evaluate("[...document.querySelectorAll('#mtr .gc')].map(e=>e.dataset.f).join()").startswith("Mphasis,Globant,EPAM"); pg.mouse.move(2,2)
        for t in ["verdict","said","meter","ground"]:
            pg.click("#t-"+t); pg.wait_for_timeout(200)
            if t=="meter":
                shot(pg,name+"_meter0")
                for i,k in [(0,2),(1,5),(2,3),(3,4),(4,3)]: pg.click(f'#tray [data-i="{i}"]'); pg.click(f'#steps [data-k="{k}"] .hd')
                for k,v in [("counts",5),("risk",0),("judge",0),("base",1),("dep",0),("exit",0)]: pg.click(f'#checks [data-k="{k}"][data-v="{v}"]')
                pg.wait_for_timeout(700); pg.mouse.move(2,2); print(name,"tags:",pg.inner_text("#score"),"| dial:",pg.inner_text("#dialT"),"|",pg.inner_text("#dialS"))
            if t=="ground":
                for i in range(pg.evaluate("D.calls.length")): pg.click(f'#cs [data-i="{i}"]'); pg.click('#case [data-v="1"]'); pg.wait_for_timeout(60); pg.locator("#case").screenshot(path=O/f"{name}_case{i}.png")
                pg.click("#tbB")
            pg.evaluate("document.querySelector('#tip').style.opacity=0"); shot(pg,f"{name}_{t}")
            o=pg.evaluate("document.documentElement.scrollWidth-innerWidth"); H=pg.evaluate("document.body.scrollHeight"); W=pg.evaluate("id=>document.getElementById(id).innerText.split(/\\s+/).length",t); print(name,t,"overflow",o,"height",H,"words",W); bad+=[(name,t)] if o>0 else []
        pg.click("#t-verdict"); pg.click('#segP [data-v="full"]'); pg.fill("#cut","5"); print(name,"full year, cut 5:",[pg.inner_text(f"#lanes .lane:nth-child({i}) .n b") for i in (1,2,3)]); pg.click('#ctl [data-y="5"]'); pg.fill("#r-cut","40"); pg.click("#replay"); pg.wait_for_timeout(3000); shot(pg,name+"_v2")
        pg.click("#mo summary"); assert pg.locator("#mo .g4 button:visible").count()==4; pg.click("#scD summary"); pg.wait_for_timeout(200)
        for s in ["#pGr [data-f=EPAM]","#pGm [data-f=Endava]","#two .chip","#sbW","#simW","#mo [data-i=\"1\"]","#sv [data-i=\"1\"]","#sv [data-i=\"4\"]","#bMeth"]: pg.locator(s).first.click(); pg.click("#dX")
        pg.click("#t-said"); pg.click("#bpoL"); pg.wait_for_timeout(100); assert pg.locator("#bpoP circle").count()==13; pg.click("#dX"); pg.click("#bpoC"); pg.click("#dX"); pg.click('#cog [data-i="2"]'); pg.click("#dX"); pg.click('#pf [data-s="Open"]'); pg.click("#prom .cl"); pg.wait_for_timeout(100); pg.screenshot(path=O/f"{name}_dlg.png"); pg.click("#dX"); pg.click("#docs .doc"); pg.click("#dX"); pg.click("#t-meter"); pg.wait_for_timeout(150); pg.click("#pPast [data-i=\"1\"]"); pg.click("#dX"); pg.click("#pPast [data-i=\"cap\"]"); pg.click("#dX"); pg.click("#pastB"); pg.click("#dX"); pg.focus("#pPast [data-i=\"1\"]"); pg.keyboard.press("Enter"); assert pg.inner_text("dialog[open] h2")=="WNS, fiscal 2012"; pg.keyboard.press("Escape"); print(name,"errors",errs); bad+=errs
    for w in (1280,1024,768,414,375,320):   # firm names and dots never sit on each other
        for font in ("",'"DejaVu Sans",Verdana'):   # the usual font, then a much wider one
            pg=b.new_page(viewport={"width":w,"height":800}); pg.goto(U)
            if font: pg.add_style_tag(content="body,body *{font-family:"+font+"!important}")
            pg.click('.gbtns [data-n="4"]'); pg.click("#scD summary"); pg.wait_for_timeout(300); c=pg.evaluate(CLASH); print(w,"wide font," if font else "usual font,","labels that collide:",c); bad+=c; pg.close()
    for w,h in ((360,660),(1280,800)):   # from the bottom of any tab, the next tab opens at its start
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto(U); pg.wait_for_timeout(200)
        for how in ("tab","link","key"):
            pg.click("#t-verdict"); pg.evaluate("scrollTo(0,0)")
            for a,c in (("verdict","said"),("said","meter"),("meter","ground")):
                pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)"); pg.wait_for_timeout(100)
                if how=="tab": pg.click("#t-"+c)
                elif how=="link": pg.click(f"#{a} [data-go={c}]")
                else: pg.evaluate("a=>document.querySelector('#t-'+a).focus({preventScroll:true})",a); pg.keyboard.press("ArrowRight")
                pg.wait_for_timeout(150); d=pg.evaluate("c=>Math.round(document.querySelector('#'+c).getBoundingClientRect().top-document.querySelector('nav').getBoundingClientRect().bottom)",c)
                if not -2<=d<=60: bad.append("tab start"); print(w,how,c,"opens",d,"px from its start")
        print(w,"tabs open at their start: checked"); pg.close()
    for w,font in ((w,f) for w in (320,360,412) for f in ("Inter,Roboto,Arial","Arial,'Liberation Sans'","'DejaVu Sans',Verdana")):   # the case charts in phone-like fonts: no text touches or leaves the chart
        pg=b.new_page(viewport={"width":w,"height":740}); pg.goto(U); pg.add_style_tag(content="body,body *{font-family:"+font+",sans-serif!important}"); pg.click("#t-ground")
        for i in range(pg.evaluate("D.calls.length")):
            pg.evaluate("i=>{cur=i;kase()}",i); pg.wait_for_timeout(80); c=pg.evaluate(TEXT); bad+=c
            if c: print(w,"case",i+1,c)
        print(w,"case charts: checked"); pg.close()
    for w in (320,360,390,412,768,1024,1280):   # the additions at seven widths, in three fonts, all open
        for font in ("","Arial,'Liberation Sans'","'DejaVu Sans',Verdana"):
            pg=b.new_page(viewport={"width":w,"height":800}); pg.goto(U+"?plain"); f0=[]
            if font: pg.add_style_tag(content="body,body *{font-family:"+font+",sans-serif!important}")
            pg.click('.gbtns [data-n="4"]'); pg.wait_for_timeout(200)
            for t in ("verdict","said","meter","ground"): pg.click("#t-"+t); pg.wait_for_timeout(120); f0+=pg.evaluate(FIT)
            for i in range(3): pg.click(f'#trP [data-i="{i}"]'); pg.wait_for_timeout(60); f0+=pg.evaluate(FIT)
            pg.click("#mtD"); pg.wait_for_timeout(60); f0+=pg.evaluate(FIT); pg.click("#bGl"); pg.wait_for_timeout(80); f0+=pg.evaluate(FIT); pg.click("#dX"); bad+=f0
            if f0: print(w,font[:12] or "usual","additions:",f0[:4])
            pg.close()
        print(w,"additions: checked")
    for w,h in ((360,660),(1280,800)):   # the price-tag game: one line above the boxes gives the answer and the next step, and stays on screen
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto(U); pg.click("#t-meter"); T=pg.evaluate("D.tags.map(t=>[t[0],t[3]])"); B=pg.evaluate("D.ladder.map(s=>s[0])")
        seen="()=>{const a=document.querySelector('#now').getBoundingClientRect(),n=document.querySelector('nav').getBoundingClientRect();return a.top>=n.bottom-1&&a.bottom<=innerHeight}"
        for i,(nm,k) in enumerate(T):
            pg.click(f'#tray [data-i="{i}"]'); pg.wait_for_timeout(60)
            if nm not in pg.inner_text("#now") or "tap the box" not in pg.inner_text("#now"): bad.append("game: next step not shown")
            pg.locator(f'#steps [data-k="{k if i%2 else (0 if k else 1)}"] .hd').click(); pg.wait_for_timeout(150); s=pg.inner_text("#now")
            if f"{nm} counts {B[k]}" not in s or ("Right" in s)!=bool(i%2): bad.append("game: wrong answer text"); print(w,nm,s)
            if i<len(T)-1 and not pg.evaluate(seen): bad.append("game: line off screen"); print(w,nm,"the line is off screen")
        pg.click("#ladB"); print(w,"price-tag game: checked"); pg.close()
    COVER="""id=>{const o=[];const root=document.getElementById(id);const W=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;const seen=new Set();while(n=W.nextNode()){const e=n.parentElement;if(!n.textContent.trim()||e.closest('script,style,option,[hidden]')||(e.closest('details:not([open])')&&!e.closest('summary')))continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects()){if(r.width<3||r.height<3)continue;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||+cs.opacity<.1)continue;let bad=0,who='';for(const[fx,fy]of[[.1,.5],[.5,.5],[.9,.5]]){const x=r.left+r.width*fx,y=r.top+r.height*fy;if(x<0||y<0||x>innerWidth||y>innerHeight)continue;const t=document.elementFromPoint(x,y);if(t&&t!==e&&!e.contains(t)&&!t.contains(e)){const a=t.closest('button,a,.o,p,h2,h3,b,span,div');if(e.closest('svg')&&t.closest('svg')===e.closest('svg'))continue;if(getComputedStyle(t).pointerEvents==='none')continue;if(t.closest('label')&&t.closest('label')===e.closest('label'))continue;bad++;who=(t.id||t.className.baseVal||t.className||t.tagName)+':'+t.textContent.trim().slice(0,22)}}if(bad){const k=n.textContent.trim().slice(0,34)+' <- '+who;if(!seen.has(k)){seen.add(k);o.push(k)}}}}return o}"""
    for w in (320,360,390,430,560,640,667,700,736,768,820,844,912,932,960,1000,1030,1100,1180,1280,1440,1920):   # is any text covered by something else?
        pg=b.new_page(viewport={"width":w,"height":900},reduced_motion="reduce"); pg.goto(U+"?plain"); pg.add_style_tag(content="nav{position:static!important}"); pg.click('.gbtns [data-n="4"]'); pg.wait_for_timeout(250)
        for t in ("verdict","said","meter","ground"):
            pg.click("#t-"+t); pg.wait_for_timeout(100)
            if t=="meter": pg.click("#ladB"); pg.wait_for_timeout(300)
            pg.set_viewport_size({"width":w,"height":min(16000,pg.evaluate("document.body.scrollHeight")+50)}); pg.wait_for_timeout(100); c=pg.evaluate(COVER,t); pg.set_viewport_size({"width":w,"height":900}); bad+=c
            if c: print(w,t,"covered text:",c[:4])
        pg.close()
    print("covered text: checked at 22 widths")
    # every link that moves the reader: on a first visit, with motion on, the right card must be on screen at once. Second round: a browser that ignores smooth scrolling, as a real phone did on 2 January 2027
    JUMPS=[("said","#sdB","past"),("ground","#trA","hero"),("verdict","#goTr","trail"),("verdict","#bNum","numbers"),("verdict","#svD button","ground"),("verdict",'#verdict [data-go="said"]',"said"),("said",'#said [data-go="meter"]',"meter"),("meter",'#meter [data-go="ground"]',"ground")]+[("ground",f"role{i}",None) for i in range(3)]+[("ground",f"q{i}{j}",None) for i in range(3) for j in range(3)]
    DROP="""const o=Element.prototype.scrollIntoView,w=[scrollTo.bind(window),scrollBy.bind(window)],soft=x=>x&&x.behavior==='smooth'||(!x||!x.behavior||x.behavior==='auto')&&getComputedStyle(document.documentElement).scrollBehavior==='smooth';Element.prototype.scrollIntoView=function(x){if(!soft(x))o.call(this,x)};window.scrollTo=(...a)=>{if(typeof a[0]!=='object'||!soft(a[0]))w[0](...a)};window.scrollBy=(...a)=>{if(typeof a[0]!=='object'||!soft(a[0]))w[1](...a)}"""
    for drop in (0,1):
        for w,hh in ((411,733),(360,642),(1280,800)):
            for tab,sel,an in JUMPS:
                cx=b.new_context(viewport={"width":w,"height":hh},is_mobile=w<700,has_touch=w<700); pg=cx.new_page(); pg.goto(U); pg.click('.gbtns [data-n="4"]'); pg.wait_for_timeout(120); pg.click("#t-"+tab); pg.wait_for_timeout(120)
                if sel[:4]=="role": pg.click(f'#role [data-i="{sel[4]}"]'); an=pg.evaluate(f"D.roles[{sel[4]}][4]"); sel="#roleB"
                elif sel[0]=="q": pg.click(f'#role [data-i="{sel[1]}"]'); an=pg.evaluate(f"D.roles[{sel[1]}][5][{sel[2]}][2]"); sel=f"#mtL li:nth-child({int(sel[2])+1}) [data-to]"
                e=pg.locator(sel).first; e.scroll_into_view_if_needed(); pg.wait_for_timeout(450)
                if drop: pg.evaluate("()=>{"+DROP+"}")
                e.click(); pg.wait_for_timeout(110); d=pg.evaluate("""a=>{const n=document.getElementById(a),s=['verdict','said','meter','ground'].includes(a),p=s?document.querySelector('nav').getBoundingClientRect().bottom:parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop),end=innerHeight+scrollY>=document.body.scrollHeight-2;return n.getClientRects().length?[Math.round(n.getBoundingClientRect().top-p),end]:[9999,false]}""",an)
                if not (-3<=d[0]<=(60 if an in ("verdict","said","meter","ground") else 3) or d[1] and 0<d[0]<hh*.6): bad.append("jump"); print("jump",w,"ignores smooth" if drop else "normal",tab,sel,"to",an,"is off by",d)
                cx.close()
    print("jumps: checked",len(JUMPS),"links at three sizes, twice")
    b.close(); sys.exit(1 if bad else 0)
