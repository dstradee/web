import React, { useMemo, useState } from 'react';
import { Sparkles, AlertTriangle, CheckCircle2, RotateCcw } from 'lucide-react';
import { runVisualDirectorPipeline } from '../dstrade';
import type { VisualDirectorInput } from '../dstrade/types';
import { SvgTreeView } from './SvgTreeView';

interface ScenarioTemplate {
  id: string;
  label: string;
  input: VisualDirectorInput;
}

const SCENARIO_TEMPLATES: ScenarioTemplate[] = [
  {
    id: 'combined_pb',
    label: 'Pullback al POC + Footprint + CVD',
    input: {
      title: 'Confirmación en el Pullback al POC',
      subtitle: 'De la macroestructura de volumen a la microestructura Bid×Ask',
      explanation:
        'Tras una expansión alcista, el precio retrocede hacia el POC previo. En el zoom del Footprint observamos absorción vendedora y Stacked Buy mientras el CVD confirma el giro.',
      teleprompterScript:
        'Unimos perfil, pullback al POC, footprint y CVD de forma simultánea para validar el retesteo sin operar a ciegas.',
      primaryConcept: 'Análisis Combinado Order Flow',
      secondaryConcepts: ['Expansión alcista', 'Pullback al POC', 'Footprint', 'CVD'],
      pedagogicalGoal: 'Integrar contexto macro, Footprint y flujo CVD en una entrada al POC',
    },
  },
  {
    id: 'trend_no_p',
    label: 'Tendencia Persistente (No P-Shape)',
    input: {
      title: 'Día Tendencial de Principio a Fin',
      subtitle: 'Lectura correcta sin forzar una campana',
      explanation:
        'Cuando hay una tendencia alcista persistente con máximos y mínimos crecientes y poca rotación lateral, no fuerces una P-Shape artificial: el perfil resultante es alargado.',
      teleprompterScript:
        'Fíjate en la estructura HH y HL continua. Apenas hay consolidación, por eso el perfil queda estrecho y vertical.',
      primaryConcept: 'Tendencia Alcista Persistente',
      secondaryConcepts: ['Elongated Profile', 'LVN', 'Expansión direccional'],
      pedagogicalGoal: 'Distinguir una tendencia persistente (Elongated) de una P-Shape',
    },
  },
  {
    id: 'abs_dom',
    label: 'DOM: Muro Pasivo y Pulling',
    input: {
      title: 'Muros de Liquidez y Pulling en el Libro',
      subtitle: 'Diferenciando intención pasiva de ejecución real',
      explanation:
        'El DOM muestra liquidez pasiva en forma de Liquidity Wall en el Ask y retirada rápida de órdenes (Pulling) en el Bid, separado del volumen ya ejecutado en el tape.',
      teleprompterScript:
        'No confundas órdenes límite en el libro de órdenes con volumen ejecutado en el tape.',
      primaryConcept: 'DOM y Liquidez Pasiva',
      secondaryConcepts: ['Liquidity Wall', 'Pulling and Stacking', 'Tape'],
      pedagogicalGoal: 'Separar liquidez pasiva cancelable del flujo ejecutado',
    },
  },
  {
    id: 'ambiguous_neutral',
    label: 'Texto Ambiguo (Fallback Neutral)',
    input: {
      title: 'Bienvenida al Episodio de Hoy',
      subtitle: 'Presentación del temario general',
      explanation:
        'En este bloque introducimos el programa del día antes de estudiar ningún contexto específico de mercado.',
      teleprompterScript:
        'Hola a todos, hoy vamos a repasar cómo leer gráficas con claridad y método.',
      primaryConcept: 'Introducción general',
      secondaryConcepts: [],
      pedagogicalGoal: 'Presentar el episodio sin sesgo direccional',
    },
  },
];

export const VisualDirectorStudio: React.FC = () => {
  const [formState, setFormState] = useState<VisualDirectorInput>(SCENARIO_TEMPLATES[0].input);
  const [secondaryText, setSecondaryText] = useState<string>(
    SCENARIO_TEMPLATES[0].input.secondaryConcepts.join(', ')
  );
  const [submittedInput, setSubmittedInput] = useState<VisualDirectorInput>(
    SCENARIO_TEMPLATES[0].input
  );
  const [errorMsg, setErrorMsg] = useState<string>('');

  const pipelineResult = useMemo(
    () => runVisualDirectorPipeline(submittedInput),
    [submittedInput]
  );

  const loadTemplate = (tpl: ScenarioTemplate) => {
    setFormState(tpl.input);
    setSecondaryText(tpl.input.secondaryConcepts.join(', '));
    setSubmittedInput(tpl.input);
    setErrorMsg('');
  };

  const handleAnalyze = (e: React.FormEvent) => {
    e.preventDefault();
    const trimmedTitle = formState.title.trim();
    const trimmedExplanation = formState.explanation.trim();
    const trimmedConcept = formState.primaryConcept.trim();

    if (!trimmedTitle && !trimmedExplanation && !trimmedConcept) {
      setErrorMsg(
        'Introduce al menos un título, concepto principal o explicación educativa para analizar el contexto.'
      );
      return;
    }

    setErrorMsg('');
    const parsedSecondary = secondaryText
      .split(',')
      .map((s) => s.trim())
      .filter(Boolean);

    setSubmittedInput({
      ...formState,
      secondaryConcepts: parsedSecondary,
    });
  };

  const handleReset = () => {
    const empty: VisualDirectorInput = {
      title: '',
      subtitle: '',
      explanation: '',
      teleprompterScript: '',
      primaryConcept: '',
      secondaryConcepts: [],
      pedagogicalGoal: '',
    };
    setFormState(empty);
    setSecondaryText('');
    setErrorMsg('');
  };

  return (
    <div className="max-w-[1440px] mx-auto px-4 sm:px-6 py-6 space-y-6">
      {/* Header + Quick Test Cases */}
      <div className="flex flex-wrap items-center justify-between gap-4 pb-5 border-b border-[#2C374D]">
        <div>
          <h1 className="text-xl sm:text-2xl font-bold text-white">
            DSTRADE Visual Director
          </h1>
          <p className="text-sm text-[#B8C0CC] mt-1">
            Introduce los metadatos de una diapositiva del generador de episodios para clasificar el contexto de mercado y seleccionar la representación gráfica óptima.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {SCENARIO_TEMPLATES.map((tpl) => (
            <button
              key={tpl.id}
              type="button"
              onClick={() => loadTemplate(tpl)}
              className="px-3 py-1.5 text-xs font-semibold text-[#B8C0CC] hover:text-white bg-[#1E2636] hover:bg-[#242E42] border border-[#2C374D] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              {tpl.label}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        {/* Left Form: Structured Slide Input */}
        <form
          onSubmit={handleAnalyze}
          className="lg:col-span-5 bg-[#1E2636] border border-[#2C374D] rounded-lg p-5 space-y-4"
        >
          <div className="flex items-center justify-between border-b border-[#2C374D] pb-3">
            <h2 className="text-sm font-bold text-white">Entrada de Diapositiva</h2>
            <button
              type="button"
              onClick={handleReset}
              className="inline-flex items-center gap-1.5 text-xs text-[#B8C0CC] hover:text-white cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" aria-hidden="true" />
              <span>Limpiar</span>
            </button>
          </div>

          <div className="space-y-3">
            <div>
              <label htmlFor="vd-title" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                Título de la diapositiva
              </label>
              <input
                id="vd-title"
                type="text"
                value={formState.title}
                onChange={(e) => setFormState({ ...formState, title: e.target.value })}
                placeholder="Ej. Absorción en Máximos y Giro de Subasta"
                className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none"
              />
            </div>

            <div>
              <label htmlFor="vd-subtitle" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                Subtítulo
              </label>
              <input
                id="vd-subtitle"
                type="text"
                value={formState.subtitle}
                onChange={(e) => setFormState({ ...formState, subtitle: e.target.value })}
                placeholder="Ej. Discrepancia entre volumen agresivo y avance del precio"
                className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none"
              />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label htmlFor="vd-primary" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                  Concepto principal
                </label>
                <input
                  id="vd-primary"
                  type="text"
                  value={formState.primaryConcept}
                  onChange={(e) => setFormState({ ...formState, primaryConcept: e.target.value })}
                  placeholder="Ej. Absorción en Footprint"
                  className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none"
                />
              </div>
              <div>
                <label htmlFor="vd-secondary" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                  Conceptos secundarios
                </label>
                <input
                  id="vd-secondary"
                  type="text"
                  value={secondaryText}
                  onChange={(e) => setSecondaryText(e.target.value)}
                  placeholder="Footprint, Delta, Reversión"
                  className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none"
                />
              </div>
            </div>

            <div>
              <label htmlFor="vd-goal" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                Objetivo pedagógico
              </label>
              <input
                id="vd-goal"
                type="text"
                value={formState.pedagogicalGoal}
                onChange={(e) => setFormState({ ...formState, pedagogicalGoal: e.target.value })}
                placeholder="Qué debe comprender el alumno al ver la gráfica"
                className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none"
              />
            </div>

            <div>
              <label htmlFor="vd-explanation" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                Explicación educativa
              </label>
              <textarea
                id="vd-explanation"
                rows={3}
                value={formState.explanation}
                onChange={(e) => setFormState({ ...formState, explanation: e.target.value })}
                placeholder="Describe el contexto de mercado, la relación entre volumen y precio..."
                className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none resize-y"
              />
            </div>

            <div>
              <label htmlFor="vd-script" className="block text-xs font-semibold text-[#B8C0CC] mb-1">
                Guion del teleprompter
              </label>
              <textarea
                id="vd-script"
                rows={3}
                value={formState.teleprompterScript}
                onChange={(e) => setFormState({ ...formState, teleprompterScript: e.target.value })}
                placeholder="Texto exacto que leerá el presentador en YouTube..."
                className="w-full bg-[#151B26] border border-[#2C374D] focus:border-[#E06E47] rounded-md px-3 py-2 text-sm text-white outline-none resize-y"
              />
            </div>
          </div>

          {errorMsg && (
            <div role="alert" className="p-3 bg-[#151B26] border border-[#E05353] rounded-md text-xs text-[#E05353]">
              {errorMsg}
            </div>
          )}

          <button
            type="submit"
            className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 text-sm font-bold text-white bg-[#E06E47] hover:bg-[#c95d38] rounded-lg transition-colors cursor-pointer"
          >
            <Sparkles className="w-4 h-4" aria-hidden="true" />
            <span>Analizar Contexto y Generar Especificación</span>
          </button>
        </form>

        {/* Right Output: VisualSpec + Live 16:9 Render */}
        <div className="lg:col-span-7 space-y-6">
          <div className="bg-[#1E2636] border border-[#2C374D] rounded-lg p-5 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-[#2C374D]">
              <div>
                <div className="text-xs text-[#E06E47] font-semibold">
                  Decisión Estructurada · {pipelineResult.spec.recommended_renderer}()
                </div>
                <h3 className="text-base font-bold text-white mt-0.5">
                  Contexto: {pipelineResult.spec.market_context}
                </h3>
              </div>

              <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-[#27B884]">
                <CheckCircle2 className="w-3.5 h-3.5" aria-hidden="true" />
                <span>Confianza {pipelineResult.spec.confidence}</span>
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
              <div className="bg-[#151B26] border border-[#2C374D] rounded-md p-3">
                <div className="text-[#7F8B9E]">chart_type</div>
                <div className="font-mono-tabular font-bold text-white mt-1">
                  {pipelineResult.spec.chart_type}
                </div>
              </div>
              <div className="bg-[#151B26] border border-[#2C374D] rounded-md p-3">
                <div className="text-[#7F8B9E]">profile_shape</div>
                <div className="font-mono-tabular font-bold text-[#E06E47] mt-1">
                  {pipelineResult.spec.profile_shape ?? 'null (sin perfil)'}
                </div>
              </div>
              <div className="bg-[#151B26] border border-[#2C374D] rounded-md p-3">
                <div className="text-[#7F8B9E]">Estados combinados</div>
                <div className="font-mono-tabular font-semibold text-[#B8C0CC] mt-1">
                  {pipelineResult.spec.combined_contexts.join(' + ')}
                </div>
              </div>
            </div>

            <div className="space-y-1.5 text-xs text-[#B8C0CC]">
              {pipelineResult.spec.reasoning.map((r, idx) => (
                <p key={idx}>• {r}</p>
              ))}
            </div>

            {pipelineResult.spec.warnings.length > 0 && (
              <div className="flex items-start gap-2.5 p-3 bg-[#151B26] border border-[#E5A93B]/40 rounded-md text-xs text-[#E5A93B]">
                <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" aria-hidden="true" />
                <span>{pipelineResult.spec.warnings.join(' ')}</span>
              </div>
            )}

            <details className="bg-[#151B26] border border-[#2C374D] rounded-md p-3">
              <summary className="text-xs font-semibold text-white cursor-pointer">
                Ver JSON de Especificación Visual Completo
              </summary>
              <pre className="mt-3 text-xs font-mono-tabular text-[#B8C0CC] overflow-x-auto leading-relaxed">
                {JSON.stringify(
                  {
                    chart_type: pipelineResult.spec.chart_type,
                    market_context: pipelineResult.spec.market_context,
                    combined_contexts: pipelineResult.spec.combined_contexts,
                    profile_shape: pipelineResult.spec.profile_shape,
                    data_source: pipelineResult.spec.data_source,
                    features: pipelineResult.spec.features,
                    annotations: pipelineResult.spec.annotations,
                    highlighted_zones: pipelineResult.spec.highlighted_zones,
                  },
                  null,
                  2
                )}
              </pre>
            </details>
          </div>

          <div
            data-testid="director-chart-stage"
            className="w-full aspect-video bg-[#151B26] border border-[#2C374D] rounded-lg overflow-hidden"
          >
            <SvgTreeView node={pipelineResult.render.svgTree} className="w-full h-full block" />
          </div>
        </div>
      </div>
    </div>
  );
};
