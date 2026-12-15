import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt, (old[:80], s.count(old)); s=s.replace(old,new)

# 1) CSS for the dock and the town HUD
rep(".frame.battlemode canvas#cv,.frame.town canvas#cv{object-position:50% 62%}",
""".frame.battlemode canvas#cv,.frame.town canvas#cv{object-position:50% 62%}
/* Town dock (Nov 2, Martin's option B): Hero, Bag, [Battle Map medallion], Inn, Settings. The scene gets the freed height. */
.frame.town .cmd{padding:0;gap:0}
.dock{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:end;padding:2.2cqw 1cqw max(4.2cqw, env(safe-area-inset-bottom,0px));position:relative;border-top:1.5px solid var(--leaf-dim);box-shadow:0 -10px 24px rgba(0,0,0,.45)}
.dkb{appearance:none;border:0;background:none;padding:0;margin:0;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:1.4cqw;min-height:max(62px,18cqw);color:var(--cream);position:relative;-webkit-tap-highlight-color:transparent}
.dkb .di{width:max(38px,11cqw);height:max(38px,11cqw);object-fit:contain;image-rendering:pixelated;filter:drop-shadow(0 2px 0 rgba(0,0,0,.55))}
.dkb svg.di{color:#cdbf9c;padding:12%;box-sizing:border-box}
.dkb .l{font:max(14px,4cqw)/1 var(--display);white-space:nowrap;text-shadow:0 1px 0 #000}
.dkb:active{scale:.93}
.dkb:focus-visible{outline:2px solid var(--cream);outline-offset:2px;border-radius:8px}
.dkb .bdg{position:absolute;top:-.4cqw;left:calc(50% + max(10px,3cqw));min-width:max(19px,5.2cqw);height:max(19px,5.2cqw);box-sizing:border-box;padding:0 .35em;border-radius:999px;display:grid;place-items:center;
  background:radial-gradient(circle at 40% 35%,#ffb072,#c25a32 60%,#7a2e14);border:2px solid var(--ink);box-shadow:0 0 8px rgba(255,140,70,.7);font:800 max(10.5px,2.9cqw)/1 var(--sans);color:#fff3d6}
.dkb.map{margin-top:-14cqw;min-height:0;gap:1cqw}
.dkb.map .med{width:max(82px,23.5cqw);aspect-ratio:1;display:grid;place-items:center;border-radius:50%;background:var(--dock-medal, var(--ui-round)) center/100% 100% no-repeat;image-rendering:pixelated;
  filter:drop-shadow(0 0 10px rgba(224,138,78,.55)) drop-shadow(0 5px 0 rgba(0,0,0,.6));animation:medglow 2.4s ease-in-out infinite}
.dkb.map .mi{width:78%;aspect-ratio:1;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 40% 35%,#c9703f,#7a3419 70%)}
.frame.hasmedal .dkb.map .mi{background:none}
.dkb.map .mi img{width:56%;image-rendering:pixelated}
.dkb.map .l{font-size:max(15px,4.3cqw);color:#f3c79a}
@keyframes medglow{0%,100%{filter:drop-shadow(0 0 6px rgba(224,138,78,.35)) drop-shadow(0 5px 0 rgba(0,0,0,.6))}50%{filter:drop-shadow(0 0 14px rgba(240,150,80,.75)) drop-shadow(0 5px 0 rgba(0,0,0,.6))}}
@media (prefers-reduced-motion: reduce){.dkb.map .med{animation:none}}
/* Town HUD: level badge by the name, HP/MP as current / max, coins and potions on the right */
.frame.town .status{grid-template-columns:1fr auto}
.lvb{display:inline-flex;align-items:center;justify-content:center;height:max(18px,5cqw);padding:0 .45em;margin-left:.45em;vertical-align:.15em;box-sizing:border-box;background:var(--bone);color:var(--ink);border-radius:2px 7px 2px 7px;font:800 max(11px,3cqw)/1 var(--sans);letter-spacing:.02em}
.purse2{display:flex;flex-direction:column;align-items:flex-end;gap:1.4cqw}
.purse2 .goldline{font:max(22px,6.2cqw)/1 var(--display);color:var(--bone)}
.pots{display:flex;gap:2.2cqw;font:800 max(12px,3.4cqw)/1 var(--sans);color:var(--cream)}
.pots span{display:inline-flex;align-items:center;gap:.2em}
.pots img{width:max(20px,5.6cqw);height:max(20px,5.6cqw);image-rendering:pixelated}""")

# 2) town HUD markup
rep("""    h += `<div class="crest"><small>Level</small><span>${S.lvl}</span></div>`;
    h += `<div class="side r"><div class="meters"><div class="nm g"><span class="goldline">${coin()}${S.gold}<small>Coins</small></span></div><div class="sub">Potions ${S.hpPot} HP · ${S.mpPot} MP</div></div></div>`;""",
"""    const pi = (k, n, l) => ART_SRC[k] ? `<span aria-label="${n} ${l}"><img src="${ART_SRC[k]}" alt="">${n}</span>` : `<span>${n} ${l}</span>`;
    h += `<div class="purse2"><span class="goldline" aria-label="${S.gold} coins">${coin()}${S.gold}</span><div class="pots">${pi('icon_hp', S.hpPot, 'health potions')}${pi('icon_mp', S.mpPot, 'mana potions')}</div></div>`;""")
rep("""<div class="nm">${esc(S.name)}${inBattle() ? `<span class="lvt">Lv ${S.lvl}</span>` : ''}</div>${pill('hp','HP',S.hp,maxHp(),'hHP')}${pill('mp','MP',S.mp,maxMp(),'hMP')}""",
"""<div class="nm">${esc(S.name)}${inBattle() ? `<span class="lvt">Lv ${S.lvl}</span>` : `<span class="lvb">Lv ${S.lvl}</span>`}</div>${pill('hp','HP',S.hp,maxHp(),'hHP',!inBattle())}${pill('mp','MP',S.mp,maxMp(),'hMP',!inBattle())}""")
rep("""  const pill = (c,l,v,m,key) => { const p = Math.max(0,Math.min(100,v/m*100)), o = PCT[key] ?? p; PCT[key] = p;
    return `<div class="pill ${c}" role="img" aria-label="${l} ${v} of ${m}"><u style="width:${o}%" data-w="${p}"></u><i style="width:${o}%" data-w="${p}"></i><span>${l}</span><b>${v}</b></div>`; };""",
"""  const pill = (c,l,v,m,key,full) => { const p = Math.max(0,Math.min(100,v/m*100)), o = PCT[key] ?? p; PCT[key] = p;
    return `<div class="pill ${c}" role="img" aria-label="${l} ${v} of ${m}"><u style="width:${o}%" data-w="${p}"></u><i style="width:${o}%" data-w="${p}"></i><span>${l}</span><b>${full ? `${v} / ${m}` : v}</b></div>`; };""")

# 3) town menu -> dock
rep("""    m += tab('inn','The Inn','Rest and gear');
    m += tab('char','Stats', S.pts ? `${S.pts} points to spend` : 'Attributes and skills', {tag: S.pts ? '+'+S.pts : ''});
    m += tab('inv','Equipment', `Gear · ${S.hpPot + S.mpPot} potions`);
    m += tab('settings','Settings','Save, tips, new hero');""",
"""    dockHtml = dock();""")
rep("""  let m = '', menuCls = 'menu', showTicker""", """  let m = '', dockHtml = '', menuCls = 'menu', showTicker""")
rep("""(m ? `<div class="${menuCls}">${m}</div>` : '');""", """(m ? `<div class="${menuCls}">${m}</div>` : '') + dockHtml;""")
rep("""function renderCmd(){""", """// Town dock: pixel icons (dock_* art, older slot art as a fallback) with labels; the Battle Map sits raised in the middle
const GEAR_SVG = '<svg class="di" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>';
function dock(){
  const im = (...ks) => { const k = ks.find(k => ART_SRC[k]); return k ? `<img class="di" src="${ART_SRC[k]}" alt="">` : ''; };
  const b = (act, label, icon, extra = '') => `<button class="dkb" data-act="${act}">${icon}<span class="l">${label}</span>${extra}</button>`;
  return `<nav class="dock" aria-label="Town">`
    + b('char', 'Hero', im('dock_hero','slot_head'), S.pts ? `<span class="bdg" aria-label="${S.pts} points to spend">${S.pts}</span>` : '')
    + b('inv', 'Bag', im('dock_bag','slot_pack'))
    + `<button class="dkb map" data-act="map"><span class="med"><span class="mi">${ART_SRC.ui_compass ? `<img src="${ART_SRC.ui_compass}" alt="">` : ''}</span></span><span class="l">Battle Map</span></button>`
    + b('inn', 'Inn', im('dock_inn','icon_chest'))
    + b('settings', 'Settings', ART_SRC.dock_gear ? im('dock_gear') : GEAR_SVG)
    + `</nav>`;
}
function renderCmd(){""")

# 4) no scroll in the scene any more
rep("""<button class="mapscroll${ART_SRC.ui_mapscroll?' art':''}" data-act="map"><span class="l">Battle Map</span></button>${musBtn()}""", """${musBtn()}""")

# 5) medallion art as a CSS var
rep("""'ui_btn_frame','ui_dialog']) if(ART_SRC[k])""", """'ui_btn_frame','ui_dialog','dock_medal']) if(ART_SRC[k])""")
rep("""if(ART_SRC.ui_btn_frame) frameEl.classList.add('hasframe');""", """if(ART_SRC.ui_btn_frame) frameEl.classList.add('hasframe'); if(ART_SRC.dock_medal) frameEl.classList.add('hasmedal');""")

# 6) tour
rep("""{sel:'.mapscroll',                 t:'The Battle Map',""", """{sel:'.dkb[data-act="map"]',       t:'The Battle Map',""")
rep("""{sel:'.tab[data-act="inn"]',       t:'The Inn',""", """{sel:'.dkb[data-act="inn"]',       t:'The Inn',""")
rep("""{sel:'.tab[data-act="char"]',      t:'Stats',""", """{sel:'.dkb[data-act="char"]',      t:'Hero',""")
rep("""{sel:'.tab[data-act="inv"]',       t:'Equipment',""", """{sel:'.dkb[data-act="inv"]',       t:'Bag',""")
rep("""{sel:'.tab[data-act="settings"]',  t:'Settings',""", """{sel:'.dkb[data-act="settings"]',  t:'Settings',""")
open(p,'w',encoding='utf-8').write(s); print('patched')
