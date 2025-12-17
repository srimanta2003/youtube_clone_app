const apiBase='/api'
const listEl=document.getElementById('list')
const recEl=document.getElementById('rec')
const player=document.getElementById('videoPlayer')
const titleEl=document.getElementById('title')
const descEl=document.getElementById('desc')
const search=document.getElementById('search')
async function fetchVideos(q=''){const r=await fetch(`${apiBase}/videos`) ; const j=await r.json(); return j.filter(v=>v.title.toLowerCase().includes(q.toLowerCase()))}
function makeCard(v){const el=document.createElement('div');el.className='card';el.innerHTML=`<div class="thumb"><img src="${v.thumbnail}" style="width:100%;height:100%;object-fit:cover"></div><div><div class="title">${v.title}</div><div class="small">${v.views} views</div></div>`;el.addEventListener('click',()=>playVideo(v));return el}
async function load(q){listEl.innerHTML='';const videos=await fetchVideos(q);videos.forEach(v=>listEl.appendChild(makeCard(v))) }
function playVideo(v){player.src=v.url;titleEl.textContent=v.title;descEl.textContent=v.description;fetchRec(v.id)}
async function fetchRec(id){recEl.innerHTML='';const r=await fetch(`${apiBase}/recommend/${id}`);const j=await r.json();for(const vid of j){const v=await (await fetch(`${apiBase}/videos/${vid}`)).json();recEl.appendChild(makeCard(v))}}
search.addEventListener('input',e=>load(e.target.value))
document.getElementById('process').addEventListener('click',async()=>{const idTitle=titleEl.textContent;if(!idTitle) return;const videos=await fetch(`${apiBase}/videos`);const arr=await videos.json();const cur=arr.find(v=>v.title===idTitle);if(!cur) return;const r=await fetch(`${apiBase}/process/${cur.id}`);const j=await r.json();alert(JSON.stringify(j))})
load()