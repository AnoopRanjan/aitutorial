/* Core UI controller: Light-first theme toggle, mobile sidebar, code copy, tabs, Mermaid & Chart.js */
(function () {
  const THEME_KEY = "acaa_theme_v1";

  function applyTheme(theme) {
    const resolved = theme === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", resolved);
    try {
      localStorage.setItem(THEME_KEY, resolved);
    } catch (_) {
      // Ignore storage error
    }
    const btn = document.getElementById("theme-toggle-btn");
    if (btn) {
      btn.textContent = resolved === "light" ? "🌙 Dark Mode" : "☀️ Light Mode";
      btn.setAttribute("aria-label", `Switch to ${resolved === "light" ? "dark" : "light"} mode`);
    }
  }

  function initTheme() {
    let saved = "light";
    try {
      saved = localStorage.getItem(THEME_KEY) || "light";
    } catch (_) {
      saved = "light";
    }
    applyTheme(saved);
  }

  function initDynamicVisuals() {
    if (window.mermaid) {
      const theme = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "default";
      window.mermaid.initialize({ startOnLoad: false, theme, securityLevel: "strict" });
      const nodes = document.querySelectorAll(".mermaid");
      if (nodes.length > 0 && typeof window.mermaid.run === "function") {
        window.mermaid.run({ nodes }).catch(() => {});
      }
    }

    const chartCanvas = document.getElementById("catalogue-chart");
    if (chartCanvas && window.Chart && !chartCanvas.dataset.rendered) {
      chartCanvas.dataset.rendered = "1";
      const azure = parseInt(chartCanvas.dataset.azure || "0", 10);
      const aws = parseInt(chartCanvas.dataset.aws || "0", 10);
      const gcp = parseInt(chartCanvas.dataset.gcp || "0", 10);
      const ai = parseInt(chartCanvas.dataset.ai || "0", 10);

      new window.Chart(chartCanvas, {
        type: "bar",
        data: {
          labels: ["Microsoft Azure", "Amazon AWS", "Google Cloud", "Independent AI"],
          datasets: [
            {
              label: "Verified Modules",
              data: [azure, aws, gcp, ai],
              backgroundColor: ["#0078D4", "#FF9900", "#4285F4", "#7C3AED"],
              borderRadius: 8,
            },
          ],
        },
        options: {
          responsive: true,
          plugins: { legend: { display: false } },
          scales: { y: { beginAtZero: true } },
        },
      });
    }
  }

  initTheme();

  document.addEventListener("DOMContentLoaded", () => {
    initTheme();

    const themeBtn = document.getElementById("theme-toggle-btn");
    if (themeBtn) {
      themeBtn.addEventListener("click", () => {
        const current = document.documentElement.getAttribute("data-theme") || "light";
        applyTheme(current === "light" ? "dark" : "light");
      });
    }

    const sidebar = document.getElementById("academy-sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    const toggleBtn = document.getElementById("menu-toggle-btn");
    function setSidebar(open) {
      if (!sidebar || !backdrop) return;
      sidebar.classList.toggle("open", open);
      backdrop.classList.toggle("open", open);
    }
    if (toggleBtn) {
      toggleBtn.addEventListener("click", () => setSidebar(!sidebar.classList.contains("open")));
    }
    if (backdrop) {
      backdrop.addEventListener("click", () => setSidebar(false));
    }

    // Highlight active sidebar link matching current path
    const path = window.location.pathname.replace(/\.html$/, "") || "/";
    document.querySelectorAll(".sidebar-nav .nav-link").forEach((link) => {
      const href = (link.getAttribute("href") || "").replace(/\.html$/, "") || "/";
      link.classList.toggle("active", href === path);
    });

    document.addEventListener("click", async (e) => {
      const copyBtn = e.target.closest(".copy-btn");
      if (copyBtn) {
        const wrap = copyBtn.closest(".code-block-wrap");
        const codeEl = wrap ? wrap.querySelector("pre") : null;
        if (!codeEl) return;
        try {
          await navigator.clipboard.writeText(codeEl.textContent || "");
          const orig = copyBtn.textContent;
          copyBtn.textContent = "Copied!";
          setTimeout(() => {
            copyBtn.textContent = orig;
          }, 1500);
        } catch (_) {
          copyBtn.textContent = "Copy";
        }
        return;
      }

      const tabBtn = e.target.closest(".tab-btn");
      if (tabBtn) {
        const group = tabBtn.closest("[data-tab-group]");
        const targetId = tabBtn.getAttribute("data-tab-target");
        if (!group || !targetId) return;
        group.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        group.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        tabBtn.classList.add("active");
        const target = group.querySelector(`#${targetId}`);
        if (target) target.classList.add("active");
      }
    });

    initDynamicVisuals();
  });

  window.AcademyUI = { initDynamicVisuals };
})();
