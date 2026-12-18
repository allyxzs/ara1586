"""ARA 1586 Gym Contract Checker — core (stdlib only)."""
DEMO=[{'label': 'FitCenter annual', 'monthly': 129, 'months_total': 12, 'months_used': 5, 'cancellation_fee': 258, 'notice_days': 30, 'auto_renew': True, 'freeze_months': 1}, {'label': 'Yoga studio', 'monthly': 180, 'months_total': 6, 'months_used': 4, 'cancellation_fee': 90, 'notice_days': 15, 'auto_renew': False, 'freeze_months': 0}, {'label': 'Language course', 'monthly': 349, 'months_total': 18, 'months_used': 3, 'cancellation_fee': 1047, 'notice_days': 60, 'auto_renew': True, 'freeze_months': 2}, {'label': 'Pool club', 'monthly': 210, 'months_total': 12, 'months_used': 11, 'cancellation_fee': 210, 'notice_days': 30, 'auto_renew': False, 'freeze_months': 0}, {'label': 'Online fitness app', 'monthly': 49, 'months_total': 12, 'months_used': 2, 'cancellation_fee': 0, 'notice_days': 0, 'auto_renew': True, 'freeze_months': 0}]

def analyze(items):
    if not isinstance(items,list) or not items: raise ValueError("contracts must be a non-empty list")
    out=[]; total=0.0; stake=0.0; clean=0
    for c in items:
        monthly=float(c["monthly"]); remaining=max(0,int(c["months_total"])-int(c["months_used"]))
        stay=round(monthly*remaining,2)
        notice_cost=monthly*float(c.get("notice_days",0))/30.0
        exit_cost=round(min(stay,float(c["cancellation_fee"])+notice_cost),2) if remaining else 0.0
        saving=round(max(0.0,stay-exit_cost),2); notes=[]
        if float(c["cancellation_fee"])>2*monthly: notes.append("high_cancellation_fee")
        if c.get("auto_renew"): notes.append("auto_renew")
        if int(c.get("notice_days",0))>30: notes.append("long_notice")
        if remaining>12: notes.append("long_lockin")
        if int(c.get("freeze_months",0))>0: notes.append("freeze_available")
        status="review" if any(x in notes for x in ("high_cancellation_fee","long_notice","long_lockin")) else ("watch" if notes else "ok")
        if status=="ok": clean+=1
        total+=stay; stake+=saving
        out.append({"label":c["label"],"amount":stay,"value":saving,"exit_cost":exit_cost,
                    "remaining_months":remaining,"status":status,"notes":notes})
    return {"count":len(out),"total":round(total,2),"stake":round(stake,2),
            "score":round(100*clean/len(out),1),"items":out}

def chart_svg(items=None):
    res=analyze(items if items is not None else DEMO)
    mx=max([1.0]+[i["value"] for i in res["items"]]); rows=[]
    for idx,it in enumerate(res["items"]):
        w=int(520*it["value"]/mx); y=52+idx*44
        rows.append(f'<text x="20" y="{y+18}" fill="#e2e8f0" font-size="15">{it["label"]}</text>'
                    f'<rect x="300" y="{y}" width="{w}" height="24" rx="7" fill="#fb7185"/>'
                    f'<text x="{312+w}" y="{y+18}" fill="#e2e8f0" font-size="15">{it["value"]:.2f}</text>')
    h=90+len(res["items"])*44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{h}" viewBox="0 0 980 {h}">'
            f'<rect width="100%" height="100%" fill="#0b1120"/>'
            f'<text x="20" y="36" fill="#f1f5f9" font-size="22" font-family="sans-serif">ARA 1586 — Gym Contract Checker</text>'
            + "".join(rows) + "</svg>\n")
