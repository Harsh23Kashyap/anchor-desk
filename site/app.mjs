const $ = id => document.getElementById(id);
let cases = [], mode = 'honest', timer = null;
const format = n => n === null ? 'Unavailable' : n === 0 ? '0' : Math.abs(n) < .0001 ? n.toExponential(3) : n.toFixed(6);
const selected = () => cases.find(r => r.shape === $('shape').value && r.noise === Number($('noise').value) && r.origin === Number($('origin').value) && r.seed === Number($('seed').value));
function stop() { clearInterval(timer); timer = null; if ($('play')) $('play').textContent = 'Play rotation'; }
function draw(row) {
  const angle = Number($('orbit').value) * Math.PI / 180;
  const center = row.x.reduce((a,p) => a.map((v,i) => v+p[i]/4),[0,0,0]);
  const points = [...row.x, row.query].map(p => p.map((v,i) => v-center[i]));
  const scale = 130 / Math.max(1,...points.flat().map(Math.abs));
  const project = p => [270+scale*(p[0]*Math.cos(angle)+p[2]*Math.sin(angle)),190-scale*(p[1]*.85+(p[2]*Math.cos(angle)-p[0]*Math.sin(angle))*.35)];
  const pixels=points.map(project);
  let svg='';
  for(let i=0;i<4;i++) for(let j=i+1;j<4;j++) svg+=`<line x1="${pixels[i][0]}" y1="${pixels[i][1]}" x2="${pixels[j][0]}" y2="${pixels[j][1]}" stroke="#245647" stroke-width="2"/>`;
  svg+=`<line x1="270" y1="190" x2="${pixels[4][0]}" y2="${pixels[4][1]}" stroke="#a83f26" stroke-dasharray="5 5"/>`;
  pixels.forEach((p,i)=>{svg+=`<circle cx="${p[0]}" cy="${p[1]}" r="${i===4?7:5}" fill="${i===4?'#a83f26':'#245647'}"/><text x="${p[0]+(p[0]>475?-10:10)}" y="${p[1]<42?p[1]+32:p[1]-10}" text-anchor="${p[0]>475?'end':'start'}">${i===4?'q':`x${i+1}`}</text>`;});
  svg+='<circle cx="270" cy="190" r="4" fill="#52665e"/><text x="278" y="212">centroid</text>';
  $('drawing').innerHTML=svg;
}
function render() {
  const row=selected(); if(!row)return;
  const result=row[mode]; const licensed=result.domain&&result.premise;
  $('verdict').className=`verdict${licensed?'':' warning'}`;
  $('verdict').textContent=!result.premise?'Noise premise fails: no certificate for this match.':!result.domain?'Theorem condition fails: no bound available.':'Conditional bound available for this authored match.';
  const numbers=[['Actual task-point error',result.actual_error],['Centroid anchor bound',licensed?result.anchor_bound:null],['Separate-origin bound',licensed?result.separate_bound:null],['Fit residual',result.residual]];
  $('values').innerHTML=numbers.map(([label,n])=>`<div><span>${label}</span><strong>${format(n)}</strong></div>`).join('');
  $('interpretation').textContent=!licensed?'Withhold the bound. A fit and a number are not enough to establish the required premises.':row.origin===0?'At the centroid origin, the two expressions agree. Shift the origin to see the avoidable looseness.':`Same relative task point. The anchor bound is ${(100*result.anchor_bound/result.separate_bound).toFixed(2)}% of the separate-origin bound.`;
  $('case-id').textContent=`Saved case ${row.id} · ${mode==='honest'?'bounded noise':'cyclic target permutation'} · coordinates in authored units`;
  $('origin-table').innerHTML=cases.filter(r=>r.shape===row.shape&&r.noise===row.noise&&r.seed===row.seed).map(r=>{const v=r[mode],ok=v.domain&&v.premise;return `<tr><th>${['Centroid','x + 10','y + 100'][r.origin]}</th><td>${format(ok?v.anchor_bound:null)}</td><td>${format(ok?v.separate_bound:null)}</td><td>${format(v.actual_error)}</td></tr>`;}).join('');
  document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===mode)));
  draw(row);
}
function resumeAfterRetry(retry) {
  if (document.activeElement !== retry) return;
  const title = document.querySelector('h1');
  title.tabIndex = -1;
  title.focus();
}
async function load(retrying = false) {
  const retry = $('retry');
  if (retry.getAttribute('aria-disabled') === 'true') return;
  if (retrying) retry.setAttribute('aria-disabled', 'true');

  $('app').hidden=true;if(!retrying) retry.hidden=true;$('load-status').textContent='Loading saved fixtures…';
  try {
    const response=await fetch('cases.json',{cache:'no-store'}); if(!response.ok)throw Error(`HTTP ${response.status}`);
    const data=await response.json();if(data.cases?.length!==576)throw Error('Incomplete fixture collection');
    cases=data.cases;$('app').hidden=false;$('load-status').textContent='576 saved fixtures loaded. Conditionality is checked separately for each case.';
    try{$('note').value=localStorage.getItem('anchor-desk-note')||'';}catch{}
    render();
  resumeAfterRetry(retry);retry.hidden=true;} catch(error){$('load-status').textContent=`Could not load the saved fixtures (${error.message}). Try again.`;$('retry').hidden=false;} finally {
    retry.removeAttribute('aria-disabled');
  }
}
document.addEventListener('change',event=>{if(['shape','noise','origin','seed'].includes(event.target.id)){stop();render();}});
document.addEventListener('input',event=>{if(event.target.id==='orbit')draw(selected());});
document.addEventListener('click',event=>{
  const target=event.target.closest('button');if(!target)return;
  if(target.dataset.mode){mode=target.dataset.mode;stop();render();}
  if(target.id==='retry')load(true);
  if(target.id==='reset'){stop();$('orbit').value=35;draw(selected());}
  if(target.id==='play'){
    if(timer){stop();return;}
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){$('orbit').value=(Number($('orbit').value)+45)%360;draw(selected());return;}
    let elapsed=0;target.textContent='Pause rotation';timer=setInterval(()=>{$('orbit').value=(Number($('orbit').value)+3)%360;draw(selected());elapsed++;if(elapsed>=120)stop();},40);
  }
  if(target.id==='save'||target.id==='clear'){
    try{if(target.id==='clear'){$('note').value='';localStorage.removeItem('anchor-desk-note');}else localStorage.setItem('anchor-desk-note',$('note').value);$('note-status').textContent=target.id==='clear'?'Note cleared.':'Saved in this browser.';}
    catch{$('note-status').textContent='Browser storage is unavailable. Export your review instead.';}
  }
  if(target.id==='export'){
    const row=selected();const blob=new Blob([JSON.stringify({case:row.id,mode,note:$('note').value,result:row[mode],limitation:'Authored fixture; conditional bound only; no real-world match verification.'},null,2)],{type:'application/json'});
    const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='anchor-desk-review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('note-status').textContent='Review export requested.';
  }
});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
document.addEventListener('study:restore',()=>{stop();render();});
load();
