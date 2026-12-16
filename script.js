// A site-wide theme switch and two small controls for the project and game pages.
const themeToggle = document.getElementById('theme-toggle');
let savedTheme = null;
try { savedTheme = localStorage.getItem('portfolio-theme'); } catch (error) { /* The page still works if storage is unavailable. */ }
function setTheme(dark) {
  document.body.classList.toggle('dark-mode', dark);
  themeToggle.setAttribute('aria-pressed', String(dark));
  themeToggle.textContent = dark ? '☀ Light mode' : '☾ Dark mode';
}
setTheme(savedTheme === 'dark');
themeToggle.addEventListener('click', () => {
  const dark = !document.body.classList.contains('dark-mode');
  setTheme(dark);
  try { localStorage.setItem('portfolio-theme', dark ? 'dark' : 'light'); } catch (error) { /* Theme remains active for this page. */ }
});
const counter = document.getElementById('click-count');
if (counter) {
  let rounds = 0;
  document.getElementById('add-round').addEventListener('click', () => { counter.textContent = ++rounds; });
  document.getElementById('reset-rounds').addEventListener('click', () => { rounds = 0; counter.textContent = rounds; });
}
const backToTop = document.getElementById('back-to-top');
if (backToTop) backToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }));
