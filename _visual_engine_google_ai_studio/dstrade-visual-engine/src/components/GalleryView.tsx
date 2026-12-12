import React, { useMemo, useState } from 'react';
import { Download, CheckCircle2, AlertTriangle, SlidersHorizontal } from 'lucide-react';
import {
  GALLERY_EXAMPLES,
  analyzeSlide,
  renderExample,
  validateChartPayload,
} from '../dstrade';
import type { FootprintConfig, GalleryCategory, GalleryExample } from '../dstrade/types';
import { SvgTreeView } from './SvgTreeView';

const CATEGORY_TABS: Array<{ id: GalleryCategory; label: string }> = [
  { id: 'todos', label: 'Todos (18)' },
  { id: 'volume_profile', label: 'Volume Profile' },
  { id: 'candlestick', label: 'Candlestick' },
  { id: 'footprint', label: 'Footprint' },
  { id: 'delta_cvd', label: 'Delta & CVD' },
  { id: 'dom', label: 'DOM' },
  { id: 'amt', label: 'AMT' },
  { id: 'combinado', label: 'Combinado' },
];

export const GalleryView: React.FC = () => {
  const [category, setCategory] = useState<GalleryCategory>('todos');
  const [selectedId, setSelectedId] = useState<string>(GALLERY_EXAMPLES[0].id);

  // Configurable Footprint & Value Area parameters
  const [imbalanceRatio, setImbalanceRatio] = useState<number>(3.0);
  const [minVolume, setMinVolume] = useState<number>(90);
  const [stackedMinLevels, setStackedMinLevels] = useState<number>(3);
  const [valueAreaPct, setValueAreaPct] = useState<number>(0.7);
  const [showJsonSpec, setShowJsonSpec] = useState<boolean>(false);

  const filteredExamples = useMemo(() => {
    if (category === 'todos') return GALLERY_EXAMPLES;
    return GALLERY_EXAMPLES.filter((ex) => ex.category === category);
  }, [category]);

  const activeExample: GalleryExample = useMemo(() => {
    return (
      GALLERY_EXAMPLES.find((ex) => ex.id === selectedId) ??
      filteredExamples[0] ??
      GALLERY_EXAMPLES[0]
    );
  }, [selectedId, filteredExamples]);

  const fpConfig: FootprintConfig = useMemo(
    () => ({
      imbalanceRatio,
      minVolume,
      stackedMinLevels,
      showDeltaPerLevel: true,
      showVolumeTotals: true,
    }),
    [imbalanceRatio, minVolume, stackedMinLevels]
  );

  const renderResult = useMemo(
    () =>
      renderExample(activeExample, {
        footprintConfig: fpConfig,
        valueAreaPct,
      }),
    [activeExample, fpConfig, valueAreaPct]
  );

  const directorSpec = useMemo(() => analyzeSlide(activeExample.input), [activeExample]);
  const validation = useMemo(
    () => validateChartPayload(activeExample.payloadType, activeExample.data),
    [activeExample]
  );

  const supportsFootprintConfig =
    activeExample.payloadType === 'footprint' || activeExample.payloadType === 'combined_chart';
  const supportsValueAreaConfig =
    activeExample.payloadType === 'volume_profile' ||
    activeExample.payloadType === 'composite_profile' ||
    activeExample.payloadType === 'auction_structure' ||
    activeExample.payloadType === 'combined_chart';

  const handleDownloadSvg = () => {
    const blob = new Blob([renderResult.svgString], { type: 'image/svg+xml;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `dstrade_${activeExample.id}_1920x1080.svg`;
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="max-w-[1440px] mx-auto px-4 sm:px-6 py-6">
      {/* Category filter strip */}
      <div className="flex flex-wrap items-center justify-between gap-4 pb-5 border-b border-[#2C374D]">
        <div className="flex flex-wrap items-center gap-1 p-1 bg-[#1E2636] border border-[#2C374D] rounded-lg" role="tablist" aria-label="Filtrar gráficos por categoría">
          {CATEGORY_TABS.map((tab) => {
            const active = category === tab.id;
            return (
              <button
                key={tab.id}
                type="button"
                role="tab"
                aria-selected={active}
                onClick={() => {
                  setCategory(tab.id);
                  const first =
                    tab.id === 'todos'
                      ? GALLERY_EXAMPLES[0]
                      : GALLERY_EXAMPLES.find((e) => e.category === tab.id);
                  if (first) setSelectedId(first.id);
                }}
                className={`px-3 py-1.5 text-xs font-semibold rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                  active
                    ? 'bg-[#E06E47] text-white'
                    : 'text-[#B8C0CC] hover:text-white hover:bg-[#242E42]'
                }`}
              >
                {tab.label}
              </button>
            );
          })}
        </div>

        <div className="flex items-center gap-4 text-xs text-[#B8C0CC] tabular-nums">
          <span>Formato 1920 × 1080</span>
          <span aria-hidden="true">·</span>
          <span>Motor {renderResult.rendererName}()</span>
        </div>
      </div>

      {/* Main 2-column Gallery Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 mt-6 items-start">
        {/* Left Navigation List */}
        <aside className="lg:col-span-3 bg-[#1E2636] border border-[#2C374D] rounded-lg overflow-hidden">
          <div className="px-4 py-3 border-b border-[#2C374D] flex items-center justify-between">
            <h2 className="text-sm font-bold text-white">Catálogo Educativo</h2>
            <span className="text-xs text-[#B8C0CC] font-mono-tabular">{filteredExamples.length} vistas</span>
          </div>
          <div className="max-h-[720px] overflow-y-auto divide-y divide-[#2C374D]/60">
            {filteredExamples.map((ex) => {
              const isSelected = ex.id === activeExample.id;
              return (
                <button
                  key={ex.id}
                  type="button"
                  onClick={() => setSelectedId(ex.id)}
                  className={`w-full text-left px-4 py-3 transition-colors cursor-pointer flex items-start gap-3 ${
                    isSelected ? 'bg-[#242E42]' : 'hover:bg-[#192130]'
                  }`}
                >
                  <span
                    className={`font-mono-tabular text-xs font-bold pt-0.5 shrink-0 ${
                      isSelected ? 'text-[#E06E47]' : 'text-[#7F8B9E]'
                    }`}
                  >
                    {String(ex.index).padStart(2, '0')}.
                  </span>
                  <div className="min-w-0 flex-1">
                    <div
                      className={`text-sm font-semibold leading-snug ${
                        isSelected ? 'text-white' : 'text-[#B8C0CC]'
                      }`}
                    >
                      {ex.shortTitle}
                    </div>
                    <div className="text-xs text-[#7F8B9E] mt-0.5 truncate">
                      {ex.input.primaryConcept}
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        </aside>

        {/* Right Main Chart Stage + Analysis */}
        <section className="lg:col-span-9 space-y-6">
          {/* Chart Action Header */}
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <div className="text-xs text-[#E06E47] font-semibold">
                {String(activeExample.index).padStart(2, '0')} · {activeExample.input.primaryConcept}
              </div>
              <h1 className="text-xl sm:text-2xl font-bold text-white mt-0.5">
                {activeExample.input.title}
              </h1>
            </div>

            <div className="flex items-center gap-3 shrink-0">
              <button
                type="button"
                onClick={() => setShowJsonSpec((v) => !v)}
                className="px-3.5 py-2 text-xs font-semibold text-[#B8C0CC] hover:text-white bg-[#1E2636] border border-[#2C374D] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
              >
                {showJsonSpec ? 'Ocultar JSON' : 'Ver Especificación JSON'}
              </button>
              <button
                type="button"
                onClick={handleDownloadSvg}
                className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold text-white bg-[#E06E47] hover:bg-[#c95d38] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
              >
                <Download className="w-3.5 h-3.5" aria-hidden="true" />
                <span>Exportar SVG 1080p</span>
              </button>
            </div>
          </div>

          {/* 16:9 Chart Viewport */}
          <div
            data-testid="chart-stage"
            className="w-full aspect-video bg-[#151B26] border border-[#2C374D] rounded-lg overflow-hidden"
          >
            <SvgTreeView node={renderResult.svgTree} className="w-full h-full block" />
          </div>

          {/* Configurable Engine Parameters (when relevant) */}
          {(supportsFootprintConfig || supportsValueAreaConfig) && (
            <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-4 flex flex-wrap items-center gap-6">
              <div className="flex items-center gap-2 text-xs font-bold text-white">
                <SlidersHorizontal className="w-4 h-4 text-[#E06E47]" aria-hidden="true" />
                <span>Parámetros Configurables</span>
              </div>

              {supportsFootprintConfig && (
                <>
                  <label className="flex items-center gap-3 text-xs text-[#B8C0CC]">
                    <span>Ratio Imbalance:</span>
                    <input
                      type="range"
                      min={2.0}
                      max={4.5}
                      step={0.5}
                      value={imbalanceRatio}
                      onChange={(e) => setImbalanceRatio(Number(e.target.value))}
                      className="accent-[#E06E47] cursor-pointer"
                    />
                    <span className="font-mono-tabular font-bold text-white w-10">
                      {imbalanceRatio.toFixed(1)}x
                    </span>
                  </label>

                  <label className="flex items-center gap-3 text-xs text-[#B8C0CC]">
                    <span>Volumen Mín.:</span>
                    <input
                      type="range"
                      min={40}
                      max={180}
                      step={10}
                      value={minVolume}
                      onChange={(e) => setMinVolume(Number(e.target.value))}
                      className="accent-[#E06E47] cursor-pointer"
                    />
                    <span className="font-mono-tabular font-bold text-white w-10">
                      {minVolume}
                    </span>
                  </label>

                  <label className="flex items-center gap-3 text-xs text-[#B8C0CC]">
                    <span>Stacked Mín.:</span>
                    <select
                      value={stackedMinLevels}
                      onChange={(e) => setStackedMinLevels(Number(e.target.value))}
                      className="bg-[#151B26] border border-[#2C374D] text-white text-xs rounded px-2 py-1 font-mono-tabular"
                    >
                      <option value={2}>2 niveles</option>
                      <option value={3}>3 niveles</option>
                      <option value={4}>4 niveles</option>
                    </select>
                  </label>
                </>
              )}

              {supportsValueAreaConfig && (
                <label className="flex items-center gap-3 text-xs text-[#B8C0CC]">
                  <span>Value Area (%):</span>
                  <select
                    value={valueAreaPct}
                    onChange={(e) => setValueAreaPct(Number(e.target.value))}
                    className="bg-[#151B26] border border-[#2C374D] text-white text-xs rounded px-2 py-1 font-mono-tabular"
                  >
                    <option value={0.68}>68%</option>
                    <option value={0.7}>70% (Estándar)</option>
                    <option value={0.75}>75%</option>
                  </select>
                </label>
              )}
            </div>
          )}

          {/* Optional JSON Spec drawer */}
          {showJsonSpec && (
            <div className="bg-[#151B26] border border-[#2C374D] rounded-lg p-4">
              <div className="text-xs font-bold text-[#E06E47] mb-2">
                Especificación Estructurada del Director Visual
              </div>
              <pre className="text-xs font-mono-tabular text-[#B8C0CC] overflow-x-auto leading-relaxed">
                {JSON.stringify(directorSpec, null, 2)}
              </pre>
            </div>
          )}

          {/* 2-Column Decision & Validation Breakdown */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Director Reasoning */}
            <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-5 space-y-4">
              <div className="flex items-center justify-between gap-3 pb-3 border-b border-[#2C374D]">
                <h3 className="text-sm font-bold text-white">Clasificación del Director Visual</h3>
                <span className="text-xs font-mono-tabular text-[#E06E47]">
                  Confianza: {directorSpec.confidence}
                </span>
              </div>

              <div className="space-y-2 text-xs">
                <div className="flex justify-between gap-4 py-1 border-b border-[#2C374D]/50">
                  <span className="text-[#7F8B9E]">Tipo de gráfico</span>
                  <span className="font-mono-tabular font-semibold text-white">{directorSpec.chart_type}</span>
                </div>
                <div className="flex justify-between gap-4 py-1 border-b border-[#2C374D]/50">
                  <span className="text-[#7F8B9E]">Contexto principal</span>
                  <span className="font-mono-tabular font-semibold text-[#E06E47]">{directorSpec.market_context}</span>
                </div>
                <div className="flex justify-between gap-4 py-1 border-b border-[#2C374D]/50">
                  <span className="text-[#7F8B9E]">Estados combinados</span>
                  <span className="font-mono-tabular text-[#B8C0CC] text-right">
                    {directorSpec.combined_contexts.join(' + ')}
                  </span>
                </div>
                <div className="flex justify-between gap-4 py-1 border-b border-[#2C374D]/50">
                  <span className="text-[#7F8B9E]">Forma de perfil</span>
                  <span className="font-mono-tabular text-white">
                    {directorSpec.profile_shape ?? 'No aplica'}
                  </span>
                </div>
              </div>

              <div className="text-xs text-[#B8C0CC] leading-relaxed">
                <span className="font-semibold text-white">Por qué se eligió: </span>
                {activeExample.whyChosen}
              </div>

              {directorSpec.warnings.length > 0 && (
                <div className="flex items-start gap-2.5 p-3 bg-[#151B26] border border-[#E5A93B]/40 rounded-md text-xs text-[#E5A93B]">
                  <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" aria-hidden="true" />
                  <span>{directorSpec.warnings[0]}</span>
                </div>
              )}
            </div>

            {/* Calculated Metrics & Mathematical Validation */}
            <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-5 space-y-4">
              <div className="flex items-center justify-between gap-3 pb-3 border-b border-[#2C374D]">
                <h3 className="text-sm font-bold text-white">Métricas y Validación Matemática</h3>
                <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-[#27B884]">
                  <CheckCircle2 className="w-3.5 h-3.5" aria-hidden="true" />
                  <span>{validation.valid ? 'Datos validados' : 'Error de validación'}</span>
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3">
                {renderResult.metricsSummary.map((m) => (
                  <div key={m.label} className="bg-[#151B26] border border-[#2C374D] rounded-md p-3">
                    <div className="text-[11px] text-[#7F8B9E]">{m.label}</div>
                    <div className="text-sm font-bold text-white font-mono-tabular mt-1 truncate">
                      {m.value}
                    </div>
                  </div>
                ))}
              </div>

              <div className="space-y-1.5 pt-1">
                <div className="text-xs font-semibold text-white">Controles superados</div>
                <div className="text-xs text-[#B8C0CC]">
                  {validation.checked.join(' · ')}
                </div>
                <div className="text-xs text-[#7F8B9E] pt-1">
                  Guion origen: «{activeExample.input.teleprompterScript}»
                </div>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  );
};
