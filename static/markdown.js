/**
 * Renderizador Markdown com realce de sintaxe leve (Python, SQL, Bash, JS) e citações editoriais.
 */

export function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function highlightCode(safeCode, lang) {
  const l = (lang || "").toLowerCase();
  if (!["python", "py", "sql", "bash", "sh", "javascript", "js", "dockerfile"].includes(l)) {
    return safeCode;
  }
  const tokens = [];
  const stash = (cls, text) => {
    const id = tokens.length;
    tokens.push(`<span class="${cls}">${text}</span>`);
    return `@@HL_${id}@@`;
  };

  let out = safeCode;
  // Comentários (# ou -- ou //)
  out = out.replace(/(#[^\n]*|--[^\n]*|\/\/[^\n]*)/g, (m) => stash("hl-cmt", m));
  // Strings
  out = out.replace(/(&quot;[^&]*?&quot;|&#39;[^&]*?&#39;)/g, (m) => stash("hl-str", m));

  if (l === "sql") {
    out = out.replace(
      /\b(SELECT|FROM|WHERE|JOIN|INNER|LEFT|RIGHT|FULL|OUTER|ON|GROUP BY|HAVING|ORDER BY|INSERT|INTO|VALUES|UPDATE|SET|DELETE|CREATE|TABLE|INDEX|ALTER|DROP|PRIMARY|KEY|FOREIGN|REFERENCES|BEGIN|COMMIT|ROLLBACK|DISTINCT|AS|AND|OR|NOT|NULL|IS|IN|EXISTS|COUNT|SUM|AVG|MAX|MIN|EXPLAIN)\b/gi,
      (m) => stash("hl-kw", m)
    );
  } else {
    out = out.replace(
      /\b(def|class|return|yield|async|await|import|from|as|if|elif|else|for|while|in|try|except|finally|with|raise|pass|break|continue|match|case|lambda|True|False|None|and|or|not|is|const|let|var|function|FROM|RUN|COPY|WORKDIR|EXPOSE|CMD|ENTRYPOINT)\b/g,
      (m) => stash("hl-kw", m)
    );
  }
  out = out.replace(/\b(\d+(?:\.\d+)?)\b/g, (m) => stash("hl-num", m));
  out = out.replace(/@@HL_(\d+)@@/g, (_, idx) => tokens[Number(idx)]);
  return out;
}

function renderInline(text) {
  let out = escapeHtml(text);
  out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
  out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  out = out.replace(/(?<!\*)\*([^*]+)\*(?!\*)/g, "<em>$1</em>");
  return out;
}

export function renderMarkdown(mdText) {
  if (!mdText) return "";
  const raw = String(mdText).replace(/\r\n/g, "\n");

  const codeBlocks = [];
  const textWithPlaceholders = raw.replace(/```([a-zA-Z0-9_-]*)\n([\s\S]*?)```/g, (_, lang, code) => {
    const idx = codeBlocks.length;
    const cleanLang = (lang || "texto").trim();
    const safeCode = escapeHtml(code.replace(/\n$/, ""));
    const highlighted = highlightCode(safeCode, cleanLang);
    codeBlocks.push(
      `<div class="code-block-wrap">` +
        `<div class="code-block-head"><span>${escapeHtml(cleanLang)}</span>` +
        `<button type="button" class="copy-code-btn" data-copy-code="${idx}">Copiar</button></div>` +
        `<pre><code data-code-idx="${idx}">${highlighted}</code></pre>` +
      `</div>`
    );
    return `\n@@CODE_BLOCK_${idx}@@\n`;
  });

  const lines = textWithPlaceholders.split("\n");
  const html = [];
  let i = 0;

  while (i < lines.length) {
    const line = lines[i];
    const trimmed = line.trim();

    if (!trimmed) {
      i++;
      continue;
    }

    const codeMatch = trimmed.match(/^@@CODE_BLOCK_(\d+)@@$/);
    if (codeMatch) {
      html.push(codeBlocks[Number(codeMatch[1])]);
      i++;
      continue;
    }

    if (/^>\s?/.test(trimmed)) {
      const qLines = [];
      while (i < lines.length && /^>\s?/.test(lines[i].trim())) {
        qLines.push(renderInline(lines[i].trim().replace(/^>\s?/, "")));
        i++;
      }
      html.push(`<blockquote>${qLines.join("<br>")}</blockquote>`);
      continue;
    }

    const hMatch = trimmed.match(/^(#{2,4})\s+(.+)$/);
    if (hMatch) {
      const level = Math.min(4, Math.max(3, hMatch[1].length));
      html.push(`<h${level}>${renderInline(hMatch[2])}</h${level}>`);
      i++;
      continue;
    }

    if (trimmed.includes("|") && i + 1 < lines.length && /^\s*\|?[\s:-]+\|[\s|:-]*$/.test(lines[i + 1])) {
      const parseRow = (r) =>
        r.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map((c) => c.trim());
      const headers = parseRow(trimmed);
      i += 2;
      const bodyRows = [];
      while (i < lines.length && lines[i].trim().includes("|")) {
        bodyRows.push(parseRow(lines[i]));
        i++;
      }
      let tbl = `<div class="table-scroll"><table><thead><tr>`;
      headers.forEach((h) => { tbl += `<th>${renderInline(h)}</th>`; });
      tbl += `</tr></thead><tbody>`;
      bodyRows.forEach((row) => {
        tbl += `<tr>`;
        headers.forEach((_, ci) => { tbl += `<td>${renderInline(row[ci] ?? "")}</td>`; });
        tbl += `</tr>`;
      });
      tbl += `</tbody></table></div>`;
      html.push(tbl);
      continue;
    }

    if (/^[-*•]\s+/.test(trimmed)) {
      const items = [];
      while (i < lines.length && /^[-*•]\s+/.test(lines[i].trim())) {
        items.push(`<li>${renderInline(lines[i].trim().replace(/^[-*•]\s+/, ""))}</li>`);
        i++;
      }
      html.push(`<ul>${items.join("")}</ul>`);
      continue;
    }

    if (/^\d+\.\s+/.test(trimmed)) {
      const items = [];
      while (i < lines.length && /^\d+\.\s+/.test(lines[i].trim())) {
        items.push(`<li>${renderInline(lines[i].trim().replace(/^\d+\.\s+/, ""))}</li>`);
        i++;
      }
      html.push(`<ol>${items.join("")}</ol>`);
      continue;
    }

    const paraLines = [];
    while (
      i < lines.length &&
      lines[i].trim() &&
      !/^@@CODE_BLOCK_\d+@@$/.test(lines[i].trim()) &&
      !/^>\s?/.test(lines[i].trim()) &&
      !/^#{2,4}\s+/.test(lines[i].trim()) &&
      !/^[-*•]\s+/.test(lines[i].trim()) &&
      !/^\d+\.\s+/.test(lines[i].trim())
    ) {
      paraLines.push(renderInline(lines[i].trim()));
      i++;
    }
    html.push(`<p>${paraLines.join("<br>")}</p>`);
  }

  return html.join("\n");
}

/**
 * Quebra uma seção extensa em pílulas/tópicos leves (por subtítulo ###),
 * permitindo estudar 1 bloco focado por vez sem parede de texto aglomerada.
 */
export function splitMarkdownIntoPills(mdText) {
  if (!mdText) return [];
  const raw = String(mdText).replace(/\r\n/g, "\n").trim();
  const lines = raw.split("\n");
  const chunks = [];
  let currentTitle = "Conceito Principal";
  let currentLines = [];
  let inCode = false;

  const flush = () => {
    const body = currentLines.join("\n").trim();
    if (!body) return;
    const hasCode = /```/.test(body);
    const hasTable = /\n\s*\|?[\s:-]+\|[\s|:-]*/.test(body);
    chunks.push({
      title: currentTitle,
      body_md: body,
      hasCode,
      hasTable,
    });
  };

  for (const line of lines) {
    if (/^```/.test(line.trim())) inCode = !inCode;
    const hMatch = !inCode ? line.trim().match(/^###\s+(.+)$/) : null;
    if (hMatch) {
      flush();
      currentTitle = hMatch[1]
        .replace(/\*\*/g, "")
        .replace(/(?<!\*)\*([^*]+)\*(?!\*)/g, "$1")
        .replace(/`/g, "")
        .trim();
      currentLines = [];
    } else {
      currentLines.push(line);
    }
  }
  flush();

  if (chunks.length === 0 && raw) {
    return [{ title: "Conteúdo Principal", body_md: raw, hasCode: /```/.test(raw), hasTable: false }];
  }
  return chunks;
}
