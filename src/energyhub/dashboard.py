from __future__ import annotations
from flask import Response

def dashboard_html() -> Response:
    html = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EnergyHub Dashboard</title>
<style>
  body{font-family:system-ui;background:#111;color:#eee;margin:0;padding:12px}
  header{display:flex;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px}
  .tabs{display:flex;gap:8px;flex-wrap:wrap}
  .tab{padding:10px 12px;border-radius:12px;background:#222;color:#ddd;border:1px solid #333;cursor:pointer;user-select:none}
  .tab.active{background:#2a2a2a;color:#fff;border-color:#555}
  .view{display:none}
  .view.active{display:block}
  .grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
  .card{background:#222;border-radius:14px;padding:14px;border:1px solid #333}
  .label{color:#9ab;font-size:12px}
  .val{font-size:32px;font-weight:800}
  .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
  button{background:#333;color:#fff;border:1px solid #555;border-radius:12px;padding:12px 14px;font-size:16px}
  input[type="range"]{width:220px}
  input[type="text"]{background:#111;color:#fff;border:1px solid #444;border-radius:10px;padding:10px;font-size:16px;min-width:220px}
  .small{font-size:13px;color:#bbb}
  .cal{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
  .day{background:#1d1d1d;border:1px solid #333;border-radius:10px;min-height:90px;padding:6px}
  .day .num{font-size:12px;color:#9ab;margin-bottom:4px}
  .evt{font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-left:3px solid #6aa;padding-left:6px;margin:2px 0}
  @media (max-width:800px){.grid{grid-template-columns:1fr} input[type="range"]{width:160px}}
</style></head><body>
<header>
  <div style="font-size:18px;font-weight:800">EnergyHub</div>
  <div class="tabs">
    <div class="tab active" data-view="v-energy">Energy</div>
    <div class="tab" data-view="v-spotify">Spotify</div>
    <div class="tab" data-view="v-tado">Tado</div>
    <div class="tab" data-view="v-hue">Hue</div>
    <div class="tab" data-view="v-system">System</div>
    <div class="tab" data-view="v-calendar">Kalender</div>
  </div>
</header>

<section id="v-energy" class="view active">
  <div class="grid">
    <div class="card"><div class="label">PV</div><div class="val" id="pv">–</div></div>
    <div class="card"><div class="label">Load</div><div class="val" id="load">–</div></div>
    <div class="card"><div class="label">Grid</div><div class="val" id="grid">–</div></div>
    <div class="card"><div class="label">Battery</div><div class="val" id="batt">–</div></div>
    <div class="card"><div class="label">Kessel</div><div class="val" id="boiler">–</div></div>
    <div class="card"><div class="label">Außen</div><div class="val" id="outside">–</div></div>
  </div>
  <div class="small" id="ts_energy" style="margin-top:8px"></div>
</section>

<section id="v-spotify" class="view">
  <div class="card">
    <div class="row" style="justify-content:space-between">
      <div>
        <div class="label">Now playing</div>
        <div style="font-size:20px;font-weight:800" id="sp_title">–</div>
        <div class="small" id="sp_sub">–</div>
      </div>
      <img id="sp_img" src="" style="width:72px;height:72px;border-radius:12px;display:none;border:1px solid #333"/>
    </div>
    <div class="row" style="margin-top:10px">
      <button onclick="spCmd('/api/spotify/prev')">⏮</button>
      <button onclick="spCmd('/api/spotify/playpause')">⏯</button>
      <button onclick="spCmd('/api/spotify/next')">⏭</button>
      <div class="row">
        <div class="small">Vol</div>
        <input id="sp_vol" type="range" min="0" max="100" value="50" oninput="spVol(this.value)">
        <div class="small" id="sp_volv"></div>
      </div>
    </div>
    <div class="row" style="margin-top:12px">
      <input id="sp_q" type="text" placeholder="Suche (Track)">
      <button onclick="spSearch()">Suchen</button>
    </div>
    <div id="sp_results" style="margin-top:10px"></div>
  </div>
</section>

<section id="v-tado" class="view">
  <div class="card">
    <div class="row" style="justify-content:space-between">
      <div>
        <div class="label">Zonen</div>
        <div id="tado_zones" class="small">–</div>
      </div>
      <div class="row">
        <button onclick="tadoMinus()">−</button>
        <div style="font-size:22px;font-weight:800" id="tado_set">–</div>
        <button onclick="tadoPlus()">+</button>
      </div>
    </div>
    <div class="row" style="margin-top:10px">
      <div class="card" style="flex:1"><div class="label">Ist</div><div class="val" id="tado_temp">–</div></div>
      <div class="card" style="flex:1"><div class="label">Feuchte</div><div class="val" id="tado_hum">–</div></div>
      <div class="card" style="flex:1"><div class="label">Heizleistung</div><div class="val" id="tado_pow">–</div></div>
    </div>
  </div>
</section>

<section id="v-hue" class="view">
  <div class="card">
    <div class="row" style="justify-content:space-between">
      <div style="font-size:18px;font-weight:800">Lichter</div>
      <div class="row">
        <button onclick="hueAll(true)">Alle AN</button>
        <button onclick="hueAll(false)">Alle AUS</button>
        <button onclick="hueRefresh()">Refresh</button>
      </div>
    </div>
    <div id="hue_list" style="margin-top:10px"></div>
  </div>
</section>

<section id="v-system" class="view">
  <div class="grid">
    <div class="card"><div class="label">CPU</div><div class="val" id="sys_cpu">–</div></div>
    <div class="card"><div class="label">RAM</div><div class="val" id="sys_ram">–</div></div>
    <div class="card"><div class="label">Disk</div><div class="val" id="sys_disk">–</div></div>
    <div class="card"><div class="label">CPU Temp</div><div class="val" id="sys_temp">–</div></div>
  </div>
  <div class="small" id="sys_up" style="margin-top:8px"></div>
</section>

<section id="v-calendar" class="view">
  <div class="card">
    <div class="row" style="justify-content:space-between">
      <div style="font-size:18px;font-weight:800" id="cal_title">Kalender</div>
      <div class="row">
        <button onclick="calPrev()">◀</button>
        <button onclick="calNext()">▶</button>
        <button onclick="calRefresh()">Refresh</button>
      </div>
    </div>
    <div class="row small" style="margin:8px 0 6px 0;gap:18px">
      <div>Mo</div><div>Di</div><div>Mi</div><div>Do</div><div>Fr</div><div>Sa</div><div>So</div>
    </div>
    <div id="cal_grid" class="cal"></div>
  </div>
</section>

<script>
const tabs = document.querySelectorAll('.tab');
tabs.forEach(t => t.addEventListener('click', () => {
  tabs.forEach(x => x.classList.remove('active'));
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  t.classList.add('active');
  document.getElementById(t.dataset.view).classList.add('active');
}));

async function jsonGET(url){ const r = await fetch(url,{cache:'no-store'}); return await r.json(); }
async function jsonPOST(url, body){ const r= await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body: JSON.stringify(body||{})}); return await r.json(); }

// Energy
async function tickEnergy(){
  const j = await jsonGET('/api/latest');
  if(j.fronius){
    pv.textContent = (j.fronius.pv_kw ?? 0).toFixed(1) + " kW";
    load.textContent = (j.fronius.load_kw ?? 0).toFixed(1) + " kW";
    grid.textContent = (j.fronius.grid_kw ?? 0).toFixed(1) + " kW";
    batt.textContent = (j.fronius.battery_kw ?? 0).toFixed(1) + " kW";
    ts_energy.textContent = "Fronius: " + (j.fronius.ts || "");
  }
  if(j.bmk){
    boiler.textContent = (j.bmk.boiler_temp ?? 0).toFixed(1) + " °C";
    outside.textContent = (j.bmk.outside_temp ?? 0).toFixed(1) + " °C";
  }
}
setInterval(tickEnergy, 2000); tickEnergy();

// Spotify
async function tickSpotify(){
  const j = await jsonGET('/api/spotify/status');
  if(!j.ok){ sp_title.textContent = "Spotify nicht konfiguriert"; sp_sub.textContent = j.error||""; return; }
  if(!j.item){ sp_title.textContent = "–"; sp_sub.textContent = ""; sp_img.style.display='none'; return; }
  sp_title.textContent = j.item.name || "–";
  sp_sub.textContent = (j.item.artists||"") + " · " + (j.item.album||"");
  if(j.item.image){ sp_img.src=j.item.image; sp_img.style.display='block'; } else { sp_img.style.display='none'; }
  if(j.volume_percent != null){ sp_vol.value = j.volume_percent; sp_volv.textContent = j.volume_percent+"%"; }
}
async function spCmd(path){ await jsonPOST(path,{}); setTimeout(tickSpotify,250); }
async function spVol(v){ sp_volv.textContent = v+"%"; await jsonPOST('/api/spotify/volume',{volume: parseInt(v)}); }
async function spSearch(){
  const q = sp_q.value.trim(); if(!q) return;
  const j = await jsonGET('/api/spotify/search?q='+encodeURIComponent(q));
  const items = (((j.results||{}).tracks||{}).items)||[];
  sp_results.innerHTML = items.slice(0,8).map(it => {
    const name = it.name;
    const art = (it.artists||[]).map(a=>a.name).join(', ');
    return `<div class="row" style="justify-content:space-between;border-top:1px solid #333;padding-top:8px;margin-top:8px">
      <div style="min-width:0">
        <div style="font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${name}</div>
        <div class="small" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${art}</div>
      </div>
      <button onclick="spPlay('${it.uri}')">Play</button>
    </div>`;
  }).join('') || '<div class="small">Keine Treffer</div>';
}
async function spPlay(uri){ await jsonPOST('/api/spotify/play',{uri}); setTimeout(tickSpotify,250); }
setInterval(tickSpotify, 4000); tickSpotify();

// Tado
let tadoCurrentZone = null;
let tadoSet = 20.0;
async function tickTado(){
  const j = await jsonGET('/api/tado/status');
  if(!j.ok){ tado_zones.textContent="Tado nicht konfiguriert"; return; }
  if(!j.zones || j.zones.length===0){ tado_zones.textContent="Keine Zonen"; return; }
  const z = j.zones[0];
  tadoCurrentZone = z.id;
  tadoSet = (z.setpoint ?? 20.0);
  tado_zones.textContent = j.zones.map(x=>x.name).join(', ');
  tado_set.textContent = tadoSet.toFixed(1)+"°C";
  tado_temp.textContent = (z.temperature ?? 0).toFixed(1)+"°C";
  tado_hum.textContent = (z.humidity ?? 0).toFixed(0)+"%";
  tado_pow.textContent = (z.power ?? 0).toFixed(0)+"%";
}
async function tadoPlus(){ tadoSet += 0.5; await jsonPOST('/api/tado/set_temp',{zone_id:tadoCurrentZone,temp_c:tadoSet}); tickTado(); }
async function tadoMinus(){ tadoSet -= 0.5; await jsonPOST('/api/tado/set_temp',{zone_id:tadoCurrentZone,temp_c:tadoSet}); tickTado(); }
setInterval(tickTado, 8000); tickTado();

// Hue
async function hueRefresh(){
  const j = await jsonGET('/api/hue/lights');
  if(!j.ok){ hue_list.innerHTML='<div class="small">Hue nicht konfiguriert</div>'; return; }
  hue_list.innerHTML = (j.lights||[]).map(l => {
    const checked = l.on ? 'checked' : '';
    const bri = l.bri ?? 1;
    return `<div class="card" style="margin-top:10px">
      <div class="row" style="justify-content:space-between">
        <div style="font-weight:800">${l.name}</div>
        <label class="row small" style="gap:8px">
          <span>On</span>
          <input type="checkbox" ${checked} onchange="hueToggle('${l.id}', this.checked)">
        </label>
      </div>
      <div class="row" style="margin-top:8px">
        <span class="small">Helligkeit</span>
        <input type="range" min="1" max="254" value="${bri}" oninput="hueBri('${l.id}', this.value)">
      </div>
    </div>`;
  }).join('') || '<div class="small">Keine Lichter</div>';
}
async function hueToggle(id,on){ await jsonPOST('/api/hue/toggle',{id, on}); }
async function hueBri(id,bri){ await jsonPOST('/api/hue/brightness',{id, bri: parseInt(bri)}); }
async function hueAll(on){ await jsonPOST('/api/hue/all',{on}); setTimeout(hueRefresh,300); }
setInterval(hueRefresh, 15000); hueRefresh();

// System
async function tickSystem(){
  const j = await jsonGET('/api/system');
  if(!j.ok) return;
  sys_cpu.textContent = (j.cpu_percent??0).toFixed(0)+"%";
  sys_ram.textContent = (j.ram_percent??0).toFixed(0)+"%";
  sys_disk.textContent = (j.disk_percent??0).toFixed(0)+"%";
  sys_temp.textContent = (j.cpu_temp_c==null) ? "–" : j.cpu_temp_c.toFixed(1)+"°C";
  sys_up.textContent = "Uptime: " + (j.uptime_s||0) + " s";
}
setInterval(tickSystem, 5000); tickSystem();

// Calendar
let calY = new Date().getFullYear();
let calM = new Date().getMonth()+1;
function daysInMonth(y,m){ return new Date(y,m,0).getDate(); }
function monthName(m){ return ["Jänner","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"][m-1]||""; }

async function calRefresh(){
  cal_title.textContent = "Kalender · " + monthName(calM) + " " + calY;
  const j = await jsonGET(`/api/calendar?year=${calY}&month=${calM}`);
  if(!j.ok){ cal_grid.innerHTML = '<div class="small">Kalender nicht konfiguriert</div>'; return; }
  const events = (j.events||[]).map(e => ({...e, d: new Date(e.start)}));
  const first = new Date(calY, calM-1, 1);
  let wd = first.getDay(); wd = (wd===0)?7:wd; // 1..7
  const offset = wd-1;
  const dim = daysInMonth(calY, calM);

  const cells = [];
  for(let i=0;i<offset;i++) cells.push({num:"", events:[]});
  for(let d=1; d<=dim; d++){
    const dayEvents = events.filter(ev => ev.d.getFullYear()==calY && (ev.d.getMonth()+1)==calM && ev.d.getDate()==d)
                           .slice(0,3)
                           .map(ev => ev.summary||"(ohne Titel)");
    cells.push({num:d, events:dayEvents});
  }
  while(cells.length % 7 !== 0) cells.push({num:"", events:[]});

  cal_grid.innerHTML = cells.map(c => {
    const evs = c.events.map(t => `<div class="evt">${t}</div>`).join('');
    return `<div class="day"><div class="num">${c.num||""}</div>${evs}</div>`;
  }).join('');
}
function calPrev(){ calM--; if(calM<1){calM=12; calY--;} calRefresh(); }
function calNext(){ calM++; if(calM>12){calM=1; calY++;} calRefresh(); }
setInterval(calRefresh, 60000); calRefresh();
</script>
</body></html>"""
    return Response(html, mimetype="text/html")
