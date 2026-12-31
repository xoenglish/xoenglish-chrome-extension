const MENU_ID = "xoenglish-lookup";
const MENU_DAILY_ID = "xoenglish-daily-ear";

function getMenuTitle() {
  try {
    if (chrome && chrome.i18n && chrome.i18n.getMessage) {
      const m = chrome.i18n.getMessage("ctxMenuTitle");
      if (m && m.indexOf("%s") >= 0) return "🎬 " + m;
    }
  } catch (e) {}
  return '🎬 Hear "%s" in TV & Movie Clips (XO English)';
}

function ensureContextMenu() {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: MENU_ID,
      title: getMenuTitle(),
      contexts: ["selection"]
    });
    chrome.contextMenus.create({
      id: MENU_DAILY_ID,
      title: "🎧 Daily 45s Sitcom Ear Test (XO English)",
      contexts: ["action"]
    });
  });
}

chrome.runtime.onInstalled.addListener(ensureContextMenu);
if (chrome.runtime.onStartup) {
  chrome.runtime.onStartup.addListener(ensureContextMenu);
}

function openClipPopupWindow(targetUrl) {
  if (chrome.windows && chrome.windows.create) {
    chrome.windows.create(
      {
        url: targetUrl,
        type: "popup",
        width: 460,
        height: 740
      },
      () => {
        if (chrome.runtime && chrome.runtime.lastError) {
          chrome.tabs.create({ url: targetUrl });
        }
      }
    );
  } else {
    chrome.tabs.create({ url: targetUrl });
  }
}

chrome.contextMenus.onClicked.addListener((info) => {
  if (info.menuItemId === MENU_DAILY_ID) {
    chrome.tabs.create({ url: "https://www.xoenglish.com/daily/?utm_source=ext_ctx" });
    return;
  }
  if (info.menuItemId !== MENU_ID || !info.selectionText) return;
  const query = info.selectionText.trim().slice(0, 120);
  if (!query) return;
  const targetUrl =
    "https://www.xoenglish.com/tools/movie-quote-finder/?q=" +
    encodeURIComponent(query) +
    "&utm_source=ext_popup_clip";
  openClipPopupWindow(targetUrl);
});
