"""Recomputes every number the page states and proves each fact has one home. Run: python3 tests/test_numbers.py"""
import csv, json, pathlib, re
R=pathlib.Path(__file__).resolve().parents[1]; h=(R/"docs/index.html").read_text(encoding="utf-8")
D=json.loads(re.search(r"const D=(\{.*?\});\nconst \$",h,re.S)[1]); ok=0
def t(c,m):
    global ok; assert c,m; ok+=1
for r in D["rows"]:
    if r["n"] and r["d"]: t(abs(100*r["n"]/r["d"]-r["s"])<.001,r); t(r["n"]<r["d"],r)
    t(0<r["s"]<100 and r["src"] in D["src"],r)
F=D["firms"]; s=lambda f,p:next(r["s"] for r in D["rows"] if r["f"]==f and r["p"]==p); g={x["f"]:x for x in D["gm"]}
def split(k,c): v=[x[k] for x in F.values() if x.get(k) is not None]; return sum(x>=c-.005 for x in v),sum(abs(x)<c-.005 for x in v),sum(x<=-c+.005 for x in v)
t(split("dLatest",4)==(5,3,2),"latest"); t(split("dFull",4)==(5,3,2),"full"); t(split("dFull",5)==(4,4,2),"sensitivity"); t(round(s("LTM","FY2026")-s("LTM","FY2022"),1)==5.9 and [round(s("LTM",p),1) for p in("FY2022","FY2026")]==[67.0,72.9],"LTM")
t(round(100*35762/261087,1)==13.7 and round(100*31339/423076,1)==7.4,"LTM purely fixed price"); t(100*291906/(423076-16396)-s("LTM","FY2022")>4,"LTM still moves 4 points with products left out")
t(round(s("WNS (billed by headcount)","FY2022"),1)==63.4 and round(s("WNS (billed by headcount)","FY2023"),1)==67.7,"WNS filed years")
t(len(D["gm"])==11 and sorted(x["f"] for x in D["gm"] if x["d"]>0)==["Coforge","Genpact","Mphasis"],"margins: eight down, three up"); t(round(100-100*2834.8/4371.172,1)==g["Genpact"]["bv"],"Genpact 2022")
# did the move pay: ranks against growth and margin, and with each firm left out in turn
G=D["gr"]; rk=lambda v:[sorted(v).index(x)+1 for x in v]
def rho(a,b): a,b=rk(a),rk(b); m=(len(a)+1)/2; return sum((x-m)*(y-m) for x,y in zip(a,b))/sum((x-m)**2 for x in a)
t(len(G)==10 and {x["f"] for x in G}=={f for f in F if F[f].get("dFull") is not None},"same ten firms")
for x in G: t(abs(x["r"]-100*((x["lv"]/x["bv"])**(1/x["y"])-1))<.051,x["f"])
t(round(rho([x["m"] for x in G],[x["r"] for x in G]),2)==-.15,"growth rank"); M=[x for x in G if x["gm"] is not None]; t(round(rho([x["m"] for x in M],[x["gm"] for x in M]),2)==-.17,"margin rank"); e=[rho([x["m"] for x in M if x is not o],[x["gm"] for x in M if x is not o]) for o in M]; t((round(min(e),2),round(max(e),2))==(-.48,.19),"margin, leave one out"); q=[x["m"] for x in G if F[x["f"]]["ms"]=="Fixed price"]; t((len(q),sum(v>=4 for v in q),sum(abs(v)<4 for v in q),sum(v<=-4 for v in q))==(6,4,2,0),"plain fixed-price labels only"); t(len(M)==9 and sum(x["gm"]<0 for x in M)==7,"fell at 7 of 9")
d=[rho([x["m"] for x in G if x is not o],[x["r"] for x in G if x is not o]) for o in G]; t((round(min(d),2),round(max(d),2))==(-.43,.17),"leave one out")
o=sorted(G,key=lambda x:x["r"]); t((o[0]["f"],o[-1]["f"])==("Wipro","Coforge") and o[0]["m"]<-4 and o[-1]["m"]<-4,"slowest and fastest both moved away")
N=lambda f:[(x["y"],round(x["s"],1)) for x in D["near"] if x["f"]==f]; t(N("WNS outcome-based")==[(2011,.5),(2012,1.4),(2013,1.1),(2014,.9),(2015,1.1),(2016,.7),(2017,.3)],"WNS outcome line"); t(N("Mphasis per unit")[0][1]==16.0 and N("Mphasis per unit")[-1][1]==8.4 and N("Cognizant per unit")[0][1]==10.0 and N("Cognizant per unit")[-1][1]==9.2,"per unit")
t(round(s("Cognizant","2022")-s("Cognizant","2018"),1)==5.7 and round(s("Cognizant","Jan–Sep 2026")-s("Cognizant","2022"),1)==6.6,"Cognizant pace")
t(round(100*1474/16558,1)==8.9 and round(100*6917/16558,1)==41.8 and round(49.3+8.9+41.8,1)==100,"Cognizant lines")
t(round(100*(797231-65900)/(4727940-65900),1)==15.7 and 15.7>s("EPAM","2023"),"EPAM 2024 clears the year before"); t(12.6<s("EPAM","2024"),"EPAM 2025 does not")
t([round(s("Wipro",p),1) for p in("FY2021","FY2022")]==[61.7,57.9],"Wipro fell before ChatGPT")
t([s("Coforge",p) for p in("FY2022","FY2023","FY2024","FY2025","FY2026")]==[54.0,52.0,50.4,46.2,46.9] and abs(100*77010/164027-s("Coforge","FY2026"))<.06,"Coforge full years, 2026 agrees with its audited accounts")
t(D["cig"]=={"as reported":50.4,"with Cigniti":42.5,"without Cigniti":49.0} and round(50.4-49.0,1)==1.4,"Coforge with and without Cigniti")
t(D["wn"]=={"2024":28.8,"2025":26.5} and 966205+200802+89166+24822+33947==1314942 and [x["s"] for x in D["near"] if x["f"].startswith("WNS others") and x["y"] in(2024,2025)]==[4.2,2.6],"WNS: text and table, and the Others line")
t(all(re.fullmatch(r"(FY)?20\d\d",F[f][k]) for f in F for k in("base","full")),"last full year is twelve months for every firm")
t({f:F[f]["ms"] for f in F if F[f]["ms"]!="Fixed price"}=={"LTM":"Not billed hourly","Grid Dynamics":"Fixed fee","Wipro":"Fixed + volume","Coforge":"Fixed + transactions"},"labels that are not plain fixed price")
t([round(s("Mphasis",p),1) for p in("FY2025","FY2026")]==[31.9,44.3],"Mphasis"); t(round(s("WNS (billed by headcount)","FY2018"),1)==62.5,"WNS"); t(round(100*106.6/130)==82,"Globant progress"); t(round(100*2983.6/5230.8)==57,"Maximus")
S=8*.7*.25; t(round(3*S+2*S*.4,1)==5.3 and round(2*S*.6,1)==1.7 and round(5*(8*.25),1)==10 and round(5*(S-2),1)==-3 and round(100*(3*S+.8*S)/(5*S))==76,"simulator"); t(all(abs(a+b-5*S)<1e-9 for a,b in((10,5*(S-2)),(2*S*.6,3*S+2*S*.4),(2.5*S,2.5*S))) and round(5*S,1)==7.0,"both sides add up to the cost AI removes, in every deal")
k=[x[2] for x in D["src"].values()]; t(round(100*sum(x in("Filing","Company document") for x in k)/len(k))>=80,"source mix")
t(len(D["cog"])-1+len(D["claims"])+1+1+len(D["tags"])+1+1+1==20,"20 re-checked items: 3 Cognizant, 6 claims, Capgemini, Accenture, McKinsey, WNS, 6 tags, 1 survey"); t(D["src"]["mck"][2]=="News report" and all(len(x)==4 and "." in x[3] for x in D["src"].values()),"every source says who published it")
full=[D["firms"][f]["dFull"] for f in D["firms"]]+[m["d"] for m in D["more"]]; t(len(full)==14 and [sum(x>=4 for x in full),sum(-4<x<4 for x in full),sum(x<=-4 for x in full)]==[6,5,3],"fourteen firms")
for m in D["more"]: t(abs(m["d"]-(m["b"]-m["a"]))<.051 and abs(100*((m["rb"]/m["ra"])**.25-1)-m["r"])<.051 and len(m["src"])==2,"more "+m["f"])
t(max(D["more"],key=lambda m:m["r"])["f"]=="KPIT" and D["more"][0]["r"]>21.2,"KPIT fastest of fourteen")
def rk(v): s=sorted(v); return [s.index(x)+1 for x in v]
def rho(a,b):
    a,b=rk(a),rk(b); m=(len(a)+1)/2; return sum((x-m)*(y-m) for x,y in zip(a,b))/sum((x-m)**2 for x in a)
t(round(rho(full,[next(g["r"] if "r" in g else g["g"] for g in D["gr"] if g["f"]==f) for f in D["firms"]]+[m["r"] for m in D["more"]]),2)==.13,"growth score, fourteen firms")
for c in D["claims"]: t(re.fullmatch(r"\d{1,2} \w{3} 20\d\d",c["d"]),"exact date: "+c["f"])
def ids(o):
    if isinstance(o,dict): o=list(o.values())
    if isinstance(o,list):
        for x in o: yield from ids(x)
    elif isinstance(o,str): yield o
used={x for n in("rows","firms","gm","gr","near","more","cog","claims","shown","tags","checks","calls") for x in ids(D[n])}; t({i for i in D["src"] if i not in used}<={"lunon","wnsDeal","g25","g26","g26c3","wns18","wns20","wns21","wns22","wns25","wns12","wns15","wns17","hfs","hcl19","hcl21b","cra","mck","cigniti","hfsS"},"unused sources")
text=re.sub(r"<script.*?</script>|<style.*?</style>","",h,flags=re.S).lower(); j=json.dumps(D).lower()
import os
words=["layoff","lorem","outcome-driven"]+(open(os.environ["PRIVATE_WORDS"]).read().split() if os.environ.get("PRIVATE_WORDS") else [])  # names that must never reach the page
for w in words: t(w not in text and w not in j,w)
# one fact, one home: read each tab as a visitor sees it, without the full table
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); pg=b.new_page(viewport={"width":1280,"height":900},reduced_motion="reduce"); pg.goto("file://"+str(R/"docs/index.html")); pg.click('.gbtns [data-n="4"]'); T={}
    for x in("verdict","said","meter","ground"):
        pg.click("#t-"+x); pg.wait_for_timeout(100)
        if x=="meter": pg.click("#ladB")
        if x=="ground":
            T[x]=""
            for i in range(6): pg.click(f'#cs [data-i="{i}"]'); pg.click('#case [data-v="0"]'); T[x]+=pg.evaluate("document.getElementById('ground').textContent.replace(document.getElementById('tbox').textContent,'')")
        else: T[x]=pg.evaluate("id=>document.getElementById(id).innerText",x)
    b.close()
for f in("73.5%","28.8%","26.5%","49.0%","under 45%","8.9%","49.3%","$106.6M","44.3%","32.4%","$0.99","$1.50","$0.09","57%","8 of 12","15.7%","61.7%","−8.2","non-linear","Encora","Maximus","Zendesk","TCS","CI&T, 11","11 Aug","19 Nov","Capgemini","expect to sign","1.4%","McKinsey","KPIT","fastest grower","16.0"):
    n=[x for x in T if f in T[x]]; t(len(n)<=1,(f,n))
print(ok,"checks passed;",len(D["rows"]),"shares,",len(D["src"]),"sources; words per tab",{x:len(T[x].split()) for x in("verdict","said","meter")})
