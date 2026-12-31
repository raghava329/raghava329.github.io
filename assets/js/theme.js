/* Small, dependency-free theme preference. No tracking or remote requests. */
(() => {
  'use strict';
  const key = 'raghava-portfolio-theme';
  const root = document.documentElement;
  const supportsMedia = typeof window.matchMedia === 'function';
  const media = supportsMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  let preference = null;
  try {
    const saved = localStorage.getItem(key);
    if (saved === 'light' || saved === 'dark') preference = saved;
  } catch (_) { /* Keep working when storage is unavailable. */ }
  const systemTheme = () => media && media.matches ? 'dark' : 'light';
  const currentTheme = () => preference || systemTheme();
  let button = null;
  const apply = () => {
    const dark = currentTheme() === 'dark';
    root.dataset.theme = dark ? 'dark' : 'light';
    if (button) {
      button.setAttribute('aria-pressed', String(dark));
      button.textContent = dark ? 'Light mode' : 'Dark mode';
      button.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    }
  };
  apply(); // Before stylesheet loading, to avoid a flash of the wrong theme.
  document.addEventListener('DOMContentLoaded', () => {
    button = document.querySelector('.theme-toggle');
    if (!button) return;
    button.hidden = false;
    apply();
    button.addEventListener('click', () => {
      preference = currentTheme() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, preference); } catch (_) {}
      apply();
    });
  });
  if (media && media.addEventListener) media.addEventListener('change', () => {
    if (!preference) apply();
  });
  window.addEventListener('storage', (event) => {
    if (event.key === key || event.key === null) {
      preference = event.newValue === 'light' || event.newValue === 'dark' ? event.newValue : null;
      apply();
    }
  });
})();
