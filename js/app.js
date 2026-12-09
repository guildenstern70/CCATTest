const $=id=>document.getElementById(id), LIMIT=900;
let order,opts,answers,cur,end,tick;
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function show(id){["intro","test","result"].forEach(s=>$(s).classList.toggle("hidden",s!==id))}
// Fixed split of the 150-question pool into 3 tests of 50 (diagrams dealt evenly first)
// Test 4 = the 50 questions appended after the base pool (js/pool3.js)
const BASE=window.POOL3_START;
function testIds(t){if(t===3)return QUESTIONS.map((_,i)=>i).filter(i=>i>=BASE);
  const f=[],x=[];QUESTIONS.slice(0,BASE).forEach((q,i)=>(q.fig?f:x).push(i));
  return [...f,...x].filter((_,k)=>k%3===t)}
document.querySelectorAll(".start").forEach(btn=>btn.onclick=()=>{
  const t=+btn.dataset.t;window.curTest=t+1;
  order=shuffle(testIds(t));
  // opts[k] = display order of option indices (keeps "n/a" style 3-option items unshuffled enough)
  opts=order.map(i=>shuffle(QUESTIONS[i].o.map((_,k)=>k)));
  answers=order.map(()=>null);cur=0;end=Date.now()+LIMIT*1000;
  show("test");render();tick=setInterval(update,250);update();
});
function update(){
  const left=Math.max(0,Math.round((end-Date.now())/1000));
  $("timer").textContent=String(Math.floor(left/60)).padStart(2,"0")+":"+String(left%60).padStart(2,"0");
  $("timer").classList.toggle("low",left<=60);
  if(left<=0)finish();
}
function render(){
  const q=QUESTIONS[order[cur]];
  $("count").textContent=`Question ${cur+1} of ${order.length}`;
  $("qtext").textContent=q.q;$("fig").innerHTML=q.svg||"";$("opts").innerHTML="";
  opts[cur].forEach((k,pos)=>{const b=document.createElement("button");b.className="opt"+(answers[cur]===k?" sel":"");
    b.textContent=String.fromCharCode(65+pos)+". "+q.o[k];
    b.onclick=()=>{answers[cur]=k;render()};$("opts").appendChild(b)});
  $("prev").disabled=cur===0;$("next").disabled=answers[cur]===null;$("next").textContent=cur===order.length-1?"Finish":"Next";
  const firstUn=answers.indexOf(null);
  $("grid").innerHTML="";order.forEach((_,i)=>{const b=document.createElement("button");b.textContent=i+1;
    b.disabled=firstUn!==-1&&i>firstUn;
    b.className=(answers[i]!==null?"ans ":"")+(i===cur?"cur":"");b.onclick=()=>{cur=i;render()};$("grid").appendChild(b)});
}
$("prev").onclick=()=>{cur--;render()};
$("next").onclick=()=>{if(answers[cur]===null)return;if(cur===order.length-1)confirmFinish();else{cur++;render()}};
$("finish").onclick=confirmFinish;
function confirmFinish(){const un=answers.filter(a=>a===null).length;
  if(!un||confirm(`${un} question(s) unanswered. Finish the test?`))finish()}
const PCT=[[10,3],[15,10],[19,25],[24,50],[28,70],[33,85],[38,95],[50,99]];
function finish(){
  clearInterval(tick);
  const score=order.reduce((s,qi,i)=>s+(answers[i]===QUESTIONS[qi].a?1:0),0);
  const used=Math.min(LIMIT,Math.round(LIMIT-(end-Date.now())/1000));
  sessionStorage.setItem("ccat",JSON.stringify({order,opts,answers,score,used,test:window.curTest}));
  let p=1;for(const [s,v] of PCT){if(score<=s){p=v;break}}
  $("score").textContent=`${score} / 50`;
  $("pct").textContent=`Estimated percentile: ~${p}th (approximate; average is ~24/50)`;
  $("detail").textContent=`Answered ${answers.filter(a=>a!==null).length} of 50 · Time used ${Math.floor(used/60)}m ${used%60}s`;
  show("result");
}
$("again").onclick=()=>show("intro");
