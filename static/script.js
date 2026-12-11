(() => {
  const themeButton = document.querySelector('.theme-toggle');
  const savedTheme = localStorage.getItem('mirali-theme');
  if (savedTheme === 'dark') document.documentElement.dataset.theme = 'dark';

  const updateThemeLabel = () => {
    const dark = document.documentElement.dataset.theme === 'dark';
    themeButton?.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
  };
  updateThemeLabel();
  themeButton?.addEventListener('click', () => {
    const dark = document.documentElement.dataset.theme !== 'dark';
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    localStorage.setItem('mirali-theme', dark ? 'dark' : 'light');
    updateThemeLabel();
  });

  const bioButton = document.querySelector('[data-bio-toggle]');
  const extraBio = document.querySelector('.extra-bio');
  bioButton?.addEventListener('click', () => {
    const expanded = bioButton.getAttribute('aria-expanded') === 'true';
    bioButton.setAttribute('aria-expanded', String(!expanded));
    extraBio.hidden = expanded;
    bioButton.innerHTML = expanded ? 'A bit more <span aria-hidden="true">＋</span>' : 'A bit less <span aria-hidden="true">−</span>';
  });
})();
