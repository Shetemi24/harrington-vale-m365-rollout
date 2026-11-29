import xml.sax.saxutils as sx
from PIL import Image, ImageDraw, ImageFont
GREEN="#d5e8d4"; BLUE="#dae8fc"; RED="#f8cecc"; GREY="#f5f5f5"; AMBER="#fff2cc"
def build(name, nodes, edges, W, H):
    cells=['<mxCell id="0"/>','<mxCell id="1" parent="0"/>']
    for i,(l,x,y,w,h,c) in nodes.items():
        cells.append(f'<mxCell id="{i}" value="{sx.escape(l)}" style="rounded=1;whiteSpace=wrap;html=1;fillColor={c};strokeColor=#333333;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for n,(a,b,l) in enumerate(edges):
        cells.append(f'<mxCell id="e{n}" value="{sx.escape(l)}" style="endArrow=block;html=1;edgeStyle=orthogonalEdgeStyle;" edge="1" parent="1" source="{a}" target="{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
    xml=f'<mxfile host="app.diagrams.net"><diagram name="{name}"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}"><root>{"".join(cells)}</root></mxGraphModel></diagram></mxfile>'
    open(f'{name}.drawio','w').write(xml)
    im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
    try: f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
    except: f=ImageFont.load_default()
    def ctr(i): l,x,y,w,h,c=nodes[i]; return (x+w/2,y+h/2)
    for a,b,l in edges:
        (x1,y1),(x2,y2)=ctr(a),ctr(b); d.line([(x1,y1),(x2,y2)],fill="#333",width=2)
        d.ellipse([x2-4,y2-4,x2+4,y2+4],fill="#333")
        if l: d.text(((x1+x2)/2+4,(y1+y2)/2-14),l,fill="#555",font=f)
    for i,(l,x,y,w,h,c) in nodes.items():
        d.rounded_rectangle([x,y,x+w,y+h],8,fill=c,outline="#333",width=2)
        words=l.split(" "); lines=[]; cur=""
        for wd in words:
            t=(cur+" "+wd).strip()
            if d.textlength(t,font=f)>w-12: lines.append(cur); cur=wd
            else: cur=t
        lines.append(cur)
        ty=y+h/2-len(lines)*8
        for k,s in enumerate(lines): d.text((x+w/2-d.textlength(s,font=f)/2,ty+k*16),s,fill="black",font=f)
    im.save(f'{name}.png')
n={"p1":("PSTN caller dials Manchester main number",20,20,200,60,GREY),"p2":("PSTN caller dials Leeds main number",20,300,200,60,GREY),
"a1":("Manchester Auto Attendant (resource account)",270,20,200,60,BLUE),"a2":("Leeds Auto Attendant (resource account)",270,300,200,60,BLUE),
"h1":("Business hours 08:00 to 18:00 Mon to Fri?",520,20,200,60,AMBER),"h2":("Business hours 08:00 to 18:00 Mon to Fri?",520,300,200,60,AMBER),
"ah":("After hours: greeting then shared voicemail",520,170,200,60,RED),
"q1":("Reception queue (longest idle)",780,20,200,60,GREEN),"q2":("Paralegal queue (round robin)",780,170,200,60,GREEN),"q3":("Billing queue (serial)",780,300,200,60,GREEN),
"ag":("Agents in queue (Teams clients and desk phones)",1040,170,200,60,BLUE),
"fb":("Fallback: 60s timeout or no agents signed in, overflow to other office queue then voicemail",1040,400,200,80,RED)}
e=[("p1","a1",""),("p2","a2",""),("a1","h1",""),("a2","h2",""),("h1","q1","option 0"),("h1","q2","option 1"),("h2","q3","option 2"),("h2","q2","option 1"),("h1","ah","closed"),("h2","ah","closed"),("q1","ag",""),("q2","ag",""),("q3","ag",""),("ag","fb","no answer")]
build("call_flow",n,e,1300,520)
n={"t0":("Tier 0: Global Administrator. Eligible only. Approval workflow, 2 approvers, 2 break glass accounts excluded",20,20,260,90,RED),
"t1":("Tier 1: Exchange, Teams, SharePoint Admin. Eligible. MFA plus justification, 4 hour maximum",20,170,260,90,AMBER),
"t2":("Tier 2: Helpdesk Administrator. Standing assignment, monthly access review",20,320,260,90,GREEN),
"pim":("Entra PIM (Entra ID P2 or ID Governance)",360,170,220,70,BLUE),
"ca":("Conditional Access: admin activation needs compliant device or MFA, trusted named locations",360,320,220,100,BLUE),
"nl":("Named locations: Manchester office, Leeds office",640,320,200,70,GREY),
"ar":("Access reviews: monthly Tier 2, quarterly Tier 1 eligibility",640,170,200,70,GREY),
"au":("Audit: PIM history and sign in logs to Log Analytics and Purview Audit",640,20,200,80,GREY)}
e=[("t0","pim","eligible"),("t1","pim","eligible"),("t2","pim","standing"),("pim","ca","activation"),("ca","nl",""),("pim","ar",""),("pim","au","logs")]
build("identity_tiering",n,e,900,460)
n={"s":("Sender (internal or external)",20,150,160,60,GREY),
"eop":("EOP: SPF, DKIM, DMARC checks, anti spam and malware",230,150,200,70,BLUE),
"r1":("Rule: block executables, allow PDF",480,20,200,60,RED),
"r2":("Rule: subject contains Privileged, set header X-HV-Privileged and BCC compliance mailbox",480,120,220,80,AMBER),
"dlp":("Purview DLP: credit card and client reference HV-CL numbers, block external send",480,250,220,70,RED),
"r3":("Disclaimer rules: Manchester, Leeds, general",480,360,220,60,GREEN),
"mb":("Recipient mailbox (partner mailboxes on Litigation Hold)",760,150,200,70,BLUE),
"cm":("Compliance mailbox (journal and privileged copies)",760,20,200,70,GREY),
"q":("Quarantine and admin notification",760,300,200,60,RED)}
e=[("s","eop",""),("eop","r1",""),("eop","r2",""),("eop","dlp",""),("eop","r3",""),("r2","cm","copy"),("r2","mb",""),("r3","mb",""),("dlp","q","block"),("r1","q","block")]
build("email_flow",n,e,1000,460)
