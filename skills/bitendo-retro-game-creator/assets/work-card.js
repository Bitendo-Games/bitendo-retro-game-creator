// Reused by the standalone showcase and the catalog viewer.
const WorkActivity = (() => {
  const cache = new Map();
  const watched = new Map();
  function read(key) {
    let value = cache.get(key);
    try { value = JSON.parse(localStorage.getItem(key)) || value; } catch {}
    return value || { views: 0, shares: 0, downloads: 0, liked: false };
  }
  function record(id, event) {
    const key = 'bitendo:activity:' + id;
    const value = read(key);
    if (event === 'like') value.liked = !value.liked;
    else value[event] = (value[event] || 0) + 1;
    cache.set(key, value);
    try { localStorage.setItem(key, JSON.stringify(value)); } catch {}
    watched.get(key)?.(value);
  }
  function bind(card, id) {
    const key = 'bitendo:activity:' + id;
    watched.clear();
    watched.set(key, value => {
      for (const count of card.querySelectorAll('[data-count]')) {
        const name = count.dataset.count;
        count.textContent = name === 'like' ? Number(value.liked) : value[name] || 0;
      }
      card.querySelector('[data-like]').setAttribute('aria-pressed', String(value.liked));
    });
    card.querySelector('[data-like]').onclick = () => record(id, 'like');
    record(id, 'views');
  }
  window.addEventListener('storage', e => { if (watched.has(e.key)) watched.get(e.key)(read(e.key)); });
  return { bind, record };
})();
async function shareWork({ title, text, url, onShared, openFallback }) {
  if (url && navigator.share) {
    try { await navigator.share({ title, text, url }); onShared(); return; }
    catch (err) { if (err.name === 'AbortError') return; }
  }
  openFallback();
}
async function copyShareText(field) {
  if (location.protocol === 'file:') {
    field.focus(); field.select();
    if (document.execCommand('copy')) return true;
  }
  try { await navigator.clipboard.writeText(field.value); return true; }
  catch {
    field.focus(); field.select();
    return document.execCommand('copy');
  }
}
