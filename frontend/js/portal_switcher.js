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

    const nextHtml = ``;

    if (bar.innerHTML !== nextHtml) bar.innerHTML = nextHtml;
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", window.renderGoalisbPortalBar);
  } else {
    window.renderGoalisbPortalBar();
  }
  window.addEventListener("storage", window.renderGoalisbPortalBar);
})();
