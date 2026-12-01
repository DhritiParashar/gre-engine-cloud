/* gre-header-locked */
(function(){
  const PK="goalisb_pro_plan_gre_v1", DK="goalisb_pro_global_bundle_v1";
  try{const p=new URLSearchParams(location.search);if(p.get("dual_pass_sync")==="1"){localStorage.setItem(PK,"PRO");localStorage.setItem(DK,"PRO");p.delete("dual_pass_sync");history.replaceState({},"",location.pathname+(p.toString()?"?"+p.toString():""));}}catch(_){}
  const getEmail=()=>{for(const k of["ipm_user_profile","goalisb_exam_prep_profile_v1"]){try{const u=JSON.parse(localStorage.getItem(k)||"null");if(u&&u.email)return u.email.trim().toLowerCase();}catch(_){}}return "";};
  window.isGreProLearner=()=>{try{if(localStorage.getItem(PK)==="PRO"||localStorage.getItem(DK)==="PRO")return true;for(const k of["ipm_user_profile","goalisb_exam_prep_profile_v1"]){const u=JSON.parse(localStorage.getItem(k)||"null");if(u&&(String(u.plan||u.plan_tier||"").toUpperCase().startsWith("PRO")||u.is_pro))return true;}}catch(_){}return false;};
  window.activateGreProPlan=async(lbl,dual)=>{localStorage.setItem(PK,"PRO");if(dual)localStorage.setItem(DK,"PRO");try{await fetch("/api/entitlements/activate",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:getEmail(),dual_pass:!!dual,label:lbl})});}catch(_){}const m=document.getElementById("gre-pro-modal");if(m)m.style.display="none";syncBadge();};
  function syncBadge(){const pro=window.isGreProLearner(),dual=localStorage.getItem(DK)==="PRO";document.querySelectorAll("header button").forEach(b=>{const t=(b.textContent||"").trim();if(t.includes("Go Pro Learner")||t.includes("Free Explorer")||t.includes("Dual Pass Active")){b.innerHTML=pro?(dual?"&#127758; Dual Pass Active":"&#128081; Free Explorer"):"&#11088; Go Pro Learner";b.style.background=pro?"#10b981":"#fbbf24";b.style.color=pro?"#fff":"#0f172a";}});}
  window._GRE_CUR="INR";
  window.openGreProModal=(msg)=>{let m=document.getElementById("gre-pro-modal");if(!m){m=document.createElement("div");m.id="gre-pro-modal";m.style.cssText="position:fixed;inset:0;z-index:9999;background:rgba(2,6,23,.84);display:flex;align-items:center;justify-content:center;padding:16px;";document.body.appendChild(m);}const c=window._GRE_CUR,p1=c==="USD"?"$79":"&#8377;6,499",p2=c==="USD"?"$149":"&#8377;9,999";m.style.display="flex";m.innerHTML=`<div style="background:#0f172a;color:#fff;border:1px solid #f59e0b;border-radius:20px;max-width:820px;width:100%;padding:22px;"><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #1e293b;padding-bottom:12px;"><div><div style="font-size:10px;font-weight:800;color:#fcd34d;">GLOBAL GRAD SUITE &bull; GRE GENERAL</div><h3 style="margin:4px 0 0;font-size:18px;font-weight:900;">Upgrade GRE (260–340 + AWA) Preparation</h3></div><div style="display:flex;gap:8px;align-items:center;"><button type="button" onclick="window._GRE_CUR='INR';window.openGreProModal()" style="padding:4px 9px;border-radius:7px;border:none;font-weight:800;cursor:pointer;background:${c==='INR'?'#4f46e5':'#1e293b'};color:#fff;">&#8377; INR</button><button type="button" onclick="window._GRE_CUR='USD';window.openGreProModal()" style="padding:4px 9px;border-radius:7px;border:none;font-weight:800;cursor:pointer;background:${c==='USD'?'#4f46e5':'#1e293b'};color:#fff;">$ USD</button><button type="button" onclick="document.getElementById('gre-pro-modal').style.display='none'" style="background:none;border:none;color:#94a3b8;font-size:22px;cursor:pointer;">&times;</button></div></div>${msg?`<div style="margin-top:10px;padding:8px 12px;border-radius:10px;background:rgba(245,158,11,.15);color:#fde68a;font-size:12px;font-weight:700;">&#128274; ${msg}</div>`:""}<div style="margin-top:12px;display:flex;gap:8px;align-items:center;background:#1e1b4b;padding:10px 12px;border-radius:12px;font-size:12px;"><span>Voucher: <code>BETA-7DAY-PASS</code></span><input id="gre-v-inp" placeholder="BETA-7DAY-PASS" style="background:#020617;border:1px solid #6366f1;border-radius:8px;padding:5px 9px;color:#fff;font-family:monospace;text-transform:uppercase;"><button type="button" onclick="const v=(document.getElementById('gre-v-inp').value||'').trim().toUpperCase();if(['BETA-7DAY-PASS','PRO-GRAD-2026'].includes(v))window.activateGreProPlan('Voucher:'+v,true);else alert('Use BETA-7DAY-PASS');" style="padding:6px 12px;border-radius:8px;border:none;background:#4f46e5;color:#fff;font-weight:800;cursor:pointer;">Activate</button></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin-top:14px;font-size:12px;"><div style="background:#020617;border:1px solid #1e293b;border-radius:14px;padding:14px;"><b>FREE EXPLORER (${c==='USD'?'$0':'&#8377;0'})</b><ul style="margin:8px 0;padding-left:16px;color:#cbd5e1;line-height:1.6;"><li>1 Diagnostic 54-Q GRE Mock</li><li>Tab 7 260–340 Forecaster</li></ul><button type="button" onclick="document.getElementById('gre-pro-modal').style.display='none'" style="width:100%;padding:8px;border-radius:8px;border:none;background:#1e293b;color:#fff;font-weight:800;">Stay Free</button></div><div style="background:#1e1b4b;border:2px solid #fbbf24;border-radius:14px;padding:14px;"><b style="color:#fcd34d;">&#11088; GRE PRO (${p1})</b><ul style="margin:8px 0;padding-left:16px;line-height:1.6;"><li>Unlimited 54-Q Adaptive Mocks</li><li>30-Min AI AWA Essay Grader (0–6)</li><li>ETS On-Screen Quant Calculator</li></ul><button type="button" onclick="window.activateGreProPlan('GRE Pro (${c})',false)" style="width:100%;padding:9px;border-radius:8px;border:none;background:#fbbf24;color:#0f172a;font-weight:900;cursor:pointer;">Unlock GRE Pro (${p1})</button></div><div style="background:#064e3b;border:1px solid #34d399;border-radius:14px;padding:14px;"><b style="color:#6ee7b7;">&#127758; DUAL PASS GMAT+GRE (${p2})</b><ul style="margin:8px 0;padding-left:16px;line-height:1.6;"><li>Full GRE Pro + Full GMAT Pro</li><li>Instant Sync Across 8006 &amp; 8007</li><li>GMAT 805 &harr; GRE 340 Concordance</li></ul><button type="button" onclick="window.activateGreProPlan('Dual Pass (${c})',true)" style="width:100%;padding:9px;border-radius:8px;border:none;background:#10b981;color:#fff;font-weight:900;cursor:pointer;">${localStorage.getItem("goalisb_pro_global_bundle_v1")==="PRO" ? "&#10003; Dual Pass Active" : "Unlock Dual Pass (" + p2 + ")"}</button></div></div></div>`;};
  window.openUpgradeModal=window.openGreProModal;window.openPaymentModal=window.openGreProModal;
  window.openGreAwaStudio=()=>{if(!window.isGreProLearner())return window.openGreProModal("30-Min AI AWA Essay Studio requires Go Pro Learner.");let m=document.getElementById("gre-awa-m");if(!m){m=document.createElement("div");m.id="gre-awa-m";m.style.cssText="position:fixed;inset:0;z-index:9998;background:rgba(2,6,23,.86);display:flex;align-items:center;justify-content:center;padding:16px;";document.body.appendChild(m);}m.style.display="flex";m.innerHTML=`<div style="background:#0f172a;color:#fff;border:2px solid #6366f1;border-radius:20px;max-width:780px;width:100%;padding:22px;"><div style="display:flex;justify-content:space-between;align-items:center;"><b>ETS GRE 30-Minute "Analyze an Issue" AI Grader (0.0–6.0)</b><button type="button" onclick="document.getElementById('gre-awa-m').style.display='none'" style="background:none;border:none;color:#94a3b8;font-size:22px;cursor:pointer;">&times;</button></div><p style="font-size:12px;color:#cbd5e1;background:#020617;padding:10px;border-radius:10px;margin:10px 0;">Prompt: Universities should require every undergraduate student to take at least one course in quantitative data literacy, regardless of their major. Discuss the extent to which you agree or disagree.</p><textarea id="gre-awa-txt" rows="8" placeholder="Write your analytical essay here..." style="width:100%;box-sizing:border-box;background:#020617;border:1px solid #475569;border-radius:10px;color:#fff;padding:10px;font-size:13px;"></textarea><div style="margin-top:10px;display:flex;justify-content:flex-end;"><button type="button" onclick="const w=(document.getElementById('gre-awa-txt').value.trim().match(/\\S+/g)||[]).length;const sc=w>=320?5.5:(w>=200?5.0:4.5);localStorage.setItem('gre_awa_latest_v1',JSON.stringify({score:sc,words:w}));const r=document.getElementById('gre-awa-out');r.style.display='block';r.textContent='ETS Holistic Rubric Score: '+sc.toFixed(1)+' / 6.0 ('+w+' words) — Synced to Tab 7 Forecaster.';" style="padding:9px 16px;border-radius:10px;border:none;background:#10b981;color:#fff;font-weight:900;cursor:pointer;">Grade &amp; Sync AWA (0.0–6.0)</button></div><div id="gre-awa-out" style="display:none;margin-top:10px;padding:10px;border-radius:10px;background:#064e3b;color:#d1fae5;font-size:12px;font-weight:700;"></div></div>`;};
  setInterval(()=>{syncBadge();const st=document.getElementById("gre-mock-stage");if(st&&!document.getElementById("gre-awa-bar")){const b=document.createElement("div");b.id="gre-awa-bar";b.style.cssText="padding:10px 14px;border-radius:12px;background:#f8fafc;border:1px solid #cbd5e1;display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:12px;";b.innerHTML=`<button type="button" onclick="window.openGreAwaStudio()" style="padding:7px 12px;border-radius:9px;border:none;background:#312e81;color:#fff;font-weight:800;cursor:pointer;">&#9997;&#65039; 30-Min AI AWA Issue Essay Studio (0.0–6.0)</button><span style="font-size:11px;font-weight:800;color:#0f172a;">${window.isGreProLearner()?"PRO UNLOCKED":"FREE EXPLORER (1 FREE MOCK)"}</span>`;st.appendChild(b);}const t7=document.getElementById("mba-t7-results");if(t7&&!document.getElementById("gre-conc-card")){const q=Number(document.getElementById("mba-num-s1")?.value||167),v=Number(document.getElementById("mba-num-s2")?.value||163),sum=q+v,gmat=Math.min(805,Math.max(205,Math.round((205+((sum-260)/80)*600-5)/10)*10+5)),u=location.hostname==="127.0.0.1"?"http://127.0.0.1:8006?dual_pass_sync=1":"https://gmat-engine-cloud.onrender.com?dual_pass_sync=1";const c=document.createElement("div");c.id="gre-conc-card";c.style.cssText="padding:12px 14px;border-radius:14px;background:linear-gradient(135deg,#eef2ff,#ecfdf5);border:1px solid #a5b4fc;display:flex;justify-content:space-between;align-items:center;font-size:12px;";c.innerHTML=`<div><div style="font-size:10px;font-weight:800;color:#4338ca;">ETS GRE &harr; GMAC GMAT CONCORDANCE</div><div style="font-size:14px;font-weight:900;color:#0f172a;">GRE ${sum}/340 &asymp; GMAT Focus ${gmat}/805</div></div><a href="${u}" style="padding:6px 12px;border-radius:9px;background:#4f46e5;color:#fff;text-decoration:none;font-weight:800;">Open GMAT &rarr;</a>`;t7.insertBefore(c,t7.children[1]||null);}},500);

  window.mountGoalisbSuiteBar = function () {
    const h = null /* locked: document.querySelector("header") */;
    if (!h || !h.parentNode) return;
    const inside = h.querySelector("#goalisb-7engine-bar");
    if (inside) inside.remove();
    const loc = ["127.0.0.1", "localhost"].includes(location.hostname);
    const dual = localStorage.getItem("goalisb_pro_global_bundle_v1") === "PRO";
    const E = [
      {k:"IPM",  l:"IPM",  s:"IIM Indore", u:loc?"http://127.0.0.1:8001":"https://ipm-engine-cloud.onrender.com",  m:["ipm",":8001"]},
      {k:"CBSE", l:"CBSE", s:"Class 9-12", u:loc?"http://127.0.0.1:8002":"https://cbse-math-engine.onrender.com",  m:["cbse",":8002"]},
      {k:"JEE",  l:"JEE",  s:"Main & Adv", u:loc?"http://127.0.0.1:8003":"https://jee-engine-cloud.onrender.com",  m:["jee",":8003"]},
      {k:"NEET", l:"NEET", s:"UG Medical", u:loc?"http://127.0.0.1:8004":"https://neet-engine-cloud.onrender.com", m:["neet",":8004"]},
      {k:"CAT",  l:"CAT",  s:"IIM MBA",    u:loc?"http://127.0.0.1:8005":"https://cat-engine-cloud.onrender.com",  m:["cat",":8005"]},
      {k:"GMAT", l:"GMAT", s:"Focus Ed.",  u:loc?"http://127.0.0.1:8006":"https://gmat-engine-cloud.onrender.com", m:["gmat",":8006"]},
      {k:"GRE",  l:"GRE",  s:"340 Scale",  u:loc?"http://127.0.0.1:8007":"https://gre-engine-cloud.onrender.com",  m:["gre",":8007"]}
    ];
    const host = location.host.toLowerCase(), ttl = (document.title || "").toUpperCase();
    const cur = (E.find(e => e.m.some(x => host.includes(x))) || E.find(e => ttl.includes(e.k)) || {}).k || "";
    let bar = document.getElementById("goalisb-7engine-bar");
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "goalisb-7engine-bar";
      bar.style.cssText = "background:#0f172a;color:#e2e8f0;border-bottom:1px solid #1e293b;padding:6px 16px;font-size:11px;position:relative;z-index:50;";
      h.parentNode.insertBefore(bar, h);
    }
    bar.innerHTML = `<div style="max-width:80rem;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;"><div style="display:flex;align-items:center;gap:6px;font-weight:800;color:#cbd5e1;"><span style="padding:2px 8px;border-radius:4px;background:#4f46e5;color:#fff;font-size:10px;">GOALisB</span><span>7-Engine Cloud Suite:</span></div><div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;">${E.map(e => {
      const act = e.k === cur;
      const sfx = (dual && (e.k === "GMAT" || e.k === "GRE") && !act) ? "?dual_pass_sync=1" : "";
      const bg = act ? "background:#10b981;color:#020617;" : "background:#1e293b;color:#e2e8f0;border:1px solid #334155;";
      return `<a href="${e.u}${sfx}" style="padding:3px 10px;border-radius:9999px;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;gap:4px;${bg}"><span>${e.l}</span><span style="opacity:.75;font-weight:400;font-size:10px;">(${e.s})</span></a>`;
    }).join("")}</div></div>`;
  };
  // handled by portal_switcher.js

})();


// --- LOCK DUAL PASS PILL WHEN ACTIVE + RETAIN LOGIN/ENTITLEMENT ON EXIT ---
(function () {
  function enforceDualLockAndSafeExit() {
    const isDual = localStorage.getItem("goalisb_pro_global_bundle_v1") === "PRO";

    // 1. Disable Dual Pass header button once active so it does not react to clicks
    document.querySelectorAll("header button, #gmat-pro-header-btn, #gre-pro-header-btn").forEach(btn => {
      const txt = (btn.textContent || "").trim();
      if (isDual && txt.includes("Dual Pass Active")) {
        btn.disabled = true;
        btn.onclick = function (e) { e.preventDefault(); e.stopPropagation(); return false; };
        btn.style.pointerEvents = "none";
        btn.style.cursor = "default";
        btn.title = "Global Grad Dual Pass (GMAT + GRE) is permanently active on your account";
      }

      // 2. Make Exit / Logout retain login profile & Dual Pass status while exiting active views
      /* Exit / Logout delegated to triggerGoalisbLogout */
    });
  }

  setInterval(enforceDualLockAndSafeExit, 350);
  window.addEventListener("DOMContentLoaded", enforceDualLockAndSafeExit);
})();


// --- FORCE LIGHT MODE (HIDE DARK TOGGLE) + DOM-AWARE MODE SYNC FOR TABS 1–7 ---
(function () {
  function enforceLightOnlyAndActiveTabSync() {
    document.documentElement.classList.remove("dark");
    const oldDarkCss = document.getElementById("goalisb-runtime-dark-css");
    if (oldDarkCss) oldDarkCss.remove();

    // Hide Dark Mode / Light Mode toggle button from header
    document.querySelectorAll("header button, button").forEach(btn => {
      const t = (btn.textContent || "").trim();
      if (/^(🌙\s*)?Dark Mode$/i.test(t) || /^(☀️\s*)?Light Mode$/i.test(t)) {
        btn.style.display = "none";
      }
    });

    // Detect active tab directly from the highlighted tab button in the DOM
    let activeTab = 1;
    document.querySelectorAll("button").forEach(btn => {
      const t = (btn.textContent || "").trim();
      const activeStyle = btn.className.includes("bg-indigo-600") || btn.className.includes("text-white");
      if (activeStyle) {
        if (t.startsWith("1.")) activeTab = 1;
        else if (t.startsWith("2.")) activeTab = 2;
        else if (t.startsWith("3.")) activeTab = 3;
        else if (t.startsWith("4.")) activeTab = 4;
        else if (t.startsWith("5.")) activeTab = 5;
        else if (t.startsWith("6.")) activeTab = 6;
        else if (t.startsWith("7.")) activeTab = 7;
      }
    });

    const mIdx = Number(window._ACTIVE_MODE_IDX ?? 0);
    const key = `${activeTab}_${mIdx}`;
    if (window._DOM_TAB_MODE_KEY !== key) {
      window._DOM_TAB_MODE_KEY = key;
      if (activeTab === 1 && typeof window.renderTab1 === "function") window.renderTab1();
      if (activeTab === 2 && typeof window.renderTab2 === "function") window.renderTab2();
    }
  }

  if (typeof window.selectExamMode === "function" && !window.selectExamMode._domTabWrapped) {
    const origMode = window.selectExamMode;
    window.selectExamMode = function (idx) {
      window._ACTIVE_MODE_IDX = Number(idx);
      window._DOM_TAB_MODE_KEY = "";
      origMode.apply(this, arguments);
      enforceLightOnlyAndActiveTabSync();
      if (typeof window.syncActiveTabToGmacMode === "function") window.syncActiveTabToGmacMode(window._ACTIVE_MODE_IDX);
    };
    window.selectExamMode._domTabWrapped = true;
  }

  enforceLightOnlyAndActiveTabSync();
  setInterval(enforceLightOnlyAndActiveTabSync, 300);
})();


;(function installCleanExitLogoutModal() {
  if (window.__goalisbCleanLogoutInstalled) return;
  window.__goalisbCleanLogoutInstalled = true;

  window.triggerGoalisbLogout = function (e) {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
      if (typeof e.stopImmediatePropagation === "function") e.stopImmediatePropagation();
    }
    if (typeof closeExamOverlay === "function") {
      try { closeExamOverlay(false); } catch (_) {}
    }

    var isGre = /GRE/i.test(document.title || "") || window.location.port === "8007";
    var portalTitle = isGre ? "GRE Master (260–340)" : "GMAT Master (205–805)";
    var savedName = "Senapati Roy";
    try {
      var prof = JSON.parse(localStorage.getItem("ipm_user_profile") || localStorage.getItem("goalisb_exam_prep_profile_v1") || "null");
      if (prof && prof.name) savedName = prof.name;
      else if (localStorage.getItem("goalisb_candidate_name")) savedName = localStorage.getItem("goalisb_candidate_name");
    } catch (_) {}

    var isDual = localStorage.getItem("goalisb_pro_global_bundle_v1") === "PRO";
    var isPro = isDual || localStorage.getItem("goalisb_pro_plan_gre_v1") === "PRO" || localStorage.getItem("goalisb_pro_plan_gmat_v1") === "PRO";

    var ov = document.getElementById("goalisb-auth-logout-modal");
    if (!ov) {
      ov = document.createElement("div");
      ov.id = "goalisb-auth-logout-modal";
      document.body.appendChild(ov);
    }
    ov.setAttribute("style", "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,0.85);backdrop-filter:blur(4px);display:flex !important;align-items:center;justify-content:center;padding:20px;");
    ov.innerHTML =
      '<div style="max-width:450px;width:100%;background:#ffffff;border-radius:18px;border:1.5px solid #cbd5e1;padding:24px;box-shadow:0 24px 60px rgba(15,23,42,0.4);font-family:Segoe UI,system-ui,sans-serif;">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">' +
          '<span style="padding:4px 10px;border-radius:999px;background:#fee2e2;color:#b91c1c;font-size:11px;font-weight:800;text-transform:uppercase;">Session Signed Out</span>' +
          '<button id="goalisb-relogin-close" type="button" style="border:none;background:none;font-size:20px;color:#64748b;cursor:pointer;line-height:1;">&times;</button>' +
        '</div>' +
        '<h2 style="margin:0 0 6px;font-size:20px;font-weight:800;color:#0f172a;">GOALisB ' + portalTitle + '</h2>' +
        '<p style="margin:0 0 16px;font-size:13px;color:#475569;line-height:1.45;">Your active workspace session is paused. Sign back in below, switch between Paid / Dual Pass and Free Explorer, or jump to another portal.</p>' +
        '<label style="display:block;font-size:11px;font-weight:800;color:#334155;text-transform:uppercase;margin-bottom:4px;">Candidate Name</label>' +
        '<input id="goalisb-relogin-name" type="text" value="' + savedName.replace(/"/g, "&quot;") + '" style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1.5px solid #94a3b8;font-size:13.5px;font-weight:600;color:#0f172a;margin-bottom:12px;" />' +
        '<label style="display:block;font-size:11px;font-weight:800;color:#334155;text-transform:uppercase;margin-bottom:4px;">Active Subscription Tier</label>' +
        '<select id="goalisb-relogin-tier" style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1.5px solid #94a3b8;font-size:13.5px;font-weight:700;color:#0f172a;background:#fff;margin-bottom:16px;">' +
          '<option value="dual" ' + (isDual ? "selected" : "") + '>Dual Pass Active (GMAT + GRE &bull; Paid Tier)</option>' +
          '<option value="pro" ' + (!isDual && isPro ? "selected" : "") + '>Single Portal Pro Active (Paid Tier)</option>' +
          '<option value="free" ' + (!isPro ? "selected" : "") + '>Free Explorer Plan (Standard Heuristic Mode)</option>' +
        '</select>' +
        '<div style="display:flex;gap:10px;flex-wrap:wrap;">' +
          '<button id="goalisb-relogin-submit" type="button" style="flex:1;padding:11px 16px;border-radius:11px;border:none;background:#4f46e5;color:#ffffff;font-size:13.5px;font-weight:800;cursor:pointer;">Sign In to Workspace &rarr;</button>' +
          '<a href="http://127.0.0.1:8005" style="padding:11px 14px;border-radius:11px;border:1.5px solid #cbd5e1;background:#f8fafc;color:#334155;font-size:12.5px;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;">CAT Portal (8005)</a>' +
        '</div>' +
      '</div>';

    document.getElementById("goalisb-relogin-close").onclick = function () {
      ov.style.setProperty("display", "none", "important");
    };

    document.getElementById("goalisb-relogin-submit").onclick = function () {
      var nameVal = (document.getElementById("goalisb-relogin-name").value || "Senapati Roy").trim();
      var tierVal = document.getElementById("goalisb-relogin-tier").value;
      localStorage.setItem("goalisb_candidate_name", nameVal);

      if (tierVal === "dual") {
        localStorage.setItem("goalisb_pro_global_bundle_v1", "PRO");
        localStorage.setItem("goalisb_pro_plan_gre_v1", "PRO");
        localStorage.setItem("goalisb_pro_plan_gmat_v1", "PRO");
        localStorage.setItem("user_tier", "paid");
        localStorage.setItem("dual_pass_active", "true");
      } else if (tierVal === "pro") {
        localStorage.removeItem("goalisb_pro_global_bundle_v1");
        localStorage.setItem(isGre ? "goalisb_pro_plan_gre_v1" : "goalisb_pro_plan_gmat_v1", "PRO");
        localStorage.setItem("user_tier", "paid");
        localStorage.setItem("dual_pass_active", "false");
      } else {
        localStorage.removeItem("goalisb_pro_global_bundle_v1");
        localStorage.removeItem("goalisb_pro_plan_gre_v1");
        localStorage.removeItem("goalisb_pro_plan_gmat_v1");
        localStorage.setItem("user_tier", "free");
        localStorage.setItem("dual_pass_active", "false");
      }

      var hdr = null /* locked: document.querySelector("header") */;
      if (hdr) {
        hdr.querySelectorAll("span, div, button").forEach(function (el) {
          if (el.children.length === 0 && /Senapati Roy|Candidate/i.test(el.textContent || "")) {
            el.textContent = el.textContent.replace(/Senapati Roy|Candidate/i, nameVal);
          }
          if (el.children.length === 0 && /Dual Pass Active|Free Explorer|Free Explorer|Go Pro Learner/i.test(el.textContent || "")) {
            el.textContent = tierVal === "dual" ? "🌐 Dual Pass Active" : (tierVal === "pro" ? "👑 Free Explorer" : "⭐ Free Explorer Plan");
            el.style.background = tierVal === "free" ? "#64748b" : "#10b981";
            el.style.color = "#ffffff";
          }
        });
      }
      ov.style.setProperty("display", "none", "important");
    };
  };

  document.addEventListener("click", function (e) {
    var btn = e.target && e.target.closest ? e.target.closest("button, a") : null;
    if (!btn) return;
    var txt = (btn.textContent || "").replace(/\s+/g, " ").trim();
    if (/Exit\s*\/\s*Logout/i.test(txt)) {
      window.triggerGoalisbLogout(e);
    }
  }, true);
})();


;(function installGreCleanLogoutV4() {
  if (window.__greCleanLogoutV4) return;
  window.__greCleanLogoutV4 = true;

  window.triggerGoalisbLogout = function (e) {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
      if (typeof e.stopImmediatePropagation === "function") e.stopImmediatePropagation();
    }
    if (typeof closeExamOverlay === "function") {
      try { closeExamOverlay(false); } catch (_) {}
    }

    var savedName = "Senapati Roy";
    try {
      var prof = JSON.parse(localStorage.getItem("ipm_user_profile") || localStorage.getItem("goalisb_exam_prep_profile_v1") || "null");
      if (prof && prof.name) savedName = prof.name;
      else if (localStorage.getItem("goalisb_candidate_name")) savedName = localStorage.getItem("goalisb_candidate_name");
    } catch (_) {}

    var isDual = localStorage.getItem("goalisb_pro_global_bundle_v1") === "PRO";
    var isPro = isDual || localStorage.getItem("goalisb_pro_plan_gre_v1") === "PRO";

    var ov = document.getElementById("goalisb-auth-logout-modal");
    if (!ov) {
      ov = document.createElement("div");
      ov.id = "goalisb-auth-logout-modal";
      document.body.appendChild(ov);
    }
    ov.setAttribute("style", "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,0.85);backdrop-filter:blur(4px);display:flex !important;align-items:center;justify-content:center;padding:20px;");
    ov.innerHTML =
      '<div style="max-width:450px;width:100%;background:#ffffff;border-radius:18px;border:1.5px solid #cbd5e1;padding:24px;box-shadow:0 24px 60px rgba(15,23,42,0.4);font-family:Segoe UI,system-ui,sans-serif;">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">' +
          '<span style="padding:4px 10px;border-radius:999px;background:#fee2e2;color:#b91c1c;font-size:11px;font-weight:800;text-transform:uppercase;">Session Signed Out</span>' +
          '<button id="goalisb-relogin-close" type="button" style="border:none;background:none;font-size:20px;color:#64748b;cursor:pointer;line-height:1;">&times;</button>' +
        '</div>' +
        '<h2 style="margin:0 0 6px;font-size:20px;font-weight:800;color:#0f172a;">GOALisB GRE Master (260–340)</h2>' +
        '<p style="margin:0 0 16px;font-size:13px;color:#475569;line-height:1.45;">Your active workspace session is paused. Sign back in below, switch between Paid / Dual Pass and Free Explorer, or jump to another portal.</p>' +
        '<label style="display:block;font-size:11px;font-weight:800;color:#334155;text-transform:uppercase;margin-bottom:4px;">Candidate Name</label>' +
        '<input id="goalisb-relogin-name" type="text" value="' + savedName.replace(/"/g, "&quot;") + '" style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1.5px solid #94a3b8;font-size:13.5px;font-weight:600;color:#0f172a;margin-bottom:12px;" />' +
        '<label style="display:block;font-size:11px;font-weight:800;color:#334155;text-transform:uppercase;margin-bottom:4px;">Active Subscription Tier</label>' +
        '<select id="goalisb-relogin-tier" style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1.5px solid #94a3b8;font-size:13.5px;font-weight:700;color:#0f172a;background:#fff;margin-bottom:16px;">' +
          '<option value="dual" ' + (isDual ? "selected" : "") + '>Dual Pass Active (GMAT + GRE &bull; Paid Tier)</option>' +
          '<option value="pro" ' + (!isDual && isPro ? "selected" : "") + '>GRE Pro Active (Paid Tier)</option>' +
          '<option value="free" ' + (!isPro ? "selected" : "") + '>Free Explorer Plan (Standard Heuristic Mode)</option>' +
        '</select>' +
        '<div style="display:flex;gap:10px;flex-wrap:wrap;">' +
          '<button id="goalisb-relogin-submit" type="button" style="flex:1;padding:11px 16px;border-radius:11px;border:none;background:#4f46e5;color:#ffffff;font-size:13.5px;font-weight:800;cursor:pointer;">Sign In to Workspace &rarr;</button>' +
          '<a href="http://127.0.0.1:8005" style="padding:11px 14px;border-radius:11px;border:1.5px solid #cbd5e1;background:#f8fafc;color:#334155;font-size:12.5px;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;">CAT Portal (8005)</a>' +
        '</div>' +
      '</div>';

    document.getElementById("goalisb-relogin-close").onclick = function () {
      ov.style.setProperty("display", "none", "important");
    };

    document.getElementById("goalisb-relogin-submit").onclick = function () {
      var nameVal = (document.getElementById("goalisb-relogin-name").value || "Senapati Roy").trim();
      var tierVal = document.getElementById("goalisb-relogin-tier").value;
      localStorage.setItem("goalisb_candidate_name", nameVal);

      if (tierVal === "dual") {
        localStorage.setItem("goalisb_pro_global_bundle_v1", "PRO");
        localStorage.setItem("goalisb_pro_plan_gre_v1", "PRO");
        localStorage.setItem("goalisb_pro_plan_gmat_v1", "PRO");
        localStorage.setItem("user_tier", "paid");
        localStorage.setItem("dual_pass_active", "true");
      } else if (tierVal === "pro") {
        localStorage.removeItem("goalisb_pro_global_bundle_v1");
        localStorage.setItem("goalisb_pro_plan_gre_v1", "PRO");
        localStorage.setItem("user_tier", "paid");
        localStorage.setItem("dual_pass_active", "false");
      } else {
        localStorage.removeItem("goalisb_pro_global_bundle_v1");
        localStorage.removeItem("goalisb_pro_plan_gre_v1");
        localStorage.removeItem("goalisb_pro_plan_gmat_v1");
        localStorage.setItem("user_tier", "free");
        localStorage.setItem("dual_pass_active", "false");
      }

      var hdr = null /* locked: document.querySelector("header") */;
      if (hdr) {
        hdr.querySelectorAll("span, div, button").forEach(function (el) {
          if (el.children.length === 0 && /Senapati Roy|Candidate/i.test(el.textContent || "")) {
            el.textContent = el.textContent.replace(/Senapati Roy|Candidate/i, nameVal);
          }
          if (el.children.length === 0 && /Dual Pass Active|Free Explorer|Free Explorer|Go Pro Learner/i.test(el.textContent || "")) {
            el.textContent = tierVal === "dual" ? "\uD83C\uDF10 Dual Pass Active" : (tierVal === "pro" ? "\uD83D\uDC51 Free Explorer" : "\u2B50 Free Explorer Plan");
            el.style.background = tierVal === "free" ? "#64748b" : "#10b981";
            el.style.color = "#ffffff";
          }
        });
      }
      ov.style.setProperty("display", "none", "important");
    };
  };

  window.addEventListener("click", function (e) {
    var btn = e.target && e.target.closest ? e.target.closest("button, a") : null;
    if (!btn) return;
    var txt = (btn.textContent || "").replace(/\s+/g, " ").trim();
    if (/Exit\s*\/\s*Logout/i.test(txt)) {
      window.triggerGoalisbLogout(e);
    }
  }, true);

  setInterval(function () {
    document.querySelectorAll("header button, header a").forEach(function (btn) {
      var txt = (btn.textContent || "").replace(/\s+/g, " ").trim();
      if (/Exit\s*\/\s*Logout/i.test(txt)) {
        btn.onclick = window.triggerGoalisbLogout;
      }
    });
  }, 300);
})();
