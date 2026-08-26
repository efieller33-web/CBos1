const msg=document.querySelector('#message');
async function launch(tool){
  msg.textContent='LAUNCHING '+tool.toUpperCase();
  if(tool==='web') window.open('https://duckduckgo.com','_blank');
  else {
    try { const r=await fetch('/api/launch/'+tool,{method:'POST'}); if(!r.ok) throw Error(); msg.textContent=tool.toUpperCase()+' OPEN'; }
    catch { msg.textContent='COULD NOT OPEN '+tool.toUpperCase(); }
  }
}
document.querySelectorAll('[data-tool]').forEach(button=>button.addEventListener('click',()=>launch(button.dataset.tool)));
setInterval(()=>document.querySelector('#clock').textContent=new Date().toLocaleTimeString(),1000);
document.querySelector('#net').textContent=navigator.onLine?'ONLINE':'OFFLINE';
addEventListener('online',()=>document.querySelector('#net').textContent='ONLINE');
addEventListener('offline',()=>document.querySelector('#net').textContent='OFFLINE');
const c=document.querySelector('#rain'),x=c.getContext('2d');let cols,drops;
function size(){c.width=innerWidth;c.height=innerHeight;cols=Math.floor(c.width/18);drops=Array(cols).fill(1)}size();addEventListener('resize',size);
setInterval(()=>{x.fillStyle='#03080622';x.fillRect(0,0,c.width,c.height);x.fillStyle='#36ff85';x.font='13px monospace';drops.forEach((y,i)=>{x.fillText(Math.random()>.5?'1':'0',i*18,y*18);if(y*18>c.height&&Math.random()>.98)drops[i]=0;drops[i]++})},55);
