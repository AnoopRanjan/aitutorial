/* Interactive quiz submission via stateless REST API */
(function () {
  document.addEventListener("submit", async (e) => {
    const form = e.target.closest(".quiz-form");
    if (!form) return;
    e.preventDefault();

    const quizId = form.getAttribute("data-quiz-id");
    const resultEl = document.getElementById(`quiz-result-${quizId}`);
    const answers = {};

    form.querySelectorAll("input[type='radio']:checked").forEach((radio) => {
      const qid = radio.getAttribute("data-question-id");
      answers[qid] = parseInt(radio.value, 10);
    });

    try {
      const res = await fetch("/api/quiz/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quiz_id: quizId, answers }),
      });
      const data = await res.json();
      if (!res.ok) {
        if (resultEl) {
          resultEl.innerHTML = `<div class="badge badge-retired">${data.message || "Unable to grade quiz."}</div>`;
        }
        return;
      }

      if (window.AcademyProgress) {
        window.AcademyProgress.saveQuizScore(quizId, data.score_percent, data.passed);
      }

      if (resultEl) {
        const statusClass = data.passed ? "badge-ga" : "badge-preview";
        const statusLabel = data.passed ? "PASSED" : "REVIEW RECOMMENDED";
        const details = data.breakdown
          .map(
            (b) => `
            <li style="margin-bottom:0.4rem;">
              <strong>${b.is_correct ? "✓" : "✗"}</strong>
              <span>${b.explanation}</span>
            </li>`
          )
          .join("");
        resultEl.innerHTML = `
          <div class="card" style="margin-top:0.85rem;background:var(--bg-subtle);">
            <div style="display:flex;align-items:center;gap:0.75rem;flex-wrap:wrap;">
              <span class="badge ${statusClass}">${statusLabel}</span>
              <strong>Score: ${data.correct} / ${data.total} (${data.score_percent}%)</strong>
            </div>
            <ul style="margin:0.75rem 0 0 1.2rem;padding:0;font-size:0.88rem;">${details}</ul>
          </div>`;
      }
    } catch (_) {
      if (resultEl) {
        resultEl.innerHTML = '<div class="badge badge-retired">Network error submitting quiz.</div>';
      }
    }
  });
})();
