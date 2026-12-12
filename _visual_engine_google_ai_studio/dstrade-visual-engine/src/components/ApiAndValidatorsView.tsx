import React, { useMemo, useState } from 'react';
import { CheckCircle2, Play, Download } from 'lucide-react';
import { GALLERY_EXAMPLES, validateChartPayload } from '../dstrade';

const RENDERER_DOCS = [
  {
    fn: 'renderCandlestick(data)',
    schema: 'CandlestickChartData',
    desc: 'Motor OHLC con mechas, swings HH/HL/LH/LL, breakout, pullback, niveles de referencia y zonas.',
  },
  {
    fn: 'renderVolumeProfile(data)',
    schema: 'VolumeProfileData',
    desc: 'Soporta D-Shape, P-Shape, b-Shape, B-Shape, Elongated, Multi-Distribution y Developing (dPOC).',
  },
  {
    fn: 'renderFootprint(data)',
    schema: 'FootprintData',
    desc: 'Bid × Ask diagonal, Delta por nivel, Delta total, POC de vela, Absorption, Exhaustion y Stacked Imbalance configurable.',
  },
  {
    fn: 'renderDelta(data)',
    schema: 'DeltaCvdData',
    desc: 'Histograma de Delta positivo/negativo alineado con el gráfico superior de precio.',
  },
  {
    fn: 'renderCVD(data)',
    schema: 'DeltaCvdData',
    desc: 'Delta + línea Cumulative Volume Delta, comparación de swings y líneas de divergencia / confirmación.',
  },
  {
    fn: 'renderDOM(data)',
    schema: 'DOMData',
    desc: 'Profundidad Bid/Ask, Liquidity Walls, Pulling/Stacking y separación estricta entre libro pasivo y volumen ejecutado.',
  },
  {
    fn: 'renderCompositeProfile(data)',
    schema: 'CompositeProfileData',
    desc: 'Perfiles de múltiples sesiones lado a lado, migración del Value Area y Composite POC acumulado.',
  },
  {
    fn: 'renderAuctionStructure(data)',
    schema: 'AuctionStructureData',
    desc: 'Estructuras AMT: Balance→Expansión, Initial Balance, Range Extension, Excess vs Poor High/Low, Single Prints, pdVA.',
  },
  {
    fn: 'renderCombinedChart(data)',
    schema: 'CombinedChartData',
    desc: 'Vista institucional 1920×1080 sincronizando Velas + Volume Profile + Delta/CVD + Zoom Footprint.',
  },
];

export const ApiAndValidatorsView: React.FC<{ onDownloadStandalone: () => void }> = ({
  onDownloadStandalone,
}) => {
  const [auditRunCount, setAuditRunCount] = useState<number>(1);

  const auditResults = useMemo(() => {
    void auditRunCount;
    return GALLERY_EXAMPLES.map((ex) => ({
      id: ex.id,
      index: ex.index,
      title: ex.shortTitle,
      renderer: ex.rendererName,
      validation: validateChartPayload(ex.payloadType, ex.data),
    }));
  }, [auditRunCount]);

  const passedCount = auditResults.filter((r) => r.validation.valid).length;

  return (
    <div className="max-w-[1440px] mx-auto px-4 sm:px-6 py-6 space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4 pb-5 border-b border-[#2C374D]">
        <div>
          <h1 className="text-xl sm:text-2xl font-bold text-white">
            Biblioteca Modular, Esquemas y Validadores
          </h1>
          <p className="text-sm text-[#B8C0CC] mt-1">
            Arquitectura desacoplada preparada para el generador automático de episodios de DSTRADE y uso directo en Chrome mediante <span className="font-mono-tabular text-white">biblioteca_graficos_dstrade.html</span>.
          </p>
        </div>

        <button
          type="button"
          onClick={onDownloadStandalone}
          className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold text-white bg-[#E06E47] hover:bg-[#c95d38] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
        >
          <Download className="w-3.5 h-3.5" aria-hidden="true" />
          <span>Descargar biblioteca_graficos_dstrade.html</span>
        </button>
      </div>

      {/* Modular Renderers Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {RENDERER_DOCS.map((doc) => (
          <div
            key={doc.fn}
            className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-4 space-y-2"
          >
            <div className="font-mono-tabular text-sm font-bold text-[#E06E47]">{doc.fn}</div>
            <div className="text-xs font-mono-tabular text-[#7F8B9E]">Esquema: {doc.schema}</div>
            <p className="text-xs text-[#B8C0CC] leading-relaxed">{doc.desc}</p>
          </div>
        ))}
      </div>

      {/* Integration code example */}
      <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-5 space-y-3">
        <h2 className="text-sm font-bold text-white">
          Integración en el Generador Automático de Episodios (Sin dependencias externas)
        </h2>
        <pre className="bg-[#151B26] border border-[#2C374D] rounded-md p-4 text-xs font-mono-tabular text-[#B8C0CC] overflow-x-auto leading-relaxed">
{`// 1. El Director Visual interpreta los metadatos de la diapositiva
const spec = DSTRADE.VisualDirector.analyzeSlide({
  title, subtitle, explanation, teleprompterScript,
  primaryConcept, secondaryConcepts, pedagogicalGoal
});

// 2. Renderiza el gráfico 1920x1080 mediante la función modular correspondiente
const result = DSTRADE[spec.recommended_renderer](dataset);
document.getElementById('slide-chart').innerHTML = result.svgString;`}
        </pre>
      </div>

      {/* Mathematical Validator Audit Table */}
      <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg overflow-hidden">
        <div className="px-5 py-4 border-b border-[#2C374D] flex flex-wrap items-center justify-between gap-4">
          <div>
            <h2 className="text-sm font-bold text-white">
              Auditoría de Integridad Matemática ({passedCount}/{auditResults.length} validados)
            </h2>
            <p className="text-xs text-[#B8C0CC] mt-0.5">
              Verifica geometría OHLC, cálculo POC = máximo volumen, Value Area 70%, Delta = Ask − Bid, identidad CVD y separación Pasivo vs Ejecutado en DOM.
            </p>
          </div>

          <button
            type="button"
            onClick={() => setAuditRunCount((c) => c + 1)}
            className="inline-flex items-center gap-2 px-3.5 py-2 text-xs font-semibold text-white bg-[#242E42] hover:bg-[#2C374D] border border-[#3B4863] rounded-lg transition-colors cursor-pointer"
          >
            <Play className="w-3.5 h-3.5 text-[#E06E47]" aria-hidden="true" />
            <span>Re-ejecutar Validadores</span>
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-[#2C374D] text-[#7F8B9E] bg-[#151B26]/50">
                <th className="py-3 px-4 font-semibold">#</th>
                <th className="py-3 px-4 font-semibold">Ejemplo</th>
                <th className="py-3 px-4 font-semibold">Renderizador</th>
                <th className="py-3 px-4 font-semibold">Invariantes Verificadas</th>
                <th className="py-3 px-4 font-semibold text-right">Estado</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2C374D]/60">
              {auditResults.map((row) => (
                <tr key={row.id} className="hover:bg-[#242E42]/40">
                  <td className="py-2.5 px-4 font-mono-tabular text-[#7F8B9E]">
                    {String(row.index).padStart(2, '0')}
                  </td>
                  <td className="py-2.5 px-4 font-semibold text-white">{row.title}</td>
                  <td className="py-2.5 px-4 font-mono-tabular text-[#B8C0CC]">{row.renderer}()</td>
                  <td className="py-2.5 px-4 text-[#B8C0CC]">
                    {row.validation.checked.join(' · ')}
                  </td>
                  <td className="py-2.5 px-4 text-right">
                    <span className="inline-flex items-center gap-1 font-semibold text-[#27B884]">
                      <CheckCircle2 className="w-3.5 h-3.5" aria-hidden="true" />
                      <span>{row.validation.valid ? 'OK' : 'Error'}</span>
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
