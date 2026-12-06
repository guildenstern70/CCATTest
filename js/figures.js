// Diagram-based questions (SVG). Appended to QUESTIONS; flagged with fig:true.
(function(){
const S='stroke="#555" stroke-width="2.5" fill="none"';
const wrap=(w,h,inner)=>`<svg viewBox="0 0 ${w} ${h}" style="max-width:${w}px;width:100%" font-family="system-ui,sans-serif">${inner}</svg>`;
const node=(x,y,t)=>`<circle cx="${x}" cy="${y}" r="24" fill="#f0f2f6" stroke="#777" stroke-width="3"/><text x="${x}" y="${y+9}" text-anchor="middle" font-size="26" font-weight="700" fill="${t==='?'?'#2f5bea':'#444'}">${t}</text>`;
function panel(dx,top,l,r){return `<g transform="translate(${dx},0)">
<path d="M70 38 L30 100 M70 38 L110 100 M30 100 L110 100" ${S}/>
<path d="M60 70 L70 52 L80 70 Z" fill="#999"/>${node(70,34,top)}${node(30,100,l)}${node(110,100,r)}</g>`}
const triFig=(a,b,c)=>wrap(480,135,panel(0,...a)+panel(170,...b)+panel(340,...c));
const tri=(q,a,b,c,ans,e)=>({fig:true,q,svg:triFig(a,b,c),o:[...new Set([ans-2,ans-1,ans,ans+1,ans+3].map(String))],a:null,ans:String(ans),e});
const out=[];
function add(x){ if(x.a===null){x.a=x.o.indexOf(x.ans)} delete x.ans; out.push(x)}
add(tri("Each group of circles follows the same rule. What number replaces the question mark?",[7,4,3],[11,6,5],['?',8,7],15,"In each group the top number is the sum of the two bottom numbers: 8 + 7 = 15."));
add(tri("Each group follows the same rule. What number replaces the question mark?",[10,2,5],[12,3,4],['?',6,3],18,"The top number is the product of the bottom numbers: 6 × 3 = 18."));
add(tri("Each group follows the same rule. What number replaces the question mark?",[5,9,4],[7,8,1],['?',6,2],4,"The top number is the left number minus the right number: 6 − 2 = 4."));
add(tri("Each group follows the same rule. What number replaces the question mark?",[6,3,9],[7,10,4],['?',12,6],9,"The top number is the average of the bottom numbers: (12 + 6) ÷ 2 = 9."));
add(tri("Each group follows the same rule. What number replaces the question mark?",[7,2,5],[10,4,6],[13,'?',4],9,"The top number is the sum of the bottom two: 13 − 4 = 9."));

// Dot moving around a square
const sq=(dx,pos,q)=>{const pts={tl:[20,20],tr:[60,20],br:[60,60],bl:[20,60]};
 const d=pos?`<circle cx="${pts[pos][0]}" cy="${pts[pos][1]}" r="8" fill="#2f5bea"/>`:`<text x="40" y="52" text-anchor="middle" font-size="34" fill="#2f5bea" font-weight="700">?</text>`;
 return `<g transform="translate(${dx},0)"><rect x="5" y="5" width="70" height="70" rx="4" ${S}/>${d}</g>`};
out.push({fig:true,q:"A dot moves around the square in a fixed pattern. Where is the dot in the missing box?",
 svg:wrap(400,80,sq(0,'tl')+sq(100,'tr')+sq(200,'br')+sq(300,null)),
 o:["Top-left","Top-right","Bottom-left","Bottom-right","Center"],a:2,e:"The dot moves one corner clockwise each step: TL → TR → BR → BL."});

// Latin-square matrix
const shp=(x,y,t)=>t==='c'?`<circle cx="${x}" cy="${y}" r="16" fill="#2f5bea"/>`:t==='s'?`<rect x="${x-15}" y="${y-15}" width="30" height="30" fill="#e8742a"/>`:t==='t'?`<path d="M${x} ${y-18} L${x+18} ${y+14} L${x-18} ${y+14} Z" fill="#2a9d55"/>`:`<text x="${x}" y="${y+12}" text-anchor="middle" font-size="36" font-weight="700" fill="#2f5bea">?</text>`;
const rows=[['c','s','t'],['s','t','c'],['t','c','?']];
let m='';rows.forEach((r,i)=>r.forEach((t,j)=>m+=`<rect x="${j*60+5}" y="${i*60+5}" width="60" height="60" ${S}/>`+shp(j*60+35,i*60+35,t)));
out.push({fig:true,q:"Each row and column contains each shape once. Which shape replaces the question mark?",svg:wrap(190,190,m),
 o:["Blue circle","Orange square","Green triangle","Blue square","Orange circle"],a:1,e:"The last row already has a triangle and a circle, so it needs the orange square."});

// Odd one out polygons
const poly=(cx,cy,n,r=28)=>{let p=[];for(let i=0;i<n;i++){const a=-Math.PI/2+2*Math.PI*i/n;p.push((cx+r*Math.cos(a)).toFixed(1)+','+(cy+r*Math.sin(a)).toFixed(1))}return `<polygon points="${p.join(' ')}" fill="#dce6ff" stroke="#555" stroke-width="2.5"/>`};
let po='';[5,5,5,6,5].forEach((n,i)=>po+=poly(45+i*85,45,n)+`<text x="${45+i*85}" y="95" text-anchor="middle" font-size="18" font-weight="700">${'ABCDE'[i]}</text>`);
out.push({fig:true,q:"Which figure is the odd one out?",svg:wrap(440,105,po),o:["A","B","C","D","E"],a:3,e:"Figure D is a hexagon (6 sides); all the others are pentagons (5 sides)."});

// Rotating arrow
const arrow=(dx,deg)=>`<g transform="translate(${dx},0)"><rect x="5" y="5" width="70" height="70" rx="4" ${S}/>`+(deg===null?`<text x="40" y="52" text-anchor="middle" font-size="34" fill="#2f5bea" font-weight="700">?</text>`:`<g transform="rotate(${deg} 40 40)"><path d="M40 14 L40 66 M40 14 L28 30 M40 14 L52 30" stroke="#333" stroke-width="5" fill="none" stroke-linecap="round"/></g>`)+`</g>`;
out.push({fig:true,q:"The arrow rotates by the same amount each step. Which way does it point in the missing box?",svg:wrap(400,80,arrow(0,0)+arrow(100,90)+arrow(200,180)+arrow(300,null)),
 o:["Up","Right","Down","Left","Up-right"],a:3,e:"It turns 90° clockwise each step: up → right → down → left."});

// Pie fill
const pie=(dx,q)=>{let b=`<circle cx="40" cy="40" r="30" fill="#fff" ${S}/>`;
 if(q===4)b=`<circle cx="40" cy="40" r="30" fill="#2f5bea" stroke="#555" stroke-width="2.5"/>`;
 else if(q===0)b+=`<text x="40" y="52" text-anchor="middle" font-size="34" fill="#2f5bea" font-weight="700">?</text>`;
 else if(q>0){const a=q*Math.PI/2-Math.PI/2,x=40+30*Math.cos(a),y=40+30*Math.sin(a);b+=`<path d="M40 40 L40 10 A30 30 0 ${q>2?1:0} 1 ${x.toFixed(1)} ${y.toFixed(1)} Z" fill="#2f5bea"/>`}
 return `<g transform="translate(${dx},0)">${b}</g>`};
out.push({fig:true,q:"The circles are filled in a growing pattern. What goes in the missing circle?",svg:wrap(400,80,pie(0,1)+pie(100,2)+pie(200,3)+pie(300,0)),
 o:["Empty circle","One quarter filled","Half filled","Three quarters filled","Completely filled"],a:4,e:"Each circle gains another quarter: 1/4, 2/4, 3/4, then fully filled."});
window.FIGURE_QUESTIONS=out;
out.forEach(x=>QUESTIONS.push(x));
})();
