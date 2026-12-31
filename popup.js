const BASE = "https://www.xoenglish.com";
const LABELS = { tv: "TV", movie: "Film", speech: "Talks", book: "Books" };

const form = document.getElementById("search-form");
const input = document.getElementById("q");
const resultsEl = document.getElementById("results");

function fmtTime(sec) {
  const s = Math.max(0, Math.floor(Number(sec) || 0));
  return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
}

function workHref(lib, h) {
  const slug = h.work_slug || "";
  if (!slug) return `${BASE}/search/?q=${encodeURIComponent(input.value.trim())}`;
  if (lib === "tv" && h.season && h.episode) {
    return `${BASE}/ep/${slug}/s${String(h.season).padStart(2, "0")}e${String(h.episode).padStart(2, "0")}/`;
  }
  const cat = lib === "speech" ? "ted-talk" : lib;
  return `${BASE}/${cat}/${slug}/`;
}

function clearNode(el) {
  while (el.firstChild) el.removeChild(el.firstChild);
}

function renderSafeLine(container, rawText, span) {
  const text = String(rawText || "");
  const needle = String(span || "").trim();
  if (!needle) {
    container.textContent = text;
    return;
  }
  const idx = text.toLowerCase().indexOf(needle.toLowerCase());
  if (idx === -1) {
    container.textContent = text;
    return;
  }
  container.appendChild(document.createTextNode(text.slice(0, idx)));
  const mk = document.createElement("mark");
  mk.textContent = text.slice(idx, idx + needle.length);
  container.appendChild(mk);
  container.appendChild(document.createTextNode(text.slice(idx + needle.length)));
}

async function runSearch(query) {
  const q = String(query || "").trim();
  if (!q) return;
  clearNode(resultsEl);
  const loading = document.createElement("p");
  loading.className = "hint";
  loading.textContent = "Searching 4.94M+ lines across TV, Film, Talks & Books…";
  resultsEl.appendChild(loading);

  try {
    const resp = await fetch(`${BASE}/api/star?mode=smart&ctx=1&q=${encodeURIComponent(q)}`);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const data = await resp.json();
    clearNode(resultsEl);

    const counts = data.counts || {};
    const total = Number(data.total || counts.all || 0);

    const regBox = document.createElement("div");
    regBox.className = "reg-box";
    const regTop = document.createElement("div");
    regTop.className = "reg-top";
    const leftSpan = document.createElement("span");
    leftSpan.textContent = `“${q}”`;
    const rightSpan = document.createElement("strong");
    rightSpan.textContent = `${total.toLocaleString("en-US")} lines`;
    regTop.appendChild(leftSpan);
    regTop.appendChild(rightSpan);
    regBox.appendChild(regTop);

    const bars = document.createElement("div");
    bars.className = "reg-bars";
    for (const k of ["tv", "movie", "speech", "book"]) {
      const n = Number(counts[k] || 0);
      const pct = total > 0 ? Math.round((n / total) * 100) : 0;
      const pill = document.createElement("div");
      pill.className = "reg-pill";
      const b = document.createElement("b");
      b.textContent = `${pct}%`;
      const lbl = document.createTextNode(`${LABELS[k]} (${n.toLocaleString("en-US")})`);
      pill.appendChild(b);
      pill.appendChild(lbl);
      bars.appendChild(pill);
    }
    regBox.appendChild(bars);
    resultsEl.appendChild(regBox);

    const blocks = Array.isArray(data.results) ? data.results : [];
    let countShown = 0;
    for (const blk of blocks) {
      const lib = blk.indexUid;
      for (const h of (blk.hits || []).slice(0, 2)) {
        if (countShown >= 4) break;
        countShown++;
        const card = document.createElement("a");
        card.className = "hit-card";
        card.href = workHref(lib, h);
        card.target = "_blank";
        card.rel = "noopener";

        const meta = document.createElement("div");
        meta.className = "hit-meta";
        let src = `${LABELS[lib] || lib} · ${h.work || ""}`;
        if (h.season && h.episode) {
          src += ` S${String(h.season).padStart(2, "0")}E${String(h.episode).padStart(2, "0")}`;
        }
        const s1 = document.createElement("span");
        s1.textContent = src;
        const s2 = document.createElement("span");
        s2.textContent = lib !== "book" && h.start_seconds ? fmtTime(h.start_seconds) : "";
        meta.appendChild(s1);
        meta.appendChild(s2);

        const line = document.createElement("div");
        line.className = "hit-line";
        renderSafeLine(line, h.text, h.span || q);

        card.appendChild(meta);
        card.appendChild(line);
        resultsEl.appendChild(card);
      }
    }

    const fullLink = document.createElement("a");
    fullLink.className = "open-full";
    fullLink.href = `${BASE}/tools/movie-quote-finder/?q=${encodeURIComponent(q)}&utm_source=ext_popup`;
    fullLink.target = "_blank";
    fullLink.rel = "noopener";
    fullLink.textContent = `▶ Play 5 Real Movie Clips for “${q}” →`;
    fullLink.addEventListener("click", (ev) => {
      if (typeof chrome !== "undefined" && chrome.windows && chrome.windows.create) {
        ev.preventDefault();
        chrome.windows.create({
          url: fullLink.href,
          type: "popup",
          width: 460,
          height: 740
        });
      }
    });
    resultsEl.appendChild(fullLink);
  } catch (err) {
    clearNode(resultsEl);
    const p = document.createElement("p");
    p.className = "hint";
    p.textContent = "Could not reach xoenglish.com. Click below to open search directly.";
    resultsEl.appendChild(p);
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  runSearch(input.value);
});

document.querySelectorAll(".chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    input.value = btn.dataset.q || "";
    runSearch(input.value);
  });
});
