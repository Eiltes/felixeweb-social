import json,glob,re
L=[]
for f in sorted(glob.glob('leads_*.json')):
    if f=='leads_final.json': continue
    for x in json.load(open(f)): x['_area']=f[6:-5]; L.append(x)
drops=[]
def drop(pred,reason):
    global L
    keep=[]
    for x in L:
        if pred(x): drops.append((x['business'],reason))
        else: keep.append(x)
    L=keep
drop(lambda x:x['short_name']=='Qway','weak fit: no named owner or membership, Instagram points to a different company')
drop(lambda x:x['short_name']=='Identity','part of a multi-location group with franchise wording')
drop(lambda x:x['short_name']=='Reid MD','single-provider studio inside a salon-suite building')
drop(lambda x:x['email']=='allaymedspa@gmail.com' and x['_area']=='hou1','duplicate of another lead found twice')
# names used in subject (<=2 words) and body
names={ # short -> (subject_name, body_name)
 'Laser Lounge':('Laser Skin','Laser Skin Lounge'),'Pearland Med Spa':('Pearland','Pearland Med Spa'),
 'Frost':('Emily Frost','Emily Frost Aesthetics'),'One':('One Aesthetics','One Aesthetics'),
 'Regen':('Regenerative','Regenerative Medical Spa'),'AZ Health':('Arizona Health','Arizona Health & Wellness'),
 'Gables Aesthetics':('Gables Medical','Gables Medical Aesthetics'),'HTX Medspa':("Houston's Medspa","Houston's Medspa"),
 'Villagio':('Villagio','MedSpa at Villagio'),'Beauty Lab':('Beauty Lab','Beauty Lab'),
 'Absolute':('Absolute','Absolute Face & Body'),'Secrets':('Secrets','Secrets Aesthetics'),
 'Contour':('Contour Medical','Contour Medical'),'Renew':('Renew','Renew'),
 'Green Valley':('Green Valley','Green Valley Aesthetics'),'Sculpt Spa':('Sculpt Spa','Sculpt Spa'),
 'Ageless Anatomy':('Ageless Anatomy','Ageless Anatomy'),'Arcadia Wellness':('Arcadia Wellness','Arcadia Wellness Center'),
 'Skin & Beyond':('Skin & Beyond','Skin & Beyond'),
}
obs={ # short -> new observation ('' = fallback)
 'Oasis':'','Le Blanc':'','Musa':'','Boca':'',
 'Tourmaline':'new clients text or call to book',
 'Arcadia Wellness':"the memberships have no join button, so clients sign up by booking or calling",
 'Renew':None,'MODE':'memberships are something you ask about at your consult rather than join online',
 'Blanqa':'returning clients use a form on the Book page, or call to be booked',
 'Aesthetica MD':'the Book Now buttons jump to a form rather than a live calendar',
 'Kulture':'the Beauty Kult membership is joined through the booking system, by text or at your next visit',
 'Essence':'the memberships are listed, but you join by booking a consultation or calling',
 'AZ Health':'online booking opens a separate AestheticsPro page and new patients fill out a separate health form',
 'Secrets':'joining the Secrets Society membership starts with a request form and a follow-up from the team',
 'Contour You':'booking starts with a short form before you reach the calendar',
 'Beso':'memberships start with an enrollment form and a call with a membership coordinator',
 'éclat':'joining the Glow Club opens a separate Mangomint page or happens by phone',
 'Live MedSpa':'the Reserva tu cita button opens a separate Zenoti page',
 'B&B Laser':'booking runs through a separate booking page, with WhatsApp offered too',
 'Skeanmed':'clients are asked to call or text when no online slot fits',
 'Geor':'new clients book a free consultation through WhatsApp or by phone',
}
BODY={'Paradise':'Paradise Medspa','Nude':'Nude Aesthetics','LOVE':'LOVE Aesthetics','Beautiful':'Beautiful Med Spa','Caviar':'Caviar Med Spa','Beauty Bar':'Beauty Bar Aesthetics','White Coat':'White Coat Aesthetics','Eye Candy':'Eye Candy Medspa','Crave':'Crave Aesthetics','Serenity':'Serenity Med Spa','Allure':'Allure Aesthetics MD','Avail':'Avail Aesthetics','Oasis':'Oasis Luxury Med Spa','Musa':'Musa Med Spa','Boca':'Boca Med Spa','Macie':'Macie Aesthetics','Le Blanc':'Le Blanc Med Spa','Essence':'Essence Wellness','Geor':'Geor Med Spa','Primp':'Primp Medi Spa','Galena':'Galena Aesthetics','Samano':'Samano Aesthetics','Aloha':'Aloha Aesthetics','Vamped':'Vamped Aesthetics','Dream Skin':'Dream Skin Lasers','Reviv':'Reviv Beauty','Tulua':'Tulua Medical','Kulture':'Kulture Aesthetics','Bluepoint':'Bluepoint Medical Spa','Nursie':'Nursie Cosmetics','Blanqa':'Blanqa Medspa','Beso':'Beso Wellness','Le Chloé':'Le Chloé MedSpa','Allay':'Allay Med Spa','Desert Bloom':'Desert Bloom Skin Care','Onyx':'Onyx Integrative','Crave':'Crave Aesthetics','LBC':'LBC Aesthetics','Natural Glow':'Natural Glow Med Spa','Glow Suite':'Glow Suite','DRIP Health':'DRIP Health & MedSpa','AMMA':'AMMA Aesthetics','Dermalier':'Dermalier','NovaGen':'NovaGen Skin & Wellness','Revana':'Revana Medspa','MODE':'MODE Aesthetics','Contour You':'Contour You','Miami Elegance':'Miami Elegance Medspa','Doral Medical':'Doral Medical Aesthetics','E-Luxe':'E-Luxe Aesthetics','Live MedSpa':'Live MedSpa','Skeanmed':'Skeanmed','Revitalize':'Revitalize Infusion & Aesthetics','Dermaglow':'Dermaglow Medspa','Tourmaline':'Tourmaline Skin Care','New U':'New U Med Spa','Vamped':'Vamped Aesthetics','SkinRitual':'SkinRitual','CurateMD':'CurateMD','Forever Flawless':'Forever Flawless','Aesthetica MD':'Aesthetica MD','HTX Aesthetics':'HTX Aesthetics','Botox Anonymous':'Botox Anonymous'}
for x in L:
    s=x['short_name']
    if s=='Renew' and x['state']=='TX': x['observation']='booking opens a separate Boulevard page'
    elif s in obs and obs[s] is not None: x['observation']=obs[s]
    sn,bn=names.get(s,(s,s))
    bn=BODY.get(s,bn)
    if s=='Renew' and x['state']=='NV': x['observation']='the Schedule Appointment page is a message form and a phone number rather than live online booking'
    if s=='Renew': bn='Renew Wellness' if x['state']=='TX' else 'Renew Medical Spa'
    x['subject_name']=sn; x['body_name']=bn
    if s=='HTX Aesthetics': x['wordmark']='HTX AESTHETICS'
    if s=='Laser Lounge': x['wordmark']='Laser Skin Lounge'
    if s=='Botox Anonymous': x['wordmark']='botox anonymous'
    x['slug']=re.sub(r'[^a-z0-9]+','-',x['business'].lower().replace('é','e').replace('ō','o').replace("'",'')).strip('-')
    o=x['observation'].strip().rstrip('.')
    first=(f"I was on the {bn} site and noticed {o}." if o else f"I was looking at {bn} and had an idea for making booking and memberships easier for your clients.")
    x['subject']=f"{sn} app idea"
    x['body']=("Hi {{greeting}},\n\n"+first+"\n\nI've built 50+ websites, including for wellness brands, and I sketched a branded app for "+bn+
      " where clients book, pay a deposit and manage their membership from their phone, in your colours.\n\nMind if I send the screens over?")
# checks
bad=[]
for x in L:
    b=x['body']; w=len(b.replace('{{greeting}}','there').split())
    sw=len(x['subject'].split())
    issues=[]
    if w>=80: issues.append(f'words {w}')
    if '!' in b or '$' in b or re.search(r'https?:|www\.|\.(com|net|co|us)\b',b): issues.append('link/price/!')
    if not (2<=sw<=4): issues.append(f'subject words {sw}')
    if b.count('?')!=1 or not b.endswith('?'): issues.append('question')
    if issues: bad.append((x['business'],issues,w))
    x['_words']=w
print('kept',len(L),'dropped',len(drops)); print('issues',bad)
ss=[x['slug'] for x in L]; assert len(ss)==len(set(ss))
json.dump(L,open('leads_final.json','w'),indent=1,ensure_ascii=False)
json.dump(drops,open('drops.json','w'),indent=1)
for x in L: print(x['_words'],x['subject'],'|',x['body'].split('\n')[2][:150])
