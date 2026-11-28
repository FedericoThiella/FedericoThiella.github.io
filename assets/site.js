const sections = [...document.querySelectorAll('main > section[id]')];
const navigation = [...document.querySelectorAll('header nav a')];
const menu = document.querySelector('#mobile-nav');
const menuButton = document.querySelector('.menu-btn');
const languageLink = document.querySelector('.language');
const alternate = languageLink.getAttribute('href');

function closeMenu() {
  menu.hidden = true;
  menuButton.setAttribute('aria-expanded', 'false');
}
menuButton.addEventListener('click', () => {
  if (!menu.hidden) return closeMenu();
  menu.hidden = false;
  menuButton.setAttribute('aria-expanded', 'true');
});
for (const link of menu.querySelectorAll('a')) link.addEventListener('click', closeMenu);
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && !menu.hidden) {
    closeMenu();
    menuButton.focus();
  }
});
window.matchMedia('(min-width: 761px)').addEventListener('change', closeMenu);

let scheduled = false;
function markSection() {
  scheduled = false;
  const offset = document.querySelector('header').offsetHeight + 52;
  const nearEnd = window.scrollY > 0 && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 3;
  const current = nearEnd ? sections.at(-1) : sections.filter(section => section.getBoundingClientRect().top <= offset).pop() || sections[0];
  for (const link of navigation) {
    if (link.hash === '#' + current.id) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
  languageLink.href = current === sections[0] ? alternate : alternate + '#' + current.id;
}
function requestMark() {
  if (!scheduled) {
    scheduled = true;
    requestAnimationFrame(markSection);
  }
}
window.addEventListener('scroll', requestMark, {passive: true});
window.addEventListener('resize', requestMark);
window.addEventListener('pageshow', requestMark);
markSection();

const today = new Date();
today.setHours(0,0,0,0);
for (const time of document.querySelectorAll('#seminari time')) {
  const day = new Date(time.dateTime + 'T00:00:00');
  if (day > today) {
    time.append(document.documentElement.lang === 'en' ? ' · Scheduled' : ' · In programma');
  }
}
