// Simple theme toggle: stores preference in localStorage and applies class to <html>
(function(){
  const KEY = 'astra-theme';
  const root = document.documentElement;
  const btn = document.getElementById('theme-toggle');
  const icon = document.getElementById('theme-icon');
  const label = document.getElementById('theme-label');
  const themes = ['light', 'dark', 'sunset'];

  function setThemeClass(theme){
    root.classList.remove('theme-dark', 'theme-sunset');
    if(theme !== 'light') root.classList.add(`theme-${theme}`);
  }

  function applyTheme(theme){
    setThemeClass(theme);
    btn.setAttribute('aria-pressed', theme !== 'light');

    switch(theme){
      case 'dark':
        icon.textContent = '🌅';
        label.textContent = 'Sunset';
        break;
      case 'sunset':
        icon.textContent = '☀️';
        label.textContent = 'Light';
        break;
      default:
        icon.textContent = '🌙';
        label.textContent = 'Dark';
    }
  }

  function nextTheme(current){
    const index = themes.indexOf(current);
    return themes[(index + 1) % themes.length];
  }

  function init(){
    if(!btn) return;
    const saved = localStorage.getItem(KEY);
    let theme = 'light';
    if(themes.includes(saved)) theme = saved;
    else if(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) theme = 'dark';

    applyTheme(theme);

    btn.addEventListener('click', ()=>{
      const current = root.classList.contains('theme-dark') ? 'dark' : root.classList.contains('theme-sunset') ? 'sunset' : 'light';
      const next = nextTheme(current);
      applyTheme(next);
      localStorage.setItem(KEY, next);
    });
  }

  // init on DOM ready
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
