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
# Coforge after March 2026: could Encora alone explain the fall? US$ million, from the two earnings calls. Yes if 0 to 100% of its work is fixed price
for tot,sh,enc in ((592.2,43.0,100.7),(652.2,40.5,147.5)): need=(sh*tot-46.3*(tot-enc))/enc; t(15<need<30,("Encora large enough to explain the fall",need))
# years that sit next to each other but come from different documents must be counted the same way: a second filing gives the same figure
SF={(x["firm"],x["period"]):x for x in csv.DictReader(open(R/"data/second_filing.csv"))}; MX=list(csv.DictReader(open(R/"data/contract_mix.csv")))
for x in MX:
    y=SF.get((x["firm"],x["period"]))
    if y: t(float(y["amount_or_pct"])==float(x["amount"] or x["share_pct"]) and (not y["total"] or abs(float(y["total"])-float(x["total"]))<1),("second filing differs",x["firm"],x["period"]))
for a,b in zip(MX,MX[1:]):
    if a["firm"]==b["firm"] and a["firm"] in F and a["source_id"]!=b["source_id"] and b["period"][:2]=="FY" or a["firm"]==b["firm"] and a["firm"] in F and a["source_id"]!=b["source_id"] and len(b["period"])==4: t((a["firm"],a["period"]) in SF or (b["firm"],b["period"]) in SF,("years from different documents, no second filing",a["firm"],a["period"],b["period"]))
t(split("dLatest",4)==(5,3,2),"latest"); t(split("dFull",4)==(5,3,2),"full"); t(split("dFull",5)==(4,4,2),"sensitivity"); t(split("dSame",4)==(5,4,1) and split("dSame",5)==(2,7,1) and round(F["Wipro"]["dSame"],1)==-3.8 and sorted(f for f in F if 4<=F[f]["dSame"]<5)==["Cognizant","LTM","Mphasis"],"same three years for every firm"); t(round(s("LTM","FY2026")-s("LTM","FY2022"),1)==5.9 and [round(s("LTM",p),1) for p in("FY2022","FY2026")]==[67.0,72.9],"LTM")
t(round(100*35762/261087,1)==13.7 and round(100*31339/423076,1)==7.4,"LTM purely fixed price"); t(100*291906/(423076-16396)-s("LTM","FY2022")>4,"LTM still moves 4 points with products left out")
t(round(s("WNS (billed by headcount)","FY2022"),1)==63.4 and round(s("WNS (billed by headcount)","FY2023"),1)==67.7,"WNS filed years")
t(len(D["gm"])==11 and sorted(x["f"] for x in D["gm"] if x["d"]>0)==["Coforge","Genpact","Mphasis"],"margins: eight down, three up"); t(round(100-100*2834.8/4371.172,1)==g["Genpact"]["bv"],"Genpact 2022")
SRC={x["id"]:x for x in csv.DictReader(open(R/"data/sources.csv",encoding="utf-8"))}
for x in MX:
    if x["firm"] in F: interim=bool(re.search(r"quarter|10-Q|September 20|, September|Q[13] ",SRC[x["source_id"]]["title"])) ; part=not re.fullmatch(r"(FY)?20\d\d",x["period"]); t(not(interim and not part),("a full year points to a part-year document",x["firm"],x["period"],x["source_id"]))
t([x["source_id"] for x in MX if x["firm"]=="Infosys" and x["period"] in("FY2026","Apr\u2013Sep 2026")]==["infy26","infyH1"],"Infosys: annual and interim filings")
KU={(x["firm"],x["period"]):SRC[x["source_id"]]["url"] for x in MX}; t(len(SF)==42 and all(y["url"]!=KU[k] for k,y in SF.items()),"a second filing is never the first one again")
t(all(set(x)>={"publisher_site","kind","evidence","period_or_event","published"} and x["evidence"] and x["period_or_event"] for x in SRC.values()) and {x["evidence"] for x in SRC.values()}=={"Filed by the company","Published by the company","Said by the company","Public price page","Reported by a news outlet","Analyst survey","Third party"} and all(re.fullmatch(r"|20\d\d-\d\d-\d\d",x["published"]) for x in SRC.values()) and sum(bool(x["published"]) for x in SRC.values())>=60,"source fields")
t(all(F[f]["line"]==next(x["line_in_latest_filing"] for x in MX if x["firm"]==f) and F[f]["line"] for f in F),"every firm shows the name of its own line")
# did the move pay: ranks against growth and margin, and with each firm left out in turn
G=D["gr"]
def rk(v):   # ranks, 1 for the smallest; equal values share the average of their ranks
    o=sorted(v); return [(o.index(x)+1+len(o)-o[::-1].index(x))/2 for x in v]
def rho(a,b):   # Spearman: the ordinary correlation of the two sets of ranks
    a,b=rk(a),rk(b); ma,mb=sum(a)/len(a),sum(b)/len(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
t(rk([5,1,3,3])==[4,1,2.5,2.5] and rk([2,2,2])==[2,2,2],"ties share the average rank"); t(abs(rho([1,2,3,4],[2,4,6,8])-1)<1e-9 and abs(rho([1,2,3,4],[9,7,5,1])+1)<1e-9 and abs(rho([1,2,2,3],[1,3,2,4])-.9486832980505138)<1e-9,"+1 same order, -1 opposite order, and a tied case worked out by hand")
# THE SCORES SHOWN ON THE PAGE: everything per year. The pop-up and the README are compared with these further down
PY=[(x["f"],x["m"]/x["y"],x["r"],None if x["gm"] is None else x["gm"]/x["y"]) for x in G]; PM=[x for x in PY if x[3] is not None]
t(len(PY)==10 and round(rho([x[1] for x in PY],[x[2] for x in PY]),2)==-.14,"growth score, per year, ten firms"); t(len(PM)==9 and round(rho([x[1] for x in PM],[x[3] for x in PM]),2)==-.27,"margin score, per year, nine firms")
t(all(len(set(v))==len(v) for v in([x[1] for x in PY],[x[2] for x in PY],[x[3] for x in PM])),"no ties in the displayed scores, so the tie rule changes nothing")
t(len(G)==10 and {x["f"] for x in G}=={f for f in F if F[f].get("dFull") is not None},"same ten firms")
for x in G: t(abs(x["r"]-100*((x["lv"]/x["bv"])**(1/x["y"])-1))<.051,x["f"])
t(round(rho([x["m"] for x in G],[x["r"] for x in G]),2)==-.15,"cross-check only: growth score with the total move since 2022"); M=[x for x in G if x["gm"] is not None]; t(round(rho([x["m"] for x in M],[x["gm"] for x in M]),2)==-.17,"cross-check only: margin score with the total move since 2022"); e=[rho([x["m"] for x in M if x is not o],[x["gm"] for x in M if x is not o]) for o in M]; t((round(min(e),2),round(max(e),2))==(-.48,.19),"margin, leave one out"); q=[x["m"] for x in G if F[x["f"]]["ms"]=="Fixed price"]; t((len(q),sum(v>=4 for v in q),sum(abs(v)<4 for v in q),sum(v<=-4 for v in q))==(6,4,2,0),"plain fixed-price labels only"); t(len(M)==9 and sum(x["gm"]<0 for x in M)==7,"fell at 7 of 9")
d=[rho([x["m"] for x in G if x is not o],[x["r"] for x in G if x is not o]) for o in G]; t((round(min(d),2),round(max(d),2))==(-.43,.17),"leave one out")
o=sorted(G,key=lambda x:x["r"]); t((o[0]["f"],o[-1]["f"])==("Wipro","Coforge") and o[0]["m"]<-4 and o[-1]["m"]<-4,"slowest and fastest both moved away")
N=lambda f:[(x["y"],round(x["s"],1)) for x in D["near"] if x["f"]==f]; t(N("WNS outcome-based")==[(2011,.5),(2012,1.4),(2013,1.1),(2014,.9),(2015,1.1),(2016,.7),(2017,.3)],"WNS outcome line"); t(N("Mphasis transaction-based")[0][1]==16.0 and N("Mphasis transaction-based")[-1][1]==8.4 and N("Cognizant transaction or volume-based")[0][1]==10.0 and N("Cognizant transaction or volume-based")[-1][1]==9.2,"per unit")
t(round(s("Cognizant","2022")-s("Cognizant","2018"),1)==5.7 and round(s("Cognizant","Jan–Sep 2026")-s("Cognizant","2022"),1)==6.6,"Cognizant pace")
t(round(100*1474/16558,1)==8.9 and round(100*6917/16558,1)==41.8 and round(49.3+8.9+41.8,1)==100,"Cognizant lines")
t(D["epw"]=={"2024":15.1,"2025":12.5} and round(100*(797231-98500)/(4727940-98500),1)==15.1 and 15.1>s("EPAM","2023"),"EPAM 2024 clears the year before, with all five purchases out"); t(12.5<s("EPAM","2024"),"EPAM 2025 does not")
t([round(s("Wipro",p),1) for p in("FY2021","FY2022")]==[62.0,57.9] and round(s("Wipro","FY2021")-s("Wipro","FY2022"),1)==4.1 and round(s("Wipro","FY2022")-s("Wipro","FY2026"),1)==5.5,"Wipro fell before ChatGPT, like for like")
t([s("Coforge",p) for p in("FY2022","FY2023","FY2024","FY2025","FY2026")]==[54.0,52.0,50.4,46.2,46.9] and abs(100*77010/164027-s("Coforge","FY2026"))<.06,"Coforge full years, 2026 agrees with its audited accounts")
t([x[2] for x in D["cig"]]==[53.1,49.3,50.4,42.5,49.0,46.7,45.9,46.3,43.0,40.5] and [x[1] for x in D["cig"]].count("without Cigniti")==1 and D["cig"][-1][2]==round(s("Coforge","Sep 2026 qtr"),1),"Coforge by quarter"); W={c["k"]:c["w"]+c["h"] for c in D["calls"]}; t(len(D["calls"])==7 and all(x in W["Coforge"] for x in("53.1%","50.4%","42.5%","49.0%","46.3%","40.5%","neither show it nor rule it out")) and all(x in W["Wipro"] for x in("4.1","5.5","neither show it nor rule it out")) and "not confirmed" in W["EPAM"] and "6% to 7%" in W["The big one"],"the calls say what the numbers say"); t(not any(w in json.dumps(D["calls"]) for w in("was earned","No sign of it","hide it")),"calls never claim more than the sources")
t(D["wn"]=={"report text 2025":28.8,"report table 2025":26.5,"report table 2024":28.8,"report table, without repair payments 2025":23.7,"Capgemini slides 2025":24} and 966205+200802+89166+24822+33947==1314942 and [x["s"] for x in D["near"] if x["f"].startswith("WNS others") and x["y"] in(2024,2025)]==[4.2,2.6],"WNS: text and table, and the Others line")
# WNS files its headcount share on two totals. Both must give the same headcount revenue, within rounding, and the first must be the share on the page
for x in csv.DictReader(open(R/"data/wns_without_repair_payments.csv")):
    rv,rp,a,b=(float(x[k]) for k in("revenue_usd_m","repair_payments_usd_m","headcount_pct_of_revenue","headcount_pct_without_repair_payments")); t(abs(a*rv-b*(rv-rp))/100<=.0005*(2*rv-rp)+.1 and b>a,("WNS on both totals",x["fiscal_year"])); t(abs(a-s("WNS (billed by headcount)","FY"+x["fiscal_year"]))<.06 and D["wnr"][x["fiscal_year"]]==b,("WNS filed share",x["fiscal_year"]))
t(round(100-D["wnr"]["2025"],1)==D["wn"]["report table, without repair payments 2025"]==23.7 and round(23.7)==D["wn"]["Capgemini slides 2025"] and round(D["wnr"]["2025"]-D["wnr"]["2022"],1)==7.8,"the 24% is the filed table without repair payments, and the rise holds on that total"); t("explains the gaps" not in h and "No calculation given" not in h and "no explanation was found" not in (R/"README.md").read_text(encoding="utf-8"),"no old line left about the three numbers")
t(all(x["share_of"]==("revenue without product sales" if x["firm"]=="Wipro" else "total revenue") for x in MX if x["firm"] in F) and all(x["share_of"] for x in MX),"what every share is a share of")
t(all(re.fullmatch(r"(FY)?20\d\d",F[f][k]) for f in F for k in("base","full")),"last full year is twelve months for every firm")
t([c[2][0][0] for c in D["cog"]]==["fixed","both","fixed","fixed"] and round(100*8167/16558,1)==49.3 and round(100*(8167+1474)/16558,1)==58.2,"Cognizant: each bar shows what was said, and the filed lines"); t({f:F[f]["ms"] for f in F if F[f]["ms"]!="Fixed price"}=={"LTM":"Not billed hourly","Grid Dynamics":"Fixed fee","Wipro":"Fixed + volume","Coforge":"Fixed + transactions"},"labels that are not plain fixed price")
t([round(s("Mphasis",p),1) for p in("FY2025","FY2026")]==[31.9,44.3],"Mphasis"); t(round(s("WNS (billed by headcount)","FY2018"),1)==62.5,"WNS"); t(round(100*106.6/130)==82,"Globant progress"); t(round(100*2983.6/5230.8)==57,"Maximus")
S=8*.7*.25; t(round(3*S+2*S*.4,1)==5.3 and round(2*S*.6,1)==1.7 and round(5*(8*.25),1)==10 and round(5*(S-2),1)==-3 and round(100*(3*S+.8*S)/(5*S))==76,"simulator"); t(all(abs(a+b-5*S)<1e-9 for a,b in((10,5*(S-2)),(2*S*.6,3*S+2*S*.4),(2.5*S,2.5*S))) and round(5*S,1)==7.0,"both sides add up to the cost AI removes, in every deal")
k=[x[2] for x in D["src"].values()]; t(round(100*sum(x in("Filing","Company document") for x in k)/len(k))>=80,"source mix")
t(len(D["cog"])-1+len(D["claims"])+1+1+len(D["tags"])+1+1+1+1+1==21,"21 re-checked items: 3 Cognizant, 6 claims, 2 Capgemini, Accenture, McKinsey, WNS, 5 tags, Maximus, 1 survey"); t(D["src"]["mck"][2]=="News report" and all(len(x)==4 and "." in x[3] for x in D["src"].values()),"every source says who published it")
full=[D["firms"][f]["dFull"] for f in D["firms"]]+[m["d"] for m in D["more"]]; t(len(full)==14 and [sum(x>=4 for x in full),sum(-4<x<4 for x in full),sum(x<=-4 for x in full)]==[6,5,3],"fourteen firms")
for m in D["more"]: t(abs(m["d"]-(m["b"]-m["a"]))<.051 and abs(100*((m["rb"]/m["ra"])**.25-1)-m["r"])<.051 and len(m["src"])==2,"more "+m["f"])
t(max(D["more"],key=lambda m:m["r"])["f"]=="KPIT" and D["more"][0]["r"]>21.2,"KPIT fastest of fourteen")
t(round(rho(full,[next(g["r"] if "r" in g else g["g"] for g in D["gr"] if g["f"]==f) for f in D["firms"]]+[m["r"] for m in D["more"]]),2)==.13,"growth score, fourteen firms")
for c in D["claims"]: t(re.fullmatch(r"\d{1,2} \w{3} 20\d\d",c["d"]),"exact date: "+c["f"])
def ids(o):
    if isinstance(o,dict): o=list(o.values())
    if isinstance(o,list):
        for x in o: yield from ids(x)
    elif isinstance(o,str): yield o
used={x for n in("rows","firms","gm","gr","near","more","cog","claims","shown","tags","apart","checks","calls") for x in ids(D[n])}; t({i for i in D["src"] if i not in used}<={"lunon","wnsDeal","wnsDeck","g25","g26","g26c3","wns18","wns20","wns21","wns22","wns25","wns12","wns15","wns17","hfs","hcl19","hcl21b","cra","mck","cigniti","hfsS"},"unused sources")
# ---- plain words, the glossary and the three worked examples ----
PL,TR,GO=D["plain"],{x["k"]:x for x in D["trail"]},{g[0]:g for g in D["gloss"]}
t(list(PL)==["hero","sieve","marg","sim","s4","ask4","claims6","outs","wn3","who","ladder","past","unit","buy","test"] and all(len(x)==3 and all(4<=len(q.split())<=34 and q.endswith(".") for q in x) for x in PL.values()),"fifteen charts, three short answers each")
d100=lambda v:int(v+.5); has=lambda k,i,*a:t(all(q in PL[k][i] for q in a),("plain words",k,a))
has("hero",0,"In 2025",f"${d100(s('Cognizant','2025'))} of every $100","In 2022",f"about ${d100(s('Cognizant','2022'))}"); t((d100(s("Cognizant","2025")),d100(s("Cognizant","2022")))==(47,43),"47 and 43")
has("sieve",0,"three of the five"); has("sieve",1,"any of the five"); has("marg",1,"Ten firms")
has("ask4",0,"50%","58%","49.3%"); t([c[2][0][1] for c in D["cog"]]==[50,58,58,49.3],"what the leaders and the filing said")
has("claims6",0,"six"); has("claims6",1,"three open"); t(len(D["claims"])==6 and [c["st"] for c in D["claims"]].count("Open")==3,"six claims, three open")
has("outs",0,"March 2025",f"${d100(s('WNS (billed by headcount)','FY2025')-.03)} of every $100","Three years earlier",f"${d100(s('WNS (billed by headcount)','FY2022'))}"); t(round(100*966205/1314942,1)==73.5 and d100(100*966205/1314942)==73,"73 of every 100 from the amounts, before rounding")
w3=list(D["wn"].values()); has("wn3",0,"Two documents give three answers","almost 5 points"); t(4.5<D["wn"]["report text 2025"]-D["wn"]["Capgemini slides 2025"]<5,"almost 5 points apart")
has("who",0,"Ten firms","Five large ones"); has("ladder",1,"five public price pages"); t(len(D["tags"])==5,"five price pages")
has("past",0,"$1.40 of every $100"); t(max(x["s"] for x in D["near"] if x["f"]=="WNS outcome-based")==1.4,"1.4% is the peak")
m3=[x["s"] for x in D["near"] if x["f"]=="Mphasis transaction-based"]; has("unit",0,"March 2022",f"${d100(m3[0])} of every $100","Four years later",f"about ${d100(m3[-1])}"); t((d100(m3[0]),d100(m3[-1]))==(16,8) and abs(1949/1950-1)<.001,"16 and 8; at Cognizant 1,950 and 1,949")
has("buy",0,"two in three","one in five"); has("buy",1,"304 executives"); t(abs(D["ready"][0][0]/100-2/3)<.02 and D["ready"][1][0]<20,"two in three, fewer than one in five")
t(D["shows"][0]=="Five of the ten firms moved toward fixed price, or the nearest line they file. Two moved away." and split("dFull",4)==(5,3,2) and split("dLatest",4)==(5,3,2) and D["shows"][1].startswith("Four companies") and len(D["said4"])==4 and len(D["shows"])==len(D["notproved"])==3,"shown and not proved")
# the filed tables: every column adds up, the outlined line is the one behind the meter, and every sentence about it is recalculated
WE=list(csv.DictReader(open(R/"data/worked_examples.csv",encoding="utf-8"))); cm={(x["firm"],x["period"]):x for x in csv.DictReader(open(R/"data/contract_mix.csv",encoding="utf-8"))}
t(list(TR)==["Cognizant","WNS","Grid Dynamics"],"three examples")
for k,x in TR.items():
    L=[q for q in x["rows"] if q[0]!="Total"]; t(len(x["cols"])==len(x["docs"])==len(x["rows"][0])-1 and [e["source_id"] for e in WE if e["example"]==k and e["line"]==x["rows"][0][0]]==x["docs"],("documents",k))
    for i,c in enumerate(x["cols"],1):
        tot=next((q[i] for q in x["rows"] if q[0]=="Total"),100); t(abs(sum(q[i] for q in L if isinstance(q[i],(int,float)))-tot)<.001,("the filed lines add up",k,c)); p=x["rows"][x["pick"]]
        if k!="WNS": y=cm[(k,c)]; t((float(y["amount"]),float(y["total"]),y["source_id"])==(p[i],tot,x["docs"][i-1]),("the outlined line is the one behind the meter",k,c))
N2={x["y"]:x for x in D["near"] if x["f"]=="WNS outcome-based"}; p=TR["WNS"]["rows"][TR["WNS"]["pick"]]; t(p==["Outcome-based",N2[2012]["s"],N2[2017]["s"],"no line"] and [N2[2012]["src"],N2[2017]["src"]]==TR["WNS"]["docs"][:2] and next(x for x in D["near"] if x["f"].startswith("WNS others") and x["y"]==2018)["s"]==TR["WNS"]["rows"][-1][3],"WNS lines match the chart")
t("$1.40 to 30 cents" in TR["WNS"]["say"] and "$43 to about $47" in TR["Cognizant"]["say"] and (d100(s("Grid Dynamics","2022")),d100(s("Grid Dynamics","2025")))==(8,7) and "$8, then about $7" in TR["Grid Dynamics"]["say"],"the sums in everyday words")
t("1.4 points a year from 2018 to 2022" in TR["Cognizant"]["a"] and "1.6 a year" in TR["Cognizant"]["a"] and round((s("Cognizant","2022")-s("Cognizant","2018"))/4,1)==1.4 and round((s("Cognizant","2025")-s("Cognizant","2022"))/3,1)==1.6,"Cognizant's pace before and after")
t("share of all revenue" in F["Grid Dynamics"]["note"] and abs(100*30521/411827-s("Grid Dynamics","2025"))<.001 and 378899+30521+2407==411827,"Grid Dynamics: a share of all revenue")
t("the decrease in such revenue" in TR["WNS"]["a"] and h.count("the decrease in such revenue")==2,"WNS's own reason, same words in both places")
# the glossary: every word the reader was promised, in short sentences, and no dotted word without a meaning
t(len(GO)==len(D["gloss"]) and {"time and materials, T&M","full-time equivalent, FTE"}<={g[3] for g in GO.values()} and {"Fixed price","Transaction-based","Outcome-based","Revenue mix","Gross margin","Fiscal year","Billable unit"}<={g[2] for g in GO.values()} and all(len(g[4].split())<=26 for g in GO.values()),"glossary")
t("47% share means $47" in GO["mix"][4] and 45-40==5 and "From 40% to 45% is 5 points" in GO["pt"][4] and "At 30%, $30 of every $100" in GO["gm"][4],"sums in the glossary"); dk=set(re.findall(r"data-w=[\\'\"]+(\w+)",h)); t(dk-{"how"}<=set(GO) and len(dk)>=17,("dotted words without a meaning",dk-set(GO)))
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
            for i in range(len(D['calls'])): pg.click(f'#cs [data-i="{i}"]'); pg.click('#case [data-v="0"]'); T[x]+=pg.evaluate("document.getElementById('ground').textContent.replace(document.getElementById('tbox').textContent,'')")
        else: T[x]=pg.evaluate("id=>document.getElementById(id).innerText",x)
    # the scores printed on the page and in the README are the ones calculated from the data
    pg.click("#t-verdict"); pg.click("#sbW"); pop=pg.inner_text("dialog[open]"); pg.keyboard.press("Escape"); rd=(R/"README.md").read_text(encoding="utf-8"); z=lambda v:f"{v:.2f}".replace("-","\u2212")
    col=lambda a,k:[x[k] for x in a]; lo=lambda a,k:[rho(col([y for y in a if y is not x],"m"),col([y for y in a if y is not x],k)) for x in a]; c1,c2=rho(col(G,"m"),col(G,"r")),rho(col(M,"m"),col(M,"gm")); YR=[dict(f=x["f"],m=x["m"]/x["y"],r=x["r"],gm=None if x["gm"] is None else x["gm"]/x["y"]) for x in G]; YM=[x for x in YR if x["gm"] is not None]; a1,a2,l1,l2=rho(col(YR,"m"),col(YR,"r")),rho(col(YM,"m"),col(YM,"gm")),lo(YR,"r"),lo(YM,"gm"); b14=rho(col(YR,"m")+[x["d"]/4 for x in D["more"]],col(YR,"r")+[x["r"] for x in D["more"]])
    num=lambda s:re.findall(r"\u2212?\d\.\d\d",s)
    t(num(pop)==[z(v) for v in(a1,a2,min(l1),max(l1),min(l2),max(l2),c1,c2,b14)] and max(l1+l2)<.2,("scores in the pop-up",num(pop)))
    t(f"revenue growth ({z(a1)}, ten firms) or with gross margin ({z(a2)}, nine firms)" in rd and "Growth, 10 firms" in pop and "Gross margin, 9 firms" in pop and "They say nothing about cause" in pop and f"growth score between {z(min(l1))} and {z(max(l1))}, and the margin score between {z(min(l2))} and {z(max(l2))}. With the total move since 2022 instead of the move per year, the scores are {z(c1)} and {z(c2)}." in rd,"scores in the README")
    # the calculator, for every renewal year, against a year-by-year ledger: what the client pays and what the work costs
    def ledger(fee,cut,ren,back):
        cost=fee*.7; new=cost*(1-cut/100); P={"Paid by the hour":[fee*(1-cut/100)]*5,"Fixed price":[fee-(cost-new)*back/100 if ren<5 and y>ren else fee for y in range(1,6)],"Shared saving":[fee-(cost-new)/2]*5}
        return {k:(sum(fee-x for x in v),sum(x-new-(fee-cost) for x in v)) for k,v in P.items()}
    V=lambda s:float(s.replace("\u2212","-").strip("M").replace("$",""))
    pg.evaluate("document.querySelector('#ctl details').open=true")
    for ren in range(1,6):
        pg.click(f'#ctl [data-y="{ren}"]')
        for fee,cut,back in((8,25,60),(2,5,0),(40,50,100),(13,30,20)):
            for k,v in(("fee",fee),("cut",cut),("back",back)): pg.fill("#r-"+k,str(v))
            L=ledger(fee,cut,ren,back)
            cost=pg.inner_text("#simC"); steps=pg.eval_on_selector_all("#ctl .wt b","e=>e.map(q=>q.textContent)"); yr=fee*.7*cut/100*back/100; t(all(abs((0 if q=="$0" else V(q))-yr*(4-i))<.0501 for i,q in enumerate(steps)) and (abs(V(re.search(r"\$[\d.]+M",cost)[0])-yr)<.0501 if yr>.005 else "saves the client nothing" in cost),("cost of waiting",fee,cut,back,cost,steps))
            for name,c,v in pg.eval_on_selector_all("#deals .deal","e=>e.map(d=>[d.querySelector('h3').textContent,...[...d.querySelectorAll('.two b')].map(x=>x.textContent)])"): t(abs(V(c)-L[name][0])<.0501 and abs(V(v)-L[name][1])<.0501,("calculator",ren,fee,cut,back,name,c,v,L[name]))
    # "Last full year" shows no part-year period
    pg.click('#segP [data-v="full"]'); pg.wait_for_timeout(200); q=pg.inner_text("#hero"); t(not re.search(r"(Jan|Apr|Jul|Sep)\b|qtr",q) and "not the whole market" in q,"full-year view"); t("Over the same three years for all ten: 5 up, 4 about the same, 1 down." in q and split("dSame",4)==(5,4,1),"the matched result stays in sight"); pg.click("#yrN [data-same]"); pg.wait_for_timeout(200); q=pg.inner_text("#hero"); t("Five went up, four stayed about the same, one went down." in q and "2022 to 2025 for every firm" in q and [int(x) for x in pg.eval_on_selector_all("#lanes .n b","e=>e.map(a=>a.textContent)")]==[5,4,1],"same three years")
    W3=pg.eval_on_selector_all("#mtr .gc","e=>e.map(a=>[a.dataset.f,a.querySelector('.mv b').textContent,a.querySelector('.me').textContent])"); t(len(W3)==10 and all(v==("+" if F[f]["dSame"]>0 else "\u2212")+f"{abs(F[f]['dSame']):.1f}" and ("FY22 to FY25" in m or "2022 to 2025" in m) for f,v,m in W3),("same three years, every meter",W3)); pg.click('#segP [data-v="latest"]'); pg.wait_for_timeout(200); t("Jul\u2013Sep 2026" in pg.inner_text("#hero"),"latest view names its months")
    for w,a in(("Same 3 years",[5,4,1]),("Latest filed",[5,3,2]),("Last full year",[5,3,2])): pg.get_by_role("button",name=w,exact=True).click(); pg.wait_for_timeout(150); t([int(x) for x in pg.eval_on_selector_all("#lanes .n b","e=>e.map(a=>a.textContent)")]==a and pg.eval_on_selector_all("#segP [aria-pressed=true]","e=>e.map(a=>a.textContent)")==[w],("the button a reader presses",w))
    t(not pg.is_visible("#replay") and pg.is_visible("#cut"),"no replay button when motion is switched off"); pg.click('#segP [data-v="full"]')
    # one dot per firm in each chart, placed where the data says; the people rows and the grid of squares show the filed shares
    # the chain 10, 5, 2, 0; where the biggest movers rank; four said and none filed; the number to use; one question for every firm
    nums=pg.eval_on_selector_all("#fun>div","e=>e.map(d=>[+d.querySelector('b').textContent,d.querySelectorAll('i.on').length])"); t(nums==[[10,10],[5,5],[2,2],[0,0]] and split("dFull",4)[0]==5,("the chain",nums))
    mv=sorted([x for x in YR if F[x["f"]]["dFull"]>=4],key=lambda x:-x["m"]); t(len(mv)==5,"five moved")
    for i,k,top,hit,say in(("#rkG","r",5,2,"2 of 5"),("#rkM","gm",4,1,"1 of 4")):
        al=[x["f"] for x in sorted([x for x in YR if x.get(k) is not None],key=lambda x:-x[k])]; want=[[x["f"],al.index(x["f"])+1,len(al)] for x in mv if x["f"] in al]
        got=pg.eval_on_selector_all(i+" button","e=>e.map(b=>[b.dataset.f,[...b.querySelectorAll('.ln i')].findIndex(q=>q.classList.contains('on'))+1,b.querySelectorAll('.ln i').length])"); t(got==want and sum(w[1]<=top for w in want)==hit and say in pg.inner_text(i+" .win"),("ranks of the biggest movers",i,got,want))
    t(len({q[8] for q in D["said4"]})==4 and pg.eval_on_selector_all("#sd em","e=>e.map(a=>a.textContent)")==[q[8] for q in D["said4"]],"why each of the four cannot be matched"); t([q[2] for q in D["said4"]]==["25%","10%","6\u20137%","80%"] and len({tuple(q[7]) for q in D["said4"]})==4 and next(c for c in D["claims"] if c["f"]=="TCS")["v"][1]==D["said4"][3][3] and D["cog"][0][2][1][1]==D["said4"][1][3],"said, not filed"); pg.click("#t-said"); t(pg.locator("#sd button").count()==4 and "26.5%" in pg.inner_text("#wnB .use") and pg.locator("#wnB .use").count()==1,"the number to use"); t(D["wn"]["report text 2025"]==D["wn"]["report table 2024"],"the text repeats the year before"); pg.click("#t-verdict")
    t(all(F[f]["ask"].endswith("?") and F[f]["ai"] for f in F) and len({F[f]["ask"] for f in F})==10 and "12.4-point" in F["Mphasis"]["ask"] and round(s("Mphasis","FY2026")-s("Mphasis","FY2025"),1)==12.4 and "13.7% to 7.4%" in F["LTM"]["ask"] and "57.9% to 52.4%" in F["Wipro"]["ask"] and "54%" in F["Infosys"]["ask"] and "7.4%" in F["Grid Dynamics"]["ask"] and round(s("Grid Dynamics","2025"),1)==7.4,"one question for every firm"); TOP={"What is counted","Guarantee","Quality","Proof","Full cost","If it fails","AI saving"}; t(all(len(r[5])==7 and {q[0] for q in r[5]}==TOP and all(q[1].endswith("?") and len(q[1].split())<=20 for q in r[5]) for r in D["roles"]) and len({q[1] for r in D["roles"] for q in r[5]})==21,"seven questions for every role, one on each topic")
    pg.evaluate("document.querySelector('#scD').open=true"); pg.wait_for_timeout(150)
    for i,k,n in(("#pGr","r",10),("#pGm","gm",9)):
        dots=pg.eval_on_selector_all(i+" [data-f]","e=>e.map(g=>{const c=g.querySelectorAll('circle')[1];return[g.dataset.f,+c.getAttribute('cx'),+c.getAttribute('cy')]})"); t(len(dots)==n,(i,len(dots)))
        v={x["f"]:x for x in YR}; X=[(v[f]["m"],x) for f,x,y in dots]; Y=[(v[f][k],y) for f,x,y in dots]; fit=lambda P:(P[0][1]-P[1][1])/(P[0][0]-P[1][0])
        for P in(X,Y): a=fit(P); t(all(abs(P[0][1]+a*(q-P[0][0])-z)<.2 for q,z in P),("dot position",i,k))
    pg.click("#t-said"); pg.wait_for_timeout(200); w=pg.eval_on_selector_all("#pBpo clipPath rect","e=>e.map(x=>+x.getAttribute('width')/2.4)"); t([round(x,1) for x in w]==[round(s("WNS (billed by headcount)","FY2022"),1),73.5,54.0,45.0],("people rows",w)); t("10.1 points more" in pg.inner_text("#pBpo") and round(s("WNS (billed by headcount)","FY2025")-s("WNS (billed by headcount)","FY2022"),1)==10.1,"WNS change")
    q=pg.inner_text("#wn3"); t("Check the year and the total" in q and "leaves out what WNS pays to car repairers" in q and "for the year before" in q,"each of the three numbers says why it differs"); pg.click("#wn2"); q=pg.inner_text("dialog[open]"); t(all(w in q for w in("28.8%","26.5%","23.7%","24%","footnote","does not say why","without payments to car repairers")) and q.count("28.8%")>=2,("where each of the three numbers comes from",q[:300])); pg.keyboard.press("Escape"); pg.click("#bpoW"); t("from 68.5% to 76.3%" in pg.inner_text("dialog[open]"),"WNS rises on its other total too"); pg.keyboard.press("Escape"); pg.click("#bMeth"); t("Every share is of the whole firm's revenue" in pg.inner_text("dialog[open]"),"the base is stated"); pg.keyboard.press("Escape")
    t(pg.eval_on_selector_all("#cog button .qb i","e=>e.map(x=>parseFloat(x.style.width))")==[50,10,58,58,49.3],"Cognizant bars"); t(pg.inner_text("#who h2")=="Ten firms let you check. Five don\'t." and [sum(x[1]=="files" for x in D["shown"]),sum(x[1]!="files" for x in D["shown"])]==[10,5],"who lets you check"); five=[x[0] for x in D["shown"] if x[1]!="files"]; line="TCS, HCLTech, Accenture, Capgemini and Tech Mahindra"; t(sorted(five)==sorted(line.replace(" and ",", ").split(", ")) and line in pg.inner_text("#who") and line in rd and h.count(line)==2,"the five firms, same names everywhere"); two={x["f"]:x for x in D["gm"]}; t(all(f"{f} margin {two[f]['d']/3:.1f} a year" in pg.inner_text("#two").replace("+","").replace("\u2212","-") for f in("CI&T","Genpact")) and all(two[f]["b"]=="2022" and two[f]["l"]=="2025" for f in("CI&T","Genpact")),"margins outside the ten, per year"); ltm=291906/(423076-16396)*100-174884/261087*100; t(f"{ltm:.1f}"=="4.8" and h.count("rise is at least 4.8 points")==2 and 3.95<264207/(380081-7793)*100-174884/261087*100<4,"LTM without product sales"); t("Management credits outcome-based deals but files no figure" in pg.inner_text("#sv") and "files no figure for them" in rd,"Mphasis has given a reason")
    # the contract test: every state a reader can reach give the level worked out here, apart from the page's own code. Every finished test gives one level, never a place in between
    import itertools
    st=pg.evaluate("""()=>{const o=[],K=D.checks.map(c=>c[0]),n=D.checks.map(c=>c[2].length);const go=(i,a)=>{if(i===6){for(const k in A)delete A[k];a.forEach((v,j)=>{if(v>=0)A[K[j]]=v});checks();const on=document.querySelector('#lvs .on b');o.push([a,document.querySelector('#dN').textContent,document.querySelector('#dO').textContent,on?+on.textContent:0,document.querySelector('#dialT').textContent,document.querySelectorAll('#checks .mk.y').length,+document.querySelector('#hand').style.opacity,(document.querySelector('#hand').style.transform.match(/[\\d.]+/)||[0])[0]*1]);return}for(let v=-1;v<n[i];v++)go(i+1,[...a,v])};go(0,[]);for(const k in A)delete A[k];checks();return o}""")
    def lv(x): return 1 if x[0]<5 else 2 if x[1]==1 else 3 if x[2]==1 else 4 if 1 in x[3:] else 5
    seen=set()
    for a,big,small,on,head,ticks,op,deg in st:
        can={lv(x) for x in itertools.product(*[[v] if v>=0 else range(6 if i==0 else 2) for i,v in enumerate(a)])}
        if len(can)==1: k=can.pop(); seen.add(k); assert big==str(k) and small==f"Level {k} of 5" and on==k and op==1 and abs(deg-(k-.5)*36)<.01,("contract test level",a,k,big,on,deg)
        else: assert on==0 and op==0 and -1 in a and all(int(c) in can for c in re.findall(r"\d",big)) ,("contract test still open",a,can,big)
        assert ticks==(a[0]==5)+sum(v==0 for v in a[1:]),("ticks",a,ticks)
    t(len(st)==7*3**5 and seen=={1,2,3,4,5},("contract test states",len(st)))
    pg.click("#t-ground"); t((pg.locator("#dots i.on").count(),pg.locator("#dots i").count())==(10,17) and "10 of 17" in pg.inner_text("#ground"),"comment count"); pg.click("#cntB"); z3=[int(v) for v in re.findall(r"^(\d+)$",pg.inner_text("dialog[open] dl"),re.M)]; t(z3==[10,1,6] and sum(z3)==17,("how the comments were counted",z3)); pg.keyboard.press("Escape"); t(pg.eval_on_selector_all("#ground a.lk","e=>e.map(a=>a.href.match(/activity:(\\d+)/)[1])")==["7540770381884801024","7543671948434911232"],"links to the two posts"); pg.click("#t-said")
    st=[c["st"] for c in D["claims"]]; t("Six claims, graded. One has held up so far." in pg.inner_text("#said") and st.count("Kept so far")==1 and len(st)==6,"claims headline")
    # the additions, used as a visitor would: nothing open at first, one switch opens all, the trail follows the data, questions lead back to their finding
    pg.click("#t-verdict"); op="document.querySelectorAll('.pw[open]').length"; t(pg.evaluate(op)==0 and pg.locator(".pw").count()==15,"explanations start closed"); pg.click("#pwB"); t(pg.evaluate(op)==15 and pg.get_attribute("#pwB","aria-pressed")=="true","one switch opens all"); pg.reload(); pg.wait_for_timeout(200); t(pg.evaluate(op)==15,"and it is remembered"); pg.click("#pwB"); t(pg.evaluate(op)==0,"and closes all")
    for k,x in PL.items(): t(pg.evaluate("k=>[...document.querySelectorAll('#'+k+' > .pw p')].map(e=>e.textContent)",k)==x,("plain words sit under their own chart",k))
    st20=pg.inner_text("#go20").split(); t(len(st20)<=80 and all(q in " ".join(st20) for q in("clients","vendors","AI can now","accounts","who keeps the saving")),("the project in 20 seconds",len(st20)))
    pg.click("#goTr"); pg.wait_for_timeout(150); t(pg.evaluate("(()=>{const r=document.querySelector('#trail').getBoundingClientRect(),n=document.querySelector('nav').getBoundingClientRect();return r.top>=n.bottom-2&&r.top<innerHeight/3})()"),"the link opens the worked examples")
    for i,(k,x) in enumerate(TR.items()):
        pg.click(f'#trP [data-i="{i}"]'); q=pg.inner_text("#trail"); p=x["rows"][x["pick"]]; sh=[p[1],p[2]] if x["pct"] else [100*p[j]/x["rows"][-1][j] for j in(1,2)]; mv2=sh[1]-sh[0]
        t(all(w in q for w in(f"{sh[0]:.1f}%",f"{sh[1]:.1f}%",f"{'+' if mv2>0 else chr(8722)}{abs(mv2):.1f} points",x["lesson"],x["end"],x["ask"])) and pg.eval_on_selector_all("#trL a","e=>e.map(a=>a.href)")==[D["src"][d][1] for d in x["docs"]] and pg.inner_text("#trL .pick th")==p[0] and pg.locator("#trL .pick").count()==1,("worked example",k,q[:200]))
        wd=pg.eval_on_selector_all("#trL .sm1 i","e=>e.map(a=>parseFloat(a.style.width))"); t(all(abs(a-100*b/max(sh))<.01 for a,b in zip(wd,sh)),("bars",k,wd))
    for i,role in enumerate(D["roles"]):
        pg.click(f'#role [data-i="{i}"]'); t(pg.eval_on_selector_all("#mtL li span","e=>e.map(a=>a.textContent)")==[q[1] for q in role[5][:3]],"three first"); pg.click("#mtD"); t(pg.eval_on_selector_all("#mtL li span","e=>e.map(a=>a.textContent)")==[q[1] for q in role[5]] and "seven" in pg.inner_text("#mtH"),"then seven"); pg.click("#mtD")
    for k,tab in(("test","meter"),("ladder","meter"),("sim","verdict"),("s4","said")):
        ri,qi=next((a,b) for a,ro in enumerate(D["roles"]) for b,q in enumerate(ro[5]) if q[2]==k); pg.click("#t-ground"); pg.click(f'#role [data-i="{ri}"]')
        if qi>2: pg.click("#mtD")
        pg.click(f'#mtL [data-to="{k}"]'); pg.wait_for_timeout(120); t(pg.is_visible("#"+tab) and pg.evaluate("k=>{const r=document.querySelector('#'+k).getBoundingClientRect();return r.top>40&&r.top<innerHeight*.6}",k),("a question leads back to its finding",k))
        if qi>2: pg.click("#t-ground"); pg.click("#mtD")
    pg.click("#bGl"); q=pg.inner_text("dialog[open]"); t(all(g[2] in q and g[4] in q for g in D["gloss"]),"glossary shows every word"); pg.keyboard.press("Escape")
    for tab in("verdict","said","meter","ground"):   # every dotted word a reader can see shows its own meaning by tap and by keyboard
        pg.click("#t-"+tab); pg.wait_for_timeout(80); ws=pg.locator(f"#{tab} .gw:visible"); t(ws.count()>=1,("dotted words",tab))
        for i in range(ws.count()):
            e=ws.nth(i); k=e.get_attribute("data-w"); want="Any word that looks like this" if k=="how" else GO[k][4]; e.scroll_into_view_if_needed(); pg.wait_for_timeout(70); e.click(); t(want in pg.inner_text("#tip") and pg.evaluate("+document.querySelector('#tip').style.opacity")==1,("tap",k)); pg.keyboard.press("Escape"); t(pg.evaluate("+document.querySelector('#tip').style.opacity")==0,"Escape closes it")
            e.focus(); pg.wait_for_timeout(190); pg.keyboard.press("Enter"); t(want in pg.inner_text("#tip") and pg.evaluate("+document.querySelector('#tip').style.opacity")==1,("keyboard",k)); pg.keyboard.press("Escape")
    # a keyboard user who tabs to a dotted word off the screen: the page scrolls, and the meaning still shows
    pg.click("#t-said"); pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(100); pg.evaluate("document.querySelector('#cog .qa:last-child').focus()"); pg.wait_for_timeout(200); pg.keyboard.press("Tab"); pg.wait_for_timeout(450); t(pg.evaluate("document.activeElement.dataset.w")=="tx" and GO["tx"][4] in pg.inner_text("#tip") and pg.evaluate("+document.querySelector('#tip').style.opacity")==1,"tab to a dotted word")
    pg.click("#t-meter"); pg.wait_for_timeout(100); q=pg.inner_text("#buy"); t("304 executives" in q and "More buyers expect to sign than have changed how they buy" in q and "does not show how the answers overlap" in q and D["ready"][0][0]>D["ready"][1][0],"the survey heading says no more than the survey"); pg.click("#unitB"); q=pg.inner_text("dialog[open]"); t(all(w in q for w in("16.0%","8.4%","10.0%","9.2%","Source")),"the transaction chart shows its sources"); pg.keyboard.press("Escape")
    pg.click("#t-verdict"); q=pg.inner_text("#deals"); t(q.count("before AI costs")==3,"profit is named as before AI costs"); q=pg.inner_text("footer"); t("It cannot show negotiated prices or client invoices" in q,"what the page cannot see"); pg.click("#bMeth"); t("reported contract mix of ten selected IT services firms" in pg.inner_text("dialog[open]"),"what this study is"); pg.keyboard.press("Escape")
    for f in F: pg.click(f'#mtr [data-f="{f}"]'); t("Line in its latest filing: \u201c"+F[f]["line"]+"\u201d" in pg.inner_text("dialog[open]"),("line name",f)); pg.keyboard.press("Escape")
    b.close()
for w in("market-wide","one step below","one step short","per finished item","pay per unit"): t(w not in h.lower() and w not in rd.lower(),w)
for f in("73.5%","28.8%","26.5%","49.0%","under 45%","8.9%","49.3%","$106.6M","44.3%","32.4%","$0.99","$1.50","$0.09","57%","10 of 17","15.1%","62.0%","53.1%","−8.2","non-linear","Encora","Maximus","Zendesk","TCS","CI&T, 11","11 Aug","19 Nov","Capgemini","expect to sign","1.4%","McKinsey","KPIT","fastest grower","16.0"):
    n=[x for x in T if f in T[x]]; t(len(n)<=1,(f,n))
print(ok,"checks passed;",len(D["rows"]),"shares,",len(D["src"]),"sources; words per tab",{x:len(T[x].split()) for x in("verdict","said","meter")})
