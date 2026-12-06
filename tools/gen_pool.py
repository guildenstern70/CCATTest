#!/usr/bin/env python3
"""Generates js/pool2.js: 90 extra questions (math/sequences, verbal/logic, diagrams)."""
import json, math
Q=[]
def opts(ans, steps, fmt=str):
    c=[ans]
    for s in steps:
        for sg in (1,-1):
            v=ans+sg*s
            if v>0 and v not in c: c.append(v)
    c=c[:5]; assert len(c)==5,(ans,c)
    o=[fmt(v) for v in c]
    k=len(Q)%5; o[0],o[k]=o[k],o[0]
    return o, k
def num(q,ans,steps,e,fmt=str):
    o,k=opts(ans,steps,fmt); Q.append(dict(q=q,o=o,a=k,e=e))
def txt(q,o,a,e): Q.append(dict(q=q,o=o,a=a,e=e))

# ---------- math word problems ----------
for p,n in [(25,180),(12,150),(40,275),(5,640),(60,85)]:
    num(f"What is {p}% of {n}?",p*n//100,[2,5,10],f"{p}% × {n} = {p*n//100}.") if (p*n)%100==0 else None
num("A cyclist rides at 18 km/h for 2.5 hours. How far does the cyclist travel?",45,[3,5,9],"Distance = 18 × 2.5 = 45 km.",lambda v:f"{v} km")
num("A car travels 210 km at a constant 70 km/h. How many hours does the trip take?",3,[1,2],"Time = 210 ÷ 70 = 3 hours.",lambda v:f"{v} hours")
num("Maria walks 12 km in 3 hours. At the same speed, how far will she walk in 5 hours?",20,[2,4,5],"Speed = 4 km/h; 4 × 5 = 20 km.",lambda v:f"{v} km")
num("6 notebooks cost $15. How much do 10 notebooks cost?",25,[2,5],"Each costs $2.50; 10 × 2.50 = $25.",lambda v:f"${v}")
num("9 tickets cost $63. How much do 12 tickets cost?",84,[7,12],"Each costs $7; 12 × 7 = $84.",lambda v:f"${v}")
num("5 pens cost $8. How much do 15 pens cost?",24,[3,8],"15 pens is 3 × 5 pens: 3 × $8 = $24.",lambda v:f"${v}")
num("The ratio of red to blue marbles is 2:7. There are 63 marbles in total. How many are blue?",49,[7,9,14],"9 parts = 63, so 1 part = 7; blue = 7 × 7 = 49.")
num("Paint is mixed white:blue in the ratio 4:3. If 12 liters of white are used, how many liters of blue are needed?",9,[1,3,4],"12 ÷ 4 = 3 per part; blue = 3 × 3 = 9.",lambda v:f"{v} liters")
num("A recipe uses flour and sugar in the ratio 5:2. If 15 cups of flour are used, how many cups of sugar are needed?",6,[1,2,3],"15 ÷ 5 = 3 per part; sugar = 2 × 3 = 6.",lambda v:f"{v} cups")
num("The sum of three consecutive integers is 84. What is the largest of them?",29,[1,2,3],"The middle number is 84 ÷ 3 = 28, so the numbers are 27, 28, 29.")
num("The sum of two consecutive even numbers is 54. What is the larger one?",28,[2,4],"Numbers are 26 and 28 (26 + 28 = 54).")
num("The average of five numbers is 15. Four of them are 10, 12, 16 and 18. What is the fifth number?",19,[1,2,4],"Total = 75; the four sum to 56; 75 − 56 = 19.")
num("The average of 6 test scores is 82. After a 7th test the average is 84. What was the 7th score?",96,[2,4,8],"7 × 84 − 6 × 82 = 588 − 492 = 96.")
# ---------- sequences ----------
def seq(terms,ans,steps,e):
    num("What number comes next? "+", ".join(map(str,terms))+", ?",ans,steps,e)
seq([4,11,18,25,32],39,[1,2,7],"Add 7 each time: 32 + 7 = 39.")
seq([50,44,38,32,26],20,[2,4,6],"Subtract 6 each time: 26 − 6 = 20.")
seq([3,12,21,30,39],48,[1,3,9],"Add 9 each time: 39 + 9 = 48.")
seq([100,87,74,61,48],35,[3,10,13],"Subtract 13 each time: 48 − 13 = 35.")
seq([3,9,27,81,243],729,[100,243,486],"Multiply by 3: 243 × 3 = 729.")
seq([2,10,50,250],1250,[250,500,1000],"Multiply by 5: 250 × 5 = 1250.")
seq([1024,512,256,128,64],32,[8,16,32],"Halve each time: 64 ÷ 2 = 32.")
seq([7,14,28,56,112],224,[16,56,112],"Double each time: 112 × 2 = 224.")
seq([1,8,27,64,125],216,[16,64,91],"Cubes: 6³ = 216.")
seq([2,5,10,17,26],37,[1,3,10],"n² + 1: 6² + 1 = 37.")
seq([0,3,8,15,24],35,[1,3,11],"n² − 1: 6² − 1 = 35.")
seq([1,1,2,3,5,8],13,[1,2,5],"Fibonacci: 5 + 8 = 13.")
seq([3,4,7,11,18],29,[1,2,11],"Each term is the sum of the previous two: 11 + 18 = 29.")
seq([1,3,2,6,3,9],4,[1,2,5],"Two interleaved series: 1,2,3,4 and 3,6,9.")
seq([10,20,15,30,25,50],45,[5,10,15],"Alternately ×2 and −5: 50 − 5 = 45.")
seq([1,2,4,7,11,16],22,[1,2,6],"Differences 1,2,3,4,5 then 6: 16 + 6 = 22.")
seq([1,3,6,10,15,21],28,[1,2,7],"Triangular numbers: add 7 → 28.")
# ---------- verbal & logic ----------
txt("Pen is to write as knife is to ___.",["eat","cut","sharp","kitchen","blade"],1,"A pen is used to write; a knife is used to cut.")
txt("Fish is to school as wolf is to ___.",["herd","flock","pack","pride","swarm"],2,"A group of fish is a school; a group of wolves is a pack.")
txt("Whisper is to shout as walk is to ___.",["talk","run","step","sleep","jump"],1,"Whisper and shout differ in intensity, like walk and run.")
txt("Page is to book as brick is to ___.",["wall","house","mortar","red","clay"],0,"Pages make up a book; bricks make up a wall.")
txt("Author is to novel as composer is to ___.",["instrument","symphony","orchestra","conductor","audience"],1,"An author creates a novel; a composer creates a symphony.")
txt("Thermometer is to temperature as ruler is to ___.",["inches","length","wood","measure","straight"],1,"A thermometer measures temperature; a ruler measures length.")
txt("Lion is to cub as cow is to ___.",["bull","milk","calf","farm","herd"],2,"A cub is a young lion; a calf is a young cow.")
txt("Captain is to ship as pilot is to ___.",["airport","airplane","sky","wings","passenger"],1,"A captain commands a ship; a pilot flies an airplane.")
txt("Which word is most similar in meaning to LUCID?",["Confusing","Clear","Bright","Loud","Odd"],1,"Lucid means clear and easy to understand.")
txt("Which word is most similar in meaning to BENEVOLENT?",["Hostile","Kind","Wealthy","Ancient","Quiet"],1,"Benevolent means well-meaning and kind.")
txt("Which word is most similar in meaning to OBSOLETE?",["Modern","Outdated","Broken","Valuable","Hidden"],1,"Obsolete means no longer used; outdated.")
txt("Which word is most similar in meaning to TENACIOUS?",["Weak","Persistent","Tidy","Rude","Nervous"],1,"Tenacious means holding firm; persistent.")
txt("Which word is most similar in meaning to PRUDENT?",["Reckless","Cautious","Rich","Angry","Silent"],1,"Prudent means acting with care and good judgment.")
txt("Which word is most similar in meaning to ABUNDANT?",["Scarce","Plentiful","Costly","Fragile","Silent"],1,"Abundant means existing in large quantities.")
txt("Which word is most OPPOSITE in meaning to VERBOSE?",["Wordy","Loud","Concise","Angry","Simple"],2,"Verbose means using too many words; the opposite is concise.")
txt("Which word is most OPPOSITE in meaning to ARROGANT?",["Proud","Humble","Clever","Loud","Rich"],1,"Arrogant means overly proud; the opposite is humble.")
txt("Which word is most OPPOSITE in meaning to HOSTILE?",["Friendly","Angry","Distant","Strong","Quick"],0,"Hostile means unfriendly; the opposite is friendly.")
txt("Which word is most OPPOSITE in meaning to TRANSPARENT?",["Clear","Opaque","Thin","Bright","Glossy"],1,"Transparent lets light through; opaque does not.")
txt("Which does NOT belong? Violin, guitar, drum, cello, harp",["Violin","Guitar","Drum","Cello","Harp"],2,"A drum is a percussion instrument; the others are stringed.")
txt("Which does NOT belong? Oak, maple, rose, pine, birch",["Oak","Maple","Rose","Pine","Birch"],2,"A rose is a flower; the others are trees.")
txt("Which does NOT belong? Kilometer, gram, mile, meter, inch",["Kilometer","Gram","Mile","Meter","Inch"],1,"A gram measures mass; the others measure length.")
txt("The scientist's explanation was so ___ that even experts could not understand it.",["simple","transparent","convoluted","brief","popular"],2,"Convoluted (overly complex) fits \"even experts could not understand\".")
txt("Because the road was icy, the drivers proceeded ___.",["recklessly","cautiously","happily","quickly","carelessly"],1,"Icy roads call for cautious driving.")
txt("The evidence was so ___ that it left no room for doubt.",["flimsy","conclusive","vague","outdated","partial"],1,"Conclusive evidence leaves no doubt.")
txt("Anna finished before Ben. Cara finished after Ben. Dan finished before Anna. Who finished third?",["Anna","Ben","Cara","Dan","Cannot be determined"],1,"Order: Dan, Anna, Ben, Cara. Ben was third.")
txt("All squares are rectangles. Some rectangles are red. Which statement must be true?",["All squares are red","Some squares are red","No squares are red","All rectangles are squares","None of the others must be true"],4,"The red rectangles might or might not be squares, so none of the claims is guaranteed.")
txt("A is the sister of B, and B is the father of C. A is C's ___.",["mother","aunt","grandmother","cousin","sister"],1,"A is the sister of C's father, so she is C's aunt.")
txt("Today is Thursday. What day of the week was it 10 days ago?",["Sunday","Monday","Tuesday","Saturday","Friday"],1,"10 days ago = 3 days earlier in the week: Thursday − 3 = Monday.")
txt("A bag has 3 red, 5 blue and 2 green balls. What is the minimum number of balls you must draw (without looking) to be sure of having two of the same color?",["2","3","4","5","6"],2,"With 3 colors, 3 draws can all differ; the 4th must match one.")
txt("Mary is taller than John. Paul is shorter than John. Which is certainly true?",["Paul is taller than Mary","Mary is taller than Paul","John is the tallest","Paul and Mary are equal","John is the shortest"],1,"Mary > John > Paul.")
# ---------- diagrams ----------
S='stroke="#555" stroke-width="2.5" fill="none"'
BL="#2f5bea"
def wrap(w,h,i): return f'<svg viewBox="0 0 {w} {h}" style="max-width:{w}px;width:100%" font-family="system-ui,sans-serif">{i}</svg>'
def qmark(x,y,sz=34): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{sz}" fill="{BL}" font-weight="700">?</text>'
def fig(q,svg,o,a,e): Q.append(dict(fig=True,q=q,svg=svg,o=o,a=a,e=e))
def node(x,y,t):
    col=BL if t=='?' else '#444'
    return f'<circle cx="{x}" cy="{y}" r="24" fill="#f0f2f6" stroke="#777" stroke-width="3"/><text x="{x}" y="{y+9}" text-anchor="middle" font-size="26" font-weight="700" fill="{col}">{t}</text>'
def panel(dx,t,l,r):
    return (f'<g transform="translate({dx},0)"><path d="M70 38 L30 100 M70 38 L110 100 M30 100 L110 100" {S}/>'
            f'<path d="M60 70 L70 52 L80 70 Z" fill="#999"/>{node(70,34,t)}{node(30,100,l)}{node(110,100,r)}</g>')
TQ="Each group of circles follows the same rule. What number replaces the question mark?"
def tri(f,pairs,last,e):
    ps=[(f(l,r),l,r) for l,r in pairs]+[('?',)+last]
    num(TQ,f(*last),[1,2,3,5],e); Q[-1].update(fig=True,svg=wrap(480,135,''.join(panel(i*170,*p) for i,p in enumerate(ps))))
tri(lambda l,r:l+r+1,[(3,4),(5,6)],(7,6),"Top = left + right + 1: 7 + 6 + 1 = 14.")
tri(lambda l,r:2*l-r,[(6,2),(5,3)],(8,5),"Top = 2 × left − right: 16 − 5 = 11.")
tri(lambda l,r:l*r-1,[(3,4),(2,6)],(5,3),"Top = left × right − 1: 15 − 1 = 14.")
tri(lambda l,r:l*l+r,[(3,1),(4,2)],(5,3),"Top = left² + right: 25 + 3 = 28.")
tri(lambda l,r:2*(l+r),[(2,3),(4,1)],(6,5),"Top = 2 × (left + right): 2 × 11 = 22.")
def tri_missing(f,pairs,top,known,which,ans,e):
    ps=[(f(l,r),l,r) for l,r in pairs]+[(top,'?',known) if which=='left' else (top,known,'?')]
    num(TQ,ans,[1,2,3,5],e); Q[-1].update(fig=True,svg=wrap(480,135,''.join(panel(i*170,*p) for i,p in enumerate(ps))))
tri_missing(lambda l,r:l+r-2,[(5,4),(8,3)],12,5,'left',9,"Top = left + right − 2, so left = 12 + 2 − 5 = 9.")
tri_missing(lambda l,r:2*l-r,[(6,2),(5,3)],11,8,'right',5,"Top = 2 × left − right, so right = 16 − 11 = 5.")
CORN=[(20,20),(60,20),(60,60),(20,60)]; CN=["Top-left","Top-right","Bottom-right","Bottom-left"]
def sqf(dx,p):
    d=(f'<circle cx="{CORN[p][0]}" cy="{CORN[p][1]}" r="8" fill="{BL}"/>' if p is not None else qmark(40,52))
    return f'<g transform="translate({dx},0)"><rect x="5" y="5" width="70" height="70" rx="4" {S}/>{d}</g>'
def dotq(frames,ans,e):
    n=len(frames)+1
    fig("A dot moves around the square in a fixed pattern. Where is the dot in the missing box?",wrap(100*n,80,''.join(sqf(i*100,p) for i,p in enumerate(frames+[None]))),CN+["Center"],ans,e)
dotq([0,3,2],1,"The dot moves one corner counter-clockwise each step: TL → BL → BR → TR.")
dotq([0,2,0],2,"The dot jumps between opposite corners: TL → BR → TL → BR.")
dotq([1,2,3],0,"The dot moves one corner clockwise each step: TR → BR → BL → TL.")
dotq([0,1,3,0],2,"The steps alternate +1 and +2 corners clockwise: TL → TR → BL → TL → BR.")
DN={0:"Up",45:"Up-right",90:"Right",135:"Down-right",180:"Down",225:"Down-left",270:"Left",315:"Up-left"}
def arr(dx,deg):
    g=qmark(40,52) if deg is None else f'<g transform="rotate({deg} 40 40)"><path d="M40 14 L40 66 M40 14 L28 30 M40 14 L52 30" stroke="#333" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
    return f'<g transform="translate({dx},0)"><rect x="5" y="5" width="70" height="70" rx="4" {S}/>{g}</g>'
def arrq(frames,ans,e):
    n=len(frames)+1
    o=[DN[ans]]+[x for x in ["Up","Right","Down","Left","Up-right"] if x!=DN[ans]][:4]
    k=len(Q)%5; o[0],o[k]=o[k],o[0]
    Q.append(dict(fig=True,q="The arrow changes direction following a fixed rule. Which way does it point in the missing box?",
      svg=wrap(100*n,80,''.join(arr(i*100,d) for i,d in enumerate(frames+[None]))),o=o,a=k,e=e))
arrq([0,45,90],135,"It turns 45° clockwise each step: up → up-right → right → down-right.")
arrq([0,270,180],90,"It turns 90° counter-clockwise each step: up → left → down → right.")
arrq([0,180,270,90],180,"The turns alternate +180° and +90° clockwise: up → down → left → right → down.")
def pie(dx,v):
    base=f'<circle cx="40" cy="40" r="30" fill="#fff" {S}/>'
    if v is None: b=base+qmark(40,52)
    elif isinstance(v,tuple): b=base+f'<path d="M10 40 A30 30 0 0 1 70 40 Z" fill="{BL}" transform="rotate({v[0]} 40 40)"/>'
    elif v==4: b=f'<circle cx="40" cy="40" r="30" fill="{BL}" stroke="#555" stroke-width="2.5"/>'
    else:
        b=base
        if v>0:
            a=v*math.pi/2-math.pi/2; x=40+30*math.cos(a); y=40+30*math.sin(a)
            b+=f'<path d="M40 40 L40 10 A30 30 0 {1 if v>2 else 0} 1 {x:.1f} {y:.1f} Z" fill="{BL}"/>'
    return f'<g transform="translate({dx},0)">{b}</g>'
fig("The circles change in a fixed pattern. What goes in the missing circle?",wrap(400,80,''.join(pie(i*100,v) for i,v in enumerate([4,3,2,None]))),
    ["Empty circle","One quarter filled","Half filled","Three quarters filled","Completely filled"],1,"One quarter is removed each step: 4/4, 3/4, 2/4, then 1/4.")
fig("A half-shaded circle changes in a fixed pattern. What does the missing circle look like?",wrap(400,80,''.join(pie(i*100,v) for i,v in enumerate([(0,),(90,),(180,),None]))),
    ["Top half shaded","Right half shaded","Bottom half shaded","Left half shaded","Fully shaded"],3,"The shaded half turns 90° clockwise each step: top → right → bottom → left.")
def box(dx,n):
    g=qmark(40,52) if n is None else ''.join(f'<circle cx="{18+(i%4)*15}" cy="{20+(i//4)*15}" r="5" fill="{BL}"/>' for i in range(n))
    return f'<g transform="translate({dx},0)"><rect x="5" y="5" width="70" height="70" rx="4" {S}/>{g}</g>'
def cntq(frames,ans,e):
    n=len(frames)+1; cand=[v for v in [ans-1,ans+1,ans-2,ans+2,ans+3,ans+4] if v>0 and v!=ans][:4]
    o=[f"{v} dots" if v!=1 else "1 dot" for v in [ans]+cand]
    k=len(Q)%5; o[0],o[k]=o[k],o[0]
    Q.append(dict(fig=True,q="The number of dots in each box follows a rule. How many dots belong in the missing box?",
        svg=wrap(100*n,80,''.join(box(i*100,v) for i,v in enumerate(frames+[None]))),o=o,a=k,e=e))
cntq([2,4,6],8,"Add 2 dots each time.")
cntq([1,2,4],8,"The number of dots doubles each time.")
cntq([10,7,4],1,"Subtract 3 dots each time.")
def poly(cx,cy,n,r=28):
    pts=' '.join(f'{cx+r*math.cos(-math.pi/2+2*math.pi*i/n):.1f},{cy+r*math.sin(-math.pi/2+2*math.pi*i/n):.1f}' for i in range(n))
    return f'<polygon points="{pts}" fill="#dce6ff" stroke="#555" stroke-width="2.5"/>'
for sides,ans in [([4,4,4,5,4],3),([3,3,6,3,3],2),([6,6,6,6,5],4),([8,7,7,7,7],0)]:
    s=''.join(poly(45+i*85,45,n)+f'<text x="{45+i*85}" y="95" text-anchor="middle" font-size="18" font-weight="700">{"ABCDE"[i]}</text>' for i,n in enumerate(sides))
    fig("Which figure is the odd one out?",wrap(440,105,s),list("ABCDE"),ans,f"Figure {'ABCDE'[ans]} has {sides[ans]} sides; all the others have {sides[(ans+1)%5]}.")
def shape(kind,x,y):
    return {'c':f'<circle cx="{x}" cy="{y}" r="16" fill="{BL}"/>','s':f'<rect x="{x-15}" y="{y-15}" width="30" height="30" fill="#e8742a"/>',
     't':f'<path d="M{x} {y-18} L{x+18} {y+14} L{x-18} {y+14} Z" fill="#2a9d55"/>',
     'h':'<polygon points="'+' '.join(f'{x+17*math.cos(i*math.pi/3):.1f},{y+17*math.sin(i*math.pi/3):.1f}' for i in range(6))+'" fill="#8a3fc4"/>',
     'x':f'<path d="M{x-5} {y-17} H{x+5} V{y-5} H{x+17} V{y+5} H{x+5} V{y+17} H{x-5} V{y+5} H{x-17} V{y-5} H{x-5} Z" fill="#d02929"/>',
     'r':f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#1a9a9a" stroke-width="7"/>'}[kind]
def latin(rows,mr,mc,e,o,ans):
    g=''
    for i in range(3):
        for j in range(3):
            g+=f'<rect x="{j*60+5}" y="{i*60+5}" width="60" height="60" {S}/>'+(qmark(j*60+35,i*60+47,36) if (i,j)==(mr,mc) else shape(rows[i][j],j*60+35,i*60+35))
    fig("Each row and column contains each shape exactly once. Which shape replaces the question mark?",wrap(190,190,g),o,ans,e)
latin(['cts','tsc','sct'],0,1,"The first row already has a circle and a square, so the missing shape is the green triangle.",
      ["Blue circle","Orange square","Green triangle","Blue square","Orange circle"],2)
latin(['xrh','rhx','hxr'],1,0,"Row 2 already has a hexagon and a cross; the missing shape is the teal ring.",
      ["Purple hexagon","Red cross","Teal ring","Red hexagon","Purple cross"],2)
assert len(Q)==90,len(Q)
for q in Q: assert 0<=q['a']<len(q['o']) and len(set(q['o']))==len(q['o']),q
open('js/pool2.js','w').write('// Generated by tools/gen_pool.py\nQUESTIONS.push(...'+json.dumps(Q,ensure_ascii=False)+');\n')
print("ok",len(Q))
