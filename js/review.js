const d=JSON.parse(sessionStorage.getItem("ccat")||"null");
if(!d){document.getElementById("sum").textContent="No test taken yet.";}
else{
document.getElementById("sum").textContent=`Test ${d.test||""} · Score: ${d.score} / 50`;
const list=document.getElementById("list");
d.order.forEach((qi,i)=>{const q=QUESTIONS[qi],u=d.answers[i],right=u===q.a;
 const c=document.createElement("div");c.className="card";
 const h=document.createElement("div");h.className="q";h.textContent=`${i+1}. ${q.q}`;c.appendChild(h);
if(q.svg){const f=document.createElement("div");f.innerHTML=q.svg;c.appendChild(f)}
 const ul=document.createElement("ul");
 d.opts[i].forEach((k,pos)=>{const li=document.createElement("li");
  li.textContent=String.fromCharCode(65+pos)+". "+q.o[k];
  if(k===q.a){li.classList.add(u===null?"unans":"ok");li.textContent+="  ✓ correct answer"}
  if(k===u&&!right){li.classList.add("bad");li.textContent+="  ✗ your answer"}
  else if(k===u)li.textContent+="  (your answer)";
  ul.appendChild(li)});
 c.appendChild(ul);
 if(u===null){const t=document.createElement("div");t.className="tag";t.textContent="Not answered";c.appendChild(t)}
 const e=document.createElement("div");e.className="exp";e.textContent="Explanation: "+q.e;c.appendChild(e);
 list.appendChild(c)});
}
