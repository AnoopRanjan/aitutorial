/* Client-side localStorage progress, bookmarks, and roadmap tracker */
(function () {
  const STORAGE_KEY = "acaa_academy_state_v1";

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) {
        return { completed: [], bookmarks: [], roadmapTracks: [], quizScores: {} };
      }
      const parsed = JSON.parse(raw);
      return {
        completed: Array.isArray(parsed.completed) ? parsed.completed : [],
        bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : [],
        roadmapTracks: Array.isArray(parsed.roadmapTracks) ? parsed.roadmapTracks : [],
        quizScores: parsed.quizScores && typeof parsed.quizScores === "object" ? parsed.quizScores : {},
      };
    } catch (_) {
      return { completed: [], bookmarks: [], roadmapTracks: [], quizScores: {} };
    }
  }

  function saveState(state) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (_) {
      // Ignore storage quota errors gracefully
    }
  }

  function toggleItem(listName, id) {
    const state = loadState();
    const arr = state[listName];
    const idx = arr.indexOf(id);
    if (idx >= 0) {
      arr.splice(idx, 1);
    } else {
      arr.push(id);
    }
    saveState(state);
    refreshUI();
    return idx < 0;
  }

  function saveQuizScore(quizId, scorePercent, passed) {
    const state = loadState();
    state.quizScores[quizId] = {
      scorePercent,
      passed,
      updatedAt: new Date().toISOString(),
    };
    saveState(state);
    refreshUI();
  }

  function refreshUI() {
    const state = loadState();

    document.querySelectorAll("[data-bookmark-id]").forEach((btn) => {
      const id = btn.getAttribute("data-bookmark-id");
      const active = state.bookmarks.includes(id);
      btn.setAttribute("aria-pressed", String(active));
      btn.textContent = active ? "★ Bookmarked" : "☆ Bookmark";
      btn.classList.toggle("btn-primary", active);
      btn.classList.toggle("btn-outline", !active);
    });

    document.querySelectorAll("[data-complete-id]").forEach((btn) => {
      const id = btn.getAttribute("data-complete-id");
      const done = state.completed.includes(id);
      btn.setAttribute("aria-pressed", String(done));
      btn.textContent = done ? "✓ Completed" : "Mark Complete";
      btn.classList.toggle("btn-primary", done);
      btn.classList.toggle("btn-outline", !done);
    });

    document.querySelectorAll("[data-roadmap-track]").forEach((cb) => {
      const id = cb.getAttribute("data-roadmap-track");
      cb.checked = state.roadmapTracks.includes(id);
    });

    const completedCountEl = document.getElementById("topbar-completed-count");
    if (completedCountEl) {
      completedCountEl.textContent = String(state.completed.length);
    }
    const bookmarkCountEl = document.getElementById("topbar-bookmark-count");
    if (bookmarkCountEl) {
      bookmarkCountEl.textContent = String(state.bookmarks.length);
    }

    const dashboardCompleted = document.getElementById("dashboard-completed-count");
    if (dashboardCompleted) {
      dashboardCompleted.textContent = String(state.completed.length);
    }
    const dashboardBookmarks = document.getElementById("dashboard-bookmark-count");
    if (dashboardBookmarks) {
      dashboardBookmarks.textContent = String(state.bookmarks.length);
    }

    // Update roadmap hour total if on roadmap or home
    const roadmapHoursEl = document.getElementById("roadmap-hours-done");
    const roadmapBarEl = document.getElementById("roadmap-progress-bar");
    if (roadmapHoursEl || roadmapBarEl) {
      let hoursDone = 0;
      document.querySelectorAll("[data-roadmap-hours]").forEach((el) => {
        const trackId = el.getAttribute("data-roadmap-track");
        const hrs = parseInt(el.getAttribute("data-roadmap-hours") || "0", 10);
        if (state.roadmapTracks.includes(trackId)) {
          hoursDone += hrs;
        }
      });
      if (roadmapHoursEl) {
        roadmapHoursEl.textContent = `${hoursDone} / 100 hrs`;
      }
      if (roadmapBarEl) {
        roadmapBarEl.style.width = `${Math.min(100, hoursDone)}%`;
      }
    }

    const bookmarksListEl = document.getElementById("dashboard-bookmarks-list");
    if (bookmarksListEl) {
      if (state.bookmarks.length === 0) {
        bookmarksListEl.innerHTML =
          '<p class="muted-note">No bookmarked modules yet. Click <strong>☆ Bookmark</strong> on any service or module.</p>';
      } else {
        bookmarksListEl.innerHTML = state.bookmarks
          .slice(0, 8)
          .map(
            (id) =>
              `<a class="badge badge-neutral" href="/service/${encodeURIComponent(id)}">${id}</a>`
          )
          .join(" ");
      }
    }
  }

  document.addEventListener("click", (e) => {
    const bBtn = e.target.closest("[data-bookmark-id]");
    if (bBtn) {
      e.preventDefault();
      toggleItem("bookmarks", bBtn.getAttribute("data-bookmark-id"));
      return;
    }

    const cBtn = e.target.closest("[data-complete-id]");
    if (cBtn) {
      e.preventDefault();
      toggleItem("completed", cBtn.getAttribute("data-complete-id"));
    }
  });

  document.addEventListener("change", (e) => {
    const trackCb = e.target.closest("[data-roadmap-track]");
    if (trackCb) {
      toggleItem("roadmapTracks", trackCb.getAttribute("data-roadmap-track"));
    }
  });

  document.addEventListener("DOMContentLoaded", refreshUI);
  window.AcademyProgress = { loadState, saveQuizScore, refreshUI };
})();
