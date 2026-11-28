(() => {
  const language = document.documentElement.lang;
  const page = new URL(window.location.href);
  const storageKey = 'preferredLanguage';

  if (page.searchParams.get('lang') === language) {
    try {
      window.localStorage.setItem(storageKey, language);
      page.searchParams.delete('lang');
      window.history.replaceState(window.history.state, '', page.href);
    } catch {
      // Keep the explicit language in the URL when the preference cannot be saved.
    }
    return;
  }

  if (language !== 'it' || !page.pathname.endsWith('/')) return;

  let preferredLanguage;
  try {
    preferredLanguage = window.localStorage.getItem(storageKey);
  } catch {
    // Use the browser language when storage is unavailable.
  }

  if (preferredLanguage !== 'it' && preferredLanguage !== 'en') {
    preferredLanguage = /^it(?:-|$)/i.test(navigator.language) ? 'it' : 'en';
  }

  if (preferredLanguage === 'en') {
    const english = new URL('en/index.html', page);
    english.search = page.search;
    english.hash = page.hash;
    window.location.replace(english.href);
  }
})();
