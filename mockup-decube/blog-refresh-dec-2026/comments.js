/* Comments on the Decube blog refresh mockup. Click text, a table, an image or a numbered change, type, Send.
   Saved in an internal Google Sheet through an Apps Script web app; status and reply come back from the Sheet. */
(()=>{
const S=document.currentScript,ENDPOINT=S.dataset.endpoint,PAGE=S.dataset.page||'';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const mem={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const post=b=>fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(b)}).then(r=>r.json()).then(j=>{if(!j.ok)throw new Error(j.error);return j});
const load=()=>fetch(ENDPOINT+'?t='+Date.now()).then(r=>r.json()).then(j=>{if(!j.ok)throw new Error(j.error);return j.comments||[]});
let all=[];
/* ---- list of posts: a count per post ---- */
if(!PAGE){load().then(c=>{$$('[data-cc]').forEach(x=>{const n=c.filter(k=>k.page===x.dataset.cc),o=n.filter(k=>k.status==='Open').length;x.textContent=n.length?n.length+(o?' ('+o+' open)':' (all answered)'):'0'})}).catch(()=>$$('[data-cc]').forEach(x=>x.textContent='Could not load'));return}

const F=$$('iframe'),SIDE=f=>f.closest('.p-old')?'current':'updated',frameOf=s=>F.find(f=>SIDE(f)===s);
let loaded=false,failed=false,mine=mem.get('nv_mine',[]),pending=null,sel=null,sending=false;
const MARKCSS='.nv-hov{outline:2px dashed #7a5af8!important;outline-offset:2px;cursor:pointer}.nv-cm{outline:2px solid #7a5af8!important;outline-offset:2px}.nv-cx{outline:4px solid #7a5af8!important;outline-offset:2px}.nv-cb{position:absolute;z-index:60;min-width:26px;height:24px;padding:0 7px;border:0;border-radius:6px 6px 6px 0;background:#7a5af8;color:#fff;font:700 13px/24px Arial,sans-serif;cursor:pointer}';
const BLOCK='h1,h2,h3,h4,h5,h6,p,li,td,th,pre,blockquote,figcaption,img';
const KIND=e=>e.tagName==='IMG'?'image':/^H/.test(e.tagName)?'heading':/^T[DH]$/.test(e.tagName)?'table cell':e.tagName==='LI'?'list item':e.tagName==='PRE'?'code':'paragraph';
const area=d=>$$('h1,.hero-description,#content *,.faq-section *',d).filter(e=>e.matches(BLOCK));
const txt=e=>e.tagName==='IMG'?'image: '+(e.getAttribute('src')||'').split('/').pop().slice(0,150):e.textContent.replace(/\s+/g,' ').trim().slice(0,300);
const pick=t=>{const e=t.closest&&t.closest(BLOCK);return e&&area(e.ownerDocument).includes(e)?e:null};
const here=()=>all.filter(c=>c.page===PAGE).sort((a,b)=>String(a.time).localeCompare(String(b.time)));
const label=c=>c.where;

/* ---- interface ---- */
const aside=$('aside'),kids=[...aside.childNodes],pc=document.createElement('div'),pm=document.createElement('div'),tabs=document.createElement('div');
pc.id='nvChanges';kids.forEach(k=>pc.appendChild(k));pm.id='nvComments';pm.hidden=true;tabs.className='nv-tabs';
tabs.innerHTML=`<button type="button" class="on" data-t="c">Changes (${$$('.chg',pc).length})</button><button type="button" data-t="m">Comments</button>`;
aside.append(tabs,pc,pm);
pm.innerHTML='<p class="nv-help">Click any text, table cell or image on either page to comment on it. For a few words, select them first. Links open as normal.</p><button type="button" class="nv-btn" id="nvWhole">Comment on the whole post</button><div id="nvList" aria-live="polite"></div>';
document.body.insertAdjacentHTML('beforeend',`<button type="button" id="nvSel" class="nv-btn" hidden>Comment on selected words</button>
<form id="nvBox" hidden role="dialog" aria-labelledby="nvWhat"><b id="nvWhat"></b><div id="nvQuote"></div><label>Your comment<textarea id="nvText" rows="4" maxlength="5000"></textarea></label><label>Your name<input id="nvName" maxlength="80" autocomplete="off"></label><p id="nvMsg" role="alert"></p><div><button class="nv-btn" id="nvSend">Send comment</button> <button type="button" class="nv-btn2" id="nvCancel">Cancel</button></div></form><div id="nvToast" role="status"></div>`);
const st=document.createElement('style');st.textContent=`.nv-tabs{display:flex;gap:6px;position:sticky;top:-14px;background:#fff;padding:10px 0;z-index:3;margin-top:-10px}.nv-tabs button{flex:1;border:1px solid #98a2b3;background:#fff;color:#101828;border-radius:8px;padding:8px;font:inherit;font-weight:700;cursor:pointer}.nv-tabs button.on{background:#0f2c61;color:#fff}
.nv-btn{border:0;border-radius:8px;background:#6941c6;color:#fff;padding:9px 14px;font:inherit;font-weight:700;cursor:pointer}.nv-btn:disabled{opacity:.6}.nv-btn2{border:1px solid #98a2b3;border-radius:8px;background:#fff;color:#101828;padding:8px 14px;font:inherit;cursor:pointer}
#nvSel{position:fixed;z-index:80;box-shadow:0 4px 16px #0005}#nvBox{position:fixed;z-index:90;right:12px;bottom:12px;width:min(346px,calc(100vw - 24px));max-height:85vh;overflow:auto;background:#fff;border:2px solid #6941c6;border-radius:12px;padding:14px;box-shadow:0 10px 40px #0005}#nvBox[hidden],#nvSel[hidden]{display:none}
#nvBox label{display:block;margin-top:8px;font-weight:600}#nvBox textarea,#nvBox input{display:block;width:100%;font:inherit;font-size:16px;padding:8px;border:1px solid #98a2b3;border-radius:8px;margin-top:3px}#nvQuote,.nv-q{border-left:3px solid #7a5af8;background:#f4f3ff;padding:6px 10px;margin:8px 0;max-height:110px;overflow:auto;overflow-wrap:anywhere;font-size:14px}#nvMsg{color:#b42318;margin:6px 0}
.nv-c{border:1px solid #d0d5dd;border-radius:10px;padding:10px 12px;margin:10px 0;cursor:pointer}.nv-c:hover,.nv-c.on{border-color:#7a5af8;box-shadow:0 0 0 2px #7a5af833}.nv-n{display:inline-block;background:#7a5af8;color:#fff;border-radius:6px 6px 6px 0;padding:0 8px;font-weight:700;font-size:13px;margin-right:6px}.nv-t{white-space:pre-wrap;overflow-wrap:anywhere;margin:6px 0}.nv-s{background:#e7f8ee;border-radius:8px;padding:6px 10px;overflow-wrap:anywhere}.nv-x{color:#667085;font-size:13px}
.nv-link{border:0;background:none;color:#6941c6;font:inherit;font-weight:700;padding:4px 0;cursor:pointer;text-decoration:underline}#nvToast{position:fixed;z-index:99;left:50%;bottom:24px;transform:translateX(-50%);background:#101828;color:#fff;padding:10px 16px;border-radius:8px;opacity:0;pointer-events:none;transition:opacity .2s}#nvToast.on{opacity:1}`;document.head.append(st);
const toast=t=>{const x=$('#nvToast');x.textContent=t;x.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>x.classList.remove('on'),3000)};
const tab=t=>{$$('button',tabs).forEach(b=>b.classList.toggle('on',b.dataset.t===t));pc.hidden=t!=='c';pm.hidden=t!=='m'};
$$('button',tabs).forEach(b=>b.onclick=()=>tab(b.dataset.t));
$$('.chg').forEach(c=>{const b=document.createElement('button');b.type='button';b.className='nv-link nv-cc';b.textContent='Comment on this change';c.append(b);b.onclick=e=>{e.stopPropagation();open({kind:'change',change:c.dataset.id,where:'Change '+c.dataset.id.slice(1),snip:$('b',c).textContent})}});

/* ---- writing a comment ---- */
function outline(e){F.forEach(f=>{const d=f.contentDocument;if(d)$$('.nv-cx',d).forEach(x=>x.classList.remove('nv-cx'))});if(e)e.classList.add('nv-cx')}
function open(p){
 const kept=!$('#nvBox').hidden&&$('#nvText').value.trim();pending=p;hideSel();outline(p.el);
 $('#nvWhat').textContent='Comment on: '+p.where;$('#nvQuote').textContent=p.words||p.snip||S.dataset.title;$('#nvMsg').textContent='';
 if(kept)toast('Your typed comment is kept. It now points here.');else $('#nvText').value='';
 $('#nvName').value=$('#nvName').value||mem.get('nv_name','');$('#nvBox').hidden=false;$('#nvText').focus({preventScroll:true})}
function close(){$('#nvBox').hidden=true;$('#nvText').value='';pending=null;outline()}
$('#nvWhole').onclick=()=>open({kind:'whole post',where:'Whole post',snip:''});
$('#nvCancel').onclick=()=>{if(!$('#nvText').value.trim()||confirm('Discard the comment you typed?'))close()};
$('#nvBox').addEventListener('keydown',e=>{if(e.key==='Escape')$('#nvCancel').click()});
$('#nvBox').onsubmit=async e=>{e.preventDefault();if(sending)return;const text=$('#nvText').value.trim(),name=$('#nvName').value.trim();
 if(!text){$('#nvMsg').textContent='Please type your comment.';$('#nvText').focus();return}
 if(!name){$('#nvMsg').textContent='Please add your name, so we know who wrote it.';$('#nvName').focus();return}
 mem.set('nv_name',name);const p=pending,c={id:Date.now().toString(36)+Math.random().toString(36).slice(2,7),page:PAGE,pageTitle:S.dataset.title,where:p.where,side:p.side||'',change:p.change||'',kind:p.kind,snip:p.snip||'',words:p.words||'',idx:p.el?area(p.el.ownerDocument).indexOf(p.el):-1,tag:p.el?p.el.tagName:'',text,name,status:'Open',reply:'',time:new Date().toISOString()};
 const b=$('#nvSend');sending=b.disabled=true;b.textContent='Sending...';
 try{await post({action:'add',comment:c});all.push(c);mine.push(c.id);mem.set('nv_mine',mine);close();render();tab('m');toast('Thank you, your comment is saved.')}
 catch(err){$('#nvMsg').textContent='Not saved. Your text is still here. Please check your connection and press Send again.'}
 sending=b.disabled=false;b.textContent='Send comment'};
addEventListener('beforeunload',e=>{if(!$('#nvBox').hidden&&$('#nvText').value.trim()){e.preventDefault();e.returnValue=''}});

/* ---- the two pages ---- */
function hideSel(){$('#nvSel').hidden=true;sel=null}
$('#nvSel').onmousedown=e=>e.preventDefault();
$('#nvSel').onclick=()=>{if(!sel)return;const s=sel;s.el.ownerDocument.getSelection().removeAllRanges();open(s)};
const target=(e,f,words)=>({el:e,side:SIDE(f),kind:words?'words':KIND(e),where:(SIDE(f)==='current'?'Current':'Updated')+' page, '+(words?'selected words':KIND(e))+(/^T[DH]$/.test(e.tagName)&&e.cellIndex>0?' in row '+e.parentElement.cells[0].textContent.trim().slice(0,60):''),snip:txt(e),words:words||''});
function hook(f){const d=f.contentDocument;if(!d||!d.body||!$('#content',d)||d.nvHooked)return;d.nvHooked=true;
 const s=d.createElement('style');s.textContent=MARKCSS;d.head.append(s);let hov=null;
 d.addEventListener('mouseover',e=>{const x=e.target.closest('a,button')?null:pick(e.target);if(hov)hov.classList.remove('nv-hov');hov=x;if(x)x.classList.add('nv-hov')});
 d.addEventListener('mouseleave',()=>{if(hov)hov.classList.remove('nv-hov')});
 d.addEventListener('click',e=>{if(e.target.closest('a,button'))return;const g=d.getSelection();if(g&&!g.isCollapsed&&g.toString().trim())return;const x=pick(e.target);if(x)open(target(x,f))});
 const onsel=()=>{clearTimeout(onsel.t);onsel.t=setTimeout(()=>{const g=d.getSelection();if(!g||g.isCollapsed||!g.toString().trim()){if(sel&&sel.el.ownerDocument===d)hideSel();return}
  const n=g.anchorNode.nodeType===3?g.anchorNode.parentElement:g.anchorNode,x=pick(n);if(!x)return hideSel();sel=target(x,f,g.toString().replace(/\s+/g,' ').trim().slice(0,500));
  const r=g.getRangeAt(0).getBoundingClientRect(),o=f.getBoundingClientRect(),k=o.width/f.offsetWidth,b=$('#nvSel');b.hidden=false;b.style.left=Math.max(8,Math.min(innerWidth-b.offsetWidth-8,o.left+r.left*k))+'px';b.style.top=Math.max(8,Math.min(innerHeight-b.offsetHeight-8,o.top+r.bottom*k+8))+'px'},200)};
 d.addEventListener('selectionchange',onsel);f.contentWindow.addEventListener('scroll',()=>{if(sel)hideSel()});
 let h=0;new f.contentWindow.ResizeObserver(()=>{const n=d.body.scrollHeight;if(n!==h){h=n;paint()}}).observe(d.body);paint()}
function find(c){const f=c.side&&frameOf(c.side),d=f&&f.contentDocument;if(!d||!d.nvHooked)return null;const a=area(d);return a[c.idx]&&txt(a[c.idx])===c.snip?a[c.idx]:a.find(e=>e.tagName===c.tag&&txt(e)===c.snip)||null}
function paint(){F.forEach(f=>{const d=f.contentDocument;if(!d||!d.nvHooked)return;$$('.nv-cb',d).forEach(x=>x.remove());$$('.nv-cm',d).forEach(x=>x.classList.remove('nv-cm'))});const used=[];
 here().forEach((c,i)=>{const e=find(c);if(!e)return;const r=e.getBoundingClientRect(),d=e.ownerDocument,w=d.defaultView;if(!r.height)return;e.classList.add('nv-cm');const b=d.createElement('button');b.className='nv-cb';b.type='button';b.textContent=i+1;b.title=c.name+': '+c.text;let x=Math.min(r.right+w.scrollX-14,d.documentElement.clientWidth-34),y=Math.max(0,r.top+w.scrollY-14);while(used.some(u=>u[2]===d&&Math.abs(u[0]-x)<28&&Math.abs(u[1]-y)<24))x-=30;used.push([x,y,d]);b.style.left=x+'px';b.style.top=y+'px';b.onclick=()=>{tab('m');mark(c.id);$('.nv-c.on').scrollIntoView({block:'nearest'})};d.body.append(b)})}
function mark(id){$$('.nv-c').forEach(x=>x.classList.toggle('on',x.dataset.id===id))}
function jump(c){mark(c.id);if(c.change){const k=$('.chg[data-id="'+CSS.escape(c.change)+'"]');if(k){k.click()}return}const e=find(c);if(!e)return;
 const f=frameOf(c.side);if(!f.offsetWidth){const b=$('[data-view="'+(innerWidth<=900?(c.side==='current'?'one-old':'one-new'):'both')+'"]');if(b)b.click()}
 setTimeout(()=>{const w=e.ownerDocument.defaultView;w.scrollTo(0,e.getBoundingClientRect().top+w.scrollY-90);outline(e);if(innerWidth<=900)$('.main').scrollIntoView()},60)}
function render(){const cs=here(),box=$('#nvList');$('[data-t=m]',tabs).textContent=loaded?`Comments (${cs.length})`:'Comments';
 $$('.chg').forEach(k=>{const n=cs.filter(c=>c.change===k.dataset.id).length;$('.nv-cc',k).textContent='Comment on this change'+(n?` (${n})`:'')});
 box.innerHTML=failed?'<p>Earlier comments could not be loaded. <button type="button" class="nv-link" id="nvRetry">Try again</button></p>':!loaded?'<p>Loading comments...</p>':cs.length?cs.map((c,i)=>`<div class="nv-c" data-id="${esc(c.id)}"><span class="nv-n">${i+1}</span><b>${esc(c.name)}</b> <span class="nv-x">${esc(label(c))} · ${new Date(c.time).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})}</span>${c.words||c.snip?`<div class="nv-q">${esc(c.words||c.snip)}</div>`:''}<div class="nv-t">${esc(c.text)}</div>${c.status!=='Open'||c.reply?`<div class="nv-s"><b>${esc(c.status)}</b>${c.reply?': '+esc(c.reply):''}</div>`:''}${c.side&&!find(c)?'<div class="nv-x">This text has changed since the comment, so it is not marked on the page.</div>':''}${mine.includes(c.id)&&c.status==='Open'?`<button type="button" class="nv-link" data-del="${esc(c.id)}">Delete</button>`:''}</div>`).join(''):'<p>No comments on this post yet.</p>';
 if($('#nvRetry'))$('#nvRetry').onclick=start;
 $$('.nv-c',box).forEach(x=>x.onclick=e=>{if(!e.target.closest('button'))jump(all.find(c=>c.id===x.dataset.id))});
 $$('[data-del]',box).forEach(b=>b.onclick=async()=>{if(!confirm('Delete this comment?'))return;b.disabled=true;try{await post({action:'delete',id:b.dataset.del});all=all.filter(c=>c.id!==b.dataset.del);render();toast('Comment deleted.')}catch(e){b.disabled=false;toast('Not deleted. Please try again.')}});paint()}
function start(){failed=false;render();load().then(c=>{const ids=new Set(c.map(x=>x.id));all=c.concat(all.filter(x=>!ids.has(x.id)));loaded=true}).catch(()=>{failed=true}).finally(render)}
let left=F.length;F.forEach(f=>{const go=()=>{hook(f);if(--left<=0)render()};f.addEventListener('load',go);if(f.contentDocument&&f.contentDocument.readyState==='complete'&&$('#content',f.contentDocument))go()});
$$('[data-view],[data-w],[data-hl]').forEach(b=>b.addEventListener('click',()=>setTimeout(paint,350)));addEventListener('resize',()=>setTimeout(paint,100));
start();
})();
