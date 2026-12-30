/*
 * Remember the reader's language choice and send returning English readers
 * from the site root to the English home page. The URL is always the source
 * of truth for the language of the current page.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "site-language";
  // The first entry is the GitHub Pages project sub-path; "/" is local preview.
  var BASE_PATHS = ["/markdown-notes/", "/"];

  function readPreference() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (error) {
      return null;
    }
  }

  function writePreference(language) {
    try {
      window.localStorage.setItem(STORAGE_KEY, language);
    } catch (error) {
      // Storage may be unavailable (private mode / blocked cookies). The
      // switcher links still work because navigation is URL based.
    }
  }

  function getBaseAndRest() {
    var pathname = window.location.pathname;
    for (var i = 0; i < BASE_PATHS.length; i += 1) {
      var base = BASE_PATHS[i];
      if (pathname.indexOf(base) === 0) {
        return { base: base, rest: pathname.slice(base.length) };
      }
    }
    return { base: "/", rest: pathname.replace(/^\//, "") };
  }

  function localeFromRest(rest) {
    return rest === "en" || rest.indexOf("en/") === 0 || rest === "en.html"
      ? "en"
      : "zh";
  }

  function localeFromPathname(pathname) {
    for (var i = 0; i < BASE_PATHS.length; i += 1) {
      var base = BASE_PATHS[i];
      if (pathname.indexOf(base) === 0) {
        return localeFromRest(pathname.slice(base.length));
      }
    }
    return null;
  }

  var location = getBaseAndRest();
  var stored = readPreference();
  var isRoot =
    location.rest === "" ||
    location.rest === "index.html" ||
    location.rest === "en/index.html";

  // Only redirect when the reader previously chose English. A first visit to
  // "/" stays Chinese.
  if (
    isRoot &&
    location.rest !== "en/index.html" &&
    stored === "en"
  ) {
    window.location.replace(
      location.base + "en/" + window.location.search + window.location.hash
    );
    return;
  }

  writePreference(localeFromRest(location.rest));

  // Material renders the language picker as links carrying an hreflang
  // attribute. Store the target language as soon as a link is activated.
  document.addEventListener("click", function (event) {
    var target = event.target;
    var link = target && target.closest ? target.closest("a[hreflang]") : null;
    if (!link) {
      return;
    }
    var lang = (link.getAttribute("hreflang") || "").toLowerCase();
    if (lang === "en" || lang.indexOf("en-") === 0) {
      writePreference("en");
    } else if (lang === "zh" || lang.indexOf("zh-") === 0) {
      writePreference("zh");
    }
  });

  /*
   * The search index contains both locales. Keep the visible result list in
   * the language of the current page by hiding result groups whose links
   * point at the other locale. Results are re-rendered on every query.
   */
  function applySearchLanguageFilter() {
    var currentLocale = localeFromRest(getBaseAndRest().rest);
    var items = document.querySelectorAll(".md-search-result__item");
    for (var i = 0; i < items.length; i += 1) {
      var item = items[i];
      var link = item.querySelector("a.md-search-result__link[href]");
      if (!link) {
        continue;
      }
      var href = link.getAttribute("href");
      var resultLocale = null;
      try {
        resultLocale = localeFromPathname(new URL(href, window.location.href).pathname);
      } catch (error) {
        resultLocale = null;
      }
      var visible = resultLocale === null || resultLocale === currentLocale;
      item.hidden = !visible;
      item.style.display = visible ? "" : "none";
    }
  }

  function watchSearchResults() {
    applySearchLanguageFilter();
    var target = document.querySelector(".md-search-result__list");
    if (!target || !window.MutationObserver) {
      return;
    }
    var scheduled = false;
    var observer = new MutationObserver(function () {
      if (scheduled) {
        return;
      }
      scheduled = true;
      window.requestAnimationFrame(function () {
        scheduled = false;
        applySearchLanguageFilter();
      });
    });
    observer.observe(target, { childList: true, subtree: true });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", watchSearchResults);
  } else {
    watchSearchResults();
  }
})();
