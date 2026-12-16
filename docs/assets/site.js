const search = document.querySelector("#search");
const cards = [...document.querySelectorAll("[data-search]")];
const directory = document.querySelector("#search-results");
const reader = document.querySelector("#reader");
const hero = document.querySelector("#hero");

function normalize(value) {
  return value.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
}

search.addEventListener("input", () => {
  const query = normalize(search.value.trim());
  if (directory) directory.hidden = !query;
  if (reader) reader.hidden = Boolean(query);
  if (hero) hero.hidden = Boolean(query);
  let visible = 0;
  for (const card of cards) {
    card.hidden = !normalize(card.dataset.search).includes(query);
    if (!card.hidden) visible += 1;
  }
  document.querySelector("#empty").hidden = visible > 0;
});
