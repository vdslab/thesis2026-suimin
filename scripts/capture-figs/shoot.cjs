// 論文の図（figs/*.png）を pickcup（vdslab/theme2026-suimin）から撮る．
// 使い方（README の「図の撮り直し」を参照）:
//   1. theme2026-suimin で  npx vite --port 5199 --strictPort
//   2. ここで  npm i --no-save playwright && node shoot.cjs && python3 stack.py && cp out/*.png ../../figs/
// CHROME を指定しなければ Playwright が入れたブラウザを使う．
const {chromium}=require('playwright');
const EXE=process.env.CHROME||undefined;
const URL=process.env.PICKCUP_URL||'http://localhost:5199/';
const union=async(p,sels,pad=16)=>{const bs=[];for(const s of sels){bs.push(...await p.$$eval(s,es=>es.flatMap(e=>[e,...e.querySelectorAll('*')]).map(e=>e.getBoundingClientRect()).filter(r=>r.width>0&&r.height>0).map(r=>({x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height}))))}
 const x=Math.min(...bs.map(b=>b.x))-pad,y=Math.min(...bs.map(b=>b.y))-pad,X=Math.max(...bs.map(b=>b.x+b.width))+pad,Y=Math.max(...bs.map(b=>b.y+b.height))+pad;return {x:Math.max(0,x),y:Math.max(0,y),width:X-Math.max(0,x),height:Y-Math.max(0,y)}};
const leaves=async(p,sel,pad=16,skip='')=>{const bs=await p.$$eval(sel,(es,skip)=>es.flatMap(e=>[...e.querySelectorAll('*')]).filter(e=>e.childElementCount===0&&!(skip&&e.closest(skip))).map(e=>e.getBoundingClientRect()).filter(r=>r.width>0&&r.height>0&&r.height<800).map(r=>({x:r.x+scrollX,y:r.y+scrollY,w:r.width,h:r.height})),skip);
 const x=Math.min(...bs.map(b=>b.x))-pad,y=Math.min(...bs.map(b=>b.y))-pad,X=Math.max(...bs.map(b=>b.x+b.w))+pad,Y=Math.max(...bs.map(b=>b.y+b.h))+pad;return {x:Math.max(0,x),y:Math.max(0,y),width:X-Math.max(0,x),height:Y-Math.max(0,y)}};
(async()=>{
 require('fs').mkdirSync('out/parts',{recursive:true});
 const b=await chromium.launch({executablePath:EXE});
 const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
 const seg=l=>p.locator(`[role=button][aria-label^="${l}:"]`).first();
 const open=async(h='')=>{await p.mouse.move(0,0);await p.goto(URL+h);await p.waitForLoadState('networkidle');await p.waitForTimeout(800)};
 // 1 サンバースト（選ぶ前）
 await open(); await p.screenshot({path:'out/parts/sunburst_wheel.png',clip:await leaves(p,'.flavor-wheel',12)});
 await p.screenshot({path:'out/parts/sunburst_key.png',clip:await leaves(p,'.flavor-ring-key',12)});
 // 2 全体画面（チョコレート）
 await seg('ナッツ・ココア ＞ ココア ＞ チョコレート').click(); await p.mouse.move(0,0); await p.waitForTimeout(1500);
 await p.screenshot({path:'out/overview.png'});
 // 3 詳細（ジャスミン）
 await open(); await seg('花の香り ＞ 花 ＞ ジャスミン').click(); await p.waitForTimeout(1500);
 await p.mouse.move(0,0); await p.setViewportSize({width:1440,height:2200}); await p.waitForTimeout(800);
 await p.addStyleTag({content:'.flavor-detail-close{visibility:hidden !important}'});
 await p.screenshot({path:'out/detail.png',clip:await leaves(p,'.flavor-detail-card',10,'.flavor-detail-close, details:not([open]) > :not(summary)')});
 await p.setViewportSize({width:1440,height:900});
 // 4 早見表
 for (const h of ['matrix','matrix-plain']){await open('#'+h); await p.addStyleTag({content:'.flavor-matrix-eval-head > div:first-child, .flavor-matrix-readout{display:none !important}'}); await p.waitForTimeout(300);
   await p.screenshot({path:`out/parts/${h}_key.png`,clip:await leaves(p,'.flavor-matrix-eval-head > :last-child',12)});
   await p.screenshot({path:`out/parts/${h}_table.png`,clip:await leaves(p,'.flavor-matrix-scroll',12)});}
 await b.close();
})();
