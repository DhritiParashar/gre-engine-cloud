(function () {
  const ENGINES = [
    { k: "GMAT", l: "GMAT Focus", s: "205–805 Scale", port: "8006", prod: "https://gmat-engine-cloud.onrender.com", match: ["gmat-engine", "gmat_engine"] },
    { k: "GRE",  l: "GRE General", s: "260–340 + AWA", port: "8007", prod: "https://gre-engine-cloud.onrender.com",  match: ["gre-engine", "gre_engine"] }
  ];

  function detectActiveKey() {
    const port = String(window.location.port || "");
    if (port === "8006") return "GMAT";
    if (port === "8007") return "GRE";
    const host = String(window.location.hostname || "").toLowerCase();
    const byHost = ENGINES.find(e => e.match.some(m => host.includes(m)));
    if (byHost) return byHost.k;
    return /GRE/i.test(document.title || "") ? "GRE" : "GMAT";
  }

  window.renderGoalisbPortalBar = function () {
    const h = document.querySelector("header");
    if (!h || !h.parentNode) return;
    const inside = h.querySelector("#goalisb-7engine-bar");
    if (inside) inside.remove();

    let bar = document.getElementById("goalisb-7engine-bar");
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "goalisb-7engine-bar";
      bar.style.cssText = "background:#0f172a;color:#e2e8f0;border-bottom:1px solid #1e293b;padding:6px 16px;font-size:11px;position:relative;z-index:60;";
      h.parentNode.insertBefore(bar, h);
    }

    const loc = ["127.0.0.1", "localhost"].includes(window.location.hostname);
    const dual = localStorage.getItem("goalisb_pro_global_bundle_v1") === "PRO";
    const cur = detectActiveKey();

    const nextHtml = `<div style="max-width:80rem;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;"><div style="display:flex;align-items:center;gap:6px;font-weight:800;color:#cbd5e1;"><span style="padding:2px 8px;border-radius:4px;background:#4f46e5;color:#fff;font-size:10px;">GOALisB</span><span>Global Grad Suite (GMAT + GRE):</span></div><div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">${ENGINES.map(e => {
      const act = e.k === cur;
      const href = loc ? `http://127.0.0.1:${e.port}` : e.prod;
      const sfx = (dual && !act) ? "?dual_pass_sync=1" : "";
      const bg = act ? "background:#10b981;color:#020617;" : "background:#1e293b;color:#e2e8f0;border:1px solid #334155;";
      const ring = dual ? "box-shadow:0 0 0 1.5px #fbbf24;" : "";
      const badge = (dual && !act) ? `<span style="margin-left:4px;padding:1px 6px;border-radius:999px;background:#fbbf24;color:#0f172a;font-size:9px;font-weight:900;">DUAL PASS</span>` : "";
      return `<a href="${href}${sfx}" style="padding:3px 12px;border-radius:9999px;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;gap:5px;${bg}${ring}"><span>${e.l}</span><span style="opacity:.8;font-weight:400;font-size:10px;">(${e.s})</span>${badge}</a>`;
    }).join("")}</div></div>`;

    if (bar.innerHTML !== nextHtml) bar.innerHTML = nextHtml;
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", window.renderGoalisbPortalBar);
  } else {
    window.renderGoalisbPortalBar();
  }
  window.addEventListener("storage", window.renderGoalisbPortalBar);
})();
