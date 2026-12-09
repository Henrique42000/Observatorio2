# -*- coding: utf-8 -*-
"""
Configura as extensões do MPE no ~/.crossnote/head.html e ~/.crossnote/style.less
para habilitar:
1. Pesquisa instantânea na visualização do Markdown (Ctrl+F com destaque em neon, contador e navegação).
2. Ordenação dinâmica de tabelas clicando no cabeçalho das colunas (▲ / ▼).
3. Estilização moderna de tabelas com cabeçalho fixo (sticky header), zebra striping e bordas suaves.
"""

import os
import json

head_content = '''<!-- MPE In-Preview Interactive Features: Live Search (Ctrl+F) and Table Sorting -->
<style>
  /* Floating Find Widget */
  .mpe-find-widget {
    position: fixed;
    top: 16px;
    right: 24px;
    z-index: 99999;
    display: none;
    align-items: center;
    gap: 8px;
    background: rgba(15, 23, 42, 0.95);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(56, 189, 248, 0.4);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.7), 0 0 15px rgba(56, 189, 248, 0.2);
    border-radius: 8px;
    padding: 6px 10px;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #f8fafc;
    font-size: 13px;
    animation: mpeFadeIn 0.2s ease-out;
  }
  @keyframes mpeFadeIn {
    from { opacity: 0; transform: translateY(-8px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .mpe-find-widget input {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 4px;
    color: #ffffff;
    padding: 4px 8px;
    font-size: 12px;
    outline: none;
    width: 220px;
    transition: all 0.2s;
  }
  .mpe-find-widget input:focus {
    border-color: #38bdf8;
    background: rgba(255, 255, 255, 0.12);
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.3);
  }
  .mpe-find-count {
    font-size: 11px;
    color: #94a3b8;
    font-weight: 600;
    min-width: 45px;
    text-align: center;
  }
  .mpe-find-btn {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #cbd5e1;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    width: 26px;
    height: 26px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.15s;
  }
  .mpe-find-btn:hover {
    background: rgba(56, 189, 248, 0.2);
    border-color: #38bdf8;
    color: #ffffff;
  }
  .mpe-find-close {
    font-size: 16px;
    color: #94a3b8;
    background: transparent;
    border: none;
    cursor: pointer;
    padding: 0 4px;
  }
  .mpe-find-close:hover { color: #f87171; }

  /* Match Highlights */
  mark.mpe-find-match {
    background-color: rgba(250, 204, 21, 0.4);
    color: #ffffff;
    border-radius: 2px;
    padding: 1px 2px;
  }
  mark.mpe-find-active {
    background-color: #f59e0b !important;
    color: #000000 !important;
    font-weight: bold;
    outline: 2px solid #38bdf8;
    box-shadow: 0 0 10px rgba(245, 158, 11, 0.8);
  }

  /* Floating Trigger Pill */
  .mpe-find-pill {
    position: fixed;
    bottom: 24px;
    right: 24px;
    z-index: 99998;
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 20px;
    padding: 6px 14px;
    color: #38bdf8;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    transition: all 0.2s;
    display: flex;
    align-items: center;
    gap: 6px;
    user-select: none;
  }
  .mpe-find-pill:hover {
    background: #0284c7;
    color: #ffffff;
    box-shadow: 0 6px 16px rgba(56, 189, 248, 0.4);
    transform: translateY(-1px);
  }

  /* Enhanced Tables in MPE */
  .markdown-preview table {
    border-collapse: separate !important;
    border-spacing: 0 !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 8px !important;
    overflow: hidden !important;
    width: 100% !important;
    margin: 16px 0 !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
  }
  .markdown-preview table thead th {
    position: sticky !important;
    top: 0 !important;
    background-color: #1e293b !important;
    color: #f1f5f9 !important;
    font-weight: 700 !important;
    border-bottom: 2px solid rgba(56, 189, 248, 0.4) !important;
    padding: 10px 12px !important;
    z-index: 5 !important;
    cursor: pointer !important;
    user-select: none !important;
    transition: background-color 0.2s !important;
  }
  .markdown-preview table thead th:hover {
    background-color: #334155 !important;
    color: #38bdf8 !important;
  }
  .markdown-preview table tbody tr:nth-child(even) {
    background-color: rgba(255, 255, 255, 0.02) !important;
  }
  .markdown-preview table tbody tr:hover {
    background-color: rgba(56, 189, 248, 0.08) !important;
  }
  .markdown-preview table td {
    padding: 8px 12px !important;
    border-top: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-bottom: none !important;
    border-left: none !important;
    border-right: none !important;
    font-size: 13px !important;
  }
  .mpe-sort-arrow {
    display: inline-block;
    margin-left: 6px;
    font-size: 10px;
    opacity: 0.6;
  }
</style>

<script>
(function() {
  let matches = [];
  let currentIndex = -1;
  let lastQuery = '';

  function createFindBar() {
    if (document.getElementById('mpe-find-widget')) return;

    // Widget HTML
    const widget = document.createElement('div');
    widget.id = 'mpe-find-widget';
    widget.className = 'mpe-find-widget';
    widget.innerHTML = `
      <input type="text" id="mpe-find-input" placeholder="Buscar no preview... (Enter p/ próximo)" />
      <span class="mpe-find-count" id="mpe-find-count">0/0</span>
      <button class="mpe-find-btn" id="mpe-find-prev" title="Anterior (Shift+Enter)">▲</button>
      <button class="mpe-find-btn" id="mpe-find-next" title="Próximo (Enter)">▼</button>
      <button class="mpe-find-close" id="mpe-find-close" title="Fechar (Esc)">&times;</button>
    `;
    document.body.appendChild(widget);

    // Pill trigger
    const pill = document.createElement('div');
    pill.id = 'mpe-find-pill';
    pill.className = 'mpe-find-pill';
    pill.innerHTML = '🔍 Buscar no Doc (Ctrl+F)';
    pill.onclick = openFind;
    document.body.appendChild(pill);

    const input = document.getElementById('mpe-find-input');
    input.addEventListener('input', () => doSearch(input.value));
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        e.preventDefault();
        if (e.shiftKey) prevMatch();
        else nextMatch();
      } else if (e.key === 'Escape') {
        closeFind();
      }
    });

    document.getElementById('mpe-find-prev').onclick = prevMatch;
    document.getElementById('mpe-find-next').onclick = nextMatch;
    document.getElementById('mpe-find-close').onclick = closeFind;

    // Intercept Ctrl+F or Cmd+F anywhere in preview
    window.addEventListener('keydown', function(e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'f') {
        e.preventDefault();
        e.stopPropagation();
        openFind();
      } else if (e.key === 'Escape' && widget.style.display === 'flex') {
        closeFind();
      }
    }, true);
  }

  function openFind() {
    const widget = document.getElementById('mpe-find-widget');
    if (!widget) return;
    widget.style.display = 'flex';
    const input = document.getElementById('mpe-find-input');
    input.focus();
    input.select();
    if (input.value) doSearch(input.value);
  }

  function closeFind() {
    const widget = document.getElementById('mpe-find-widget');
    if (widget) widget.style.display = 'none';
    clearHighlights();
    matches = [];
    currentIndex = -1;
    lastQuery = '';
    const countEl = document.getElementById('mpe-find-count');
    if (countEl) countEl.innerText = '0/0';
  }

  function clearHighlights() {
    const highlighted = document.querySelectorAll('mark.mpe-find-match');
    highlighted.forEach(el => {
      const parent = el.parentNode;
      parent.replaceChild(document.createTextNode(el.textContent), el);
      parent.normalize();
    });
  }

  function doSearch(query) {
    clearHighlights();
    matches = [];
    currentIndex = -1;
    const countEl = document.getElementById('mpe-find-count');

    if (!query || query.trim().length < 2) {
      if (countEl) countEl.innerText = '0/0';
      return;
    }

    const q = query.trim().toLowerCase();
    const container = document.querySelector('.markdown-preview') || document.body;

    const walker = document.createTreeWalker(
      container,
      NodeFilter.SHOW_TEXT,
      {
        acceptNode: function(node) {
          if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
          let p = node.parentElement;
          while (p) {
            if (p.id === 'mpe-find-widget' || p.id === 'mpe-find-pill' || p.tagName === 'SCRIPT' || p.tagName === 'STYLE') {
              return NodeFilter.FILTER_REJECT;
            }
            p = p.parentElement;
          }
          return node.nodeValue.toLowerCase().includes(q) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
        }
      }
    );

    const nodesToReplace = [];
    while (walker.nextNode()) {
      nodesToReplace.push(walker.currentNode);
    }

    nodesToReplace.forEach(textNode => {
      const text = textNode.nodeValue;
      const lower = text.toLowerCase();
      let pos = 0;
      let idx = lower.indexOf(q, pos);

      const frag = document.createDocumentFragment();
      while (idx !== -1) {
        if (idx > pos) {
          frag.appendChild(document.createTextNode(text.substring(pos, idx)));
        }
        const mark = document.createElement('mark');
        mark.className = 'mpe-find-match';
        mark.textContent = text.substring(idx, idx + q.length);
        frag.appendChild(mark);
        matches.push(mark);

        pos = idx + q.length;
        idx = lower.indexOf(q, pos);
      }
      if (pos < text.length) {
        frag.appendChild(document.createTextNode(text.substring(pos)));
      }
      textNode.parentNode.replaceChild(frag, textNode);
    });

    if (matches.length > 0) {
      currentIndex = 0;
      updateActiveMatch();
    } else {
      if (countEl) countEl.innerText = '0/0';
    }
  }

  function updateActiveMatch() {
    matches.forEach(m => m.classList.remove('mpe-find-active'));
    if (currentIndex >= 0 && currentIndex < matches.length) {
      const active = matches[currentIndex];
      active.classList.add('mpe-find-active');
      active.scrollIntoView({ behavior: 'smooth', block: 'center' });
      const countEl = document.getElementById('mpe-find-count');
      if (countEl) countEl.innerText = `${currentIndex + 1}/${matches.length}`;
    }
  }

  function nextMatch() {
    if (matches.length === 0) return;
    currentIndex = (currentIndex + 1) % matches.length;
    updateActiveMatch();
  }

  function prevMatch() {
    if (matches.length === 0) return;
    currentIndex = (currentIndex - 1 + matches.length) % matches.length;
    updateActiveMatch();
  }

  // Interactive Table Sorter
  function initTableSorting() {
    document.querySelectorAll('.markdown-preview table').forEach(table => {
      const headers = table.querySelectorAll('thead th');
      headers.forEach((th, colIdx) => {
        th.title = 'Clique para ordenar esta coluna';
        let arrow = th.querySelector('.mpe-sort-arrow');
        if (!arrow) {
          arrow = document.createElement('span');
          arrow.className = 'mpe-sort-arrow';
          arrow.innerHTML = '⇅';
          th.appendChild(arrow);
        }

        th.onclick = function() {
          const tbody = table.querySelector('tbody');
          if (!tbody) return;
          const rows = Array.from(tbody.querySelectorAll('tr'));
          const currentAsc = th.getAttribute('data-sort-asc') === 'true';
          const newAsc = !currentAsc;

          // Clear other arrows
          headers.forEach(h => {
            h.removeAttribute('data-sort-asc');
            const arr = h.querySelector('.mpe-sort-arrow');
            if (arr) arr.innerHTML = '⇅';
          });

          th.setAttribute('data-sort-asc', newAsc);
          arrow.innerHTML = newAsc ? '▲' : '▼';

          rows.sort((a, b) => {
            const cellA = (a.children[colIdx] ? a.children[colIdx].innerText : '').trim();
            const cellB = (b.children[colIdx] ? b.children[colIdx].innerText : '').trim();

            const numA = parseFloat(cellA.replace(/[^0-9.-]+/g, ''));
            const numB = parseFloat(cellB.replace(/[^0-9.-]+/g, ''));

            if (!isNaN(numA) && !isNaN(numB) && cellA.match(/[0-9]/) && cellB.match(/[0-9]/)) {
              return newAsc ? numA - numB : numB - numA;
            }
            return newAsc ? cellA.localeCompare(cellB, 'pt-BR') : cellB.localeCompare(cellA, 'pt-BR');
          });

          rows.forEach(r => tbody.appendChild(r));
        };
      });
    });
  }

  function initMPEEnhancements() {
    createFindBar();
    initTableSorting();

    const observer = new MutationObserver((mutations) => {
      let shouldRebind = false;
      for (let m of mutations) {
        if (m.addedNodes.length > 0 && !document.getElementById('mpe-find-widget')) {
          shouldRebind = true;
          break;
        }
      }
      if (shouldRebind) {
        createFindBar();
        initTableSorting();
      }
    });
    observer.observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initMPEEnhancements);
  } else {
    initMPEEnhancements();
  }
})();
</script>
'''

crossnote = os.path.expanduser('~/.crossnote')
head_path = os.path.join(crossnote, 'head.html')
with open(head_path, 'w', encoding='utf-8') as f:
    f.write(head_content)

print(f'Successfully updated {head_path} ({len(head_content)} chars)!')
