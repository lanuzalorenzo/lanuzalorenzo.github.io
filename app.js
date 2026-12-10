const navLinks = [...document.querySelectorAll('.page-index a[href^="#"]')];
const expandButtons = [...document.querySelectorAll("[data-expand-all]")];

// Las anclas antiguas de la portada viven ahora en páginas propias. Se conserva
// el fragmento para que un enlace a un grupo concreto caiga en su sitio.
// `replace` no deja entrada en el historial: «atrás» vuelve a donde estaba.
const legacyPages = [
  ["#portfolio", "portfolio.html"],
  ["#capa-", "portfolio.html"],
  ["#comicteca", "comicteca.html"],
  ["#api", "api.html"],
  ["#ia", "ia.html"],
];
const atHome = location.pathname.endsWith("/") || /(?:^|\/)index\.html$/.test(location.pathname);
const legacyPage = atHome ? legacyPages.find(([prefix]) => location.hash.startsWith(prefix)) : null;
if (legacyPage) location.replace(legacyPage[1] + location.hash);

// Llegada con ancla: el <head> marca <html class="landing-hash"> para que el
// salto inicial no se anime. Al cargar se retira y vuelve el desplazamiento
// suave para los clics siguientes. El destino ya es el punto de partida de la
// navegación por teclado.
const landingRoot = document.documentElement;
if (landingRoot.classList.contains("landing-hash")) {
  const releaseLanding = () => landingRoot.classList.remove("landing-hash");
  if (document.readyState === "complete") releaseLanding();
  else window.addEventListener("load", releaseLanding, { once: true });
}

function setActiveSection(id) {
  navLinks.forEach((link) => {
    const isActive = id !== null && link.getAttribute("href") === `#${id}`;
    link.classList.toggle("is-active", isActive);
    if (isActive) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
}

function updateActiveSection() {
  // En las páginas de detalle el enlace activo lo fija el build: no hay spy.
  if (navLinks.length === 0) return;

  const header = document.querySelector(".site-header");
  const marker = window.scrollY + (header?.offsetHeight ?? 78) + window.innerHeight * 0.18;
  const sections = [...document.querySelectorAll("main > section[id]")];
  let current = null;

  sections.forEach((section) => {
    if (section.getBoundingClientRect().top + window.scrollY <= marker) current = section.id;
  });

  if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
    current = sections.at(-1)?.id ?? current;
  }

  setActiveSection(current === "inicio" ? null : current);
}

let spyFrame = null;
window.addEventListener("scroll", () => {
  if (spyFrame !== null) return;
  spyFrame = requestAnimationFrame(() => {
    updateActiveSection();
    spyFrame = null;
  });
}, { passive: true });
window.addEventListener("resize", updateActiveSection);
updateActiveSection();

const expandControllers = expandButtons.map((button) => {
  const scope = document.querySelector(button.dataset.expandAll);
  const groups = scope ? [...scope.querySelectorAll(".module-group")] : [];

  const sync = () => {
    const allOpen = groups.length > 0 && groups.every((group) => group.open);
    button.setAttribute("aria-expanded", String(allOpen));
    button.textContent = allOpen ? "Contraer todos" : "Desplegar todos";
  };

  button.addEventListener("click", () => {
    const expand = button.getAttribute("aria-expanded") !== "true";
    groups.forEach((group) => {
      group.open = expand;
    });
    sync();
  });

  groups.forEach((group) => group.addEventListener("toggle", sync));
  sync();

  return sync;
});

const expandableItems = [...document.querySelectorAll(".timeline-item, .module-group")];
let printState = [];

window.addEventListener("beforeprint", () => {
  printState = expandableItems.map((item) => item.open);
  expandableItems.forEach((item) => {
    item.open = true;
  });
});

window.addEventListener("afterprint", () => {
  expandableItems.forEach((item, index) => {
    item.open = printState[index] ?? item.open;
  });
  expandControllers.forEach((sync) => sync());
});

const year = document.querySelector("#current-year");
if (year) year.textContent = String(new Date().getFullYear());
