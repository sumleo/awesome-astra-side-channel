// Two small things: remember a hand-picked language, and filter the
// tests by their mark. The page reads fine without any of this.
(function () {
  var root = document.documentElement;
  root.classList.add("js");

  // Language links: remember the choice so the first-visit redirect
  // (see the inline script on the English page) stops second-guessing it.
  document.querySelectorAll("[data-set-lang]").forEach(function (link) {
    link.addEventListener("click", function () {
      try {
        localStorage.setItem("lang", link.getAttribute("data-set-lang"));
      } catch (e) {}
    });
  });

  var buttons = Array.prototype.slice.call(document.querySelectorAll("[data-filter]"));
  var entries = Array.prototype.slice.call(document.querySelectorAll(".entry"));
  var groups = Array.prototype.slice.call(document.querySelectorAll(".group"));
  var folds = Array.prototype.slice.call(document.querySelectorAll("details.more"));

  // A link to a test that sits in a folded part of its group opens the fold.
  function reveal() {
    var id = decodeURIComponent(location.hash.slice(1));
    var target = id && document.getElementById(id);
    var fold = target && target.closest ? target.closest("details") : null;
    if (fold) {
      fold.open = true;
      target.scrollIntoView();
    }
  }
  window.addEventListener("hashchange", reveal);
  // Again once fonts and images have settled, or the scroll lands short.
  window.addEventListener("load", reveal);
  reveal();

  var note = document.querySelector(".note");
  if (!buttons.length || !note) return;

  var noteText = note.querySelector("[data-note]");
  var current = null;

  function apply(status) {
    current = status;

    entries.forEach(function (entry) {
      entry.hidden = !!status && entry.getAttribute("data-status") !== status;
    });
    // Filtering looks through the folded tests too, so open the folds
    // while a filter is on and close the ones we opened when it is off.
    folds.forEach(function (fold) {
      if (status && !fold.open) {
        fold.open = true;
        fold.setAttribute("data-opened-by-filter", "");
      } else if (!status && fold.hasAttribute("data-opened-by-filter")) {
        fold.open = false;
        fold.removeAttribute("data-opened-by-filter");
      }
      fold.hidden = !fold.querySelector(".entry:not([hidden])");
    });
    groups.forEach(function (group) {
      var empty = !group.querySelector(".entry:not([hidden])");
      group.hidden = empty;
      var link = document.querySelector('[data-cat="' + group.id + '"]');
      if (link) link.hidden = empty;
    });
    buttons.forEach(function (button) {
      var on = button.getAttribute("data-filter") === status;
      button.setAttribute("aria-pressed", String(on));
      if (on) {
        noteText.textContent = note
          .getAttribute("data-template")
          .replace("{label}", button.getAttribute("data-label"))
          .replace("{n}", button.getAttribute("data-count"))
          .replace("{total}", note.getAttribute("data-total"));
      }
    });
    note.hidden = !status;
    document.getElementById("tests").classList.toggle("is-filtered", !!status);
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      var status = button.getAttribute("data-filter");
      if (status === current) {
        apply(null);
        return;
      }
      apply(status);
      document.getElementById("tests").scrollIntoView();
    });
  });

  note.querySelector("[data-clear]").addEventListener("click", function () {
    apply(null);
  });
})();
