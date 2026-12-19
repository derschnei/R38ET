python3 - <<'PY'
W,H=1600,1200
TOP,BH,GAP=196,96,8
STEP=BH+GAP
R=[("L8","ceiling · council of 12","refutes","may not defer","100 %","year","rights · boundaries · text","veto"),
("L7","syntax consensus","questions","may not refute","2/3","quarter","form · culture · language","not admissible"),
("L6","national","coheres","may not question","51 %","month","framework laws · infrastructure","form fails"),
("L5","region","explains","may not cohere","51 %","month","planning · hospitals · higher ed","formulation fails"),
("L4","district","understands","may not explain","51 %","month","district admin · schools","interpretation fails"),
("L3","city · municipality","compares","may not understand","51 %","month","local ordinances","readings diverge"),
("L2","quarter · citizen office","checks","may not compare","51 %","week","wording","wording fails"),
("L1","plenum of 18","believes","may not check","handshake","on report","the only decision","no quorum"),
("L0","human","means","cannot fully say","—","—","—","")]
o=[];A=o.append
A('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Inter, Helvetica, Arial, sans-serif">'%(W,H,W,H))
A('<defs><marker id="d" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#133A26"/></marker></defs>')
A('<rect width="%d" height="%d" fill="#FAF8F2"/>'%(W,H))
A('<text x="60" y="70" font-size="44" font-weight="800" fill="#133A26" letter-spacing="-1.2">The ladder is the flow</text>')
A('<text x="60" y="104" font-size="18" font-weight="500" fill="#4E685A">One axis. The ceiling sits on top, the human at the base — level numbers ascend upward, so the flow has a direction.</text>')
A('<text x="60" y="136" font-size="18" font-weight="700" fill="#133A26">Downward is lex superior<tspan font-weight="500" fill="#4E685A"> — the invariants press down from the ceiling.</tspan></text>')
A('<text x="60" y="162" font-size="18" font-weight="700" fill="#133A26">Upward is subsidiarity<tspan font-weight="500" fill="#4E685A"> — decisions rise from the plenum.</tspan></text>')
A('<text x="60" y="184" font-size="13.5" font-weight="600" fill="#6B5F52">Quorum follows from what a level disposes of: reversible 51 %, half-reversible 2/3, final unanimity. L1 is event-driven. Ostrom\u2019s principles are the argument for this shape, not part of it.</text>')
A('<line x1="44" y1="%d" x2="44" y2="%d" stroke="#133A26" stroke-width="2.4" marker-start="url(#d)" marker-end="url(#d)"/>'%(TOP+4,TOP+8*STEP+BH-4))
A('<text x="26" y="%d" font-size="11" font-weight="700" fill="#B0AA9A" letter-spacing="1.6" transform="rotate(-90 26 %d)">CEILING</text>'%(TOP+52,TOP+52))
A('<text x="26" y="%d" font-size="11" font-weight="700" fill="#B0AA9A" letter-spacing="1.6" transform="rotate(-90 26 %d)">BASE</text>'%(TOP+8*STEP+BH-16,TOP+8*STEP+BH-16))
for i,(lv,cell,fn,mn,q,cd,dp,rf) in enumerate(R):
    y=TOP+i*STEP
    fill,st,sw=("#F7EDE4","#C98A4B",2.2) if i==0 else ("#E8F2E2","#4D8C36",2.2) if i==7 else ("#F2F7EF","#133A26",1.8) if i==8 else ("#FFFFFF","#E4DFD2",1.3)
    A('<rect x="60" y="%d" width="1480" height="%d" rx="8" fill="%s" stroke="%s" stroke-width="%s"/>'%(y,BH,fill,st,sw))
    A('<text x="82" y="%d" font-size="26" font-weight="800" fill="#B0AA9A">%s</text>'%(y+40,lv))
    A('<text x="150" y="%d" font-size="26" font-weight="800" fill="#133A26">%s</text>'%(y+40,cell))
    A('<text x="150" y="%d" font-size="17" font-weight="700" fill="#2F6320">%s<tspan fill="#9A9484" font-weight="600"> · %s</tspan></text>'%(y+68,fn,mn))
    if rf:
        pw=len(rf)*7.2+28; px=1518-pw
        A('<rect x="%d" y="%d" width="%d" height="28" rx="14" fill="#FBEEE1" stroke="#C98A4B" stroke-width="1.3"/>'%(px,y+34,pw))
        A('<text x="%d" y="%d" font-size="13.5" font-weight="700" fill="#A85A1E" text-anchor="middle">%s</text>'%(px+pw/2,y+53,rf))
    for j,(lab,val) in enumerate((("QUORUM",q),("CADENCE",cd),("DISPOSES",dp))):
        lx=[600,780,980][j]
        A('<text x="%d" y="%d" font-size="11" font-weight="700" fill="#B0AA9A" letter-spacing="1.3">%s</text>'%(lx,y+34,lab))
        A('<text x="%d" y="%d" font-size="22" font-weight="700" fill="#3D5247">%s</text>'%(lx,y+66,val))
A('<text x="60" y="1150" font-size="15" font-weight="600" fill="#4E685A">Levels 2–8 may check, refuse to attest, or fail a handshake. None of them may decide.</text>')
A('<text x="60" y="1176" font-size="15" font-weight="800" fill="#133A26">Only the handshake between L0 and an L1 plenum decides.</text>')
A('</svg>')
open('ladder-linear.svg','w').write("\n".join(o))
print("SVG geschrieben")
PY
