import * as model from './engine.mjs'
const $=q=>document.querySelector(q)
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
function download(data){
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}))
  a.download='quietband.json'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}
let data
function draw(){
 const f=+$('#freq').value,[lo,hi]=$('#range').value.split(' ').map(Number),power=model.spectrum(model.wave(f)),max=Math.max(...power)
 data={f,lo,hi,power}
 $('#pct').textContent=(100*model.share(power,lo,hi)).toFixed(1)+'%'
 $('output').textContent=f+' Hz'
 $('#plot').innerHTML='<svg viewBox="0 0 720 368"><rect y="8" x="'+(lo-1)*20+'" width="'+(hi-lo+1)*20+'" height="312" fill="#faeed4"/>'+power.map((p,i)=>{
 const h=Math.max(3,p/max*295)
 return '<rect rx="5" x="'+(i*20+2)+'" y="'+(320-h)+'" width="16" height="'+h+'" fill="'+(i>=lo-1&&i<hi?'#cb5c23':'#3c67cb')+'"/>'+((i+1)%4?'':'<text y="352" x="'+(i*20+8)+'" font-size="17" text-anchor="middle">'+(i+1)+'</text>')
 }).join('')+'</svg>'
}
document.oninput=draw;$('#download').onclick=()=>download(data);draw()
