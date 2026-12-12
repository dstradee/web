import { buildSync } from 'esbuild';
import fs from 'node:fs';
import path from 'node:path';

const rootDir = process.cwd();

const bundleResult = buildSync({
  entryPoints: [path.join(rootDir, 'src/dstrade/index.ts')],
  bundle: true,
  minify: true,
  format: 'iife',
  globalName: 'DSTRADE_RAW',
  platform: 'browser',
  target: ['es2020'],
  write: false,
});

const bundledJs = bundleResult.outputFiles[0].text;

const htmlContent = `<!doctype html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DSTRADE — Biblioteca Visual de Order Flow & Auction Market Theory</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #151B26;
      --panel: #1E2636;
      --panel-alt: #242E42;
      --border: #2C374D;
      --orange: #E06E47;
      --white: #FFFFFF;
      --gray: #B8C0CC;
      --muted: #7F8B9E;
      --bull: #27B884;
      --bear: #E05353;
      --amber: #E5A93B;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--white);
      font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      -webkit-font-smoothing: antialiased;
    }
    .mono {
      font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
      font-variant-numeric: tabular-nums;
    }
    header {
      border-bottom: 1px solid var(--border);
      background: var(--bg);
      position: sticky;
      top: 0;
      z-index: 20;
    }
    .header-inner {
      max-width: 1440px;
      margin: 0 auto;
      padding: 0 24px;
      height: 64px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 32px;
    }
    .brand {
      font-size: 18px;
      font-weight: 800;
      letter-spacing: -0.02em;
      white-space: nowrap;
    }
    .nav-tabs {
      display: flex;
      gap: 24px;
    }
    .nav-btn {
      background: none;
      border: none;
      border-bottom: 2px solid transparent;
      color: var(--gray);
      font: 600 14px 'Montserrat', sans-serif;
      padding: 6px 2px;
      cursor: pointer;
      white-space: nowrap;
    }
    .nav-btn.active {
      color: var(--white);
      border-bottom-color: var(--orange);
    }
    .btn-primary {
      background: var(--orange);
      color: var(--white);
      border: none;
      border-radius: 8px;
      padding: 8px 16px;
      font: 700 12px 'Montserrat', sans-serif;
      cursor: pointer;
      white-space: nowrap;
    }
    .btn-secondary {
      background: var(--panel);
      color: var(--gray);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 8px 14px;
      font: 600 12px 'Montserrat', sans-serif;
      cursor: pointer;
      white-space: nowrap;
    }
    .container {
      max-width: 1440px;
      margin: 0 auto;
      padding: 24px;
    }
    .filter-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding-bottom: 18px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 24px;
    }
    .segmented {
      display: flex;
      flex-wrap: wrap;
      gap: 4px;
      padding: 4px;
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
    }
    .seg-btn {
      background: transparent;
      border: none;
      color: var(--gray);
      font: 600 12px 'Montserrat', sans-serif;
      padding: 6px 12px;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
    }
    .seg-btn.active {
      background: var(--orange);
      color: var(--white);
    }
    .grid-layout {
      display: grid;
      grid-template-columns: 290px 1fr;
      gap: 24px;
      align-items: start;
    }
    @media (max-width: 980px) {
      .grid-layout { grid-template-columns: 1fr; }
    }
    .sidebar {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      overflow: hidden;
    }
    .sidebar-head {
      padding: 12px 16px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 13px;
      font-weight: 700;
    }
    .sidebar-list {
      max-height: 720px;
      overflow-y: auto;
    }
    .item-btn {
      width: 100%;
      text-align: left;
      background: transparent;
      border: none;
      border-bottom: 1px solid rgba(44, 55, 77, 0.55);
      padding: 12px 16px;
      display: flex;
      gap: 10px;
      cursor: pointer;
      color: var(--gray);
    }
    .item-btn:hover { background: #192130; }
    .item-btn.active { background: var(--panel-alt); color: var(--white); }
    .item-idx { font-weight: 700; font-size: 12px; color: var(--muted); }
    .item-btn.active .item-idx { color: var(--orange); }
    .stage-wrap {
      width: 100%;
      aspect-ratio: 16 / 9;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      overflow: hidden;
    }
    .two-col {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
      margin-top: 20px;
    }
    @media (max-width: 820px) {
      .two-col { grid-template-columns: 1fr; }
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 18px;
    }
    .card h3 {
      margin: 0 0 12px;
      font-size: 14px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 10px;
    }
    .kv-row {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      padding: 6px 0;
      border-bottom: 1px solid rgba(44, 55, 77, 0.45);
      font-size: 12px;
    }
    .controls-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 20px;
      align-items: center;
      margin-top: 16px;
      padding: 12px 16px;
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      color: var(--gray);
    }
    .director-grid {
      display: grid;
      grid-template-columns: 440px 1fr;
      gap: 24px;
      align-items: start;
    }
    @media (max-width: 980px) {
      .director-grid { grid-template-columns: 1fr; }
    }
    label.field { display: block; font-size: 12px; font-weight: 600; color: var(--gray); margin-bottom: 10px; }
    input[type="text"], textarea, select {
      width: 100%;
      margin-top: 4px;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 8px 10px;
      color: var(--white);
      font: 500 13px 'Montserrat', sans-serif;
    }
    pre {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 12px;
      font-size: 11px;
      color: var(--gray);
      overflow-x: auto;
      margin: 12px 0 0;
    }
    .hidden { display: none; }
  </style>
</head>
<body>
  <header>
    <div class="header-inner">
      <div class="brand">DSTRADE</div>
      <nav class="nav-tabs" aria-label="Navegación principal">
        <button type="button" class="nav-btn active" data-tab="gallery">Galería Visual (18)</button>
        <button type="button" class="nav-btn" data-tab="director">Director Visual</button>
      </nav>
      <button type="button" id="btn-export-svg" class="btn-primary">Exportar SVG 1080p</button>
    </div>
  </header>

  <main class="container">
    <section id="view-gallery">
      <div class="filter-bar">
        <div class="segmented" id="category-tabs"></div>
        <div class="mono" style="font-size:12px;color:var(--gray);" id="renderer-meta">Formato 1920 × 1080</div>
      </div>
      <div class="grid-layout">
        <aside class="sidebar">
          <div class="sidebar-head">
            <span>Catálogo Educativo</span>
            <span class="mono" id="example-count" style="color:var(--gray);font-weight:500;">18 vistas</span>
          </div>
          <div class="sidebar-list" id="example-list"></div>
        </aside>
        <div>
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px;">
            <div>
              <div id="ex-kicker" style="font-size:12px;font-weight:700;color:var(--orange);"></div>
              <h1 id="ex-title" style="margin:4px 0 0;font-size:22px;"></h1>
            </div>
            <button type="button" id="btn-toggle-json" class="btn-secondary">Ver Especificación JSON</button>
          </div>

          <div class="stage-wrap" id="chart-stage"></div>

          <div class="controls-bar hidden" id="fp-controls">
            <strong style="color:var(--white);">Parámetros Footprint:</strong>
            <label>Ratio Imbalance:
              <input type="range" id="fp-ratio" min="2" max="4.5" step="0.5" value="3.0" />
              <span class="mono" id="fp-ratio-val">3.0x</span>
            </label>
            <label>Volumen Mín.:
              <input type="range" id="fp-minvol" min="40" max="180" step="10" value="90" />
              <span class="mono" id="fp-minvol-val">90</span>
            </label>
            <label>Stacked Mín.:
              <select id="fp-stacked" style="width:auto;display:inline-block;">
                <option value="2">2 niveles</option>
                <option value="3" selected>3 niveles</option>
                <option value="4">4 niveles</option>
              </select>
            </label>
          </div>

          <pre id="json-drawer" class="mono hidden"></pre>

          <div class="two-col">
            <div class="card">
              <h3>Clasificación del Director Visual</h3>
              <div id="director-details"></div>
            </div>
            <div class="card">
              <h3>Métricas y Validación Matemática</h3>
              <div id="validation-details"></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="view-director" class="hidden">
      <div class="director-grid">
        <form class="card" id="director-form">
          <h3>Entrada de Diapositiva</h3>
          <label class="field">Título
            <input type="text" id="in-title" value="El Pullback al POC tras un Breakout" />
          </label>
          <label class="field">Subtítulo
            <input type="text" id="in-subtitle" value="Retroceso ordenado hacia la zona de mayor volumen previo" />
          </label>
          <label class="field">Concepto principal
            <input type="text" id="in-primary" value="Pullback al POC" />
          </label>
          <label class="field">Conceptos secundarios (separados por coma)
            <input type="text" id="in-secondary" value="Breakout, Expansión alcista, Footprint" />
          </label>
          <label class="field">Objetivo pedagógico
            <input type="text" id="in-goal" value="Integrar contexto de perfil y confirmación en el retroceso" />
          </label>
          <label class="field">Explicación educativa
            <textarea rows="3" id="in-explanation">Tras la expansión alcista esperamos el pullback al POC y confirmamos en Footprint y CVD de forma simultánea.</textarea>
          </label>
          <label class="field">Guion del teleprompter
            <textarea rows="3" id="in-script">Observa la ruptura limpia, el retroceso ordenado al POC y la confirmación en el flujo.</textarea>
          </label>
          <button type="submit" class="btn-primary" style="width:100%;padding:10px;">Analizar Contexto y Generar Gráfico</button>
        </form>
        <div>
          <div class="card" style="margin-bottom:20px;">
            <h3>Especificación Seleccionada por el Director</h3>
            <div id="director-output-summary"></div>
            <pre id="director-output-json" class="mono"></pre>
          </div>
          <div class="stage-wrap" id="director-stage"></div>
        </div>
      </div>
    </section>
  </main>

  <script>${bundledJs}</script>
  <script>
    (function () {
      var lib = window.DSTRADE_RAW;
      // Expose clean public DSTRADE namespace for external YouTube generator scripts
      window.DSTRADE = {
        renderCandlestick: lib.renderCandlestick,
        renderVolumeProfile: lib.renderVolumeProfile,
        renderFootprint: lib.renderFootprint,
        renderDelta: lib.renderDelta,
        renderCVD: lib.renderCVD,
        renderDOM: lib.renderDOM,
        renderCompositeProfile: lib.renderCompositeProfile,
        renderAuctionStructure: lib.renderAuctionStructure,
        renderCombinedChart: lib.renderCombinedChart,
        renderExample: lib.renderExample,
        VisualDirector: lib.DSTRADEVisualDirector,
        Validators: {
          validateOHLC: lib.validateOHLC,
          validateVolumeProfile: lib.validateVolumeProfile,
          validateFootprint: lib.validateFootprint,
          validateDeltaCVD: lib.validateDeltaCVD,
          validateDOM: lib.validateDOM,
          validateChartPayload: lib.validateChartPayload
        },
        Calculators: {
          calculateVolumeProfileMetrics: lib.calculateVolumeProfileMetrics,
          computeFootprintCandle: lib.computeFootprintCandle,
          calculateCvdSeries: lib.calculateCvdSeries
        },
        GALLERY_EXAMPLES: lib.GALLERY_EXAMPLES,
        runVisualDirectorPipeline: lib.runVisualDirectorPipeline
      };

      function createSvgDom(node) {
        var el = document.createElementNS('http://www.w3.org/2000/svg', node.tag);
        if (node.attrs) {
          Object.keys(node.attrs).forEach(function (k) {
            if (node.attrs[k] !== undefined) el.setAttribute(k, String(node.attrs[k]));
          });
        }
        if (node.text !== undefined) el.textContent = node.text;
        if (node.children) {
          node.children.forEach(function (ch) { el.appendChild(createSvgDom(ch)); });
        }
        return el;
      }

      function mountChart(container, renderResult) {
        while (container.firstChild) container.removeChild(container.firstChild);
        container.appendChild(createSvgDom(renderResult.svgTree));
      }

      var categories = [
        ['todos', 'Todos (18)'],
        ['volume_profile', 'Volume Profile'],
        ['candlestick', 'Candlestick'],
        ['footprint', 'Footprint'],
        ['delta_cvd', 'Delta & CVD'],
        ['dom', 'DOM'],
        ['amt', 'AMT'],
        ['combinado', 'Combinado']
      ];
      var activeCat = 'todos';
      var activeId = lib.GALLERY_EXAMPLES[0].id;
      var lastRender = null;

      function addKv(parent, label, value, color) {
        var row = document.createElement('div');
        row.className = 'kv-row';
        var s1 = document.createElement('span');
        s1.style.color = 'var(--muted)';
        s1.textContent = label;
        var s2 = document.createElement('span');
        s2.className = 'mono';
        s2.style.color = color || 'var(--white)';
        s2.style.fontWeight = '600';
        s2.textContent = value;
        row.appendChild(s1);
        row.appendChild(s2);
        parent.appendChild(row);
      }

      function renderGallery() {
        var list = activeCat === 'todos'
          ? lib.GALLERY_EXAMPLES
          : lib.GALLERY_EXAMPLES.filter(function (e) { return e.category === activeCat; });

        var catWrap = document.getElementById('category-tabs');
        while (catWrap.firstChild) catWrap.removeChild(catWrap.firstChild);
        categories.forEach(function (c) {
          var b = document.createElement('button');
          b.type = 'button';
          b.className = 'seg-btn' + (activeCat === c[0] ? ' active' : '');
          b.textContent = c[1];
          b.onclick = function () {
            activeCat = c[0];
            var next = activeCat === 'todos' ? lib.GALLERY_EXAMPLES[0] : lib.GALLERY_EXAMPLES.find(function (e) { return e.category === activeCat; });
            if (next) activeId = next.id;
            renderGallery();
          };
          catWrap.appendChild(b);
        });

        var ex = lib.GALLERY_EXAMPLES.find(function (e) { return e.id === activeId; }) || list[0];
        document.getElementById('example-count').textContent = list.length + ' vistas';

        var listWrap = document.getElementById('example-list');
        while (listWrap.firstChild) listWrap.removeChild(listWrap.firstChild);
        list.forEach(function (item) {
          var btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'item-btn' + (item.id === ex.id ? ' active' : '');
          var idx = document.createElement('span');
          idx.className = 'item-idx mono';
          idx.textContent = String(item.index).padStart(2, '0') + '.';
          var txt = document.createElement('div');
          var t1 = document.createElement('div');
          t1.style.fontWeight = '600';
          t1.style.fontSize = '13px';
          t1.textContent = item.shortTitle;
          var t2 = document.createElement('div');
          t2.style.fontSize = '11px';
          t2.style.color = 'var(--muted)';
          t2.textContent = item.input.primaryConcept;
          txt.appendChild(t1);
          txt.appendChild(t2);
          btn.appendChild(idx);
          btn.appendChild(txt);
          btn.onclick = function () { activeId = item.id; renderGallery(); };
          listWrap.appendChild(btn);
        });

        var fpControls = document.getElementById('fp-controls');
        var showFp = ex.payloadType === 'footprint' || ex.payloadType === 'combined_chart';
        fpControls.className = showFp ? 'controls-bar' : 'controls-bar hidden';

        var ratio = Number(document.getElementById('fp-ratio').value);
        var minVol = Number(document.getElementById('fp-minvol').value);
        var stacked = Number(document.getElementById('fp-stacked').value);
        document.getElementById('fp-ratio-val').textContent = ratio.toFixed(1) + 'x';
        document.getElementById('fp-minvol-val').textContent = String(minVol);

        lastRender = lib.renderExample(ex, {
          footprintConfig: {
            imbalanceRatio: ratio,
            minVolume: minVol,
            stackedMinLevels: stacked,
            showDeltaPerLevel: true,
            showVolumeTotals: true
          }
        });
        mountChart(document.getElementById('chart-stage'), lastRender);

        document.getElementById('ex-kicker').textContent = String(ex.index).padStart(2, '0') + ' · ' + ex.input.primaryConcept;
        document.getElementById('ex-title').textContent = ex.input.title;
        document.getElementById('renderer-meta').textContent = 'Formato 1920 × 1080 · ' + lastRender.rendererName + '()';

        var spec = lib.analyzeSlide(ex.input);
        var val = lib.validateChartPayload(ex.payloadType, ex.data);

        document.getElementById('json-drawer').textContent = JSON.stringify(spec, null, 2);

        var dirEl = document.getElementById('director-details');
        while (dirEl.firstChild) dirEl.removeChild(dirEl.firstChild);
        addKv(dirEl, 'Tipo de gráfico', spec.chart_type);
        addKv(dirEl, 'Contexto principal', spec.market_context, 'var(--orange)');
        addKv(dirEl, 'Estados combinados', spec.combined_contexts.join(' + '), 'var(--gray)');
        addKv(dirEl, 'Forma de perfil', spec.profile_shape || 'No aplica');
        var pWhy = document.createElement('p');
        pWhy.style.fontSize = '12px';
        pWhy.style.color = 'var(--gray)';
        pWhy.style.lineHeight = '1.5';
        pWhy.textContent = ex.whyChosen;
        dirEl.appendChild(pWhy);

        var valEl = document.getElementById('validation-details');
        while (valEl.firstChild) valEl.removeChild(valEl.firstChild);
        addKv(valEl, 'Estado de integridad', val.valid ? 'Datos validados' : 'Error', val.valid ? 'var(--bull)' : 'var(--bear)');
        lastRender.metricsSummary.forEach(function (m) {
          addKv(valEl, m.label, m.value);
        });
        var pChk = document.createElement('p');
        pChk.style.fontSize = '12px';
        pChk.style.color = 'var(--gray)';
        pChk.textContent = 'Validaciones: ' + val.checked.join(' · ');
        valEl.appendChild(pChk);
      }

      function runDirectorForm() {
        var input = {
          title: document.getElementById('in-title').value,
          subtitle: document.getElementById('in-subtitle').value,
          primaryConcept: document.getElementById('in-primary').value,
          secondaryConcepts: document.getElementById('in-secondary').value.split(',').map(function (s) { return s.trim(); }).filter(Boolean),
          pedagogicalGoal: document.getElementById('in-goal').value,
          explanation: document.getElementById('in-explanation').value,
          teleprompterScript: document.getElementById('in-script').value
        };
        var res = lib.runVisualDirectorPipeline(input);
        var sum = document.getElementById('director-output-summary');
        while (sum.firstChild) sum.removeChild(sum.firstChild);
        addKv(sum, 'Renderizador', res.spec.recommended_renderer + '()', 'var(--orange)');
        addKv(sum, 'Contexto', res.spec.market_context);
        addKv(sum, 'Combinados', res.spec.combined_contexts.join(' + '));
        addKv(sum, 'Perfil', res.spec.profile_shape || 'null');
        document.getElementById('director-output-json').textContent = JSON.stringify(res.spec, null, 2);
        mountChart(document.getElementById('director-stage'), res.render);
      }

      document.querySelectorAll('.nav-btn').forEach(function (btn) {
        btn.onclick = function () {
          document.querySelectorAll('.nav-btn').forEach(function (b) { b.classList.remove('active'); });
          btn.classList.add('active');
          var tab = btn.getAttribute('data-tab');
          document.getElementById('view-gallery').className = tab === 'gallery' ? '' : 'hidden';
          document.getElementById('view-director').className = tab === 'director' ? '' : 'hidden';
          if (tab === 'director') runDirectorForm();
        };
      });

      document.getElementById('btn-toggle-json').onclick = function () {
        var el = document.getElementById('json-drawer');
        el.classList.toggle('hidden');
      };
      document.getElementById('fp-ratio').oninput = renderGallery;
      document.getElementById('fp-minvol').oninput = renderGallery;
      document.getElementById('fp-stacked').onchange = renderGallery;
      document.getElementById('director-form').onsubmit = function (e) {
        e.preventDefault();
        runDirectorForm();
      };
      document.getElementById('btn-export-svg').onclick = function () {
        if (!lastRender) return;
        var blob = new Blob([lastRender.svgString], { type: 'image/svg+xml;charset=utf-8' });
        var url = URL.createObjectURL(blob);
        var a = document.createElement('a');
        a.href = url;
        a.download = 'dstrade_' + activeId + '_1920x1080.svg';
        a.click();
        URL.revokeObjectURL(url);
      };

      renderGallery();
    })();
  </script>
</body>
</html>
`;

fs.mkdirSync(path.join(rootDir, 'public'), { recursive: true });
fs.writeFileSync(path.join(rootDir, 'biblioteca_graficos_dstrade.html'), htmlContent, 'utf8');
fs.writeFileSync(path.join(rootDir, 'public/biblioteca_graficos_dstrade.html'), htmlContent, 'utf8');
console.log('Generated biblioteca_graficos_dstrade.html (' + Math.round(htmlContent.length / 1024) + ' KB)');
