const PAGE_SIZE = 10;
const search = document.querySelector("#search");
const cards = [...document.querySelectorAll("[data-search]")];
const cardsWrap = document.querySelector(".cards");
const directory = document.querySelector("#search-results");
const catalogSection = document.querySelector("#catalogo");
const emptyState = document.querySelector("#empty");
const reader = document.querySelector("#reader");
const hero = document.querySelector("#hero");

// Aplica a logo como favicon em todas as páginas
(function applyFavicon() {
  const styleLink = document.querySelector('link[href$="assets/style.css"]');
  if (!styleLink) return;
  const logoHref = styleLink.getAttribute("href").replace(/style\.css$/, "logo.svg");
  let icon = document.querySelector('link[rel="icon"]');
  if (!icon) {
    icon = document.createElement("link");
    icon.rel = "icon";
    icon.type = "image/svg+xml";
    document.head.appendChild(icon);
  }
  icon.href = logoHref;
})();

// Pastas de temas recolhidas por padrão (mantém aberta só a rota do guia ativo)
document.querySelectorAll(".folders details").forEach((details) => {
  details.open = Boolean(details.querySelector('a[aria-current="page"]'));
});

let currentPage = getInitialPage();
let filteredCards = [...cards];

function getInitialPage() {
  const params = new URLSearchParams(window.location.search);
  const raw = parseInt(params.get("pagina") || "1", 10);
  return Number.isFinite(raw) && raw > 0 ? raw : 1;
}

function normalize(value) {
  return value.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
}

function ensurePaginationBar() {
  if (!catalogSection) return null;
  let bar = document.querySelector("#pagination");
  if (!bar) {
    bar = document.createElement("nav");
    bar.id = "pagination";
    bar.className = "pagination";
    bar.setAttribute("aria-label", "Paginação dos guias");
    catalogSection.appendChild(bar);
  }
  return bar;
}

function getPageItems(totalPages, page) {
  if (totalPages <= 7) {
    return Array.from({ length: totalPages }, (_, i) => i + 1);
  }
  const items = [1];
  const start = Math.max(2, page - 1);
  const end = Math.min(totalPages - 1, page + 1);
  if (start > 2) items.push("...");
  for (let i = start; i <= end; i += 1) items.push(i);
  if (end < totalPages - 1) items.push("...");
  items.push(totalPages);
  return items;
}

function updateUrlPage(page) {
  const url = new URL(window.location.href);
  if (page <= 1) url.searchParams.delete("pagina");
  else url.searchParams.set("pagina", String(page));
  window.history.replaceState({}, "", url);
}

function renderPage(scrollToTop = false) {
  const total = filteredCards.length;
  const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
  if (currentPage > totalPages) currentPage = totalPages;

  const start = (currentPage - 1) * PAGE_SIZE;
  const end = start + PAGE_SIZE;
  const visibleSet = new Set(filteredCards.slice(start, end));

  for (const card of cards) {
    card.hidden = !visibleSet.has(card);
  }

  if (emptyState) emptyState.hidden = total > 0;

  const bar = ensurePaginationBar();
  if (!bar) return;

  if (total === 0) {
    bar.hidden = true;
    bar.innerHTML = "";
    return;
  }

  bar.hidden = false;
  const showingStart = start + 1;
  const showingEnd = Math.min(end, total);
  const infoText = `Mostrando ${showingStart}–${showingEnd} de ${total} ${total === 1 ? "guia" : "guias"}`;

  if (totalPages <= 1) {
    bar.innerHTML = `<span class="page-info">${infoText}</span>`;
    return;
  }

  const parts = [];
  parts.push(
    `<button type="button" class="page-btn page-nav" data-page="${currentPage - 1}" ${currentPage === 1 ? "disabled" : ""} aria-label="Página anterior">← <span>Anterior</span></button>`
  );

  parts.push('<div class="page-numbers">');
  for (const item of getPageItems(totalPages, currentPage)) {
    if (item === "...") {
      parts.push('<span class="page-ellipsis" aria-hidden="true">…</span>');
    } else {
      const active = item === currentPage;
      parts.push(
        `<button type="button" class="page-btn${active ? " is-active" : ""}" data-page="${item}"${active ? ' aria-current="page"' : ""}>${item}</button>`
      );
    }
  }
  parts.push("</div>");

  parts.push(
    `<span class="page-mobile-status" aria-live="polite">${currentPage} / ${totalPages}</span>`
  );

  parts.push(
    `<button type="button" class="page-btn page-nav" data-page="${currentPage + 1}" ${currentPage === totalPages ? "disabled" : ""} aria-label="Próxima página"><span>Próxima</span> →</button>`
  );

  bar.innerHTML = `${parts.join("")}<span class="page-info">${infoText}</span>`;

  bar.querySelectorAll("button[data-page]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = parseInt(btn.dataset.page, 10);
      if (!Number.isFinite(next) || next < 1 || next > totalPages || next === currentPage) return;
      currentPage = next;
      updateUrlPage(currentPage);
      renderPage(true);
    });
  });

  if (scrollToTop && catalogSection) {
    catalogSection.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function applySearch() {
  const query = search ? normalize(search.value.trim()) : "";
  if (directory) directory.hidden = !query;
  if (reader) reader.hidden = Boolean(query);
  if (hero) hero.hidden = Boolean(query);

  filteredCards = query
    ? cards.filter((card) => normalize(card.dataset.search).includes(query))
    : [...cards];

  currentPage = query ? 1 : currentPage;
  if (query) updateUrlPage(1);
  renderPage(false);
}

if (search) {
  search.addEventListener("input", applySearch);
}

if (cardsWrap && cards.length > 0) {
  renderPage(false);
}
