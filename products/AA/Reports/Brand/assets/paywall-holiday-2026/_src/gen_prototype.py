#!/usr/bin/env python3
"""Bản tương tác (English only) của paywall AA: dọc + ngang đặt cạnh nhau, cùng tỉ lệ.
Chọn Normal / offer, bấm nút để mở cửa sổ mua App Store, bấm vân tay để mô phỏng thanh toán xong.

Chạy: python gen_prototype.py <xmas|bf|cm> <đường_dẫn_file_html_ra> [doc]
Dùng lại hình cảnh + CSS từ gen_paywall_holiday.py (cùng thư mục). Phông lấy từ Google Fonts (cần mạng khi mở file).
"""
import base64
import importlib.util
import json
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gph", here / "gen_paywall_holiday.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

theme = sys.argv[1]
out = pathlib.Path(sys.argv[2])
T = g.THEMES[theme]

ICON = g._root / "products" / "AA" / "product-info" / "brand-pack-extracted" / "icon-256.jpg"
icon_uri = "data:image/jpeg;base64," + base64.b64encode(ICON.read_bytes()).decode()


def uniq(svg, suf):
    """Đặt id duy nhất cho từng màn hình để hai màn hình không dẫm id của nhau."""
    for i in set(re.findall(r'id="([A-Za-z0-9_]+)"', svg)):
        svg = svg.replace(f'id="{i}"', f'id="{i}{suf}"').replace(f"url(#{i})", f"url(#{i}{suf})")
    return svg


FP = ('<svg viewBox="0 0 48 48" width="58" height="58" fill="none" stroke="#E8559F" stroke-width="2.3" stroke-linecap="round" data-fp>'
      '<path d="M8 21C8 12.5 15 7 24 7s16 5.5 16 14"/><path d="M13 22c0-6.5 4.5-10 11-10s11 3.5 11 10v5"/>'
      '<path d="M18 41c-2-4-2-8-2-12 0-4.5 3-8 8-8s8 3.5 8 8c0 5-1 9-3 13"/><path d="M24 26c0 5-1 10-3 15"/>'
      '<path d="M29 30c0 4-1 8-2 11"/><path d="M19 32c0 3 0 6-1 9"/><path d="M8 28c0 5 .5 9 2 13"/></svg>')
OK = ('<svg viewBox="0 0 48 48" width="58" height="58" data-ok><circle cx="24" cy="24" r="21" fill="#34C759"/>'
      '<path d="M14 25l7 7 13-14" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CLOSE_X = '<svg width="18" height="18" viewBox="0 0 18 18" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 3l12 12M15 3L3 15"/></svg>'

OVERLAY = f'''<div class="scrim" data-scrim></div>
<div class="asheet" role="dialog" aria-modal="true" aria-label="App Store" aria-hidden="true">
  <div class="ah"><span>App Store</span><button class="ax" type="button" aria-label="Close" data-close>{CLOSE_X}</button></div>
  <div class="acard" data-card></div>
  <div class="abio">
    <button class="fp" type="button" data-pay aria-label="Touch ID"><span data-fpwrap>{FP}</span></button>
    <div class="bio-t" data-biot>Subscribe with Touch ID</div>
    <button class="pw" type="button" data-pw>Enter Password</button>
  </div>
</div>
<div class="toast" data-toast></div>'''


def screen(o):
    body = uniq(g.cx_body(theme, o, "year"), theme + o)
    return f'<div class="screen {T["scope"]} {o} go" data-o="{o}">{body}{OVERLAY}</div>'


PAGE_CSS = r"""
:root{
  --bg:#F3F0F5; --surface:#FFFFFF; --fg:#2E2A36; --muted:#6A6574; --line:#E1DCE6;
  --accent:#C62F3A;
  --font-display:'Petrona',Georgia,'Times New Roman',serif;
  --font-body:'Manrope',system-ui,-apple-system,'Segoe UI',sans-serif;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){--bg:#141018;--surface:#1E1827;--fg:#F2EFF3;--muted:#B9B3C6;--line:#33293F;--accent:#F08A8F;color-scheme:dark}
}
:root[data-theme="dark"]{--bg:#141018;--surface:#1E1827;--fg:#F2EFF3;--muted:#B9B3C6;--line:#33293F;--accent:#F08A8F;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--fg);font:400 16px/1.55 var(--font-body);-webkit-font-smoothing:antialiased}
.wrap{max-width:1760px;margin-inline:auto;padding-block:36px 64px;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.head{max-width:1100px}
.eyebrow{font:700 12px/1 var(--font-body);letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.pageh{font-family:var(--font-display);font-weight:800;font-size:clamp(1.9rem,4.6vw,2.9rem);line-height:1.1;letter-spacing:-.015em;margin:10px 0 8px;text-wrap:balance}
.lede{color:var(--muted);max-width:64ch}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;margin:20px 0 26px}
.reset{font:700 13.5px var(--font-body);border:1px solid var(--line);background:var(--surface);color:var(--fg);padding:8px 18px;border-radius:999px;cursor:pointer}
.reset:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.tip{font-size:14px;color:var(--muted)}
.tip b{color:var(--fg)}
.stage{width:100%}
.pair{display:flex;flex-direction:column;align-items:center;gap:40px}
.pair.row{flex-direction:row;justify-content:center;align-items:flex-start;gap:36px}
.devunit{margin:0;display:grid;gap:12px;justify-items:center;max-width:100%}
.devunit figcaption{font-size:13.5px;font-weight:700;color:var(--muted)}
.devunit figcaption b{color:var(--fg)}
.dev{background:#18181c;border-radius:42px;padding:14px;box-shadow:0 30px 70px rgba(20,10,30,.35),inset 0 0 0 2px #36363e;max-width:100%}
.dbox{position:relative;overflow:hidden;border-radius:28px;background:#000}
.note{font-size:13px;color:var(--muted);max-width:90ch;margin:26px auto 0;text-align:center}

/* ---- màn hình paywall (tỉ lệ thật, thu phóng bằng transform) ---- */
.screen{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden;line-height:normal;font-family:'Manrope',sans-serif;color:var(--ink);background:var(--bg)}
.screen.P{width:834px;height:1210px}
.screen.L{width:1210px;height:834px}
.screen *{box-sizing:border-box;margin:0;padding:0}
.screen svg{display:block}
.screen .btn-round,.screen .btn-restore{cursor:default}
"""

OVERRIDE_CSS = r"""
/* ---- tương tác + hiệu ứng lấp lánh (nền khung chọn đã nằm trong CSS theme) ---- */
.screen .cta{cursor:pointer;transition:transform .12s}
.screen .cta:active{transform:scale(.985)}
.screen .cta::after{content:"";position:absolute;top:-10%;bottom:-10%;width:70px;left:-120px;background:linear-gradient(100deg,transparent,rgba(255,255,255,.6),transparent);transform:skewX(-20deg);animation:sweep 3.8s ease-in-out infinite;pointer-events:none}
@keyframes sweep{0%,55%{left:-120px}100%{left:115%}}
.screen .cta .spk{animation:twinkle 2.1s ease-in-out infinite;animation-delay:var(--d)}
.screen .cta:focus-visible,.screen .plan:focus-visible{outline:3px solid rgba(120,200,140,.75);outline-offset:6px}
.screen .plan{cursor:pointer;transition:border-color .2s,background .2s,transform .2s}
.screen .plan:not(.sel):hover{transform:translateY(-1px);filter:brightness(1.06)}
.screen .plan.sel{animation:ring 2.6s ease-in-out infinite}
.screen.bf .plan.sel,.screen.cm .plan.sel{animation:glowp 2.6s ease-in-out infinite}
@keyframes glowp{0%,100%{box-shadow:0 0 34px rgba(224,40,154,.34),0 16px 36px rgba(8,3,20,.55)}50%{box-shadow:0 0 58px rgba(224,40,154,.62),0 16px 36px rgba(8,3,20,.55)}}
@keyframes ring{0%,100%{box-shadow:0 0 0 4px var(--ring-in),0 0 0 8px var(--ring-c1),0 18px 40px var(--glow1)}
  50%{box-shadow:0 0 0 4px var(--ring-in),0 0 0 11px var(--ring-c2),0 20px 48px var(--glow2)}}
.screen .plan.sel .chk{animation:pop .4s cubic-bezier(.2,1.4,.4,1)}
@keyframes pop{0%{transform:scale(.2)}100%{transform:scale(1)}}
.screen .plan .spk{opacity:0}
.screen .plan.sel .spk{animation:twinkle 2.4s ease-in-out infinite;animation-delay:var(--d)}
.screen .plan .spk.gs{display:block;opacity:0;animation:twinkle 1.9s ease-in-out infinite;animation-delay:var(--d)}
.screen .bst{position:absolute;pointer-events:none;transform:translate(-50%,-50%);z-index:6;left:50%;top:50%}
@keyframes twinkle{0%,100%{transform:translate(-50%,-50%) scale(.3) rotate(0deg);opacity:.1}50%{transform:translate(-50%,-50%) scale(1) rotate(45deg);opacity:1}}

/* số $2 kim loại + mũ Santa (Giáng sinh) */
.screen .plan.y .pr .big{animation:sheen 3.6s ease-in-out infinite}
@keyframes sheen{0%{background-position:0 0,0 0,0 0,135% 0,0 0}60%,100%{background-position:0 0,0 0,0 0,-35% 0,0 0}}
.screen .plan.y .pr .hat{animation:sway 3s ease-in-out infinite}
@keyframes sway{0%,100%{transform:rotate(11deg)}50%{transform:rotate(17deg)}}

/* Black Friday: cọ quét qua và hiện dòng 2 của tiêu đề */
.screen.go .h1 .rv{animation:rvl 1.7s cubic-bezier(.45,.05,.2,1) both}
@keyframes rvl{from{clip-path:inset(-40% 100% -40% -6%)}to{clip-path:inset(-40% -10% -40% -6%)}}
.screen.go .h1 .bfbrush{animation:bsw 1.7s cubic-bezier(.45,.05,.2,1) both}
@keyframes bsw{from{left:0%}to{left:100%}}

/* lấp lánh trong ảnh cảnh */
.screen svg .tw{transform-box:fill-box;transform-origin:center;animation:twk 2.8s ease-in-out infinite}
@keyframes twk{0%,100%{transform:scale(.5) rotate(0deg);opacity:.3}50%{transform:scale(1.2) rotate(30deg);opacity:1}}
.screen svg .gl{animation:gl 2.6s ease-in-out infinite}
@keyframes gl{0%,100%{opacity:.14}50%{opacity:.55}}
.screen svg .fl{transform-box:fill-box;transform-origin:50% 100%;animation:fl 1.4s ease-in-out infinite alternate}
@keyframes fl{from{transform:scale(.97,.93)}to{transform:scale(1.03,1.07)}}
.screen svg .bp{animation:wig 3.4s ease-in-out infinite;transform-origin:0 0}
@keyframes wig{0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}}
.screen svg .st{transform-box:fill-box;animation:steam 3.2s ease-in-out infinite}
@keyframes steam{0%{transform:translateY(6px);opacity:.25}50%{transform:translateY(-2px);opacity:.6}100%{transform:translateY(-12px);opacity:0}}

/* ---- cửa sổ mua trên App Store ---- */
.screen .scrim{position:absolute;inset:0;z-index:30;background:rgba(0,0,0,.42);opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s}
.screen .asheet{position:absolute;z-index:31;left:50%;top:50%;width:452px;transform:translate(-50%,-47%) scale(.97);opacity:0;visibility:hidden;
  transition:opacity .25s,transform .25s,visibility .25s;background:rgba(237,237,241,.95);backdrop-filter:blur(30px);border-radius:38px;padding:20px 18px 26px;
  box-shadow:0 36px 90px rgba(0,0,0,.4);color:#111;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Text','Helvetica Neue',Arial,sans-serif}
.screen.open .scrim,.screen.open .asheet{opacity:1;visibility:visible}
.screen.open .asheet{transform:translate(-50%,-50%) scale(1)}
.asheet .ah{display:flex;justify-content:space-between;align-items:center;padding:2px 4px 14px 10px}
.asheet .ah span{font-size:22px;font-weight:600;letter-spacing:-.01em}
.asheet .ax{width:40px;height:40px;border-radius:50%;border:0;background:rgba(0,0,0,.07);color:#111;display:grid;place-items:center;cursor:pointer}
.asheet .acard{background:#fff;border-radius:28px;padding:0 20px}
.asheet .r1{display:flex;gap:14px;align-items:center;padding:18px 0}
.asheet .aicon{width:58px;height:58px;border-radius:14px;flex:none;object-fit:cover;box-shadow:0 0 0 .5px rgba(0,0,0,.15)}
.asheet .t1{font-size:17.5px;font-weight:500;line-height:1.25}
.asheet .t2,.asheet .t3{font-size:14.5px;color:#7A7A80;line-height:1.35}
.asheet .rule{height:1px;background:#E6E6EA}
.asheet .rp{padding:16px 0 14px;display:grid;gap:14px}
.asheet .rp b{display:block;font-size:22px;font-weight:600;letter-spacing:-.01em;line-height:1.2}
.asheet .rp span{display:block;font-size:14.5px;color:#7A7A80;margin-top:2px}
.asheet .rn{padding:15px 0;font-size:15.5px;line-height:1.5}
.asheet .ra{padding:15px 0 17px;font-size:15px;color:#8A8A8E}
.asheet .abio{display:grid;justify-items:center;padding-top:18px;gap:8px}
.asheet .fp{border:0;background:transparent;cursor:pointer;display:grid;place-items:center;padding:4px;border-radius:50%}
.asheet .fp:focus-visible,.asheet .pw:focus-visible,.asheet .ax:focus-visible{outline:3px solid rgba(10,122,255,.6);outline-offset:2px}
.asheet .bio-t{font-size:18px;font-weight:500}
.asheet .pw{border:0;background:transparent;color:#0A7AFF;font:500 21px -apple-system,BlinkMacSystemFont,'SF Pro Text','Helvetica Neue',Arial,sans-serif;cursor:pointer;margin-top:10px;padding:6px 12px}
.asheet.busy .fp svg[data-fp]{animation:pulse .5s ease-in-out infinite alternate}
@keyframes pulse{from{opacity:.4}to{opacity:1}}
.screen .toast{position:absolute;z-index:40;left:50%;bottom:44px;transform:translate(-50%,16px);background:rgba(28,28,30,.94);color:#fff;font:600 17px 'Manrope',sans-serif;padding:14px 24px;border-radius:999px;opacity:0;visibility:hidden;transition:opacity .25s,transform .25s,visibility .25s;white-space:nowrap}
.screen .toast.show{opacity:1;visibility:visible;transform:translate(-50%,0)}
@media (prefers-reduced-motion: reduce){
  .screen *,.screen *::after{animation:none!important;transition:none!important}
  .screen .plan.sel .spk,.screen .plan .spk.gs,.screen .cta .spk{opacity:1;transform:translate(-50%,-50%) scale(.8)}
}
"""

JS = r"""
(function(){
  var CFG=__CFG__;
  var K={title:{year:'Artasy Yearly Subscription',month:'Artasy Monthly Subscription'},
    sub:'Artasy – Cozy Coloring Book', fam:'Family subscription', p1s:'1-year offer', p2:'$55.99/year', pm:'$12.99/month',
    note:'You can cancel anytime in Settings › Apple Account, but you need to do so at least one day before renewal. The subscription renews automatically until canceled.',
    acct:'Account: you@example.com', touch:'Subscribe with Touch ID', done:'Done', toast:'Simulation: subscribed'};
  var STAR='__STAR__', ICON='__ICON__';
  var st={plan:'year'}, busy={};
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var screens={}; document.querySelectorAll('.screen').forEach(function(s){screens[s.getAttribute('data-o')]=s;});
  var units={}; document.querySelectorAll('.devunit').forEach(function(u){units[u.getAttribute('data-o')]=u;});
  var pair=document.getElementById('pair'), stage=document.getElementById('stage');

  function renew(){var d=new Date();d.setFullYear(d.getFullYear()+1);
    return ('0'+(d.getMonth()+1)).slice(-2)+'/'+('0'+d.getDate()).slice(-2)+'/'+d.getFullYear();}
  function card(){
    var y=st.plan==='year';
    var prices=y?'<div><b>'+CFG.p1+'</b><span>'+K.p1s+'</span></div><div><b>'+K.p2+'</b><span>Starting '+renew()+'</span></div>':'<div><b>'+K.pm+'</b></div>';
    return '<div class="r1"><img class="aicon" alt="" src="'+ICON+'"><div><div class="t1">'+K.title[st.plan]+'</div><div class="t2">'+K.sub+'</div><div class="t3">'+K.fam+'</div></div></div>'
      +'<div class="rule"></div><div class="rp">'+prices+'</div><div class="rule"></div><div class="rn">'+K.note+'</div><div class="rule"></div><div class="ra">'+K.acct+'</div>';}
  function render(){
    var p=CFG.plans[st.plan];
    Object.keys(screens).forEach(function(k){var s=screens[k];
      s.querySelectorAll('.plan').forEach(function(el){var on=el.getAttribute('data-plan')===st.plan;el.classList.toggle('sel',on);el.setAttribute('aria-checked',on?'true':'false');});
      s.querySelector('[data-ct]').textContent=p.cta; s.querySelector('[data-ci]').style.display=p.gift?'':'none';
      s.querySelector('[data-terms]').textContent=p.terms;
      s.querySelector('[data-card]').innerHTML=card();
    });
  }
  function fit(){
    var W=stage.clientWidth, bez=28, row=W>=1180;
    pair.classList.toggle('row',row);
    var kp,kl;
    if(row){kp=kl=Math.max(.25,(W-2*bez-36)/(834+1210));}
    else{kp=Math.max(.25,(Math.min(W,620)-bez)/834);kl=Math.max(.25,(Math.min(W,1000)-bez)/1210);}
    [['P',kp,834,1210],['L',kl,1210,834]].forEach(function(a){
      var u=units[a[0]], box=u.querySelector('.dbox'), s=screens[a[0]];
      box.style.width=a[2]*a[1]+'px'; box.style.height=a[3]*a[1]+'px'; s.style.transform='scale('+a[1]+')';
    });
  }
  function burst(host){
    if(reduce)return;
    var cols=CFG.burst;
    for(var i=0;i<14;i++){(function(i){
      var s=document.createElement('span'); s.className='bst'; s.innerHTML=STAR; s.style.color=cols[i%cols.length];
      var sz=11+Math.random()*13; s.style.width=s.style.height=sz+'px';
      s.style.left=(30+Math.random()*40)+'%'; host.appendChild(s);
      var a=Math.random()*Math.PI*2, d=70+Math.random()*90;
      var an=s.animate([{transform:'translate(-50%,-50%) scale(.2) rotate(0deg)',opacity:1},
        {transform:'translate(calc(-50% + '+Math.cos(a)*d+'px), calc(-50% + '+Math.sin(a)*d+'px)) scale(1.1) rotate(120deg)',opacity:0}],
        {duration:650+Math.random()*350,easing:'cubic-bezier(.15,.7,.3,1)'});
      an.onfinish=function(){s.remove();};
    })(i);}
  }
  function choose(plan){
    var changed=plan!==st.plan; st.plan=plan; render();
    if(changed)Object.keys(screens).forEach(function(k){var el=screens[k].querySelector('.plan.sel');if(el)burst(el);});
  }
  function sheet(k,open){
    var s=screens[k]; s.classList.toggle('open',open);
    s.querySelector('.asheet').setAttribute('aria-hidden',open?'false':'true');
    if(open){busy[k]=false;resetBio(s);setTimeout(function(){try{s.querySelector('[data-pay]').focus({preventScroll:true});}catch(e){}},50);}
  }
  function resetBio(s){s.querySelector('.asheet').classList.remove('busy');
    s.querySelector('[data-fpwrap]').innerHTML=document.getElementById('tpl-fp').innerHTML; s.querySelector('[data-biot]').textContent=K.touch;}
  function pay(k){
    if(busy[k])return; busy[k]=true; var s=screens[k], a=s.querySelector('.asheet'); a.classList.add('busy');
    setTimeout(function(){a.classList.remove('busy');s.querySelector('[data-fpwrap]').innerHTML=document.getElementById('tpl-ok').innerHTML;
      s.querySelector('[data-biot]').textContent=K.done;
      setTimeout(function(){sheet(k,false);var tt=s.querySelector('[data-toast]');tt.textContent=K.toast;tt.classList.add('show');
        setTimeout(function(){tt.classList.remove('show');},2600);},850);},650);
  }
  Object.keys(screens).forEach(function(k){var s=screens[k];
    s.querySelectorAll('svg .tw,svg .gl,svg .fl,svg .bp,svg .st').forEach(function(el){el.style.animationDelay=(-Math.random()*3).toFixed(2)+'s';});
    s.querySelectorAll('.plan').forEach(function(el){
      el.addEventListener('click',function(){choose(el.getAttribute('data-plan'));});
      el.addEventListener('keydown',function(e){
        if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(el.getAttribute('data-plan'));}
        if(e.key==='ArrowUp'||e.key==='ArrowDown'){e.preventDefault();choose(st.plan==='year'?'month':'year');var n=s.querySelector('.plan.sel');if(n)n.focus();}
      });});
    s.querySelector('[data-cta]').addEventListener('click',function(){sheet(k,true);});
    s.querySelector('[data-close]').addEventListener('click',function(){sheet(k,false);});
    s.querySelector('[data-pay]').addEventListener('click',function(){pay(k);});
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape')Object.keys(screens).forEach(function(k){sheet(k,false);});});
  document.getElementById('reset').addEventListener('click',function(){Object.keys(screens).forEach(function(k){sheet(k,false);});st.plan='year';render();replay();});
  function replay(){Object.keys(screens).forEach(function(k){var s=screens[k];s.classList.remove('go');void s.offsetWidth;s.classList.add('go');});}
  var rp=document.getElementById('replay'); if(rp)rp.addEventListener('click',replay);
  window.addEventListener('resize',fit);
  if(window.ResizeObserver){new ResizeObserver(fit).observe(stage);}
  render(); fit();
})();
"""

COPY = {
    "xmas": dict(title="Christmas Paywall Prototype", eyebrow="Artasy · Interactive mockup · Christmas", h1="Christmas paywall, tap to try",
                 lede="Pick Normal or the Christmas offer, then tap the button to open the App Store purchase sheet. Portrait and landscape sit side by side at the same scale, and choosing a plan on one updates the other.",
                 note="Interface simulation, not a real transaction. Prices and the renewal date (today plus one year) follow the Christmas offer: $23.99 for the first year, then $55.99/year. The App Store sheet follows the screenshot of the current app; the account shown is a placeholder.",
                 p1="$23.99/year", burst=["#E9B949", "#C62F3A", "#2F7A55", "#F6DB92", "#FFFFFF"]),
    "bf": dict(title="Black Friday Paywall Prototype", eyebrow="Artasy · Interactive mockup · Black Friday", h1="Black Friday paywall, tap to try",
               lede="Pick Normal or the Black Friday offer, then tap the button to open the App Store purchase sheet. Portrait and landscape sit side by side at the same scale, and choosing a plan on one updates the other.",
               note="Interface simulation, not a real transaction. Prices and the renewal date (today plus one year) follow the Black Friday offer: $16.99 for the first year, then $55.99/year. The countdown is a static sample. The App Store sheet follows the screenshot of the current app; the account shown is a placeholder.",
               p1="$16.99/year", burst=["#F084A4", "#F3B243", "#95E7B0", "#8AD3E5", "#C9B6FF", "#FFFFFF"]),
    "cm": dict(title="Cyber Monday Paywall Prototype", eyebrow="Artasy · Interactive mockup · Cyber Monday", h1="Cyber Monday paywall, tap to try",
               lede="Pick Normal or the Cyber Monday offer, then tap the button to open the App Store purchase sheet. Portrait and landscape sit side by side at the same scale, and choosing a plan on one updates the other.",
               note="Interface simulation, not a real transaction. Prices and the renewal date (today plus one year) follow the Cyber Monday offer: $16.99 for the first year, then $55.99/year (same numbers as Black Friday, to be confirmed). The countdown is a static sample. The App Store sheet follows the screenshot of the current app; the account shown is a placeholder.",
               p1="$16.99/year", burst=["#8AD3E5", "#9FE7D0", "#C9B6FF", "#FFF1C9", "#FFFFFF"]),
}[theme]

CFG = dict(p1=COPY["p1"], burst=COPY["burst"],
           plans={"year": dict(cta=T["cta_year"], gift=bool(T["cta_icon"]), terms=T["terms_year"]),
                  "month": dict(cta=g.MONTH["cta"], gift=False, terms=g.MONTH["terms"])})


def devunit(o, label, dims):
    return (f'<figure class="devunit" data-o="{o}"><figcaption><b>{label}</b> · {dims}</figcaption>'
            f'<div class="dev"><div class="dbox">{screen(o)}</div></div></figure>')


REPLAY = '<button class="reset" id="replay" type="button">Replay headline brush</button>' if theme in ("bf", "cm") else ""

HTML = f'''<title>{COPY["title"]}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@400;500;600;700;800&family=Petrona:wght@500;600;700;800&display=swap">
<style>
/* Layout: tiêu đề và nút Reset ở trên; hai iPad (dọc, ngang) đặt cạnh nhau cùng tỉ lệ để so sánh, xếp dọc khi màn hình hẹp. Màn paywall dựng bằng HTML thật ở khổ 834×1210 / 1210×834, thu phóng bằng transform. */
{PAGE_CSS}
{g.CSS_THEME[theme]}
{OVERRIDE_CSS}
</style>

<div class="wrap">
  <div class="head">
    <p class="eyebrow">{COPY["eyebrow"]}</p>
    <h1 class="pageh">{COPY["h1"]}</h1>
    <p class="lede">{COPY["lede"]}</p>
  </div>
  <div class="bar">
    <button class="reset" id="reset" type="button">Reset</button>{REPLAY}
    <span class="tip"><b>Try:</b> tap a plan → tap the button → tap the fingerprint to finish the payment.</span>
  </div>
  <div class="stage" id="stage">
    <div class="pair" id="pair">
      {devunit("P", "iPad portrait", "834 × 1210 pt")}
      {devunit("L", "iPad landscape", "1210 × 834 pt")}
    </div>
    <p class="note">{COPY["note"]}</p>
  </div>
</div>
<template id="tpl-fp">{FP}</template>
<template id="tpl-ok">{OK}</template>
<script>
{JS.replace("__ICON__", icon_uri).replace("__STAR__", g.STAR.replace("'", "&#39;")).replace("__CFG__", json.dumps(CFG, ensure_ascii=False))}
</script>
'''

if len(sys.argv) > 3 and sys.argv[3] == "doc":
    # Trang riêng nằm trong cùng artifact: cần đủ doctype/head và nút quay lại
    head, body = HTML.split("</style>", 1)
    back = ('<div class="wrap" style="padding-block:16px 0"><button class="reset" id="back" type="button">← Back to the mockups</button></div>'
            "<script>document.getElementById('back').addEventListener('click',function(){if(history.length>1){history.back();}else{location.href='../index.html';}});</script>")
    HTML = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            + head + "</style><style>html,body{margin:0}</style></head><body>" + back + body + "</body></html>")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(HTML, encoding="utf-8")
print("ghi", out, f"{len(HTML) / 1024:.0f} KB")
