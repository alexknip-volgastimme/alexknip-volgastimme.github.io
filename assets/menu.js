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
