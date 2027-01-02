"""Joins data and words into one self-contained page: docs/index.html"""
import csv, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R/"src")); import content as C
rd = lambda n: list(csv.DictReader(open(R/"data"/n, encoding="utf-8")))
MAR, JUN = {"Coforge","Infosys","Wipro","Mphasis","LTM","WNS (billed by headcount)","TCS"}, {"Endava"}
def mid(f, p, x):  # middle of the reporting period, so points line up with the ChatGPT date
    x = float(x)
    if "Jan–Sep" in p: return 2026.375
    if "Jul–Sep" in p or "Sep 2026 qtr" in p: return 2026.625
    if "Apr–Sep" in p: return 2026.5
    if "Apr–Jun" in p: return int(x)+.375
    m = re.match(r"(Dec|Mar) (\d{4}) qtr", p)
    if m: return int(m[2]) + (.875 if m[1]=="Dec" else .125)
    y = int(re.search(r"\d{4}", p)[0])
    return y-.25 if f in MAR else float(y) if f in JUN else y+.5
rows = [dict(f=r["firm"], p=r["period"], t=mid(r["firm"],r["period"],r["x"]), n=float(r["amount"]) if r["amount"] else None,
             d=float(r["total"]) if r["total"] else None, s=float(r["share_pct"]), g=r["grade"], src=r["source_id"]) for r in rd("contract_mix.csv")]
UNIT, MEAS = C.UNIT, C.MEAS
BASE = {"Cognizant":"2022","Globant":"2022","EPAM":"2022","Grid Dynamics":"2022","Infosys":"FY2022","Wipro":"FY2022","Mphasis":"FY2022","LTM":"FY2022","Endava":"FY2022","Coforge":"FY2022"}
LAST = {"Cognizant":"2025","Globant":"2025","EPAM":"2025","Grid Dynamics":"2025","Infosys":"FY2026","Wipro":"FY2026","Mphasis":"FY2026","LTM":"FY2026","Endava":"FY2025","Coforge":"FY2026"}
SAME = {f:p.replace("2022","2025") for f,p in BASE.items()}  # three years for every firm
firms = {}
for f,(kind,note,src,call) in C.FIRMS.items():
    rr = [r for r in rows if r["f"]==f]; get = lambda p: next(r for r in rr if r["p"]==p)
    firms[f] = dict(call=call, kind=kind, note=note, src=src, ms=MEAS.get(f,"Fixed price"), unit=UNIT.get(f), base=BASE.get(f), full=LAST.get(f), same=SAME.get(f), line=C.LINE[f], latest=rr[-1]["p"], ai=C.ASKV[f][0], ask=C.ASKV[f][1])
    if f in BASE: firms[f].update(dFull=round(get(LAST[f])["s"]-get(BASE[f])["s"],4), dSame=round(get(SAME[f])["s"]-get(BASE[f])["s"],4), dLatest=round(rr[-1]["s"]-get(BASE[f])["s"],4))
gm = []
for g in rd("gross_margin.csv"):
    get = lambda p: next((r["s"] for r in rows if r["f"]==g["firm"] and r["p"]==p), None)
    gm.append(dict(f=g["firm"], b=g["base_period"], bv=float(g["base_pct"]), l=g["latest_period"], lv=float(g["latest_pct"]), d=round(float(g["latest_pct"])-float(g["base_pct"]),1),
                   x=None if get(g["base_period"]) is None else round(get(g["latest_period"])-get(g["base_period"]),1), g=g["grade"], src=[g["source_base"],g["source_latest"]], basis=g["basis"]))
gr = []
for g in rd("revenue.csv"):
    a,z,n=float(g["base"]),float(g["latest"]),int(g["years"]); m=next((x for x in gm if x["f"]==g["firm"]),None)
    gr.append(dict(f=g["firm"], b=g["base_period"], bv=a, l=g["latest_period"], lv=z, y=n, u=g["unit"], r=round(100*((z/a)**(1/n)-1),1), m=firms[g["firm"]]["dFull"], gm=m and m["d"], g=g["grade"], src=[g["source_base"],g["source_latest"]]+(["cigniti"] if g["firm"]=="Coforge" else []), note=g["note"]))
near = [dict(f=r["series"], p=r["period"], y=int(r["year"]), s=float(r["share_pct"]), g=r["grade"], src=r["source_id"]) for r in rd("outcome_and_transaction.csv")]
more = [dict(f=r["firm"], k=r["kind"], a=float(r["fy2022_pct"]), b=float(r["fy2026_pct"]), d=round(float(r["fy2026_pct"])-float(r["fy2022_pct"]),1), r=round(100*((float(r["fy2026_revenue_usd_m"])/float(r["fy2022_revenue_usd_m"]))**.25-1),1), ra=float(r["fy2022_revenue_usd_m"]), rb=float(r["fy2026_revenue_usd_m"]), g=r["grade"], src=[r["source_2022"],r["source_2026"]], note=r["note"]) for r in rd("more_firms.csv")]
cig = [[r["period"],r["scope"],float(r["fixed_price_pct"])] for r in rd("coforge_cigniti.csv")]
epw = {r["year"]:float(r["pct_without"]) for r in rd("epam_without_purchases.csv")}
wn = {r["where"]+" "+r["fiscal_year"]:float(r["pct"]) for r in rd("wns_three_numbers.csv")}; wnr = {r["fiscal_year"]:float(r["headcount_pct_without_repair_payments"]) for r in rd("wns_without_repair_payments.csv")}
num = lambda v: None if v=="" else v if not re.fullmatch(r"[\d.]+",v) else float(v) if "." in v else int(v)
ex = rd("worked_examples.csv")
trail = [dict(x, rows=[[ln]+[num(next(e["value"] for e in ex if e["example"]==x["k"] and e["line"]==ln and e["period"]==p)) for p in x["cols"]] for ln in dict.fromkeys(e["line"] for e in ex if e["example"]==x["k"])]) for x in C.TRAIL]
D = dict(cig=cig, epw=epw, wn=wn, wnr=wnr, rows=rows, firms=firms, gm=gm, gr=gr, near=near, more=more, units=UNIT, src={x["id"]:[x["title"],x["url"],x["kind"],x["publisher_site"]] for x in rd("sources.csv")}, cog=C.COG, claims=C.CLAIMS, shown=C.SHOWN,
         ladder=C.LADDER, tags=C.TAGS, apart=C.APART, ready=C.READY, checks=C.CHECKS, calls=C.CALLS, roles=C.ROLES, said4=C.SAID4, gloss=C.GLOSS, plain=C.PLAIN, trail=trail, shows=C.SHOWS, notproved=C.NOTPROVED)
if __name__ == "__main__":
    t = (R/"src"/"template.html").read_text(encoding="utf-8")
    out = t.replace("/*DATA*/", json.dumps(D, ensure_ascii=False, separators=(",",":")).replace("</","<\\/"))
    (R/"docs"/"index.html").write_text(out, encoding="utf-8"); print("page", round(len(out)/1024), "KB")
    for f,v in firms.items(): print(f"{f:14}", v.get("dFull"), v.get("dLatest"))
    for g in gr: print(f"{g['f']:14} move {g['m']:+.1f} growth {g['r']} margin {g['gm']}")
