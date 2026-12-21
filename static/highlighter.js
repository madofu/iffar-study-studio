/**
 * Motor leve de Marca-Texto (4 cores) para o leitor de apostilas do IFFar Study Studio.
 * Seleciona trechos com contexto (prefix/quote/suffix) e reaplica <mark> com segurança
 * sem quebrar tags HTML internas (<strong>, <em>, <code>, tabelas).
 */

function isInsideSkippedElement(node) {
  let cur = node.nodeType === Node.TEXT_NODE ? node.parentElement : node;
  while (cur) {
    const tag = cur.tagName;
    if (
      tag === "PRE" ||
      tag === "BUTTON" ||
      tag === "TEXTAREA" ||
      tag === "INPUT" ||
      tag === "SELECT" ||
      cur.classList?.contains("check-card") ||
      cur.classList?.contains("sec-head-row") ||
      cur.classList?.contains("code-block-wrap")
    ) {
      return true;
    }
    cur = cur.parentElement;
  }
  return false;
}

function collectHighlightableTextNodes(sectionEl) {
  const scopes = sectionEl.querySelectorAll("[data-hl-scope]");
  const nodes = [];
  scopes.forEach((scope) => {
    const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !node.nodeValue.length) return NodeFilter.FILTER_REJECT;
        if (isInsideSkippedElement(node)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      },
    });
    let current = walker.nextNode();
    while (current) {
      nodes.push(current);
      current = walker.nextNode();
    }
  });
  return nodes;
}

function buildTextIndex(sectionEl) {
  const nodes = collectHighlightableTextNodes(sectionEl);
  let fullText = "";
  const map = [];
  for (const node of nodes) {
    const start = fullText.length;
    fullText += node.nodeValue;
    map.push({ node, start, end: fullText.length });
  }
  return { fullText, map };
}

export function extractSelectionContext(selection, articleEl) {
  if (!selection || selection.isCollapsed || selection.rangeCount === 0) return null;
  const quote = selection.toString().trim();
  if (quote.length < 2 || quote.length > 1200) return null;

  const range = selection.getRangeAt(0);
  const startEl =
    range.startContainer.nodeType === Node.TEXT_NODE ? range.startContainer.parentElement : range.startContainer;
  const endEl =
    range.endContainer.nodeType === Node.TEXT_NODE ? range.endContainer.parentElement : range.endContainer;

  if (!startEl || !endEl || !articleEl.contains(startEl) || !articleEl.contains(endEl)) return null;
  if (isInsideSkippedElement(startEl) || isInsideSkippedElement(endEl)) return null;

  const startSec = startEl.closest(".editorial-section");
  const endSec = endEl.closest(".editorial-section");
  if (!startSec || startSec !== endSec) return null;

  const sectionId = startSec.id.replace(/^sec-/, "");
  const { fullText } = buildTextIndex(startSec);
  const exactIdx = fullText.indexOf(quote);

  let prefix = "";
  let suffix = "";
  if (exactIdx >= 0) {
    prefix = fullText.slice(Math.max(0, exactIdx - 40), exactIdx);
    suffix = fullText.slice(exactIdx + quote.length, exactIdx + quote.length + 40);
  }

  const rect = range.getBoundingClientRect();
  if (!rect || (rect.width === 0 && rect.height === 0)) return null;

  return { sectionId, quote, prefix, suffix, rect };
}

function unwrapAllMarks(articleEl) {
  const marks = articleEl.querySelectorAll("mark.hl-mark");
  marks.forEach((mark) => {
    const parent = mark.parentNode;
    if (!parent) return;
    while (mark.firstChild) parent.insertBefore(mark.firstChild, mark);
    parent.removeChild(mark);
    parent.normalize();
  });
}

function findQuotePosition(fullText, hl) {
  const q = hl.quote || "";
  if (!q) return -1;

  const pre = hl.prefix || "";
  const suf = hl.suffix || "";

  if (pre && suf) {
    const needle = `${pre}${q}${suf}`;
    const pos = fullText.indexOf(needle);
    if (pos >= 0) return pos + pre.length;
  }
  if (pre) {
    const needle = `${pre}${q}`;
    const pos = fullText.indexOf(needle);
    if (pos >= 0) return pos + pre.length;
  }
  if (suf) {
    const needle = `${q}${suf}`;
    const pos = fullText.indexOf(needle);
    if (pos >= 0) return pos;
  }
  return fullText.indexOf(q);
}

export function applyHighlightsToArticle(articleEl, highlights = []) {
  if (!articleEl) return;
  unwrapAllMarks(articleEl);
  if (!highlights.length) return;

  const bySec = {};
  for (const hl of highlights) {
    if (!hl.section_id || !hl.quote) continue;
    (bySec[hl.section_id] = bySec[hl.section_id] || []).push(hl);
  }

  for (const [secId, secHighlights] of Object.entries(bySec)) {
    const sectionEl = articleEl.querySelector(`#sec-${CSS.escape(secId)}`);
    if (!sectionEl) continue;

    for (const hl of secHighlights) {
      const { fullText, map } = buildTextIndex(sectionEl);
      const matchStart = findQuotePosition(fullText, hl);
      if (matchStart < 0) continue;
      const matchEnd = matchStart + hl.quote.length;

      const slices = [];
      for (const entry of map) {
        if (entry.end <= matchStart || entry.start >= matchEnd) continue;
        const localStart = Math.max(0, matchStart - entry.start);
        const localEnd = Math.min(entry.node.nodeValue.length, matchEnd - entry.start);
        if (localEnd > localStart) {
          slices.push({ node: entry.node, localStart, localEnd });
        }
      }

      // Envolve de trás para frente para não deslocar offsets de nós irmãos
      for (let i = slices.length - 1; i >= 0; i--) {
        const { node, localStart, localEnd } = slices[i];
        if (!node.parentNode) continue;
        const parentTag = node.parentNode.tagName;
        if (parentTag === "MARK") continue;

        let targetNode = node;
        if (localEnd < targetNode.nodeValue.length) {
          targetNode.splitText(localEnd);
        }
        if (localStart > 0) {
          targetNode = targetNode.splitText(localStart);
        }

        const mark = document.createElement("mark");
        mark.className = `hl-mark hl-${hl.color || "yellow"}`;
        mark.dataset.hlId = String(hl.id);
        mark.title = "Clique para trocar cor ou remover marcação";
        targetNode.parentNode.insertBefore(mark, targetNode);
        mark.appendChild(targetNode);
      }
    }
  }
}
