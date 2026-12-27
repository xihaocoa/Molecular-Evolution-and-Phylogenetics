'use strict';
const $=s=>document.getElementById(s), data=JSON.parse($('data').textContent), ids=data.ids;
let lang='zh',book,index=0,pos=0,sec=[],timer,records=[],size=18;
const tr=(zh,en)=>lang==='zh'?zh:en, esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
function save(k,v){try{localStorage.setItem("evo2026"+k,v)}catch(e){}}
function load(k){try{return localStorage.getItem("evo2026"+k)}catch(e){return null}}
function resize(n){size=Math.max(15,Math.min(25,+n));document.documentElement.style.setProperty('--size',size+'px');save('size',size)}
function theme(b){document.documentElement.classList.toggle('dark',b);save('dark',+b)}
theme(load('dark')==='1');resize(load('size')||18);
function link(i=index,s='',l=lang){return '#'+l+'/'+ids[i]+(s?'/'+s:'')}
function name(i){return i>=2&&i<=19?String(i-1).padStart(2,'0'):i>=21&&i<24?'ABC'[i-21]:''}
function outline(){
 let r='',h=tr(['上篇　理论与方法','下篇　病原体的分子进化','习题与附录'],['I　Theory and methods','II　Pathogen evolution','Exercises and appendices']);
 for(let i=2;i<book.length;i++){
 if([2,12,20].includes(i)) r+='<label>'+h[[2,12,20].indexOf(i)]+'</label>';
 r+='<a '+(i===index?'class="here" aria-current="page" ':'')+'href="'+link(i)+'"><b>'+name(i)+'</b>'+esc(book[i][0])+'</a>';
 }
 $('toc').innerHTML=r;
 let t=$('toc').querySelector('.here');if(t)$('toc').scrollTop=Math.max(0,t.offsetTop-330)
}
function sectionList(){
 sec=[...$('content').querySelectorAll('h1')];$('select').innerHTML='<option value="">'+tr('本章导航','In this chapter')+'</option>';
 sec.forEach((e,i)=>{if(e.id==='sample'){e.removeAttribute('id');e.insertAdjacentHTML('beforebegin','<div id="sample"></div>')}e.id='s'+(i+1);$('select').add(new Option(e.innerText.trim(),e.id))});
}
function search(){
 const q=$('find').value.trim().toLowerCase();if(!q){outline();return}
 if(!records.length)book.forEach(([t,h],i)=>{
 let a=document.createElement('div');a.innerHTML=h.replace(/<img[^>]+>/g,'');let n=0;
 records.push([i,'',t]);a.querySelectorAll('h1,h2,h3,h4,p,pre,td,summary').forEach(p=>{if(p.tagName==='H1')n++;records.push([i,n?'s'+n:'',p.textContent.trim()])})});
 let r='';let count=0;
 for(let [i,s,p] of records){let m=p.toLowerCase().indexOf(q);if(m<0)continue;
 if(++count<=70)r+='<a class="hit" href="'+link(i,s)+'"><b>'+esc(book[i][0])+'</b><br><small>'+esc(p.slice(Math.max(0,m-26),m))+'<mark>'+esc(p.slice(m,m+q.length))+'</mark>'+esc(p.slice(m+q.length,m+q.length+40))+'</small></a>'}
 $('toc').innerHTML='<label>'+count+tr(' 条匹配',' matches')+(count>70?tr(' · 显示前 70 条',' · showing first 70'):'')+'</label>'+r;
 $('toc').scrollTop=0;
}
function copybtn(pre,kind){
 const box=document.createElement('div'),bt=document.createElement('button');
 box.className='codebar';box.textContent=kind;bt.textContent=tr('复制代码','Copy code');box.append(bt);pre.before(box);
 bt.onclick=async()=>{
 let text=pre.textContent,ok=false;
 try{await navigator.clipboard.writeText(text);ok=true}catch(e){
 let a=document.createElement('textarea');a.value=text;a.style.cssText='position:fixed;top:0;left:0;opacity:0.01';document.body.append(a);a.focus();a.select();try{ok=document.execCommand('copy')}catch(e){}a.remove()}
 if(!ok){let r=document.createRange();r.selectNodeContents(pre);getSelection().removeAllRanges();getSelection().addRange(r)}
 bt.textContent=ok?tr('已复制','Copied'):tr('已选中，请复制','Selected · copy now');setTimeout(()=>bt.textContent=tr('复制代码','Copy code'),1800)}
}
function widgets(c){
 const j=tr('调节参数','Change the inputs'), dp=(x,d=4)=>x.toFixed(d), s=[
 [1,tr('遗传漂变与杂合度','Drift and heterozygosity'),[['N',10,500,100,5],[tr('代数','Generations'),0,700,100,1]],([n,t])=>['Hₜ / H₀ = '+dp((1-1/(2*n))**t), 'Hₜ / H₀ = (1 − 1/2N)ᵗ',x=>(1-1/(2*n))**(x*700),t/700,700,1]],
 [2,tr('JC69 距离校正','JC69 distance correction'),[['p',0,0.749,0.15,0.001]],([p])=>['d = '+dp(-0.75*Math.log1p(-4*p/3)),'d = −¾ ln(1 − 4p/3)'+tr('。当 p 趋近 0.75 时，距离估计对抽样误差非常敏感。',' . Near 0.75, sampling error has a large effect.'),x=>-0.75*Math.log1p(-4*x*0.749/3),p/0.749,0.749,5]],
 [5,tr('两个同期样本的共同祖先时间','Time to a common ancestor'),[[tr('距离 d','Distance d'),0,.1,.04,.001],[tr('年速率 r','Annual rate r'),.0001,.005,.002,.0001]],([d,r])=>['t = '+dp(d/(2*r),2)+tr(' 年',' years'),tr('同期采样且两支等速时，t = d/(2r)。','For contemporaneous tips at equal rates, t = d/(2r).'),x=>.1*x/(2*r),d/.1,.1,.05/r]],
 [8,tr('分裂的一致性','Shared splits'),[[tr('12 叶树的共享内部分裂数','Shared internal splits in two 12-tip trees'),0,9,6,1]],([k])=>['RF = '+2*(9-k)+'　nRF = '+dp(1-k/9),tr('两棵无根二叉树各有 9 个非平凡分裂，归一化分母为 18。','Each unrooted binary tree has nine internal splits. Divide by 18 to normalize.'),x=>1-x,k/9,9,1]],
 [12,tr('标准化比例','Standardization'),[[tr('第一层权重 w','Weight of stratum one'),0,1,.8,.01]],([w])=>[dp(100*(.1*w+.7*(1-w)),1)+'%',tr('两层比例固定在 10% 和 70%。仅改变权重，观察总体比例的变化。','Fix the two frequencies at 10% and 70%. Only the weights change.'),x=>.7-.6*x,w,1,1]],
 [18,tr('丰富度与均匀度','Richness and evenness'),[[tr('第一类的比例 p','Proportion p in the first category'),.1,.999,.1,.001]],([p])=>{let f=x=>-x*Math.log(x)-(1-x)*Math.log((1-x)/9);return['H = '+dp(f(p))+'　exp(H) = '+dp(Math.exp(f(p)),2),tr('其余 9 类等分剩余比例。10 类均匀分布时，熵达到最大值。','The remaining nine categories share the rest equally. Entropy peaks at equal frequencies.'),x=>f(.1+.899*x),(p-.1)/.899,.999,Math.log(10),.1]}]
 ].find(w=>w[0]===c);if(!s)return;
 const w=document.createElement('div');w.className='lab';w.id='lab';
 w.innerHTML='<h2>'+j+' · '+s[1]+'</h2>'+s[2].map(([t,min,max,v,step])=>'<label>'+t+' <b></b><input type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'"></label>').join('')+'<output aria-live="polite"></output><svg viewBox="0 0 436 158" aria-hidden="true"></svg><p></p>';
 function compute(){
 let v=[...w.querySelectorAll('input')].map(t=>{t.previousElementSibling.textContent=t.value;return +t.value});
 let [r,p,f,m,xmax,ymax,xmin=0]=s[3](v);w.querySelector('output').textContent=r;w.querySelector('p').textContent=p;
 let xy=x=>[52+356*x,129-115*f(x)/ymax], [mx,my]=xy(m), pts=Array.from({length:101},(_,i)=>xy(i/100).join(',')).join(' ');
 w.querySelector('svg').innerHTML='<path d="M52,13 V129 H408 M52,71H408" fill="none" stroke="currentColor" opacity=".35"/><polyline fill="none" stroke="var(--accent)" stroke-width="2.7" points="'+pts+'"/><path d="M'+mx+','+my+' V129" stroke="var(--rust)" stroke-dasharray="4 3"/><circle cx="'+mx+'" cy="'+my+'" r="5" fill="var(--rust)"/><g font-size="12" font-family="system-ui" fill="currentColor"><text x="46" y="19" text-anchor="end">'+Number(ymax.toPrecision(3))+'</text><text x="52" y="148">'+xmin+'</text><text x="407" y="148" text-anchor="end">'+xmax+'</text></g>'
 }
 w.oninput=compute;compute();let before=$('content').querySelector('h1');before?before.before(w):$('content').prepend(w)
}
function render(){
 const [l,k,part]=location.hash.slice(1).split('/');let last=lang;lang=l==='en'?'en':'zh';if(last!==lang)records=[];book=data[lang];
 index=Math.max(0,ids.indexOf(k));let c=index-1;
 document.documentElement.lang=tr('zh-CN','en');$('lang').textContent=tr('EN','中文');$('find').placeholder=tr('搜索全书、公式或代码','Search the book or code');$('book').innerHTML=tr('病原体分子流行病学：<br>基于演化生物学方法','Molecular Epidemiology of Pathogens:<br>An Evolutionary Biology Approach');
 $('part').textContent=index<2?tr('基础篇','FOUNDATIONS'):index<=19?tr('第 '+c+' 章','CHAPTER '+name(index)):name(index)?tr('附录 ','APPENDIX ')+name(index):tr('第一版','FIRST EDITION');
 $('chapter').textContent=book[index][0];$('content').innerHTML=book[index][1];document.title=book[index][0]+' · '+tr('病原体分子流行病学：基于演化生物学方法（第一版）','Molecular Epidemiology of Pathogens: An Evolutionary Biology Approach (First Edition)');
 $('find').value='';outline();sectionList();
 $('content').querySelectorAll('pre').forEach((pre,i)=>{pre.id='code'+i;let s=pre.textContent.trim();copybtn(pre,pre.classList.contains('sim')?tr('R · 独立示例','R · Standalone example'):s.startsWith('library(')?'R':s.startsWith('(')?'Newick':s.startsWith('lineages')?tr('伪代码','Pseudocode'):s.startsWith('#nexus')?'NEXUS':tr('命令行','Command line'))});
 widgets(c);
 let a=(href,t)=>'<a href="'+href+'">'+esc(t)+'</a>';let buttons='';
 if(index<2)buttons+=a(link(1-index),book[1-index][0])+a(link(2),tr('进入第 1 章','Chapter 1'));
 if($('lab'))buttons+=a(link(index,'lab'),tr('参数实验','Interactive plot'));
 if($('code0'))buttons+=a(link(index,'code0'),tr('代码','Code'));
 let ex=$('content').querySelector('.exercise');if(ex){ex.id='qa';buttons+=a(link(index,'qa'),tr('习题与解答','Exercises'))}
 if(index>1&&index<20)buttons+=a(link(index,'sample'),tr('R 示例','R example'));
 $('quick').innerHTML=buttons;
 $('pages').innerHTML=[index-1,index+1].map((i,j)=>i<0||i>=book.length?'<span></span>':'<a href="'+link(i)+'"><small>'+(j?tr('下一章 →','Next →'):tr('← 上一章','← Previous'))+'</small><b>'+esc(book[i][0])+'</b></a>').join('');
 $('credit').textContent='Xihao Cao · Gemini　/　'+tr('第一版','First Edition')+'　2026-12-07\n'+tr('预防兽医学院\n中国农业大学','College of Preventive Veterinary Medicine\nChina Agricultural University')+'\n'+tr('点击书名返回基础篇','Select the book title for Foundations');
 $('brand').href=link(0);$('lang').onclick=()=>{location.hash=link(index,'',tr('en','zh'))};
 $('content').querySelectorAll('img').forEach((im,i)=>{im.alt=book[index][0]+' · '+(i+1);im.onclick=()=>{$('zoom').src=im.src;$('view').showModal();$('view').scrollTo(0,0)}});
 document.body.classList.remove('open');save('location',link(index));
 let t=part&&/^(s\d+|lab|qa|sample|code\d+)$/.test(part)?$(part):null;
 requestAnimationFrame(()=>{if(t)t.scrollIntoView();else scrollTo(0,0);progress()})
}
function progress(){let m=document.documentElement.scrollHeight-innerHeight;$('bar').style.width=(m>0?Math.min(100,100*scrollY/m):100)+'%';let n=sec.filter(s=>s.getBoundingClientRect().top<115).length;$('select').selectedIndex=n}
$('select').onchange=e=>{let t=e.target.value;if(t)$(t).scrollIntoView();else scrollTo(0,0);history.replaceState(null,'',link(index,t))};
$('menu').onclick=()=>document.body.classList.add('open');$('shade').onclick=()=>document.body.classList.remove('open');
$('find').oninput=()=>{clearTimeout(timer);timer=setTimeout(search,140)};
$('plus').onclick=()=>resize(size+1);$('minus').onclick=()=>resize(size-1);$('mode').onclick=()=>theme(!document.documentElement.classList.contains('dark'));
$('close').onclick=$('zoom').onclick=()=>$('view').close();
document.addEventListener('click',e=>{let a=e.target.closest('a');if(a&&a.getAttribute('href')===location.hash){e.preventDefault();render()}});
window.addEventListener('scroll',progress,{passive:true});window.onhashchange=render;window.onkeydown=e=>{if(e.key==='Escape'){document.body.classList.remove('open')}};
if(!location.hash&&load('location'))history.replaceState(null,'',load('location'));render();
