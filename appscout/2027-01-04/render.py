import json,html,sys,colorsys
from playwright.sync_api import sync_playwright
L=json.load(open('leads_final.json'))
only=sys.argv[1:] 
def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def on(c): return '#ffffff' if lum(c)<0.45 else '#1a1a1a'
def mix(a,b,t):
    a=a.lstrip('#');b=b.lstrip('#')
    return '#'+''.join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in (0,2,4))
FONTS={'serif':"Lora,Cardo,serif",'sans':"Montserrat,Poppins,sans-serif",'script':"&quot;TeX Gyre Chorus&quot;,Lora,serif"}
def esc(s): return html.escape(s)
def phones(x,scale):
    c=x['colors']; P=c['primary']; A=c['accent']; BG=c['bg']; T=c['text']
    cr=lambda a,b:(max(lum(a),lum(b))+0.05)/(min(lum(a),lum(b))+0.05)
    while cr(P,BG)<3.6: P=mix(P,'#000000',0.08)
    onP=on(P); wf=FONTS.get(x['logo_style'],FONTS['sans'])
    wm=esc(x['wordmark'] or x['business']); wsize=28 if len(wm)<14 else (22 if len(wm)<24 else 17)
    if x['logo_style']=='script': wsize+=6
    if x['logo_style']=='sans' and len(wm)<20: wm_style='letter-spacing:.08em;text-transform:uppercase;font-weight:600;'
    else: wm_style=''
    if x['logo_style']=='sans' and len(wm)>=20: wm_style='letter-spacing:.03em;font-weight:600;'
    svcs=x['services'][:6]
    tiles=''.join(f"<div class='tile'><span class='dot' style='background:{A}'></span>{esc(s)}</div>" for s in svcs)
    days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    cal=''.join(f"<div class='dh'>{d[0]}</div>" for d in days)
    for i in range(1,29):
        sel=" style='background:%s;color:%s'"%(P,onP) if i==14 else ''
        cal+=f"<div class='dd'{sel}>{i}</div>"
    times=''.join(f"<div class='tm' {'style=\"border-color:%s;background:%s;color:%s\"'%(P,P,onP) if t=='11:30 AM' else ''}>{t}</div>" for t in ['9:00 AM','10:15 AM','11:30 AM','1:00 PM','2:45 PM','4:00 PM'])
    bs=esc(x['booking_service']); bn=esc(x['body_name'])
    soft=mix(BG,P,0.06)
    status="<div class='sb'><span>9:41</span><span>●●● ▮</span></div>"
    nav=lambda a: "<div class='nav'>"+''.join(f"<span style='color:{P if i==a else '#9a9a9a'};font-weight:{700 if i==a else 500}'>{n}</span>" for i,n in enumerate(['Home','Book','Membership','Profile']))+"</div>"
    s1=f"""<div class='phone'><div class='scr' style='background:{BG};color:{T}'>{status}
      <div class='logo' style='font-family:{wf};font-size:{wsize}px;color:{P};{wm_style}'>{wm}</div>
      <div class='hi'>Welcome back</div>
      <div class='big' style='background:{P};color:{onP}'>Book a treatment</div>
      <div class='lbl'>Treatments</div><div class='grid'>{tiles}</div>
      <div class='card' style='background:{soft}'><b>Your membership</b><br><span class='mut'>View your plan and rewards</span></div>
      {nav(0)}</div></div>"""
    s2=f"""<div class='phone'><div class='scr' style='background:{BG};color:{T}'>{status}
      <div class='hdr'><span style='color:{P}'>‹</span> Book</div>
      <div class='svc' style='border-color:{mix(BG,P,0.25)}'><span class='mut'>Treatment</span><br><b>{bs}</b></div>
      <div class='lbl'>Choose a date</div><div class='cal'>{cal}</div>
      <div class='lbl'>Available times</div><div class='times'>{times}</div>
      <div class='dep' style='background:{soft}'>A deposit secures your spot</div>
      <div class='big' style='background:{P};color:{onP}'>Confirm booking</div>
      {nav(1)}</div></div>"""
    s3=f"""<div class='phone'><div class='scr' style='background:{BG};color:{T}'>{status}
      <div class='hdr'>My membership</div>
      <div class='mcard' style='background:linear-gradient(135deg,{P},{mix(P,A,0.55)});color:{onP}'>
        <div style='font-family:{wf};font-size:{min(wsize,22)}px;{wm_style}'>{wm}</div>
        <div class='mname'>Your name</div><div class='mm'>Member</div></div>
      <div class='row' style='background:{soft}'><b>Next visit</b><br><span class='mut'>Your upcoming appointment shows here</span></div>
      <div class='row' style='background:{soft};padding-right:104px'><b>Book again</b><br><span class='mut'>{esc(svcs[0])} · {esc(svcs[1] if len(svcs)>1 else bs)}</span>
        <div class='mini' style='background:{P};color:{onP}'>Book again</div></div>
      <div class='row' style='background:{soft}'><b>Rewards</b><br><span class='mut'>Your rewards will appear here</span></div>
      {nav(2)}</div></div>"""
    return s1+s2+s3
CSS="""*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Inter',sans-serif}
.top{height:46px;display:flex;align-items:center;justify-content:center;font-size:15px;letter-spacing:.18em;font-weight:600}
.stage{display:flex;justify-content:center;gap:56px;padding-top:34px}
.phone{width:330px;height:690px;border-radius:52px;background:#141414;padding:12px;box-shadow:0 30px 60px rgba(0,0,0,.22)}
.scr{width:100%;height:100%;border-radius:41px;overflow:hidden;position:relative;padding:14px 20px 0}
.sb{display:flex;justify-content:space-between;font-size:12px;font-weight:600;opacity:.8;margin-bottom:16px;padding:0 8px}
.logo{text-align:center;margin:8px 0 6px;line-height:1.15}
.hi{text-align:center;font-size:13px;opacity:.65;margin-bottom:16px}
.big{border-radius:16px;text-align:center;padding:15px;font-weight:600;font-size:16px;margin:10px 0 14px}
.lbl{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.7;margin:10px 0 8px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.tile{background:rgba(255,255,255,.75);border:1px solid rgba(0,0,0,.07);border-radius:12px;padding:10px 9px;font-size:11.5px;font-weight:600;line-height:1.25;min-height:50px;display:flex;align-items:center;gap:7px}
.dot{width:8px;height:8px;border-radius:50%;flex:none}
.card,.row{border-radius:14px;padding:12px 14px;font-size:13px;margin-top:10px;line-height:1.45;position:relative}
.mut{opacity:.65;font-size:12px}
.nav{position:absolute;left:0;right:0;bottom:0;height:62px;background:rgba(255,255,255,.92);border-top:1px solid rgba(0,0,0,.06);display:flex;justify-content:space-around;align-items:center;font-size:11.5px}
.hdr{font-size:20px;font-weight:700;margin:4px 0 14px}
.svc{border:1.5px solid;border-radius:14px;padding:11px 14px;font-size:14px;line-height:1.4}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center;font-size:12px}
.dh{opacity:.5;font-weight:600;font-size:11px}.dd{padding:6px 0;border-radius:9px}
.times{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}
.tm{border:1px solid rgba(0,0,0,.15);border-radius:10px;text-align:center;padding:7px 0;font-size:11.5px;font-weight:600}
.dep{border-radius:12px;padding:10px;font-size:12.5px;text-align:center;margin-top:12px;font-weight:600}
.mcard{border-radius:20px;padding:20px;height:170px;display:flex;flex-direction:column;justify-content:space-between;margin-bottom:4px;box-shadow:0 10px 24px rgba(0,0,0,.18)}
.mname{font-size:20px;font-weight:600;margin-top:auto}.mm{font-size:12px;opacity:.85;letter-spacing:.12em;text-transform:uppercase}
.mini{position:absolute;right:12px;top:14px;border-radius:10px;padding:6px 10px;font-size:11px;font-weight:600}
.strip{display:flex;justify-content:center;gap:22px;margin:56px auto 0;width:1300px}
.feat{flex:1;border-radius:20px;padding:26px;background:rgba(255,255,255,.8)}
.feat b{display:block;font-size:22px;margin-bottom:8px}.feat span{font-size:16px;opacity:.75;line-height:1.45}
"""
def page(x,full):
    c=x['colors']; BG=c['bg']; P=c['primary'];A=c['accent']
    back=f"linear-gradient(160deg,{mix(BG,A,0.35)},{mix(BG,P,0.18)})"
    P2=P
    while (max(lum(P2),lum(BG))+0.05)/(min(lum(P2),lum(BG))+0.05)<3.6: P2=mix(P2,'#000000',0.08)
    top=f"<div class='top' style='background:{P2};color:{on(P2)}'>APP CONCEPT FOR {esc(x['business'].upper())} · BY FELIXEWEB</div>"
    body=top+f"<div class='stage'>{phones(x,1)}</div>"
    extra=''
    if full:
        feats=[('Online booking','Clients pick a treatment, date and time in a few taps.'),('Deposits','A deposit secures each spot at booking.'),('Memberships','Members see their plan, visits and rewards in one place.'),('Rebooking reminders','Gentle reminders bring clients back when it is time.')]
        extra="<div class='strip'>"+''.join(f"<div class='feat'><b style='color:{P2}'>{a}</b><span>{b}</span></div>" for a,b in feats)+"</div>"
        extra+=f"<div style='text-align:center;margin-top:34px;font-size:18px;opacity:.7'>A branded app for {esc(x['body_name'])}, in your colours</div>"
    zoom='' if not full else '.stage{zoom:1.32;padding-top:40px}'
    return f"<html><head><meta charset='utf-8'><style>{CSS}{zoom}</style></head><body style='background:{back};width:{1440 if not full else 1600}px;height:{900 if not full else 1380}px;overflow:hidden'>{body}{extra}</body></html>"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for x in L:
        if only and x['slug'] not in only: continue
        for full,(w,h),suf in ((False,(1440,900),'preview'),(True,(1600,1380),'full')):
            pg.goto('about:blank'); pg.set_viewport_size({'width':w,'height':h})
            pg.set_content(page(x,full)); pg.wait_for_timeout(80)
            pg.screenshot(path=f"img/{x['slug']}-app-{suf}.png")
    b.close()
print('done')
