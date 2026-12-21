// Two small things: remember a hand-picked language, and open the fold
// a linked test sits in. The page reads fine without any of this.
(function () {
  // Language links: remember the choice so the first-visit redirect
  // (see the inline script on the English page) stops second-guessing it.
  document.querySelectorAll("[data-set-lang]").forEach(function (link) {
    function keepLocation() {
      link.search = location.search;
      link.hash = location.hash;
    }
    keepLocation();
    window.addEventListener("hashchange", keepLocation);
    link.addEventListener("click", function () {
      try {
        localStorage.setItem("lang", link.getAttribute("data-set-lang"));
      } catch (e) {}
    });
  });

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
})();
