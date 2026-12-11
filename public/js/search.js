/* Global instant search using Python /api/search with static JSON fallback */
(function () {
  let debounceTimer = null;
  let localIndexPromise = null;

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text || "";
    return div.innerHTML;
  }

  async function buildStaticIndex() {
    if (!localIndexPromise) {
      localIndexPromise = Promise.all([
        fetch("/data/azure.json").then((r) => r.json()).catch(() => []),
        fetch("/data/aws.json").then((r) => r.json()).catch(() => []),
        fetch("/data/gcp.json").then((r) => r.json()).catch(() => []),
        fetch("/data/ai_tools.json").then((r) => r.json()).catch(() => []),
        fetch("/data/sdlc.json").then((r) => r.json()).catch(() => []),
        fetch("/data/projects.json").then((r) => r.json()).catch(() => []),
      ]).then(([az, aws, gcp, ai, sdlc, proj]) => {
        const items = [];
        [...az, ...aws, ...gcp, ...ai].forEach((s) =>
          items.push({
            type: "service",
            title: s.name,
            subtitle: `${s.provider_label} • ${s.category}`,
            provider: s.provider,
            url: `/service/${s.id}`,
            blob: `${s.name} ${s.category} ${s.beginner_definition}`.toLowerCase(),
          })
        );
        sdlc.forEach((st) =>
          items.push({
            type: "sdlc",
            title: `Stage ${st.stage_number}: ${st.title}`,
            subtitle: "Complete Automated SDLC",
            provider: "ai_tools",
            url: `/sdlc#${st.id}`,
            blob: `${st.title} ${st.purpose}`.toLowerCase(),
          })
        );
        proj.forEach((p) =>
          items.push({
            type: "project",
            title: p.title,
            subtitle: `Real-World Project • ${(p.clouds || []).join(", ")}`,
            provider: (p.clouds && p.clouds[0] ? p.clouds[0].toLowerCase() : "ai_tools"),
            url: `/projects#${p.id}`,
            blob: `${p.title} ${p.summary}`.toLowerCase(),
          })
        );
        return items;
      });
    }
    return localIndexPromise;
  }

  async function runSearch(q) {
    try {
      const res = await fetch(`/api/search?q=${encodeURIComponent(q)}&limit=12`);
      if (res.ok) {
        const data = await res.json();
        return data.results || [];
      }
    } catch (_) {
      // Fallback below
    }
    const idx = await buildStaticIndex();
    const ql = q.toLowerCase();
    return idx.filter((i) => i.blob.includes(ql)).slice(0, 12);
  }

  document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("global-search-input");
    const dropdown = document.getElementById("global-search-results");
    if (!input || !dropdown) return;

    input.addEventListener("input", () => {
      const q = input.value.trim();
      clearTimeout(debounceTimer);
      if (q.length < 2) {
        dropdown.classList.remove("open");
        dropdown.innerHTML = "";
        return;
      }

      debounceTimer = setTimeout(async () => {
        const results = await runSearch(q);
        if (!results.length) {
          dropdown.innerHTML =
            '<div class="search-result-item">No matching services, SDLC stages, or modules found.</div>';
        } else {
          dropdown.innerHTML = results
            .map(
              (item) => `
              <a class="search-result-item" href="${escapeHtml(item.url)}">
                <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;">
                  <strong>${escapeHtml(item.title)}</strong>
                  <span class="badge badge-${escapeHtml(item.provider || "neutral")}">${escapeHtml(item.type)}</span>
                </div>
                <div style="font-size:0.8rem;color:var(--text-muted);margin-top:2px;">
                  ${escapeHtml(item.subtitle)}
                </div>
              </a>`
            )
            .join("");
        }
        dropdown.classList.add("open");
      }, 200);
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".global-search-wrap")) {
        dropdown.classList.remove("open");
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement.tagName !== "INPUT" && document.activeElement.tagName !== "TEXTAREA") {
        e.preventDefault();
        input.focus();
      } else if (e.key === "Escape") {
        dropdown.classList.remove("open");
      }
    });
  });
})();
