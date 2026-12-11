/* Pure HTML/CSS/JS client-side renderer for all static Academy pages (data/*.json) */
(function () {
  function esc(val) {
    const div = document.createElement("div");
    div.textContent = val == null ? "" : String(val);
    return div.innerHTML;
  }

  function cap(val) {
    const s = String(val || "");
    return s ? s.charAt(0).toUpperCase() + s.slice(1) : "";
  }

  async function loadJson(file) {
    const res = await fetch(`/data/${file}`);
    if (!res.ok) throw new Error(`Failed to load /data/${file}`);
    return res.json();
  }

  function finishRender() {
    if (window.AcademyProgress) window.AcademyProgress.refreshUI();
    if (window.AcademyUI) window.AcademyUI.initDynamicVisuals();
  }

  function keepFocus(id, pos) {
    const el = document.getElementById(id);
    if (el) {
      el.focus();
      if (typeof el.setSelectionRange === "function") el.setSelectionRange(pos, pos);
    }
  }

  function renderCodeBlock(label, code) {
    return `
      <div class="code-block-wrap">
        <div class="code-toolbar">
          <span>${esc(label)}</span>
          <button type="button" class="copy-btn">Copy</button>
        </div>
        <pre class="code-pre"><code>${esc(code)}</code></pre>
      </div>`;
  }

  async function renderHome(root) {
    const [az, aws, gcp, ai, roadmap, projects, videos, sdlc] = await Promise.all([
      loadJson("azure.json"),
      loadJson("aws.json"),
      loadJson("gcp.json"),
      loadJson("ai_tools.json"),
      loadJson("roadmap.json"),
      loadJson("projects.json"),
      loadJson("videos.json"),
      loadJson("sdlc.json"),
    ]);

    const totalServices = az.length + aws.length + gcp.length + ai.length;
    const featuredVideos = videos.filter((v) => v.video_available).slice(0, 3);
    const featuredProjects = projects.slice(0, 6);
    const sdlcPreview = sdlc.slice(0, 6);

    root.innerHTML = `
      <section class="hero-card">
        <div class="hero-eyebrow">Enterprise AI Cloud Architecture • Static Edge UI + Python Video Engine</div>
        <h1 class="hero-title">AI Cloud Architecture &amp; Automation Academy</h1>
        <p class="hero-subtitle">
          <strong>From Idea to Production — Master the Future of AI-Powered Software Engineering.</strong>
          Master how AI automates the complete 20-stage software development lifecycle across Microsoft Azure, Amazon AWS, Google Cloud, and Independent AI ecosystems.
        </p>
        <div class="hero-actions">
          <a href="/roadmap" class="btn btn-primary">Start ${esc(roadmap.total_hours)}-Hour Roadmap</a>
          <a href="/sdlc" class="btn btn-outline">Explore 20-Stage Automated SDLC</a>
          <a href="/comparison" class="btn btn-outline">Multi-Cloud Comparison</a>
          <a href="/videos" class="btn btn-outline">Official Video Library (Python)</a>
        </div>
      </section>

      <section class="grid grid-4" style="margin-bottom:1.5rem;">
        <a href="/azure" class="card card-interactive card-azure" style="color:inherit;text-decoration:none;">
          <div class="stat-label" style="color:var(--azure);">Microsoft Azure</div>
          <div class="stat-value">${az.length}</div>
          <div style="font-size:0.86rem;color:var(--text-secondary);">Foundry, OpenAI, Agent Framework, Fabric, AKS &amp; DevSecOps</div>
        </a>
        <a href="/aws" class="card card-interactive card-aws" style="color:inherit;text-decoration:none;">
          <div class="stat-label" style="color:var(--aws);">Amazon AWS</div>
          <div class="stat-value">${aws.length}</div>
          <div style="font-size:0.86rem;color:var(--text-secondary);">Bedrock, AgentCore, Nova, Strands SDK, Kiro, Lambda &amp; CDK</div>
        </a>
        <a href="/gcp" class="card card-interactive card-gcp" style="color:inherit;text-decoration:none;">
          <div class="stat-label" style="color:var(--gcp);">Google Cloud</div>
          <div class="stat-value">${gcp.length}</div>
          <div style="font-size:0.86rem;color:var(--text-secondary);">Vertex AI, Gemini, ADK, Agent Engine, Antigravity &amp; Cloud Run</div>
        </a>
        <a href="/ai-tools" class="card card-interactive card-ai_tools" style="color:inherit;text-decoration:none;">
          <div class="stat-label" style="color:var(--ai-purple);">Independent AI</div>
          <div class="stat-value">${ai.length}</div>
          <div style="font-size:0.86rem;color:var(--text-secondary);">Coding Agents, Frameworks, MCP/A2A, Vector DBs &amp; AIOps</div>
        </a>
      </section>

      <section class="grid grid-2" style="margin-bottom:1.5rem;">
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.75rem;">
            <h2 style="margin:0;font-size:1.15rem;">Interactive Learning Dashboard</h2>
            <a href="/quiz" class="btn btn-outline btn-sm">Take Assessment</a>
          </div>
          <div class="grid grid-2" style="margin-bottom:1rem;">
            <div style="background:var(--bg-subtle);padding:0.85rem;border-radius:var(--radius-sm);">
              <div class="stat-label">Completed Modules</div>
              <div class="stat-value" id="dashboard-completed-count">0</div>
            </div>
            <div style="background:var(--bg-subtle);padding:0.85rem;border-radius:var(--radius-sm);">
              <div class="stat-label">Bookmarked Items</div>
              <div class="stat-value" id="dashboard-bookmark-count">0</div>
            </div>
          </div>
          <h3 style="margin:0 0 0.45rem;font-size:0.95rem;">Your Saved Bookmarks</h3>
          <div id="dashboard-bookmarks-list" style="display:flex;flex-wrap:wrap;gap:0.4rem;"></div>
        </div>
        <div class="card">
          <h2 style="margin:0 0 0.75rem;font-size:1.15rem;">Verified Curriculum Coverage (${totalServices} Services &amp; Tools)</h2>
          <canvas id="catalogue-chart" height="155" data-azure="${az.length}" data-aws="${aws.length}" data-gcp="${gcp.length}" data-ai="${ai.length}"></canvas>
        </div>
      </section>

      <section class="card" style="margin-bottom:1.5rem;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.75rem;">
          <div>
            <h2 style="margin:0;font-size:1.15rem;">AI-Automated Software Development Lifecycle (Stages 1–20)</h2>
            <p style="margin:0.2rem 0 0;color:var(--text-secondary);font-size:0.9rem;">Beginner-friendly foundations paired with enterprise human-in-the-loop architecture gates.</p>
          </div>
          <a href="/sdlc" class="btn btn-primary btn-sm">View All 20 Stages</a>
        </div>
        <div class="diagram-box">
          <div class="mermaid">flowchart LR
  S1["1-3. Requirements &amp; Architecture"] --> S2["4-6. UI/UX, Frontend &amp; Python API"]
  S2 --> S3["7-11. DB, Auth, GenAI, RAG &amp; Agents"]
  S3 --> S4["12-14. Tests, AI Review &amp; Security"]
  S4 --> G1{"Human Gate: Security &amp; Infra"}
  G1 --> S5["15-18. IaC, Git, CI &amp; Cloud Deploy"]
  S5 --> S6["19-20. AIOps &amp; Remediation"]</div>
        </div>
        <div class="grid grid-3" style="margin-top:0.85rem;">
          ${sdlcPreview
            .map(
              (st) => `
            <a href="/sdlc#${esc(st.id)}" class="card card-interactive" style="color:inherit;text-decoration:none;padding:0.95rem;">
              <div class="badge-row" style="margin-bottom:0.4rem;">
                <span class="badge badge-ai_tools">Stage ${st.stage_number}</span>
                ${st.human_approval_required ? '<span class="badge badge-preview">Human Gate</span>' : ""}
              </div>
              <strong style="display:block;margin-bottom:0.25rem;">${esc(st.title)}</strong>
              <span style="font-size:0.84rem;color:var(--text-secondary);">${esc(st.purpose)}</span>
            </a>`
            )
            .join("")}
        </div>
      </section>

      <section style="margin-bottom:1.5rem;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.85rem;">
          <h2 style="margin:0;font-size:1.2rem;">Featured Official Training Videos</h2>
          <a href="/videos" class="btn btn-outline btn-sm">Open Video Library (${videos.length})</a>
        </div>
        <div class="grid grid-3">
          ${featuredVideos
            .map(
              (v) => `
            <div class="card">
              <div class="video-frame-wrap" style="margin-bottom:0.75rem;">
                <iframe src="https://www.youtube-nocookie.com/embed/${esc(v.youtube_id)}" title="${esc(v.title)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
              </div>
              <div class="badge-row" style="margin-bottom:0.4rem;">
                <span class="badge badge-${esc(v.provider)}">${esc(v.channel)}</span>
                <span class="badge badge-neutral">${esc(cap(v.difficulty))}</span>
              </div>
              <h3 style="margin:0 0 0.35rem;font-size:0.98rem;">${esc(v.title)}</h3>
              <a href="${esc(v.official_url)}" target="_blank" rel="noopener noreferrer" style="font-size:0.83rem;">Watch on YouTube ↗</a>
            </div>`
            )
            .join("")}
        </div>
      </section>

      <section>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.85rem;">
          <h2 style="margin:0;font-size:1.2rem;">Featured Real-World Enterprise Projects</h2>
          <a href="/projects" class="btn btn-outline btn-sm">Explore All ${projects.length} Projects</a>
        </div>
        <div class="grid grid-3">
          ${featuredProjects
            .map(
              (p) => `
            <div class="card card-interactive">
              <div class="badge-row" style="margin-bottom:0.45rem;">
                ${(p.clouds || []).map((c) => `<span class="badge badge-${esc(c.toLowerCase())}">${esc(c)}</span>`).join("")}
                <span class="badge badge-neutral">${esc(cap(p.difficulty))}</span>
              </div>
              <h3 style="margin:0 0 0.4rem;font-size:1rem;">${p.number}. ${esc(p.title)}</h3>
              <p style="margin:0 0 0.75rem;font-size:0.86rem;color:var(--text-secondary);">${esc(p.summary)}</p>
              <a href="/projects#${esc(p.id)}" class="btn btn-outline btn-sm">View Architecture &amp; Steps</a>
            </div>`
            )
            .join("")}
        </div>
      </section>
    `;
  }

  async function renderCatalogue(root, providerKey, title, subtitle, accent) {
    const fileMap = { azure: "azure.json", aws: "aws.json", gcp: "gcp.json", ai_tools: "ai_tools.json" };
    const services = await loadJson(fileMap[providerKey]);
    const categories = [...new Set(services.map((s) => s.category).filter(Boolean))];
    const params = new URLSearchParams(window.location.search);
    let q = params.get("q") || "";
    let selCat = params.get("category") || "all";
    let selDiff = params.get("difficulty") || "all";
    let selStatus = params.get("status") || "all";

    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = services.filter((s) => {
        if (selCat !== "all" && s.category.toLowerCase() !== selCat.toLowerCase()) return false;
        if (selDiff !== "all" && s.difficulty.toLowerCase() !== selDiff.toLowerCase()) return false;
        if (selStatus !== "all" && s.status_code.toLowerCase() !== selStatus.toLowerCase()) return false;
        if (ql) {
          const blob = `${s.name} ${s.category} ${s.beginner_definition} ${s.advanced_explanation} ${(s.key_features || []).join(" ")}`.toLowerCase();
          if (!blob.includes(ql)) return false;
        }
        return true;
      });

      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;">
            <span class="badge badge-${esc(accent)}">${esc(title)}</span>
            <span class="badge badge-neutral">${filtered.length} of ${services.length} shown</span>
          </div>
          <h1 class="hero-title" style="font-size:1.85rem;">${esc(title)}</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">${esc(subtitle)}</p>
        </section>

        <div class="filter-bar">
          <input id="cat-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Filter ${esc(title)} by name, feature, or use case..." />
          <select id="cat-sel" class="filter-select">
            <option value="all">All Categories</option>
            ${categories.map((c) => `<option value="${esc(c)}" ${selCat.toLowerCase() === c.toLowerCase() ? "selected" : ""}>${esc(c)}</option>`).join("")}
          </select>
          <select id="diff-sel" class="filter-select">
            <option value="all">All Levels</option>
            <option value="beginner" ${selDiff === "beginner" ? "selected" : ""}>Beginner</option>
            <option value="intermediate" ${selDiff === "intermediate" ? "selected" : ""}>Intermediate</option>
            <option value="advanced" ${selDiff === "advanced" ? "selected" : ""}>Advanced</option>
          </select>
          <select id="status-sel" class="filter-select">
            <option value="all">All Statuses</option>
            <option value="ga" ${selStatus === "ga" ? "selected" : ""}>Generally Available</option>
            <option value="preview" ${selStatus === "preview" ? "selected" : ""}>Preview</option>
            <option value="deprecated" ${selStatus === "deprecated" ? "selected" : ""}>Deprecated</option>
            <option value="retired" ${selStatus === "retired" ? "selected" : ""}>Retired / Shut Down</option>
          </select>
          <button type="button" id="cat-reset" class="btn btn-outline btn-sm">Reset</button>
        </div>

        ${
          filtered.length === 0
            ? '<div class="card"><h2 style="margin-top:0;">No matching services found</h2><p style="color:var(--text-secondary);">Try clearing a filter.</p></div>'
            : `<div class="grid grid-3">${filtered
                .map(
                  (svc) => `
              <article class="card card-interactive card-${esc(accent)}" style="display:flex;flex-direction:column;justify-content:space-between;gap:0.85rem;">
                <div>
                  <div class="badge-row" style="margin-bottom:0.55rem;">
                    <span class="badge badge-${esc(accent)}">${esc(svc.category)}</span>
                    <span class="badge badge-${esc(svc.status_code)}">${esc(svc.availability_status)}</span>
                    <span class="badge badge-neutral">${esc(cap(svc.difficulty))}</span>
                  </div>
                  <h2 style="margin:0 0 0.4rem;font-size:1.08rem;"><a href="/service/${esc(svc.id)}" style="color:var(--text-primary);">${esc(svc.name)}</a></h2>
                  <p style="margin:0;font-size:0.88rem;color:var(--text-secondary);">${esc(svc.beginner_definition)}</p>
                </div>
                <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap;padding-top:0.5rem;border-top:1px solid var(--border-subtle);">
                  <a href="/service/${esc(svc.id)}" class="btn btn-primary btn-sm">Study Card</a>
                  <div style="display:flex;gap:0.4rem;">
                    <button type="button" class="btn btn-outline btn-sm" data-bookmark-id="${esc(svc.id)}">☆ Bookmark</button>
                    <button type="button" class="btn btn-outline btn-sm" data-complete-id="${esc(svc.id)}">Mark Complete</button>
                  </div>
                </div>
              </article>`
                )
                .join("")}</div>`
        }
      `;

      document.getElementById("cat-q").addEventListener("input", (e) => {
        q = e.target.value;
        paint();
        const inp = document.getElementById("cat-q");
        if (inp) { inp.focus(); inp.setSelectionRange(q.length, q.length); }
      });
      document.getElementById("cat-sel").addEventListener("change", (e) => { selCat = e.target.value; paint(); });
      document.getElementById("diff-sel").addEventListener("change", (e) => { selDiff = e.target.value; paint(); });
      document.getElementById("status-sel").addEventListener("change", (e) => { selStatus = e.target.value; paint(); });
      document.getElementById("cat-reset").addEventListener("click", () => { q = ""; selCat = "all"; selDiff = "all"; selStatus = "all"; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderService(root) {
    const params = new URLSearchParams(window.location.search);
    let sid = params.get("id");
    if (!sid) {
      const m = window.location.pathname.match(/\/service\/([^/]+)/);
      sid = m ? decodeURIComponent(m[1]) : "";
    }
    const [az, aws, gcp, ai, videos] = await Promise.all([
      loadJson("azure.json"),
      loadJson("aws.json"),
      loadJson("gcp.json"),
      loadJson("ai_tools.json"),
      loadJson("videos.json"),
    ]);
    const svc = [...az, ...aws, ...gcp, ...ai].find((s) => s.id === sid);
    if (!svc) {
      root.innerHTML = '<div class="card"><h1>Service Not Found</h1><p>No matching cloud or AI tool found.</p><a href="/" class="btn btn-primary">Return Home</a></div>';
      return;
    }
    document.title = `${svc.name} (${svc.provider_label}) — AI Cloud Architecture & Automation Academy`;
    const relatedVideo = svc.video_id ? videos.find((v) => v.id === svc.video_id) : null;
    const providerPath = svc.provider === "ai_tools" ? "/ai-tools" : `/${svc.provider}`;

    root.innerHTML = `
      <nav aria-label="Breadcrumb" style="font-size:0.85rem;color:var(--text-muted);margin-bottom:0.85rem;">
        <a href="/">Home</a> / <a href="${esc(providerPath)}">${esc(svc.provider_label)}</a> / <span>${esc(svc.name)}</span>
      </nav>
      <section class="card card-${esc(svc.provider)}" style="margin-bottom:1.25rem;">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:1rem;">
          <div>
            <div class="badge-row" style="margin-bottom:0.6rem;">
              <span class="badge badge-${esc(svc.provider)}">${esc(svc.provider_label)}</span>
              <span class="badge badge-neutral">${esc(svc.category)}</span>
              <span class="badge badge-${esc(svc.status_code)}">${esc(svc.availability_status)}</span>
              <span class="badge badge-neutral">${esc(cap(svc.difficulty))}</span>
              <span class="badge badge-neutral">Verified: ${esc(svc.last_verified_date)}</span>
            </div>
            <h1 style="margin:0 0 0.5rem;font-size:1.85rem;">${esc(svc.name)}</h1>
            <p style="margin:0;color:var(--text-secondary);max-width:75ch;">${esc(svc.beginner_definition)}</p>
          </div>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;">
            <button type="button" class="btn btn-outline btn-sm" data-bookmark-id="${esc(svc.id)}">☆ Bookmark</button>
            <button type="button" class="btn btn-outline btn-sm" data-complete-id="${esc(svc.id)}">Mark Complete</button>
            <a href="${esc(svc.official_docs_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Official Docs ↗</a>
          </div>
        </div>
      </section>

      <div class="grid grid-2" style="margin-bottom:1.25rem;">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Advanced Technical &amp; Enterprise Explanation</h2>
          <p>${esc(svc.advanced_explanation)}</p>
          <h3 style="font-size:0.98rem;margin-bottom:0.35rem;">Why It Is Required</h3>
          <p style="margin-top:0;">${esc(svc.why_required)}</p>
          <h3 style="font-size:0.98rem;margin-bottom:0.35rem;">How It Works</h3>
          <p style="margin-top:0;margin-bottom:0;">${esc(svc.how_it_works)}</p>
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Architecture Diagram</h2>
          <div class="diagram-box"><div class="mermaid">${esc(svc.architecture_diagram)}</div></div>
          <div class="grid grid-3" style="gap:0.65rem;margin-top:0.75rem;">
            <div style="background:var(--azure-bg);padding:0.65rem;border-radius:var(--radius-sm);"><strong style="font-size:0.75rem;color:var(--azure);display:block;">Azure Equivalent</strong><span style="font-size:0.84rem;">${esc(svc.equivalents.azure)}</span></div>
            <div style="background:var(--aws-bg);padding:0.65rem;border-radius:var(--radius-sm);"><strong style="font-size:0.75rem;color:var(--aws);display:block;">AWS Equivalent</strong><span style="font-size:0.84rem;">${esc(svc.equivalents.aws)}</span></div>
            <div style="background:var(--gcp-bg);padding:0.65rem;border-radius:var(--radius-sm);"><strong style="font-size:0.75rem;color:var(--gcp);display:block;">GCP Equivalent</strong><span style="font-size:0.84rem;">${esc(svc.equivalents.gcp)}</span></div>
          </div>
        </section>
      </div>

      <div class="grid grid-2" style="margin-bottom:1.25rem;">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Key Features &amp; Enterprise Use Cases</h2>
          <h3 style="font-size:0.95rem;margin-bottom:0.3rem;">Key Features</h3>
          <ul>${(svc.key_features || []).map((f) => `<li>${esc(f)}</li>`).join("")}</ul>
          <h3 style="font-size:0.95rem;margin-bottom:0.3rem;">Enterprise Use Cases</h3>
          <ul style="margin-bottom:0;">${(svc.enterprise_use_cases || []).map((u) => `<li>${esc(u)}</li>`).join("")}</ul>
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Trade-Offs, Security &amp; Pricing</h2>
          <div class="grid grid-2" style="gap:0.75rem;">
            <div><h3 style="font-size:0.95rem;margin:0 0 0.3rem;color:var(--success);">Advantages</h3><ul style="margin:0;padding-left:1.1rem;">${(svc.advantages || []).map((a) => `<li>${esc(a)}</li>`).join("")}</ul></div>
            <div><h3 style="font-size:0.95rem;margin:0 0 0.3rem;color:var(--warning);">Limitations</h3><ul style="margin:0;padding-left:1.1rem;">${(svc.limitations || []).map((l) => `<li>${esc(l)}</li>`).join("")}</ul></div>
          </div>
          <h3 style="font-size:0.95rem;margin:0.85rem 0 0.25rem;">Security Considerations</h3>
          <p style="margin:0;">${esc(svc.security_considerations)}</p>
          <h3 style="font-size:0.95rem;margin:0.75rem 0 0.25rem;">Pricing Model Overview</h3>
          <p style="margin:0;">${esc(svc.pricing_model)}</p>
        </section>
      </div>

      <div class="grid grid-2" style="margin-bottom:1.25rem;">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Prerequisites &amp; Step-by-Step Implementation</h2>
          <h3 style="font-size:0.95rem;margin-bottom:0.3rem;">Prerequisites</h3>
          <ul>${(svc.prerequisites || []).map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
          <h3 style="font-size:0.95rem;margin-bottom:0.3rem;">Implementation Steps</h3>
          <ol style="margin-bottom:0;">${(svc.implementation_steps || []).map((s) => `<li>${esc(s)}</li>`).join("")}</ol>
        </section>
        <section class="card" data-tab-group>
          <h2 style="margin-top:0;font-size:1.1rem;">Code Examples</h2>
          <div class="tab-buttons">
            <button type="button" class="tab-btn active" data-tab-target="py-code-panel">Python</button>
            <button type="button" class="tab-btn" data-tab-target="cs-code-panel">C# (.NET)</button>
          </div>
          <div class="tab-panel active" id="py-code-panel">${renderCodeBlock("Python Example", svc.python_example)}</div>
          <div class="tab-panel" id="cs-code-panel">${renderCodeBlock("C# Example", svc.csharp_example)}</div>
        </section>
      </div>

      <div class="grid grid-2">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Official Training Video</h2>
          ${
            relatedVideo && relatedVideo.video_available
              ? `<div class="video-frame-wrap" style="margin-bottom:0.75rem;"><iframe src="https://www.youtube-nocookie.com/embed/${esc(relatedVideo.youtube_id)}" title="${esc(relatedVideo.title)}" loading="lazy" allowfullscreen></iframe></div>
                 <p style="margin:0 0 0.4rem;"><strong>${esc(relatedVideo.title)}</strong> — ${esc(relatedVideo.channel)}</p>
                 <a href="${esc(relatedVideo.official_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Watch on YouTube ↗</a>`
              : `<div class="video-unavailable"><p style="margin:0 0 0.5rem;"><strong>Video Library on Python Service:</strong> Browse verified embedded videos in the <a href="/videos">Official Video Library</a> or open official vendor links below.</p>
                 <div style="display:flex;gap:0.5rem;flex-wrap:wrap;"><a href="${esc(svc.official_docs_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Official Documentation ↗</a><a href="${esc(svc.official_training_video_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Official Channel ↗</a></div></div>`
          }
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Interview Q&amp;A, Practical Assignment &amp; Future Relevance</h2>
          ${(svc.interview_questions || []).map((qa) => `<details style="margin-bottom:0.6rem;padding:0.6rem 0.75rem;background:var(--bg-subtle);border-radius:var(--radius-sm);"><summary style="cursor:pointer;font-weight:600;">${esc(qa.question)}</summary><p style="margin:0.5rem 0 0;font-size:0.88rem;color:var(--text-secondary);">${esc(qa.answer)}</p></details>`).join("")}
          <h3 style="font-size:0.95rem;margin:0.85rem 0 0.25rem;">Practical Assignment</h3>
          <p style="margin:0;">${esc(svc.practical_assignment)}</p>
          <h3 style="font-size:0.95rem;margin:0.75rem 0 0.25rem;">Future Relevance</h3>
          <p style="margin:0;">${esc(svc.future_relevance)}</p>
        </section>
      </div>
    `;
  }

  async function renderRoadmap(root) {
    const roadmap = await loadJson("roadmap.json");
    root.innerHTML = `
      <section class="hero-card" style="padding:1.65rem 1.85rem;">
        <div class="badge-row" style="margin-bottom:0.6rem;">
          <span class="badge badge-ai_tools">Structured Curriculum</span>
          <span class="badge badge-ga" id="roadmap-hours-done">0 / ${roadmap.total_hours} hrs</span>
        </div>
        <h1 class="hero-title" style="font-size:1.85rem;">${roadmap.total_hours}-Hour AI Cloud Architecture Roadmap</h1>
        <p class="hero-subtitle">Check off tracks as you complete them. Progress persists in browser <code>localStorage</code>.</p>
        <div class="progress-track" style="max-width:560px;"><div class="progress-fill" id="roadmap-progress-bar" style="width:0%;"></div></div>
      </section>
      <div class="grid grid-2">
        ${roadmap.tracks
          .map(
            (t) => `
          <article class="card" data-roadmap-track="${esc(t.id)}" data-roadmap-hours="${t.hours}">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.75rem;">
              <div>
                <div class="badge-row" style="margin-bottom:0.4rem;">
                  <span class="badge badge-${esc(t.accent)}">${t.hours} Hours</span>
                  <span class="badge badge-neutral">${esc(cap(t.difficulty))}</span>
                </div>
                <h2 style="margin:0 0 0.35rem;font-size:1.1rem;">${t.order}. ${esc(t.title)}</h2>
              </div>
              <label style="display:flex;align-items:center;gap:0.35rem;font-size:0.84rem;font-weight:600;cursor:pointer;">
                <input type="checkbox" data-roadmap-track="${esc(t.id)}" /> Done
              </label>
            </div>
            <p style="margin:0.35rem 0 0.75rem;color:var(--text-secondary);font-size:0.9rem;">${esc(t.description)}</p>
            <ul style="margin:0 0 0.85rem;padding-left:1.15rem;font-size:0.87rem;">${(t.outcomes || []).map((o) => `<li>${esc(o)}</li>`).join("")}</ul>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap;padding-top:0.5rem;border-top:1px solid var(--border-subtle);">
              <span style="font-size:0.82rem;color:var(--text-muted);"><strong>Assessment:</strong> ${esc(t.assessment)}</span>
              <div style="display:flex;gap:0.4rem;flex-wrap:wrap;">
                ${t.video_step_url ? `<a href="${esc(t.video_step_url)}" class="btn btn-primary btn-sm">Step Videos ↗</a>` : ""}
                <a href="${esc(t.link)}" class="btn btn-outline btn-sm">Study Literature ↗</a>
              </div>
            </div>
          </article>`
          )
          .join("")}
      </div>
    `;
  }

  async function renderSdlc(root) {
    const stages = await loadJson("sdlc.json");
    root.innerHTML = `
      <section class="hero-card" style="padding:1.65rem 1.85rem;">
        <div class="badge-row" style="margin-bottom:0.6rem;">
          <span class="badge badge-ai_tools">End-to-End Lifecycle</span>
          <span class="badge badge-preview">Human-in-the-Loop Governance</span>
        </div>
        <h1 class="hero-title" style="font-size:1.85rem;">Complete 20-Stage AI-Automated SDLC</h1>
        <p class="hero-subtitle" style="margin-bottom:0;">From business requirements and UI wireframes to Python APIs, databases, RAG, testing, IaC, CI/CD, and AIOps with mandatory human approvals for sensitive and destructive changes.</p>
      </section>
      <section class="card" style="margin-bottom:1.5rem;">
        <h2 style="margin-top:0;font-size:1.15rem;">Human-in-the-Loop (HITL) Governance Boundaries</h2>
        <div class="diagram-box"><div class="mermaid">flowchart TD
  AI["AI Agent Generates Specs, Code, Tests, &amp; IaC Plan"] --> Gate1{"Gate 1: Auth, Data Schema &amp; Security Policy"}
  Gate1 -->|Approved by Lead/SecOps| CI["Automated CI: Lint, Unit, E2E, SAST, Trivy"]
  CI --> Gate2{"Gate 2: Production Deploy &amp; Destructive Infra Change"}
  Gate2 -->|Approved by Release Owner| Prod["Canary / Blue-Green Production Rollout"]
  Prod --> AIOps["AIOps Telemetry &amp; Remediation Draft"]
  AIOps --> Gate3{"Gate 3: Rollback or DB Failover Approval"}</div></div>
      </section>
      <div style="display:flex;flex-direction:column;gap:1.15rem;">
        ${stages
          .map(
            (st) => `
          <article class="card" id="${esc(st.id)}">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.75rem;margin-bottom:0.6rem;">
              <div>
                <div class="badge-row" style="margin-bottom:0.4rem;">
                  <span class="badge badge-ai_tools">Stage ${st.stage_number}</span>
                  <span class="badge badge-neutral">${esc(cap(st.difficulty))}</span>
                  ${st.human_approval_required ? '<span class="badge badge-preview">Human Approval Required</span>' : '<span class="badge badge-ga">AI-Assisted / Automated</span>'}
                </div>
                <h2 style="margin:0;font-size:1.25rem;">${esc(st.title)}</h2>
              </div>
              <div style="display:flex;gap:0.4rem;">
                <button type="button" class="btn btn-outline btn-sm" data-bookmark-id="${esc(st.id)}">☆ Bookmark</button>
                <button type="button" class="btn btn-outline btn-sm" data-complete-id="${esc(st.id)}">Mark Complete</button>
              </div>
            </div>
            <div class="grid grid-2" style="gap:1rem;">
              <div>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Purpose</h3><p style="margin:0 0 0.65rem;">${esc(st.purpose)}</p>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Architecture &amp; Flow</h3><p style="margin:0 0 0.65rem;color:var(--text-secondary);">${esc(st.architecture)}</p>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Implementation Pattern</h3><p style="margin:0;color:var(--text-secondary);">${esc(st.implementation)}</p>
              </div>
              <div>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Recommended Tools</h3>
                <div class="badge-row" style="margin-bottom:0.65rem;">${(st.recommended_tools || []).map((t) => `<span class="badge badge-neutral">${esc(t)}</span>`).join("")}</div>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Security &amp; Human Gate</h3><p style="margin:0 0 0.65rem;color:var(--text-secondary);">${esc(st.security)}</p>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Limitations</h3><p style="margin:0 0 0.65rem;color:var(--text-secondary);">${esc(st.limitations)}</p>
                <h3 style="font-size:0.95rem;margin:0 0 0.25rem;">Practical Example</h3><p style="margin:0;background:var(--bg-subtle);padding:0.65rem;border-radius:var(--radius-sm);font-size:0.88rem;">${esc(st.practical_example)}</p>
              </div>
            </div>
          </article>`
          )
          .join("")}
      </div>
    `;
  }

  async function renderTopic(root) {
    const params = new URLSearchParams(window.location.search);
    let slug = params.get("slug");
    if (!slug) {
      const m = window.location.pathname.match(/\/topics\/([^/]+)/);
      slug = m ? decodeURIComponent(m[1]) : "";
    }
    const topics = await loadJson("topics.json");
    const topic = topics.find((t) => t.slug === slug) || topics[0];
    document.title = `${topic.title} — AI Cloud Architecture & Automation Academy`;
    root.innerHTML = `
      <section class="hero-card" style="padding:1.65rem 1.85rem;">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:1rem;">
          <div>
            <div class="badge-row" style="margin-bottom:0.55rem;">
              <span class="badge badge-ai_tools">${esc(topic.section_group)}</span>
              <span class="badge badge-neutral">${esc(cap(topic.difficulty))}</span>
            </div>
            <h1 class="hero-title" style="font-size:1.85rem;">${esc(topic.title)}</h1>
            <p class="hero-subtitle" style="margin-bottom:0;">${esc(topic.summary)}</p>
          </div>
          <div style="display:flex;gap:0.5rem;">
            <button type="button" class="btn btn-outline btn-sm" data-bookmark-id="topic-${esc(topic.slug)}">☆ Bookmark</button>
            <button type="button" class="btn btn-outline btn-sm" data-complete-id="topic-${esc(topic.slug)}">Mark Complete</button>
          </div>
        </div>
      </section>
      <div class="grid grid-2" style="margin-bottom:1.25rem;">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Beginner-Friendly Foundation</h2><p>${esc(topic.beginner_overview)}</p>
          <h2 style="font-size:1.1rem;margin-top:1rem;">Enterprise Architecture Deep Dive</h2><p style="margin-bottom:0;">${esc(topic.enterprise_architecture)}</p>
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Reference Architecture Diagram</h2>
          <div class="diagram-box"><div class="mermaid">${esc(topic.mermaid_diagram)}</div></div>
          <h3 style="font-size:0.95rem;margin-bottom:0.35rem;">Recommended Stack Across Clouds</h3>
          <div class="badge-row">${(topic.recommended_stack || []).map((s) => `<span class="badge badge-neutral">${esc(s)}</span>`).join("")}</div>
        </section>
      </div>
      <div class="grid grid-2" style="margin-bottom:1.25rem;">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Implementation Blueprint &amp; Guardrails</h2>
          <ul>${(topic.implementation_steps || []).map((s) => `<li>${esc(s)}</li>`).join("")}</ul>
          <h3 style="font-size:0.95rem;margin-bottom:0.3rem;">Security &amp; Governance</h3>
          <p style="margin:0;color:var(--text-secondary);">${esc(topic.security_controls)}</p>
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Practical Code Pattern</h2>
          ${renderCodeBlock(topic.code_language, topic.code_snippet)}
        </section>
      </div>
      <section class="card">
        <h2 style="margin-top:0;font-size:1.05rem;">Explore Related SDLC Engineering Modules</h2>
        <div style="display:flex;flex-wrap:wrap;gap:0.5rem;">
          ${topics.map((t) => `<a href="/topics/${esc(t.slug)}" class="btn btn-sm ${t.slug === topic.slug ? "btn-primary" : "btn-outline"}">${esc(t.title)}</a>`).join("")}
        </div>
      </section>
    `;
  }

  async function renderFuture(root) {
    const items = await loadJson("future.json");
    let mat = "all";
    function paint() {
      const filtered = items.filter((i) => mat === "all" || i.maturity_code === mat);
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ai_tools">${items.length} Emerging &amp; Current Technologies</span><span class="badge badge-ga">GA vs Preview vs Experimental vs Prediction</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">Future AI &amp; Cloud Engineering Technologies</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Objective evaluation distinguishing Generally Available capabilities, vendor previews, experimental research, and predictions.</p>
        </section>
        <div class="filter-bar">
          <select id="mat-sel" class="filter-select">
            <option value="all" ${mat === "all" ? "selected" : ""}>All Maturity Levels</option>
            <option value="ga" ${mat === "ga" ? "selected" : ""}>Generally Available (GA)</option>
            <option value="preview" ${mat === "preview" ? "selected" : ""}>Preview / Early Rollout</option>
            <option value="experimental" ${mat === "experimental" ? "selected" : ""}>Experimental Research</option>
            <option value="prediction" ${mat === "prediction" ? "selected" : ""}>Future Prediction</option>
          </select>
        </div>
        <div class="grid grid-3">
          ${filtered
            .map((item) => {
              const bClass = item.maturity_code === "ga" ? "badge-ga" : item.maturity_code === "preview" ? "badge-preview" : item.maturity_code === "experimental" ? "badge-ai_tools" : "badge-neutral";
              return `<article class="card card-interactive card-ai_tools" id="${esc(item.id)}"><div class="badge-row" style="margin-bottom:0.5rem;"><span class="badge ${bClass}">${esc(item.maturity)}</span><span class="badge badge-neutral">${esc(item.category)}</span></div><h2 style="margin:0 0 0.4rem;font-size:1.08rem;">${esc(item.name)}</h2><p style="margin:0 0 0.6rem;font-size:0.88rem;color:var(--text-secondary);">${esc(item.summary)}</p><p style="margin:0;font-size:0.84rem;"><strong>Enterprise Impact:</strong> ${esc(item.enterprise_impact)}</p></article>`;
            })
            .join("")}
        </div>
      `;
      document.getElementById("mat-sel").addEventListener("change", (e) => { mat = e.target.value; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderProjects(root) {
    const items = await loadJson("projects.json");
    let q = "", cloud = "all", diff = "all";
    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = items.filter((p) => {
        if (cloud !== "all" && !(p.clouds || []).map((c) => c.toLowerCase()).includes(cloud)) return false;
        if (diff !== "all" && p.difficulty !== diff) return false;
        if (ql && !`${p.title} ${p.summary} ${(p.stack || []).join(" ")}`.toLowerCase().includes(ql)) return false;
        return true;
      });
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ai_tools">${items.length} Hands-On Architectures</span><span class="badge badge-ga">Production Blueprints</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">Real-World Enterprise AI Projects</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Architecture diagrams, prerequisites, code examples, deployment instructions, cost considerations, and official references.</p>
        </section>
        <div class="filter-bar">
          <input id="proj-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Search projects by title or stack..." />
          <select id="proj-cloud" class="filter-select"><option value="all">All Clouds</option><option value="azure" ${cloud === "azure" ? "selected" : ""}>Azure</option><option value="aws" ${cloud === "aws" ? "selected" : ""}>AWS</option><option value="gcp" ${cloud === "gcp" ? "selected" : ""}>GCP</option></select>
          <select id="proj-diff" class="filter-select"><option value="all">All Levels</option><option value="beginner" ${diff === "beginner" ? "selected" : ""}>Beginner</option><option value="intermediate" ${diff === "intermediate" ? "selected" : ""}>Intermediate</option><option value="advanced" ${diff === "advanced" ? "selected" : ""}>Advanced</option></select>
        </div>
        <div style="display:flex;flex-direction:column;gap:1.25rem;">
          ${filtered
            .map(
              (p) => `
            <article class="card" id="${esc(p.id)}">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.75rem;margin-bottom:0.75rem;">
                <div>
                  <div class="badge-row" style="margin-bottom:0.4rem;">
                    <span class="badge badge-ai_tools">Project ${p.number}</span>
                    ${(p.clouds || []).map((c) => `<span class="badge badge-${esc(c.toLowerCase())}">${esc(c)}</span>`).join("")}
                    <span class="badge badge-neutral">${esc(cap(p.difficulty))}</span>
                  </div>
                  <h2 style="margin:0;font-size:1.25rem;">${esc(p.title)}</h2>
                </div>
                <div style="display:flex;gap:0.4rem;"><button type="button" class="btn btn-outline btn-sm" data-bookmark-id="${esc(p.id)}">☆ Bookmark</button><button type="button" class="btn btn-outline btn-sm" data-complete-id="${esc(p.id)}">Mark Complete</button></div>
              </div>
              <p style="margin:0 0 0.9rem;color:var(--text-secondary);">${esc(p.summary)}</p>
              <div class="grid grid-2" style="gap:1rem;">
                <div>
                  <h3 style="font-size:0.95rem;margin:0 0 0.35rem;">Architecture Diagram</h3>
                  <div class="diagram-box"><div class="mermaid">${esc(p.architecture_diagram)}</div></div>
                  <h3 style="font-size:0.95rem;margin:0.75rem 0 0.3rem;">Prerequisites &amp; Stack</h3>
                  <div class="badge-row" style="margin-bottom:0.5rem;">${(p.stack || []).map((s) => `<span class="badge badge-neutral">${esc(s)}</span>`).join("")}</div>
                  <ul style="margin:0;padding-left:1.15rem;font-size:0.88rem;">${(p.prerequisites || []).map((pre) => `<li>${esc(pre)}</li>`).join("")}</ul>
                </div>
                <div>
                  <h3 style="font-size:0.95rem;margin:0 0 0.35rem;">Implementation Steps</h3>
                  <ol style="margin:0 0 0.75rem;padding-left:1.2rem;font-size:0.88rem;">${(p.implementation_steps || []).map((s) => `<li>${esc(s)}</li>`).join("")}</ol>
                  ${renderCodeBlock("Reference Snippet", p.code_example)}
                  <p style="margin:0.5rem 0 0.3rem;font-size:0.86rem;"><strong>Deployment:</strong> ${esc(p.deployment_instructions)}</p>
                  <p style="margin:0 0 0.5rem;font-size:0.86rem;"><strong>Cost Considerations:</strong> ${esc(p.cost_considerations)}</p>
                  <a href="${esc(p.official_resource_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Official Documentation ↗</a>
                </div>
              </div>
            </article>`
            )
            .join("")}
        </div>
      `;
      document.getElementById("proj-q").addEventListener("input", (e) => { q = e.target.value; paint(); keepFocus("proj-q", q.length); });
      document.getElementById("proj-cloud").addEventListener("change", (e) => { cloud = e.target.value; paint(); });
      document.getElementById("proj-diff").addEventListener("change", (e) => { diff = e.target.value; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderComparison(root) {
    const rows = await loadJson("comparison.json");
    const categories = rows.map((r) => r.category);
    let q = "", cat = "all";
    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = rows.filter((r) => {
        if (cat !== "all" && r.category !== cat) return false;
        if (ql && !`${r.category} ${r.azure} ${r.aws} ${r.gcp} ${r.independent} ${r.key_differences}`.toLowerCase().includes(ql)) return false;
        return true;
      });
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-azure">Azure</span><span class="badge badge-aws">AWS</span><span class="badge badge-gcp">Google Cloud</span><span class="badge badge-ai_tools">Independent AI</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">Multi-Cloud Service Comparison Matrix</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Compare ${rows.length} cloud and AI categories side by side—focusing on architectural differences and trade-offs.</p>
        </section>
        <div class="filter-bar">
          <input id="cmp-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Search capabilities, services, or trade-offs..." />
          <select id="cmp-cat" class="filter-select"><option value="all">All ${rows.length} Categories</option>${categories.map((c) => `<option value="${esc(c)}" ${cat === c ? "selected" : ""}>${esc(c)}</option>`).join("")}</select>
        </div>
        <div class="table-wrap"><table class="data-table"><thead><tr><th>Category</th><th style="color:var(--azure);">Microsoft Azure</th><th style="color:var(--aws);">Amazon AWS</th><th style="color:var(--gcp);">Google Cloud</th><th style="color:var(--ai-purple);">Independent Tools</th><th>Key Architectural Differences</th></tr></thead><tbody>
          ${filtered.map((r) => `<tr><td><strong>${esc(r.category)}</strong></td><td>${esc(r.azure)}</td><td>${esc(r.aws)}</td><td>${esc(r.gcp)}</td><td>${esc(r.independent)}</td><td style="color:var(--text-secondary);">${esc(r.key_differences)}</td></tr>`).join("")}
        </tbody></table></div>
      `;
      document.getElementById("cmp-q").addEventListener("input", (e) => { q = e.target.value; paint(); keepFocus("cmp-q", q.length); });
      document.getElementById("cmp-cat").addEventListener("change", (e) => { cat = e.target.value; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderInterview(root) {
    const items = await loadJson("interview.json");
    let q = "", prov = "all", diff = "all";
    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = items.filter((i) => {
        if (prov !== "all" && i.provider !== prov) return false;
        if (diff !== "all" && i.difficulty !== diff) return false;
        if (ql && !`${i.question} ${i.answer} ${i.topic}`.toLowerCase().includes(ql)) return false;
        return true;
      });
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ai_tools">Solution Architect &amp; AI Engineer</span><span class="badge badge-neutral">${filtered.length} Questions</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">AI &amp; Cloud Architecture Interview Preparation</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Scenario-driven questions with beginner foundations and enterprise architecture answers.</p>
        </section>
        <div class="filter-bar">
          <input id="iq-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Search interview topics..." />
          <select id="iq-prov" class="filter-select"><option value="all">All Providers</option><option value="azure" ${prov === "azure" ? "selected" : ""}>Azure</option><option value="aws" ${prov === "aws" ? "selected" : ""}>AWS</option><option value="gcp" ${prov === "gcp" ? "selected" : ""}>GCP</option><option value="ai_tools" ${prov === "ai_tools" ? "selected" : ""}>Architecture &amp; AI</option></select>
          <select id="iq-diff" class="filter-select"><option value="all">All Levels</option><option value="beginner" ${diff === "beginner" ? "selected" : ""}>Beginner</option><option value="intermediate" ${diff === "intermediate" ? "selected" : ""}>Intermediate</option><option value="advanced" ${diff === "advanced" ? "selected" : ""}>Advanced</option></select>
        </div>
        <div style="display:flex;flex-direction:column;gap:0.9rem;">
          ${filtered.map((item) => `<article class="card"><div class="badge-row" style="margin-bottom:0.45rem;"><span class="badge badge-${esc(item.provider)}">${esc(item.provider_label)}</span><span class="badge badge-neutral">${esc(item.topic)}</span><span class="badge badge-neutral">${esc(cap(item.difficulty))}</span></div><h2 style="margin:0 0 0.5rem;font-size:1.05rem;">${esc(item.question)}</h2><details><summary style="cursor:pointer;font-weight:600;color:var(--primary);">Show Model Answer &amp; Architecture Notes</summary><p style="margin:0.65rem 0 0;color:var(--text-secondary);">${esc(item.answer)}</p></details></article>`).join("")}
        </div>
      `;
      document.getElementById("iq-q").addEventListener("input", (e) => { q = e.target.value; paint(); keepFocus("iq-q", q.length); });
      document.getElementById("iq-prov").addEventListener("change", (e) => { prov = e.target.value; paint(); });
      document.getElementById("iq-diff").addEventListener("change", (e) => { diff = e.target.value; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderCertifications(root) {
    const certs = await loadJson("certifications.json");
    let prov = "all";
    function paint() {
      const filtered = certs.filter((c) => prov === "all" || c.provider === prov);
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-azure">Azure</span><span class="badge badge-aws">AWS</span><span class="badge badge-gcp">Google Cloud</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">Verified Cloud &amp; AI Certification Roadmap</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Current official credentials explicitly noting retired exams (AI-102, MLS-C01) and their verified replacements.</p>
        </section>
        <div class="filter-bar">
          <button type="button" class="btn btn-sm ${prov === "all" ? "btn-primary" : "btn-outline"}" data-cp="all">All Providers</button>
          <button type="button" class="btn btn-sm ${prov === "azure" ? "btn-primary" : "btn-outline"}" data-cp="azure">Microsoft Azure</button>
          <button type="button" class="btn btn-sm ${prov === "aws" ? "btn-primary" : "btn-outline"}" data-cp="aws">Amazon AWS</button>
          <button type="button" class="btn btn-sm ${prov === "gcp" ? "btn-primary" : "btn-outline"}" data-cp="gcp">Google Cloud</button>
        </div>
        <div class="grid grid-2">
          ${filtered.map((c) => `<article class="card card-${esc(c.provider)}"><div class="badge-row" style="margin-bottom:0.5rem;"><span class="badge badge-${esc(c.provider)}">${esc(c.provider_label)}</span><span class="badge badge-neutral">${esc(c.code)}</span><span class="badge badge-${esc(c.status_code)}">${esc(c.status)}</span><span class="badge badge-neutral">${esc(c.level)}</span></div><h2 style="margin:0 0 0.4rem;font-size:1.12rem;">${esc(c.name)}</h2><p style="margin:0 0 0.65rem;color:var(--text-secondary);font-size:0.9rem;">${esc(c.description)}</p><p style="margin:0 0 0.6rem;font-size:0.85rem;"><strong>Prerequisites / Notes:</strong> ${esc(c.prerequisites)}</p><ul style="margin:0 0 0.85rem;padding-left:1.15rem;font-size:0.86rem;">${(c.domains || []).map((d) => `<li>${esc(d)}</li>`).join("")}</ul><a href="${esc(c.official_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Official Certification Page ↗</a></article>`).join("")}
        </div>
      `;
      root.querySelectorAll("[data-cp]").forEach((btn) => btn.addEventListener("click", () => { prov = btn.getAttribute("data-cp"); paint(); }));
      finishRender();
    }
    paint();
  }

  async function renderQuiz(root) {
    const quizzes = await loadJson("quizzes.json");
    root.innerHTML = `
      <section class="hero-card" style="padding:1.65rem 1.85rem;">
        <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ai_tools">Interactive Assessments</span><span class="badge badge-neutral">${quizzes.length} Modules</span></div>
        <h1 class="hero-title" style="font-size:1.85rem;">Interactive Knowledge Quizzes &amp; Assessments</h1>
        <p class="hero-subtitle" style="margin-bottom:0;">Test your knowledge across Azure, AWS, GCP, Agentic AI, RAG, and DevSecOps. Graded via Python <code>POST /api/quiz/submit</code> with offline fallback.</p>
      </section>
      <div style="display:flex;flex-direction:column;gap:1.25rem;">
        ${quizzes
          .map(
            (qz) => `
          <section class="card" id="${esc(qz.id)}">
            <div class="badge-row" style="margin-bottom:0.45rem;"><span class="badge badge-${esc(qz.provider)}">${esc(qz.module_label)}</span><span class="badge badge-neutral">${esc(cap(qz.difficulty))}</span><span class="badge badge-neutral">${qz.questions.length} Questions</span></div>
            <h2 style="margin:0 0 0.75rem;font-size:1.2rem;">${esc(qz.title)}</h2>
            <form class="quiz-form" data-quiz-id="${esc(qz.id)}">
              ${qz.questions
                .map(
                  (q, idx) => `
                <fieldset style="border:1px solid var(--border-subtle);border-radius:var(--radius-sm);padding:0.85rem;margin:0 0 0.85rem;">
                  <legend style="font-weight:600;padding:0 0.35rem;">${idx + 1}. ${esc(q.prompt)}</legend>
                  <div style="display:flex;flex-direction:column;gap:0.4rem;">
                    ${q.options.map((opt, oi) => `<label style="display:flex;align-items:flex-start;gap:0.5rem;cursor:pointer;font-size:0.92rem;"><input type="radio" name="${esc(qz.id)}-${esc(q.id)}" data-question-id="${esc(q.id)}" value="${oi}" required /><span>${esc(opt)}</span></label>`).join("")}
                  </div>
                </fieldset>`
                )
                .join("")}
              <button type="submit" class="btn btn-primary">Grade Assessment</button>
            </form>
            <div id="quiz-result-${esc(qz.id)}"></div>
          </section>`
          )
          .join("")}
      </div>
    `;
  }

  async function renderGlossary(root) {
    const terms = await loadJson("glossary.json");
    const categories = [...new Set(terms.map((t) => t.category).filter(Boolean))].sort();
    let q = "", cat = "all";
    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = terms.filter((t) => {
        if (cat !== "all" && t.category !== cat) return false;
        if (ql && !`${t.term} ${t.definition} ${t.enterprise_note}`.toLowerCase().includes(ql)) return false;
        return true;
      });
      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ai_tools">Reference Dictionary</span><span class="badge badge-neutral">${filtered.length} Terms</span></div>
          <h1 class="hero-title" style="font-size:1.85rem;">AI &amp; Cloud Architecture Glossary</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">Beginner-friendly definitions paired with enterprise architecture context.</p>
        </section>
        <div class="filter-bar">
          <input id="gl-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Search glossary terms..." />
          <select id="gl-cat" class="filter-select"><option value="all">All Categories</option>${categories.map((c) => `<option value="${esc(c)}" ${cat === c ? "selected" : ""}>${esc(c)}</option>`).join("")}</select>
        </div>
        <div class="grid grid-2">
          ${filtered.map((item) => `<article class="card" id="${esc(item.id)}"><div class="badge-row" style="margin-bottom:0.4rem;"><span class="badge badge-ai_tools">${esc(item.category)}</span></div><h2 style="margin:0 0 0.35rem;font-size:1.08rem;">${esc(item.term)}</h2><p style="margin:0 0 0.5rem;">${esc(item.definition)}</p><p style="margin:0;font-size:0.86rem;color:var(--text-secondary);"><strong>Enterprise Context:</strong> ${esc(item.enterprise_note)}</p></article>`).join("")}
        </div>
      `;
      document.getElementById("gl-q").addEventListener("input", (e) => { q = e.target.value; paint(); keepFocus("gl-q", q.length); });
      document.getElementById("gl-cat").addEventListener("change", (e) => { cat = e.target.value; paint(); });
      finishRender();
    }
    paint();
  }

  async function renderVideos(root) {
    const videos = await loadJson("videos.json");
    const categories = [...new Set(videos.map((v) => v.category).filter(Boolean))].sort();
    const stepMap = new Map();
    videos.forEach((v) => {
      if (v.step_number && v.step_label && !stepMap.has(v.step_number)) {
        stepMap.set(v.step_number, v.step_label);
      }
    });
    const stepOptions = [...stepMap.entries()].sort((a, b) => a[0] - b[0]);

    const params = new URLSearchParams(window.location.search);
    let q = params.get("q") || "";
    let selStep = params.get("step") || "all";
    let selProv = params.get("provider") || "all";
    let selCat = params.get("category") || "all";
    let selDiff = params.get("difficulty") || "all";

    function paint() {
      const ql = q.trim().toLowerCase();
      const filtered = videos
        .filter((v) => {
          if (selStep !== "all" && String(v.step_number) !== String(selStep)) return false;
          if (selProv !== "all" && (v.provider || "").toLowerCase() !== selProv.toLowerCase()) return false;
          if (selCat !== "all" && (v.category || "").toLowerCase() !== selCat.toLowerCase()) return false;
          if (selDiff !== "all" && (v.difficulty || "").toLowerCase() !== selDiff.toLowerCase()) return false;
          if (ql) {
            const blob = `${v.title} ${v.channel} ${v.technology} ${v.learning_goal || ""} ${v.step_label || ""}`.toLowerCase();
            if (!blob.includes(ql)) return false;
          }
          return true;
        })
        .sort((a, b) => (a.step_number || 99) - (b.step_number || 99));

      root.innerHTML = `
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;">
            <span class="badge badge-ai_tools">Fresher → AI Forward Deployed Engineer</span>
            <span class="badge badge-ga">JSON DB (/data/videos.json)</span>
            <span class="badge badge-neutral">${filtered.length} of ${videos.length} Verified Courses</span>
          </div>
          <h1 class="hero-title" style="font-size:1.85rem;">Step-by-Step Official AI Engineering Video Library</h1>
          <p class="hero-subtitle" style="margin-bottom:0.85rem;">
            Follow Steps 1–7 in order to go from beginner to full-stack <strong>AI Forward Deployed Engineer</strong>—automating Frontend creation, Python Backend APIs, Agentic AI/MCP, <strong>SonarQube code smell &amp; compatibility checks</strong>, Playwright E2E, CI/CD, and AIOps observability.
          </p>
          <div style="display:flex;flex-wrap:wrap;gap:0.45rem;">
            <button type="button" class="btn btn-sm ${selStep === "all" ? "btn-primary" : "btn-outline"}" data-vstep="all">All 7 Steps</button>
            ${stepOptions
              .map(
                ([num, label]) =>
                  `<button type="button" class="btn btn-sm ${String(selStep) === String(num) ? "btn-primary" : "btn-outline"}" data-vstep="${num}">${esc(label)}</button>`
              )
              .join("")}
          </div>
        </section>

        <div class="filter-bar">
          <input id="vid-q" type="search" value="${esc(q)}" class="filter-input" placeholder="Search video title, SonarQube, Playwright, Frontend, CI/CD..." />
          <select id="vid-step" class="filter-select">
            <option value="all" ${selStep === "all" ? "selected" : ""}>All 7 Steps</option>
            ${stepOptions.map(([num, label]) => `<option value="${num}" ${String(selStep) === String(num) ? "selected" : ""}>${esc(label)}</option>`).join("")}
          </select>
          <select id="vid-prov" class="filter-select">
            <option value="all">All Providers</option>
            <option value="azure" ${selProv === "azure" ? "selected" : ""}>Microsoft Azure</option>
            <option value="aws" ${selProv === "aws" ? "selected" : ""}>Amazon AWS</option>
            <option value="gcp" ${selProv === "gcp" ? "selected" : ""}>Google Cloud</option>
            <option value="ai_tools" ${selProv === "ai_tools" ? "selected" : ""}>Independent AI &amp; DevOps</option>
          </select>
          <select id="vid-cat" class="filter-select">
            <option value="all">All Categories</option>
            ${categories.map((c) => `<option value="${esc(c)}" ${selCat.toLowerCase() === c.toLowerCase() ? "selected" : ""}>${esc(c)}</option>`).join("")}
          </select>
          <select id="vid-diff" class="filter-select">
            <option value="all">All Levels</option>
            <option value="beginner" ${selDiff === "beginner" ? "selected" : ""}>Beginner</option>
            <option value="intermediate" ${selDiff === "intermediate" ? "selected" : ""}>Intermediate</option>
            <option value="advanced" ${selDiff === "advanced" ? "selected" : ""}>Advanced</option>
          </select>
          <button type="button" id="vid-reset" class="btn btn-outline btn-sm">Reset</button>
        </div>

        ${
          filtered.length === 0
            ? '<div class="card"><h2 style="margin-top:0;">No matching videos found</h2><p style="color:var(--text-secondary);">Try clearing one of the filters.</p></div>'
            : `<div class="grid grid-3">${filtered
                .map(
                  (v) => `
                <article class="card card-${esc(v.provider)}">
                  ${
                    v.video_available && v.youtube_id
                      ? `<div class="video-frame-wrap" style="margin-bottom:0.8rem;">
                           <iframe src="https://www.youtube-nocookie.com/embed/${esc(v.youtube_id)}" title="${esc(v.title)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                         </div>`
                      : `<div class="video-unavailable" style="margin-bottom:0.8rem;">
                           <span class="badge badge-preview" style="margin-bottom:0.4rem;">Video Unavailable for Embed</span>
                           <p style="margin:0;font-size:0.84rem;color:var(--text-secondary);">Open the official vendor channel directly.</p>
                         </div>`
                  }
                  <div class="badge-row" style="margin-bottom:0.45rem;">
                    ${v.step_label ? `<span class="badge badge-ga">${esc(v.step_label)}</span>` : ""}
                    <span class="badge badge-${esc(v.provider)}">${esc(v.channel)}</span>
                    <span class="badge badge-neutral">${esc(cap(v.difficulty))}</span>
                  </div>
                  <h2 style="margin:0 0 0.35rem;font-size:1.02rem;">${esc(v.title)}</h2>
                  ${v.learning_goal ? `<p style="margin:0 0 0.45rem;font-size:0.85rem;color:var(--text-secondary);">${esc(v.learning_goal)}</p>` : ""}
                  <p style="margin:0 0 0.55rem;font-size:0.8rem;color:var(--text-muted);">
                    <strong>Tool:</strong> ${esc(v.technology)} • <strong>Duration:</strong> ${esc(v.duration || "Official Video")}
                  </p>
                  <a href="${esc(v.official_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Watch on YouTube ↗</a>
                </article>`
                )
                .join("")}</div>`
        }
      `;

      root.querySelectorAll("[data-vstep]").forEach((btn) =>
        btn.addEventListener("click", () => {
          selStep = btn.getAttribute("data-vstep") || "all";
          paint();
        })
      );
      document.getElementById("vid-q").addEventListener("input", (e) => {
        q = e.target.value;
        paint();
        keepFocus("vid-q", q.length);
      });
      document.getElementById("vid-step").addEventListener("change", (e) => { selStep = e.target.value; paint(); });
      document.getElementById("vid-prov").addEventListener("change", (e) => { selProv = e.target.value; paint(); });
      document.getElementById("vid-cat").addEventListener("change", (e) => { selCat = e.target.value; paint(); });
      document.getElementById("vid-diff").addEventListener("change", (e) => { selDiff = e.target.value; paint(); });
      document.getElementById("vid-reset").addEventListener("click", () => {
        q = ""; selStep = "all"; selProv = "all"; selCat = "all"; selDiff = "all";
        paint();
      });
      finishRender();
    }
    paint();
  }

  async function renderReports(root) {
    const [az, aws, gcp, ai, sdlc, topics, projects, future, comp, roadmap, videos, certs, iq, gloss, quizzes] = await Promise.all([
      loadJson("azure.json"),
      loadJson("aws.json"),
      loadJson("gcp.json"),
      loadJson("ai_tools.json"),
      loadJson("sdlc.json"),
      loadJson("topics.json"),
      loadJson("projects.json"),
      loadJson("future.json"),
      loadJson("comparison.json"),
      loadJson("roadmap.json"),
      loadJson("videos.json"),
      loadJson("certifications.json"),
      loadJson("interview.json"),
      loadJson("glossary.json"),
      loadJson("quizzes.json"),
    ]);
    const all = [...az, ...aws, ...gcp, ...ai];
    const counts = { ga: 0, preview: 0, deprecated: 0, retired: 0 };
    all.forEach((s) => { counts[s.status_code] = (counts[s.status_code] || 0) + 1; });
    const availVids = videos.filter((v) => v.video_available).length;
    root.innerHTML = `
      <section class="hero-card" style="padding:1.65rem 1.85rem;">
        <div class="badge-row" style="margin-bottom:0.6rem;"><span class="badge badge-ga">Static Edge UI + Python Video Service</span><span class="badge badge-azure">Vercel Serverless Ready</span></div>
        <h1 class="hero-title" style="font-size:1.85rem;">Content Coverage &amp; Deployment Readiness Report</h1>
        <p class="hero-subtitle" style="margin-bottom:0;">Live audit computed from bundled JSON modules—all pages except the Python <code>/videos</code> &amp; <code>/api/*</code> endpoints run purely as static HTML/CSS/JS.</p>
      </section>
      <div class="grid grid-4" style="margin-bottom:1.5rem;">
        <div class="card card-azure"><div class="stat-label">Azure Services</div><div class="stat-value">${az.length}</div></div>
        <div class="card card-aws"><div class="stat-label">AWS Services</div><div class="stat-value">${aws.length}</div></div>
        <div class="card card-gcp"><div class="stat-label">GCP Services</div><div class="stat-value">${gcp.length}</div></div>
        <div class="card card-ai_tools"><div class="stat-label">Independent AI Tools</div><div class="stat-value">${ai.length}</div></div>
      </div>
      <div class="grid grid-2">
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Curriculum Completeness</h2>
          <ul style="margin:0;padding-left:1.2rem;">
            <li>Total Catalogued Technologies: <strong>${all.length}</strong></li>
            <li>Automated SDLC Stages: <strong>${sdlc.length}</strong> • Topic Modules: <strong>${topics.length}</strong></li>
            <li>Real-World Projects: <strong>${projects.length}</strong> • Future Technologies: <strong>${future.length}</strong></li>
            <li>Comparison Categories: <strong>${comp.length}</strong> • Roadmap Hours: <strong>${roadmap.total_hours}</strong></li>
            <li>Certifications: <strong>${certs.length}</strong> • Interview Q&amp;A: <strong>${iq.length}</strong> • Glossary: <strong>${gloss.length}</strong> • Quizzes: <strong>${quizzes.length}</strong></li>
          </ul>
        </section>
        <section class="card">
          <h2 style="margin-top:0;font-size:1.1rem;">Lifecycle Status &amp; Video Verification</h2>
          <ul style="margin:0 0 0.85rem;padding-left:1.2rem;">
            <li>Generally Available: <strong>${counts.ga}</strong></li>
            <li>Public Preview: <strong>${counts.preview}</strong></li>
            <li>Deprecated: <strong>${counts.deprecated}</strong></li>
            <li>Retired / Shut Down: <strong>${counts.retired}</strong></li>
          </ul>
          <p style="margin:0;"><strong>Verified Embeddable Videos (Python <code>/videos</code>):</strong> ${availVids} / ${videos.length}</p>
        </section>
      </div>
    `;
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const root = document.getElementById("page-root");
    if (!root) return;
    const pageType = document.body.getAttribute("data-page") || "home";
    try {
      if (pageType === "home") await renderHome(root);
      else if (pageType === "azure") await renderCatalogue(root, "azure", "Microsoft Azure AI & Cloud Automation", "Verified Azure AI Foundry, Agent Service, Application, Data, and DevSecOps catalogue.", "azure");
      else if (pageType === "aws") await renderCatalogue(root, "aws", "Amazon AWS AI & Cloud Automation", "Amazon Bedrock, AgentCore, Amazon Nova, Strands Agents SDK, Kiro, Serverless, Data, and DevOps.", "aws");
      else if (pageType === "gcp") await renderCatalogue(root, "gcp", "Google Cloud AI & Agentic Platform", "Vertex AI, Gemini, ADK, Agent Engine, Google Antigravity, Firebase Studio, Cloud Run, and BigQuery.", "gcp");
      else if (pageType === "ai_tools") await renderCatalogue(root, "ai_tools", "Independent AI Tools & Frameworks", "AI Coding Agents, Frontend Builders, Foundation Models, Agentic Frameworks, Vector DBs, Workflow, Security & AIOps.", "ai_tools");
      else if (pageType === "service") await renderService(root);
      else if (pageType === "roadmap") await renderRoadmap(root);
      else if (pageType === "sdlc") await renderSdlc(root);
      else if (pageType === "topic") await renderTopic(root);
      else if (pageType === "future") await renderFuture(root);
      else if (pageType === "projects") await renderProjects(root);
      else if (pageType === "comparison") await renderComparison(root);
      else if (pageType === "interview") await renderInterview(root);
      else if (pageType === "certifications") await renderCertifications(root);
      else if (pageType === "quiz") await renderQuiz(root);
      else if (pageType === "glossary") await renderGlossary(root);
      else if (pageType === "videos") await renderVideos(root);
      else if (pageType === "reports") await renderReports(root);
      finishRender();
    } catch (err) {
      root.innerHTML = `<div class="card"><h2>Unable to load page data</h2><p>${esc(err.message)}</p></div>`;
    }
  });
})();
