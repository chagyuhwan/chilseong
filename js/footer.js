(function () {
  var mount = document.getElementById("footer-mount");
  if (!mount) return;

  fetch("partials/footer-sub.html")
    .then(function (res) {
      if (!res.ok) throw new Error("footer load failed");
      return res.text();
    })
    .then(function (html) {
      mount.outerHTML = html;
      var yearEl = document.querySelector(".site-footer #year");
      if (yearEl) yearEl.textContent = String(new Date().getFullYear());
    })
    .catch(function () {
      mount.innerHTML =
        '<footer class="site-footer"><div class="footer-bar"><div class="container"><p class="footer-copy">© ' +
        new Date().getFullYear() +
        " 칠성궁(대표 박영덕).</p></div></div></footer>";
    });
})();