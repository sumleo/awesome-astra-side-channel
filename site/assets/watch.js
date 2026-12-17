// Video on the page. Two jobs:
//
//   1. A link marked data-embed points at a test's original video. A
//      click swaps in the platform's own player (YouTube, Bilibili, X),
//      so the original plays here, served by the platform. Nothing is
//      loaded from those sites until someone asks for it.
//   2. The illustrations loop only while they are on screen.
//
// Without this script the links simply open the original.
(function () {
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var loops = Array.prototype.slice.call(document.querySelectorAll("video[data-loop]"));
  if (reduce) {
    loops.forEach(function (video) {
      video.removeAttribute("autoplay");
      video.pause();
      video.controls = true;
    });
  } else if ("IntersectionObserver" in window) {
    var watcher = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) {
          entry.target.pause();
          return;
        }
        var started = entry.target.play();
        if (started && started.catch) started.catch(function () {});
      });
    }, { threshold: 0.2 });
    loops.forEach(function (video) { watcher.observe(video); });
  }

  var FRAMES = {
    youtube: function (id) { return "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0&playsinline=1"; },
    bilibili: function (id) { return "https://player.bilibili.com/player.html?bvid=" + encodeURIComponent(id) + "&autoplay=1&danmaku=0&high_quality=1"; },
    // X's bare video player: the clip alone, without the rest of the post.
    x: function (id) { return "https://x.com/i/videos/tweet/" + encodeURIComponent(id); },
  };

  // The player, plus a way out to the original in case it is blocked
  // on this network or the visitor would rather watch it there.
  function player(link, fitted) {
    var kind = link.getAttribute("data-embed");
    var wrap = document.createElement("div");
    wrap.className = "player";
    var box = document.createElement("div");
    box.className = "player-frame";
    // In the list the player takes the video's own shape, kept short
    // enough that an upright clip still fits on screen.
    var ratio = parseFloat(link.getAttribute("data-ratio"));
    if (fitted && ratio > 0) {
      box.style.aspectRatio = String(ratio);
      wrap.style.maxWidth = "min(44rem, " + (70 * ratio).toFixed(1) + "vh)";
    }
    var frame = document.createElement("iframe");
    frame.src = FRAMES[kind](link.getAttribute("data-id"));
    frame.title = link.getAttribute("aria-label") || link.textContent;
    frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    frame.allowFullscreen = true;
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    box.appendChild(frame);
    wrap.appendChild(box);
    var out = document.createElement("a");
    out.className = "player-open";
    out.href = link.href;
    out.target = "_blank";
    out.rel = "noopener";
    out.textContent = (link.getAttribute("data-open") || link.href) + " ↗";
    wrap.appendChild(out);
    return wrap;
  }

  document.addEventListener("click", function (event) {
    var link = event.target.closest ? event.target.closest("a[data-embed]") : null;
    if (!link || !FRAMES[link.getAttribute("data-embed")]) return;
    if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();

    // On the wall, the player takes the cover's place.
    var media = link.closest(".shot-media");
    if (media) {
      media.classList.add("is-playing");
      media.replaceChild(player(link, false), link);
      return;
    }

    // In the list, it opens under the test, and the same link closes it.
    var entry = link.closest(".entry-body") || link.parentNode;
    var open = entry.querySelector(".player");
    var label = link.querySelector("span");
    if (open) {
      open.parentNode.removeChild(open);
      link.setAttribute("aria-expanded", "false");
      if (label && link.watchLabel) label.textContent = link.watchLabel;
      return;
    }
    entry.appendChild(player(link, true));
    link.setAttribute("aria-expanded", "true");
    if (label && link.getAttribute("data-close")) {
      link.watchLabel = label.textContent;
      label.textContent = link.getAttribute("data-close");
    }
  });
})();
