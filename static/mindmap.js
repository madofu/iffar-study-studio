/**
 * Mapa Mental Interativo (SVG Bézier + Árvore Semântica Clicável) para cada módulo do IFFar Study Studio.
 * Permite enxergar toda a estrutura do assunto em 5 segundos e clicar em qualquer ramo/tópico para estudar.
 */

import { escapeHtml, splitMarkdownIntoPills } from "./markdown.js";

function shortHeading(heading) {
  return String(heading || "")
    .replace(/^\d+\.\s*/, "")
    .trim();
}

export function renderMindMapHtml(detail, opts = {}) {
  const readSet = new Set(detail.read_sections || []);
  const readCount = detail.sections.filter((s) => readSet.has(s.id)).length;
  const firstUnreadIdx = Math.max(0, detail.sections.findIndex((s) => !readSet.has(s.id)));
  const showIdeas = Boolean(opts.showIdeas);
  const glossary = detail.glossary || [];

  return `
    <section class="mindmap-shell" aria-label="Mapa mental interativo do módulo">
      <div class="mindmap-head">
        <div>
          <h2 style="font-size:1.28rem;font-weight:800;">Mapa Mental · Visão Geral do Módulo</h2>
          <p style="font-size:0.88rem;color:var(--text-secondary);margin-top:4px;">
            Veja a estrutura inteira antes de começar. Clique em qualquer etapa ou sub-tópico para abrir direto no ponto certo.
          </p>
        </div>

        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button type="button" id="btnMmToggleIdeas" class="btn btn-sm">
            ${showIdeas ? "Ocultar resumos" : "Mostrar ideia central nos ramos"}
          </button>
          <button type="button" id="btnMmStartStudy" class="btn btn-primary btn-sm" data-mm-step="${firstUnreadIdx}">
            ${readCount === 0 ? "Começar pela Etapa 1 →" : `Retomar Etapa ${firstUnreadIdx + 1} →`}
          </button>
        </div>
      </div>

      <div id="mindmapCanvas" class="mindmap-canvas">
        <svg id="mindmapSvg" class="mm-svg-layer" aria-hidden="true"></svg>

        <div class="mm-root-col">
          <div id="mmRootNode" class="mm-root-node">
            <span class="mm-root-meta">${escapeHtml(detail.discipline_label)}</span>
            <div class="mm-root-title">${escapeHtml(detail.title)}</div>
            <div style="font-size:0.78rem;color:var(--text-secondary);margin-top:4px;" class="tabular">
              ${readCount}/${detail.sections.length} etapas concluídas · ${detail.questions_count} questões
            </div>
          </div>
        </div>

        <div class="mm-branches-col">
          ${detail.sections
            .map((sec, sIdx) => {
              const isDone = readSet.has(sec.id);
              const pills = splitMarkdownIntoPills(sec.body_md);
              const ideaShort = (sec.easy_explanation || "").length > 130
                ? `${sec.easy_explanation.slice(0, 128).trim()}…`
                : (sec.easy_explanation || "");
              return `
                <div class="mm-branch-row" data-mm-branch-row="${sIdx}">
                  <button
                    type="button"
                    class="mm-branch-node ${isDone ? "done" : ""}"
                    data-mm-step="${sIdx}"
                    data-mm-branch-id="${sIdx}"
                    title="Abrir Etapa ${sIdx + 1} no Passo a Passo"
                  >
                    <div class="mm-branch-top">
                      <span class="mono">Etapa ${sIdx + 1}</span>
                      <span>${isDone ? "✓ Concluída" : `${pills.length} tópico(s)`}</span>
                    </div>
                    <div class="mm-branch-title">${escapeHtml(shortHeading(sec.heading))}</div>
                    ${showIdeas && ideaShort ? `<div class="mm-branch-idea">${escapeHtml(ideaShort)}</div>` : ""}
                  </button>

                  <div class="mm-leaves-col">
                    ${pills
                      .map(
                        (pill, pIdx) => `
                      <button
                        type="button"
                        class="mm-leaf-btn"
                        data-mm-step="${sIdx}"
                        data-mm-pill="${pIdx}"
                        data-mm-leaf-of="${sIdx}"
                        title="Ir direto para o tópico ${pIdx + 1} da Etapa ${sIdx + 1}"
                      >
                        ${pIdx + 1}. ${escapeHtml(pill.title)}
                      </button>`
                      )
                      .join("")}
                  </div>
                </div>
              `;
            })
            .join("")}
        </div>
      </div>

      ${
        glossary.length > 0
          ? `<div class="mm-keywords-strip">
               <div style="font-size:0.84rem;font-weight:800;color:var(--text-secondary);">
                 Conceitos-chave conectados a este mapa (${glossary.length})
               </div>
               <div class="mm-keywords-list">
                 ${glossary
                   .map(
                     (g) => `
                   <span class="mm-kw-chip" title="${escapeHtml(g.meaning)}">
                     <strong>${escapeHtml(g.term)}</strong>
                     <span>→ ${escapeHtml(g.pt)}</span>
                   </span>`
                   )
                   .join("")}
               </div>
             </div>`
          : ""
      }
    </section>
  `;
}

export function drawMindMapConnectors(canvasEl = document.getElementById("mindmapCanvas")) {
  if (!canvasEl) return;
  const svg = canvasEl.querySelector("#mindmapSvg");
  const root = canvasEl.querySelector("#mmRootNode");
  if (!svg || !root) return;

  if (window.innerWidth <= 860) {
    svg.innerHTML = "";
    return;
  }

  const cRect = canvasEl.getBoundingClientRect();
  if (cRect.width === 0 || cRect.height === 0) return;

  svg.setAttribute("viewBox", `0 0 ${Math.round(cRect.width)} ${Math.round(cRect.height)}`);
  const rRect = root.getBoundingClientRect();
  const rootX = rRect.right - cRect.left;
  const rootY = rRect.top + rRect.height / 2 - cRect.top;

  const paths = [];
  const makeCurve = (x1, y1, x2, y2, cls) => {
    const dx = Math.max(24, (x2 - x1) * 0.5);
    return `<path class="${cls}" d="M ${x1.toFixed(1)} ${y1.toFixed(1)} C ${(x1 + dx).toFixed(1)} ${y1.toFixed(1)}, ${(x2 - dx).toFixed(1)} ${y2.toFixed(1)}, ${x2.toFixed(1)} ${y2.toFixed(1)}" />`;
  };

  canvasEl.querySelectorAll("[data-mm-branch-id]").forEach((branchEl) => {
    const bId = branchEl.dataset.mmBranchId;
    const isDone = branchEl.classList.contains("done");
    const bRect = branchEl.getBoundingClientRect();
    const bxLeft = bRect.left - cRect.left;
    const bxRight = bRect.right - cRect.left;
    const byMid = bRect.top + bRect.height / 2 - cRect.top;

    paths.push(makeCurve(rootX, rootY, bxLeft, byMid, isDone ? "mm-curve done" : "mm-curve"));

    canvasEl.querySelectorAll(`[data-mm-leaf-of="${bId}"]`).forEach((leafEl) => {
      const lRect = leafEl.getBoundingClientRect();
      const lxLeft = lRect.left - cRect.left;
      const lyMid = lRect.top + lRect.height / 2 - cRect.top;
      paths.push(makeCurve(bxRight, byMid, lxLeft, lyMid, isDone ? "mm-curve done" : "mm-curve"));
    });
  });

  svg.innerHTML = paths.join("");
}
