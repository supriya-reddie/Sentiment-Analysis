/**
 * app.js — SentiScope Frontend Logic
 *
 * Features:
 *   1. Character counter for textarea
 *   2. Loading spinner on form submit
 *   3. Auto-scroll to result after analysis
 */

document.addEventListener('DOMContentLoaded', function () {

  // ── 1. Character Counter ──────────────────────────────────
  const textarea  = document.getElementById('input_text');
  const charCount = document.getElementById('charCount');

  if (textarea && charCount) {
    // Update counter on every keystroke
    function updateCounter() {
      const len = textarea.value.length;
      charCount.textContent = len;

      // Warn user when approaching limit
      if (len > 1800) {
        charCount.style.color = '#ef4444';
      } else if (len > 1500) {
        charCount.style.color = '#f59e0b';
      } else {
        charCount.style.color = '';
      }
    }

    textarea.addEventListener('input', updateCounter);
    updateCounter(); // Run on load (pre-filled text case)
  }

  // ── 2. Loading State on Submit ───────────────────────────
  const form      = document.getElementById('sentimentForm');
  const analyzeBtn = document.getElementById('analyzeBtn');

  if (form && analyzeBtn) {
    form.addEventListener('submit', function (e) {
      const text = textarea ? textarea.value.trim() : '';
      if (!text) return; // Let Django handle validation; don't show spinner

      // Show spinner, hide normal text
      const btnText    = analyzeBtn.querySelector('.btn-text');
      const btnLoading = analyzeBtn.querySelector('.btn-loading');
      if (btnText && btnLoading) {
        btnText.style.display    = 'none';
        btnLoading.style.display = 'inline-flex';
        btnLoading.style.alignItems = 'center';
        btnLoading.style.gap = '8px';
      }
      analyzeBtn.disabled = true;
    });
  }

  // ── 3. Auto-scroll to result ─────────────────────────────
  const resultSection = document.getElementById('resultSection');
  if (resultSection) {
    setTimeout(function () {
      resultSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 200);
  }

  // ── 4. Textarea keyboard shortcut (Ctrl+Enter to submit) ─
  if (textarea && form) {
    textarea.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        form.requestSubmit();
      }
    });

    // Update placeholder hint
    textarea.setAttribute(
      'placeholder',
      "e.g. 'I absolutely love this product! It changed my life.' 😊\n\n(Tip: Press Ctrl+Enter to analyze)"
    );
  }

});
