// Interatividade: anima barra skills bainhira tama iha ekran, no fecha menu mobile bainhira klik link.
(function () {
  document.documentElement.classList.add("js");

  var bars = document.querySelectorAll(".skill-bar");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.4 });
    bars.forEach(function (b) { io.observe(b); });
  } else {
    bars.forEach(function (b) { b.classList.add("in"); });
  }

  document.querySelectorAll("#menu .nav-link").forEach(function (link) {
    link.addEventListener("click", function () {
      var menu = document.getElementById("menu");
      if (menu && menu.classList.contains("show") && window.bootstrap) {
        bootstrap.Collapse.getOrCreateInstance(menu).hide();
      }
    });
  });
})();

