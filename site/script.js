document.querySelectorAll(".languages a").forEach((link) => {
  const localeUrl = new URL(link.href);
  const keepSection = () => {
    localeUrl.hash = window.location.hash;
    link.href = localeUrl.href;
  };
  keepSection();
  window.addEventListener("hashchange", keepSection);
});
