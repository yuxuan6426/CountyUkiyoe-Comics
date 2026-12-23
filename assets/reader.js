"use strict";
const byId = id => document.getElementById(id);

// Open a cited line, including when arriving in another tab or using browser history.
function reveal() {
  const key = location.hash.slice(1);
  const text = byId("transcript");
  const node = byId(key);
  if (!text || !node) return;
  if (key === "references" || /^text-\d\d$/.test(key)) {
    text.open = true;
    node.scrollIntoView({block: "start"});
    node.focus({preventScroll: true});
  }
}

function enableCitations() {
  const title = document.querySelector("h1");
  const manual = byId("manual");
  const status = byId("copy-result");
  let hide;
  const field = manual.querySelector("textarea");
  manual.querySelector("button").onclick = () => manual.close();
  for (const button of document.querySelectorAll("[data-cite]")) {
    button.hidden = false;
    button.onclick = async () => {
      const url = new URL(location.href);
      url.search = "";
      url.hash = "panel-" + button.dataset.cite;
      const label = "第 " + title.dataset.number + " 话 · " + title.textContent.replace(/^第.+?话[：:]/u, "");
      const citation = [
        label + " · 第 " + Number(button.dataset.cite) + " 幅", url.href,
        "县城浮世绘竖屏连环画 · yuxuan6426",
        "https://github.com/yuxuan6426/CountyUkiyoe-Comics",
        "CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans"
      ].join("\n");
      try {
        await navigator.clipboard.writeText(citation);
        status.textContent = "已复制本幅链接、署名和许可";
        status.hidden = false;
        clearTimeout(hide);
        hide = setTimeout(() => { status.hidden = true; }, 2500);
      } catch {
        field.value = citation;
        if (!manual.open) manual.showModal();
        field.select();
      }
    };
  }
}

const normalize = value => value.normalize("NFKC").trim().toLowerCase().replace(/\s+/gu, " ");

function hits(book, term) {
  const matches = [];
  for (const chapter of book.chapters) {
    const { title, arc, cast, panels, slug } = chapter;
    const path = "chapters/" + slug + "/index.html";
    const includes = value => normalize(value).includes(term);
    if ([title, arc, ...cast].some(includes)) matches.push({ title, path });
    for (const { number, transcript, beat, alt } of panels) {
      if ([transcript, beat, alt].some(includes)) matches.push({ title, number, path });
    }
  }
  return matches;
}

function enableSearch() {
  const field = byId("query");
  const more = byId("more");
  const list = byId("matches");
  const status = byId("hits");
  let request, results, count = 0;
  byId("search").hidden = false;

  function append() {
    for (const match of results.slice(count, count + 20)) {
      const li = document.createElement("li");
      const link = (title, suffix) => {
        const a = document.createElement("a");
        a.href = match.path + suffix;
        a.textContent = title;
        li.append(a);
      };
      if (match.number) {
        const key = String(match.number).padStart(2, "0");
        link(match.title + " · 第 " + match.number + " 幅", "#panel-" + key);
        link("看文字稿", "#text-" + key);
      } else {
        link(match.title, "");
      }
      list.append(li);
      count++;
    }
    more.hidden = count >= results.length;
    status.textContent = results.length ? "找到 " + results.length + " 处，已列 " + count + " 处。" :
      "没找到。试试“夹不起来”或“姜片”，也可以按季浏览。";
  }

  async function update() {
    const term = normalize(field.value);
    list.replaceChildren();
    count = 0;
    more.hidden = true;
    status.textContent = "";
    if (!term) return;
    status.textContent = "正在查找…";
    try {
      request ??= fetch("reader-index.json").then(response => {
        if (!response.ok) throw new Error("Unavailable index");
        return response.json();
      });
      const book = await request;
      if (normalize(field.value) !== term) return;
      results = hits(book, term);
      list.replaceChildren();
      count = 0;
      append();
    } catch {
      request = null;
      if (normalize(field.value) === term) {
        status.textContent = "索引暂时打不开，可继续按季阅读。请稍后再搜。";
      }
    }
  }
  field.addEventListener("input", update);
  byId("clear").onclick = () => { field.value = ""; update(); field.focus(); };
  more.onclick = append;
  if (field.value) update();
}

if (byId("transcript")) {
  reveal();
  window.addEventListener("hashchange", reveal);
  window.addEventListener("pageshow", reveal);
  enableCitations();
}
if (byId("search")) enableSearch();
