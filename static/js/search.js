/* Global instant search and client-side filter enhancements */
(function () {
  let debounceTimer = null;

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text || "";
    return div.innerHTML;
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
        try {
          const res = await fetch(`/api/search?q=${encodeURIComponent(q)}&limit=12`);
          if (!res.ok) return;
          const data = await res.json();
          if (!data.results || data.results.length === 0) {
            dropdown.innerHTML =
              '<div class="search-result-item">No matching services, SDLC stages, or modules found.</div>';
          } else {
            dropdown.innerHTML = data.results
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
        } catch (_) {
          // Graceful fallback if offline
        }
      }, 220);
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
