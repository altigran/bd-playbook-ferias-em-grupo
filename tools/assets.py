CSS = r"""
:root{
  --req:#0d9488; --er:#2563eb; --eer:#7c3aed; --log:#ea580c; --fis:#16a34a; --rev:#d97706;
  --ink:#1f2937; --muted:#6b7280; --bg:#f4f6fb; --card:#ffffff; --line:#e5e7eb;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.62 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
#bar{position:fixed;top:0;left:0;height:4px;width:0;background:linear-gradient(90deg,var(--req),var(--er),var(--eer),var(--log),var(--fis));z-index:50}
header.hero{background:linear-gradient(135deg,#1e3a8a 0%,#7c3aed 55%,#ea580c 120%);color:#fff;padding:56px 24px 48px}
header.hero .in{max-width:1000px;margin:0 auto}
header.hero h1{font-size:2.4rem;line-height:1.15;margin:0 0 10px}
header.hero p{margin:4px 0;opacity:.95}
header.hero .meta{font-size:.95rem;opacity:.85}
.phases{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.phases span{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);padding:6px 12px;border-radius:999px;font-size:.9rem}
nav.top{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.96);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);overflow-x:auto;white-space:nowrap}
nav.top .in{max-width:1000px;margin:0 auto;padding:8px 16px;display:flex;gap:6px}
nav.top a{padding:5px 11px;border-radius:999px;text-decoration:none;color:var(--ink);font-size:.86rem;border:1px solid transparent}
nav.top a:hover{background:#eef2ff}
nav.top a.on{background:var(--ink);color:#fff}
main{max-width:1000px;margin:0 auto;padding:24px 16px 80px}
section.sec{background:var(--card);border-radius:16px;box-shadow:0 1px 2px rgba(0,0,0,.05),0 8px 24px rgba(31,41,55,.06);margin:28px 0;overflow:hidden;border-top:6px solid var(--c)}
section.sec>.head{padding:22px 28px 6px;display:flex;align-items:center;gap:14px}
section.sec>.head .n{flex:none;width:42px;height:42px;border-radius:12px;background:var(--c);color:#fff;font-weight:700;display:grid;place-items:center;font-size:1.15rem}
section.sec>.head h2{margin:0;font-size:1.55rem;line-height:1.2}
section.sec>.body{padding:6px 28px 26px}
.req{--c:var(--req)} .er{--c:var(--er)} .eer{--c:var(--eer)} .log{--c:var(--log)} .fis{--c:var(--fis)} .fim{--c:#475569}
h3{margin:30px 0 6px;font-size:1.22rem;color:var(--c)}
h3 .tag{font-size:.72rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;background:var(--c);color:#fff;border-radius:6px;padding:2px 8px;margin-right:8px;vertical-align:middle}
h4{margin:22px 0 4px;font-size:1.02rem;color:#7c2d12}
p{margin:.6em 0}
ul,ol{padding-left:1.25em;margin:.5em 0}
li{margin:.25em 0}
code{background:#f1f5f9;border:1px solid #e2e8f0;border-radius:5px;padding:1px 5px;font-size:.92em;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
a{color:#1d4ed8}
.rev{background:#fffbeb;border:1px solid #fcd34d;border-left:6px solid var(--rev);border-radius:10px;padding:12px 16px;margin:16px 0;font-size:.97rem}
.rev b.t{display:inline-block;background:var(--rev);color:#fff;border-radius:6px;padding:1px 8px;font-size:.78rem;letter-spacing:.04em;text-transform:uppercase;margin-bottom:6px}
.rev ul{margin:.3em 0 .1em}
.rev .links{margin-top:6px;font-size:.9rem}
.rev .links a{margin-right:12px}
details.tente{background:#f0fdf4;border:1px solid #86efac;border-left:6px solid #16a34a;border-radius:10px;padding:10px 16px;margin:16px 0}
details.tente>summary{cursor:pointer;font-weight:700;color:#166534;list-style:none}
details.tente>summary::before{content:"✏️ ";}
details.tente>summary::after{content:"  (clica para ver a resposta depois de tentar)";font-weight:400;color:#4d7c0f;font-size:.85rem}
details.tente[open]>summary::after{content:""}
details.tente .q{margin:8px 0;font-weight:600}
details.tente .a{border-top:1px dashed #86efac;margin-top:8px;padding-top:6px}
.note{border-radius:10px;padding:12px 16px;margin:16px 0;font-size:.97rem;border:1px solid}
.note b.t{display:block;margin-bottom:2px}
.note.lac{background:#fef2f2;border-color:#fca5a5}.note.lac b.t{color:#b91c1c}
.note.dir{background:#eff6ff;border-color:#93c5fd}.note.dir b.t{color:#1d4ed8}
.note.se{background:#f5f3ff;border-color:#c4b5fd}.note.se b.t{color:#6d28d9}
.note.inf{background:#f8fafc;border-color:#cbd5e1}.note.inf b.t{color:#334155}
figure{margin:18px 0;text-align:center}
figure .fig{display:block;border:1px solid var(--line);border-radius:12px;background:#fff;padding:10px;cursor:zoom-in;overflow:hidden}
figure svg{max-width:100%;height:auto;display:block;margin:0 auto}
figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}
#lb{position:fixed;inset:0;background:rgba(15,23,42,.88);z-index:100;display:none;overflow:auto;padding:30px}
#lb.on{display:block}
#lb .box{background:#fff;border-radius:12px;padding:16px;width:max-content;max-width:none;margin:0 auto}
#lb svg{width:auto;height:auto;max-width:none}
#lb .x{position:fixed;top:12px;right:18px;color:#fff;font-size:2rem;cursor:pointer}
.tbl{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:.93rem}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:#f1f5f9}
tr.hl td{background:#fff7ed}
.rels{display:flex;flex-wrap:wrap;gap:12px;margin:12px 0}
.rb{border:1px solid #fdba74;border-radius:8px;background:#fff7ed;min-width:240px;flex:1 1 280px;overflow:hidden;font-size:.9rem}
.rb .nm{background:#ea580c;color:#fff;font-weight:700;padding:4px 10px;letter-spacing:.02em}
.rb .cols{padding:6px 10px;display:flex;flex-wrap:wrap;gap:4px 10px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.86rem}
.rb .pk{text-decoration:underline;text-decoration-thickness:2px;font-weight:700}
.rb .fk{color:#9a3412;font-style:italic}
.rb .fk small{font-style:normal;color:#9a3412}
.rb .nw{background:#dcfce7;border-radius:4px;padding:0 3px}
.alg{font-family:"Cambria Math","STIX Two Math",Georgia,serif;font-size:1.02rem;background:#f8fafc;border:1px solid var(--line);border-radius:8px;padding:6px 12px;margin:6px 0}
.alg .bad{color:#b91c1c}
pre{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:14px 16px;overflow-x:auto;font-size:.84rem;line-height:1.5;position:relative;margin:12px 0}
pre code{background:none;border:0;padding:0;color:inherit;font-size:inherit}
pre .cp{position:absolute;top:8px;right:8px;background:#334155;color:#e2e8f0;border:0;border-radius:6px;padding:3px 9px;font-size:.75rem;cursor:pointer}
pre .cp:hover{background:#475569}
details.fold{border:1px solid var(--line);border-radius:10px;padding:8px 14px;margin:14px 0;background:#fafafa}
details.fold>summary{cursor:pointer;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:760px){.two{grid-template-columns:1fr} header.hero h1{font-size:1.8rem} body{font-size:16px}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.chip{border-radius:999px;padding:3px 12px;font-size:.84rem;color:#fff;font-weight:600}
.k-req{background:var(--req)}.k-er{background:var(--er)}.k-eer{background:var(--eer)}.k-log{background:var(--log)}.k-fis{background:var(--fis)}.k-rev{background:var(--rev)}
footer{max-width:1000px;margin:0 auto;padding:10px 16px 60px;color:var(--muted);font-size:.9rem}
"""

JS = r"""
(function(){
  var bar=document.getElementById('bar');
  function prog(){var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight);bar.style.width=(p*100)+'%';}
  window.addEventListener('scroll',prog,{passive:true});prog();
  var links=[].slice.call(document.querySelectorAll('nav.top a'));
  var secs=links.map(function(a){return document.querySelector(a.getAttribute('href'));});
  function spy(){var y=window.scrollY+120,cur=0;secs.forEach(function(s,i){if(s&&s.offsetTop<=y)cur=i;});links.forEach(function(a,i){a.classList.toggle('on',i===cur);});}
  window.addEventListener('scroll',spy,{passive:true});spy();
  var lb=document.getElementById('lb'),box=lb.querySelector('.box');
  document.querySelectorAll('figure .fig').forEach(function(f){f.addEventListener('click',function(){
    var s=f.querySelector('svg').cloneNode(true);
    var vb=s.getAttribute('viewBox').split(' ');
    s.removeAttribute('style');s.setAttribute('width',Math.round(parseFloat(vb[2])*1.0));s.setAttribute('height',Math.round(parseFloat(vb[3])*1.0));
    box.innerHTML='';box.appendChild(s);lb.classList.add('on');});});
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.className==='x'){lb.classList.remove('on');}});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('on');});
  document.querySelectorAll('pre').forEach(function(p){
    var b=document.createElement('button');b.className='cp';b.textContent='copiar';
    b.onclick=function(){navigator.clipboard.writeText(p.querySelector('code').innerText).then(function(){b.textContent='copiado';setTimeout(function(){b.textContent='copiar'},1400);});};
    p.appendChild(b);});
})();
"""
