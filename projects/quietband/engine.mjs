export function wave(hz){
 return Array.from({length:250},(_,i)=>Math.sin(i*2*Math.PI*hz/250)+.35*Math.sin(i*2*Math.PI*21/250))
}
export function spectrum(x){
 if(x.length!==250||x.some(v=>!Number.isFinite(v)))throw Error('Expected 250 samples')
 return Array.from({length:36},(_,k)=>{
  let a=0,b=0
  x.forEach((v,i)=>{
   const y=v*(.5-.5*Math.cos(i*2*Math.PI/249)),angle=2*Math.PI*(k+1)*i/250
   a+=y*Math.cos(angle);b+=y*Math.sin(angle)
  })
  return a*a+b*b
 })
}
export function share(power,lo,hi){
 const sum=a=>a.reduce((x,y)=>x+y,0)
 return sum(power.slice(lo-1,hi))/(sum(power)||1)
}
