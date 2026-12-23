// Web pages stored in flash.
#pragma once
#include <Arduino.h>

static const char STYLE[] PROGMEM = R"HTML(<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Antenna Switch</title><style>
:root{color-scheme:light dark}body{font:18px system-ui,sans-serif;max-width:26rem;margin:1.5rem auto;padding:0 1rem}
h1{font-size:1.5rem}button,input,select{font:inherit;width:100%;box-sizing:border-box;padding:.8rem;margin:.3rem 0 .8rem;border-radius:.5rem;border:1px solid #888}
button{cursor:pointer}button.on{background:#1565c0;color:#fff;border-color:#1565c0;font-weight:700}#msg{min-height:1.5em}.warn{border-left:4px solid #c62828;padding-left:.8rem}label{font-weight:600}</style></head><body>)HTML";

static const char MAIN_PAGE[] PROGMEM = R"HTML(<h1>Antenna Switch</h1>
<p class="warn">Stop transmitting before you change antennas.</p>
<div id="b"></div><p id="msg" role="status">Connecting...</p>
<label for="k">Control key</label><input id="k" type="password" autocomplete="current-password">
<script>
const $=i=>document.getElementById(i);let busy=false;
try{$('k').value=localStorage.key_||''}catch(e){}
$('k').onchange=()=>{try{localStorage.key_=$('k').value}catch(e){}};
function show(s){const b=$('b');if(b.children.length!=s.antennas+1){b.textContent='';for(let n=1;n<=s.antennas+1;n++){const a=n>s.antennas?0:n,e=document.createElement('button');e.textContent=a?'Antenna '+a:'Off';e.dataset.a=a;e.onclick=()=>pick(a);b.append(e)}}
for(const e of b.children){const on=e.dataset.a==s.antenna;e.className=on?'on':'';e.setAttribute('aria-pressed',on)}
$('msg').textContent=(s.antenna?'Antenna '+s.antenna+' is connected. ':'No antenna is connected. ')+'Supply '+s.volts.toFixed(1)+' V'}
async function call(u,o){const r=await fetch(u,o),j=await r.json();if(!r.ok)throw Error(j.error);return j}
async function pick(a){busy=true;try{show(await call('/api/select?antenna='+a,{method:'POST',headers:{'X-Key':$('k').value}}))}catch(e){$('msg').textContent=e.message}setTimeout(()=>busy=false,3000)}
async function poll(){if(!busy)try{show(await call('/api/status'))}catch(e){$('msg').textContent='No answer from the switch.'}setTimeout(poll,2000)}
poll()</script></body></html>)HTML";

static const char SETUP_PAGE[] PROGMEM = R"HTML(<h1>Antenna Switch setup</h1>
<form method="post" action="/setup">
<label for="s">WiFi name</label><input id="s" name="ssid" maxlength="32" required>
<label for="p">WiFi password</label><input id="p" name="pass" type="password" maxlength="63">
<label for="k">Control key: make one up, 8 to 32 characters</label><input id="k" name="key" minlength="8" maxlength="32" required>
<label for="c">Number of antennas</label><select id="c" name="count"><option value="3">3 (one switch board)</option><option value="6">6 (two switch boards)</option></select>
<button>Save and restart</button></form><p>Use a 2.4 GHz network. You need the control key to change antennas.</p></body></html>)HTML";
