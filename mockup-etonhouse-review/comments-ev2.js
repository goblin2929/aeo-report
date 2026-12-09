/* Read only comments under the older versions (Eki and Tina, 7 Dec 2026; E-V3 added 8 Dec 2026):
   E-V2 column = comments on the E-V2 copy (27 Nov to 5 Dec), E-V3 column = comments on the E-V3 copy (6 Dec to the E-V4
   launch). Each shows what she asked and our reply on what changed in the next version. New comments go on the E-V4 phone
   (comments.js). */
(() => {
const ENDPOINT = "https://script.google.com/macros/s/AKfycbyUD6fjod-ttHIcy5NP9UYS9CqeaY0a0RuLybS687jQiVN_VZPp8jCcYqIG-7xTW9iX/exec";
const EV3_FROM = "2026-12-06T00:00:00Z", EV4_FROM = "2026-12-08T00:00:00Z", EV5_FROM = "2026-12-09T11:59:00Z";  // EV4_FROM = E-V4 launch on the review page
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
let all = [], loaded = false, failed = false;
const slug = () => { const s = location.hash.slice(1).split(":")[0]; return (D.pages.find(x => x.slug === s) || D.pages[0]).slug; };
const COLS = [["EV2", "", EV3_FROM, "E-V2", "E-V3"], ["EV3", EV3_FROM, EV4_FROM, "E-V3", "E-V4"], ["EV4", EV4_FROM, EV5_FROM, "E-V4", "E-V5"]];
const mine = (a, b) => all.filter(c => c.page === slug() && !c.deleted && String(c.time) >= a && String(c.time) < b).sort((x, y) => String(x.time).localeCompare(String(y.time)));
/* 8 Dec 2026 (round 3): a reply reads as a sentence: "Done." alone, "Done. Same card updated on ...", never "Done:" with nothing after it. */
const stLine = c => { const st = c.status || "Open", r = String(c.reply || "").trim(); if (!r) return `<b>${esc(st)}</b>`;
  const m = r.match(new RegExp("^" + st + "([.,:]?)\\s*(.*)$", "i")), rest = (m ? m[2] : r).replace(/:\s*done\.?$/i, "."), sep = m && m[1] === "," ? "," : ".";
  return `<b>${esc(st)}${rest ? sep : "."}</b>${rest ? " " + esc(rest) : ""}`; };
const textOf = el => (el.innerText || el.textContent).replace(/\s+/g, " ").replace(/^[−+]\s+/, "").trim();
const imgName = el => { const raw = el.tagName === "IMG" ? el.getAttribute("src") : ((el.style.backgroundImage || "").match(/url\(["']?([^"')]+)/) || [])[1] || ""; return raw.split("/").pop(); };
function findEl(doc, c) {
  if (!c.snip) return null;
  const els = [...doc.body.querySelectorAll("*")], sn = String(c.snip);
  if (sn.startsWith("photo:")) return els.find(x => imgName(x) === sn.slice(6)) || null;
  return els.find(x => x.tagName === c.tag && textOf(x).slice(0, 160) === sn) || els.find(x => textOf(x).slice(0, 160) === sn) ||
    els.find(x => x.children.length < 4 && textOf(x).startsWith(sn.slice(0, 60))) || null;
}
function paint(frame, cs) {
  const doc = frame.contentDocument; if (!doc || !doc.body) return;
  if (!doc.getElementById("zc2css")) { const st = doc.createElement("style"); st.id = "zc2css";
    st.textContent = ".zc2-mark{outline:2px solid #ffd54a!important;outline-offset:2px;background-color:rgba(255,213,74,.18)}.zc2-on{outline:3px solid #c8102e!important}.zc2-b{position:absolute;z-index:30;min-width:22px;height:22px;padding:0 6px;border-radius:11px;background:#ffd54a;color:#1f2328;font:700 12px/22px -apple-system,Segoe UI,sans-serif;text-align:center;box-shadow:0 1px 4px rgba(0,0,0,.3)}.qa{display:block!important}";
    doc.head.appendChild(st); }
  doc.querySelectorAll(".zc2-b").forEach(x => x.remove()); doc.querySelectorAll(".zc2-mark").forEach(x => x.classList.remove("zc2-mark"));
  const w = doc.defaultView, placed = [];
  cs.forEach((c, i) => { const el = findEl(doc, c); if (!el) return; el.classList.add("zc2-mark");
    const r = el.getBoundingClientRect(), b = doc.createElement("span"); b.className = "zc2-b"; b.textContent = i + 1; b.title = c.text;
    let x = Math.max(2, r.left + w.scrollX - 8), y = Math.max(2, r.top + w.scrollY - 12);
    while (placed.some(([px, py]) => Math.abs(px - x) < 28 && Math.abs(py - y) < 24)) x += 28;
    placed.push([x, y]); b.style.left = x + "px"; b.style.top = y + "px"; doc.body.appendChild(b); });
}
function show() { COLS.forEach(([id, from, to, v, nxt]) => showCol(id, from, to, v, nxt)); }
function showCol(id, from, to, v, nxt) {
  const col = document.getElementById("col-" + id); if (!col) return;
  const frame = col.querySelector("iframe"), cs = mine(from, to);
  col.querySelectorAll(".zc2-box").forEach(x => x.remove());
  col.insertAdjacentHTML("beforeend", `<div class="zc-box zc2-box"><h3>${loaded ? `Comments on ${v} (${cs.length})` : failed ? "Could not load the comments. Please refresh the page." : "Loading comments..."}</h3>
    <p class="zc-empty" style="margin:0 0 10px">What she asked on this version, and our reply on what changed in ${nxt}. To add a new comment, use the E-V4 phone.</p>
    <div class="zc-list">${cs.map((c, i) => `<div class="zc-c" data-id="${esc(c.id)}"><div class="h"><span class="zc-num">${i + 1}</span><span>${esc(c.label)} · ${esc(c.name)} · ${new Date(c.time).toLocaleDateString("en-SG", {day: "numeric", month: "short"})}</span></div>
      ${c.kind === "page" ? "" : c.kind === "image" ? `<img class="thumb" src="${esc(c.image)}" alt="The photo this comment is about">` : `<div class="q">${esc(c.words || c.snip)}</div>`}
      <div class="t">${esc(c.text)}</div>
      <div class="st">${stLine(c)}</div></div>`).join("")}</div></div>`);
  col.querySelectorAll(".zc2-box .zc-c").forEach(x => x.onclick = () => {
    col.querySelectorAll(".zc2-box .zc-c").forEach(y => y.classList.toggle("on", y === x));
    const c = cs.find(k => k.id === x.dataset.id), doc = frame && frame.contentDocument, el = c && doc && findEl(doc, c); if (!el) return;
    doc.querySelectorAll(".zc2-on").forEach(k => k.classList.remove("zc2-on")); el.classList.add("zc2-on");
    doc.defaultView.scrollTo({top: el.getBoundingClientRect().top + doc.defaultView.scrollY - 80, behavior: "smooth"});
    col.querySelector(".phone").scrollIntoView({block: "nearest", behavior: "smooth"}); });
  if (!frame || !loaded) return;
  const t0 = Date.now(), poll = setInterval(() => { if (!frame.isConnected || Date.now() - t0 > 30000) return clearInterval(poll);
    const d = frame.contentDocument; if (d && d.body && d.querySelector("section[data-i]")) { clearInterval(poll); setTimeout(() => paint(frame, cs), 600); } }, 250);
}
const prev = window.render;
window.render = h => { prev(h); show(); };
show();
Promise.all([fetch(ENDPOINT + "?action=list&t=" + Date.now()).then(r => r.json()),
  fetch("replies-ev3-7-dec.json?t=" + Date.now()).then(r => r.ok ? r.json() : {replies: {}}).catch(() => ({replies: {}}))])
  .then(([j, rp]) => { all = (j.comments || []).map(c => { const x = (rp.replies || {})[c.id];  // 8 Dec: our E-V4 replies until they are in the Sheet
    return x && (!c.reply || (c.status || "Open") === "Open") ? Object.assign({}, c, {status: x.status, reply: x.reply}) : c; }); loaded = true; })
  .catch(() => { failed = true; }).finally(show);
})();
