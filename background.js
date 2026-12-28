const MENU_ID = "xoenglish-lookup";

function getMenuTitle() {
  try {
    if (chrome && chrome.i18n && chrome.i18n.getMessage) {
      const m = chrome.i18n.getMessage("ctxMenuTitle");
      if (m && m.indexOf("%s") >= 0) return m;
    }
  } catch (e) {}
  return 'Hear "%s" in TV & Movie Clips (XO English)';
}

function ensureContextMenu() {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: MENU_ID,
      title: getMenuTitle(),
      contexts: ["selection"]
    });
  });
}

chrome.runtime.onInstalled.addListener(ensureContextMenu);
if (chrome.runtime.onStartup) {
  chrome.runtime.onStartup.addListener(ensureContextMenu);
}

chrome.contextMenus.onClicked.addListener((info) => {
  if (info.menuItemId !== MENU_ID || !info.selectionText) return;
  const query = info.selectionText.trim().slice(0, 120);
  if (!query) return;
  const targetUrl = "https://www.xoenglish.com/search/?q=" + encodeURIComponent(query);
  chrome.tabs.create({ url: targetUrl });
});
