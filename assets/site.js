const menu = document.querySelector('.menu-toggle');
const narrow = matchMedia('(max-width: 960px)');
function resizeMenu() {
  menu.hidden = !narrow.matches;
  menu.setAttribute('aria-expanded', 'false');
}
menu.addEventListener('click', () => {
  menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    menu.setAttribute('aria-expanded', 'false');
    menu.focus();
  }
});
narrow.addEventListener('change', resizeMenu);
resizeMenu();

const catalog = document.querySelector('.catalog');
if (catalog) {
  const rows = [...catalog.querySelectorAll('tbody tr')];
  const search = document.querySelector('#module-search');
  const category = document.querySelector('#module-category');
  const previous = document.querySelector('#prev');
  const next = document.querySelector('#next');
  const status = document.querySelector('#catalog-status');
  const pageSize = 12;
  let page = 0;

  function render() {
    const term = search.value.trim().toLowerCase();
    const matches = rows.filter(row =>
      row.cells[0].textContent.toLowerCase().includes(term) &&
      (!category.value || row.cells[1].textContent === category.value)
    );
    const first = page * pageSize;
    const visible = new Set(matches.slice(first, first + pageSize));
    for (const row of rows) row.hidden = !visible.has(row);
    status.textContent = matches.length
      ? `Showing ${first + 1}–${first + visible.size} of ${matches.length} ${matches.length === 1 ? 'module' : 'modules'}`
      : 'No matching modules. Try another name or category.';
    previous.disabled = page === 0;
    next.disabled = first + pageSize >= matches.length;
    previous.parentElement.hidden = matches.length <= pageSize;
  }
  function filter() {
    page = 0;
    render();
  }
  function changePage(delta) {
    page += delta;
    render();
    status.tabIndex = -1;
    status.focus({preventScroll: true});
    status.scrollIntoView({block: 'start'});
  }
  previous.addEventListener('click', () => changePage(-1));
  next.addEventListener('click', () => changePage(1));
  category.addEventListener('change', filter);
  search.addEventListener('input', filter);
  catalog.querySelector('.catalog-tools').hidden = false;
  render();
}
