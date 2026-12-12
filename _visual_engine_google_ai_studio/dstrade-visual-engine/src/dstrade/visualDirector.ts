/**
 * DSTRADE Visual Director
 * Contextual pedagogical classifier that interprets slide metadata,
 * teleprompter script, primary/secondary concepts, and pedagogical goal
 * to choose the optimal chart type, market context(s), profile shape,
 * technical features, highlighted zones, and annotations.
 */

import type {
  ChartType,
  MarketContextTag,
  ProfileShape,
  VisualDirectorInput,
  VisualSpec,
} from './types';

function normalizeText(str: string): string {
  return str
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();
}

interface FieldTexts {
  primary: string;
  goal: string;
  title: string;
  secondary: string;
  body: string;
  all: string;
}

function buildFieldTexts(input: VisualDirectorInput): FieldTexts {
  const primary = normalizeText(input.primaryConcept || '');
  const goal = normalizeText(input.pedagogicalGoal || '');
  const title = normalizeText(`${input.title || ''} ${input.subtitle || ''}`);
  const secondary = normalizeText((input.secondaryConcepts || []).join(' '));
  const body = normalizeText(`${input.explanation || ''} ${input.teleprompterScript || ''}`);
  const all = `${primary} ${goal} ${title} ${secondary} ${body}`.trim();
  return { primary, goal, title, secondary, body, all };
}

/**
 * Checks whether a phrase appears in affirmative context (not immediately negated,
 * e.g. "no fuerces una p-shape" or "sin rotacion").
 */
function hasAffirmativePhrase(text: string, phrase: string): boolean {
  const idx = text.indexOf(phrase);
  if (idx === -1) return false;
  const prefix = text.slice(Math.max(0, idx - 26), idx);
  const negationPattern = /\b(no|sin|evitar|evita|nunca|jamás|no fuerces|no es)\s+[a-z\s]{0,12}$/;
  return !negationPattern.test(prefix);
}

function scoreSignals(fields: FieldTexts, phrases: string[]): number {
  let score = 0;
  for (const rawPhrase of phrases) {
    const phrase = normalizeText(rawPhrase);
    if (!phrase) continue;
    if (hasAffirmativePhrase(fields.primary, phrase)) score += 3.5;
    if (hasAffirmativePhrase(fields.goal, phrase)) score += 2.8;
    if (hasAffirmativePhrase(fields.title, phrase)) score += 2.2;
    if (hasAffirmativePhrase(fields.secondary, phrase)) score += 2.0;
    if (hasAffirmativePhrase(fields.body, phrase)) score += 1.3;
  }
  return score;
}

const CONTEXT_DEFINITIONS: Array<{
  tag: MarketContextTag;
  phrases: string[];
}> = [
  {
    tag: 'balance',
    phrases: ['balance', 'equilibrio', 'consolidacion lateral', 'mercado lateral', 'rango', 'd-shape', 'forma de d', 'simetrica'],
  },
  {
    tag: 'equilibrium_rotation',
    phrases: ['rotacion', 'bidireccional', 'entre vah y val', 'consenso de valor', 'responsive'],
  },
  {
    tag: 'bullish_expansion',
    phrases: ['expansion alcista', 'impulso alcista', 'rally', 'ruptura alcista', 'iniciativa compradora', 'initiative buying'],
  },
  {
    tag: 'bearish_expansion',
    phrases: ['expansion bajista', 'caida rapida', 'impulso bajista', 'iniciativa vendedora', 'initiative selling'],
  },
  {
    tag: 'bullish_trend',
    phrases: ['tendencia alcista', 'tendencia persistente', 'tendencia sostenida', 'poca rotacion', 'elongated', 'perfil alargado', 'maximos y minimos crecientes', 'higher highs'],
  },
  {
    tag: 'bearish_trend',
    phrases: ['tendencia bajista', 'tendencia descendente', 'lower highs', 'lower lows', 'minimos decrecientes'],
  },
  {
    tag: 'balance_to_expansion',
    phrases: ['balance a expansion', 'de balance a expansion', 'sale del equilibrio', 'ruptura del initial balance', 'rompe ibh', 'rompe el balance'],
  },
  {
    tag: 'expansion_to_balance',
    phrases: ['expansion a balance', 'frena y consolida', 'nuevo equilibrio', 'developing profile', 'en formacion', 'en desarrollo'],
  },
  {
    tag: 'acceptance_at_highs',
    phrases: ['aceptacion superior', 'aceptacion en maximos', 'aceptacion arriba', 'p-shape', 'forma de p', 'reubicacion de valor arriba', 'p shape'],
  },
  {
    tag: 'acceptance_at_lows',
    phrases: ['aceptacion inferior', 'aceptacion en minimos', 'aceptacion abajo', 'b-shape', 'b minuscula', 'forma de b minuscula', 'b shape'],
  },
  {
    tag: 'price_rejection',
    phrases: ['rechazo', 'mecha de rechazo', 'excess high', 'excess low', 'cola de rechazo'],
  },
  {
    tag: 'failed_auction',
    phrases: ['failed auction', 'subasta fallida', 'poor high', 'poor low', 'subasta incompleta'],
  },
  {
    tag: 'breakout',
    phrases: ['breakout', 'ruptura', 'rompe el rango', 'range extension'],
  },
  {
    tag: 'failed_breakout',
    phrases: ['failed breakout', 'falsa ruptura', 'trampa', 'reingreso al valor'],
  },
  {
    tag: 'pullback',
    phrases: ['pullback', 'retroceso al poc', 'retesteo', 'vuelta al poc', 'retroceso ordenado'],
  },
  {
    tag: 'reversal',
    phrases: ['reversion', 'giro', 'cambio de direccion'],
  },
  {
    tag: 'absorption',
    phrases: ['absorcion', 'absorption', 'absorben', 'ordenes limite absorben', 'mucho volumen sin desplazamiento'],
  },
  {
    tag: 'short_covering',
    phrases: ['short covering', 'cierre de cortos', 'cobertura de cortos'],
  },
  {
    tag: 'long_liquidation',
    phrases: ['long liquidation', 'liquidacion de largos', 'cierre forzado de largos'],
  },
  {
    tag: 'double_distribution',
    phrases: ['doble distribucion', 'double distribution', 'B-shape', 'b mayuscula', 'dos zonas de aceptacion', 'dos campanas'],
  },
  {
    tag: 'multi_distribution',
    phrases: ['multiples distribuciones', 'multi-distribution', 'tres o mas', 'varios hvn', 'escalones de volumen'],
  },
];

export function analyzeSlide(input: VisualDirectorInput): VisualSpec {
  const fields = buildFieldTexts(input);
  const warnings: string[] = [];
  const reasoning: string[] = [];

  // Score every context tag
  const contextScores = CONTEXT_DEFINITIONS.map((def) => ({
    tag: def.tag,
    score: scoreSignals(fields, def.phrases),
  }))
    .filter((item) => item.score > 0)
    .sort((a, b) => b.score - a.score);

  // Domain-mechanism scores (what visual engine is pedagogically required)
  const fpScore = scoreSignals(fields, [
    'footprint',
    'bid x ask',
    'bid ask',
    'stacked imbalance',
    'imbalance consecutivo',
    'desequilibrio consecutivo',
    'imbalance diagonal',
    'exhaustion',
    'poc de vela',
  ]);

  const domScore = scoreSignals(fields, [
    'dom',
    'profundidad de mercado',
    'libro de ordenes',
    'order book',
    'liquidity wall',
    'muro de liquidez',
    'pulling',
    'stacking',
    'liquidez pasiva',
    'tape',
  ]);

  const cvdScore = scoreSignals(fields, [
    'cvd',
    'cumulative volume delta',
    'divergencia cvd',
    'no-confirmacion',
    'non-confirmation',
    'delta acumulado',
    'confirmacion de flujo',
  ]);

  const compositeScore = scoreSignals(fields, [
    'composite',
    'perfil compuesto',
    'value migration',
    'migracion del valor',
    'varias sesiones',
    'multi-sesion',
    'previous day value',
  ]);

  const developingScore = scoreSignals(fields, [
    'developing',
    'en formacion',
    'en desarrollo',
    'dpoc',
    'poc dinamico',
    'sesion abierta',
  ]);

  const amtScore = scoreSignals(fields, [
    'auction market theory',
    'amt',
    'initial balance',
    'ibh',
    'ibl',
    'range extension',
    'excess high',
    'excess low',
    'poor high',
    'poor low',
    'single prints',
    'failed auction',
    'previous day value area',
    'initiative buying',
    'initiative selling',
    'opening drive',
  ]);

  const combinedScore = scoreSignals(fields, [
    'combinado',
    'multi-capa',
    'macroestructura y microestructura',
    'simultanea',
    'unir perfil footprint y cvd',
  ]);

  const candleScore = scoreSignals(fields, [
    'velas',
    'candlestick',
    'ohlc',
    'mechas',
    'swing high',
    'swing low',
    'soporte y resistencia',
  ]);
  const pocScore = scoreSignals(fields, ['poc', 'point of control', 'eje de gravedad']);
  const candlePocScore = candleScore > 0 && pocScore > 0 ? candleScore + pocScore : 0;

  // Insufficient context guard -> Neutral fallback (never invent directional bias)
  const topScore = contextScores[0]?.score ?? 0;
  const maxEngineScore = Math.max(
    fpScore,
    domScore,
    cvdScore,
    compositeScore,
    developingScore,
    amtScore,
    combinedScore,
    candlePocScore
  );

  if (topScore < 1.8 && maxEngineScore < 2.2) {
    return {
      chart_type: 'candlestick',
      market_context: 'neutral_mixed',
      combined_contexts: ['neutral_mixed'],
      profile_shape: null,
      data_source: 'synthetic',
      features: ['candlesticks', 'price_scale', 'neutral_reference_levels'],
      annotations: ['rango_referencia_objetivo'],
      highlighted_zones: [],
      confidence: 'baja_neutral',
      pedagogical_focus: input.pedagogicalGoal || 'Referencia objetiva sin sesgo direccional',
      reasoning: [
        'La explicación y el guion no contienen señales suficientes de desequilibrio, perfil o flujo específico.',
        'Siguiendo la regla de prudencia pedagógica, se selecciona una representación neutral de velas sin inventar tendencia ni señales artificiales.',
      ],
      warnings: ['Contexto mixto o insuficiente: evita forzar dirección o patrones no respaldados por la explicación.'],
      recommended_renderer: 'renderCandlestick',
      preset_id: 'neutral_mixed',
    };
  }

  // Extract combined contexts (top contexts >= 40% of top score or >= 2.0)
  const combinedContexts: MarketContextTag[] = [];
  for (const c of contextScores) {
    if (c.score >= Math.max(2.0, topScore * 0.42)) {
      combinedContexts.push(c.tag);
    }
  }
  if (combinedContexts.length === 0) {
    combinedContexts.push('neutral_mixed');
  }

  let primaryContext: MarketContextTag = combinedContexts[0];

  // Resolve conflicting trend vs P-Shape explicitly (Case 3 rule: never force P-Shape in persistent trend)
  const hasTrend = combinedContexts.includes('bullish_trend') || combinedContexts.includes('bearish_trend');
  const hasLowercaseB =
    fields.all.includes('b-shape') ||
    fields.all.includes('b minuscula') ||
    fields.all.includes('aceptacion inferior') ||
    fields.all.includes('long liquidation');
  const hasUppercaseB =
    fields.all.includes('doble distribucion') ||
    fields.all.includes('double distribution') ||
    fields.all.includes('b mayuscula') ||
    (input.primaryConcept || '').includes('B-Shape') ||
    (input.title || '').includes('B-Shape');

  // Default spec components
  let chartType: ChartType = 'candlestick_volume_profile';
  let profileShape: ProfileShape | null = 'D';
  let renderer: VisualSpec['recommended_renderer'] = 'renderVolumeProfile';
  let presetId = 'd_shape_balance';
  let features: string[] = ['candlesticks', 'volume_profile', 'poc', 'vah', 'val', 'value_area'];
  let annotations: string[] = [];
  let highlightedZones: string[] = [];

  // ─── Contextual Routing Logic (Prioritizing Pedagogical Intent) ─────────────

  // 1. Combined Multi-Layer Chart
  if (
    combinedScore >= 3.0 ||
    (combinedContexts.includes('pullback') && (fpScore >= 1.5 || cvdScore >= 1.5))
  ) {
    chartType = 'combined_chart';
    profileShape = 'B';
    renderer = 'renderCombinedChart';
    presetId = 'combined_full';
    features = ['candlesticks', 'volume_profile', 'poc', 'footprint_zoom', 'delta', 'cvd'];
    annotations = ['pullback_al_poc', 'stacked_buy_zoom', 'confirmacion_cvd'];
    highlightedZones = ['Zona de reacción en POC', 'Zoom Footprint de entrada'];
    reasoning.push(
      'La intención pedagógica requiere conectar contexto de valor (Volume Profile), ejecución microestructural (Footprint) y confirmación de flujo (CVD).'
    );
  }
  // 2. DOM & Liquidity (Passive vs Executed)
  else if (domScore >= 3.2 && domScore >= fpScore) {
    chartType = 'dom';
    profileShape = null;
    renderer = 'renderDOM';
    presetId = 'dom_liquidity';
    features = ['dom_ladder', 'passive_bid_ask', 'pulling_stacking', 'executed_tape', 'liquidity_walls'];
    annotations = ['liquidity_wall_ask', 'pulling_bid', 'absorcion_parcial'];
    highlightedZones = ['Ask Liquidity Wall (+Stacking)', 'Separación Pasivo vs Tape'];
    reasoning.push(
      'El foco educativo estudia la liquidez pasiva del libro de órdenes (walls, pulling/stacking) frente al volumen ya ejecutado.'
    );
  }
  // 3. Footprint (Stacked Imbalance or Absorption)
  else if (fpScore >= 2.8 || (combinedContexts.includes('absorption') && domScore < 2.5)) {
    chartType = 'footprint';
    profileShape = null;
    renderer = 'renderFootprint';
    const isAbs = combinedContexts.includes('absorption') || scoreSignals(fields, ['absorcion', 'sin desplazamiento', 'exhaustion']) >= 2.0;
    presetId = isAbs ? 'footprint_absorption' : 'footprint_stacked';
    features = ['footprint_bid_ask', 'delta_per_level', 'candle_delta', 'candle_poc', 'configurable_imbalances'];
    if (isAbs) {
      annotations = ['zona_absorcion_exacta', 'exhaustion_en_extremo', 'giro_posterior'];
      highlightedZones = ['Cluster de absorción Bid×Ask sin avance de precio'];
      reasoning.push(
        'La explicación analiza absorción ejecutada (alto volumen agresivo sin desplazamiento en el precio), requiriendo celdas Bid×Ask nivel por nivel.'
      );
    } else {
      annotations = ['stacked_imbalance_bracket', 'desequilibrio_diagonal'];
      highlightedZones = ['Celdas consecutivas con imbalance diagonal configurable'];
      reasoning.push(
        'El objetivo pedagógico explica desequilibrios consecutivos (Stacked Imbalance), donde el Footprint diagonal Bid×Ask es indispensable.'
      );
    }
  }
  // 4. CVD & Delta Divergence / Confirmation
  else if (cvdScore >= 2.8) {
    chartType = 'candlestick_cvd';
    profileShape = null;
    renderer = 'renderCVD';
    presetId = 'cvd_divergence';
    features = ['candlesticks', 'delta_histogram', 'cvd_line', 'swing_comparison', 'divergence_lines'];
    annotations = ['higher_high_precio', 'lower_high_cvd', 'no_confirmacion'];
    highlightedZones = ['Ventana de divergencia Precio vs CVD'];
    reasoning.push(
      'Se compara la evolución de máximos/mínimos del precio con la pendiente del Cumulative Volume Delta para evidenciar confirmación o divergencia.'
    );
  }
  // 5. Composite Profile / Multi-Session Value Migration
  else if (compositeScore >= 2.8) {
    chartType = 'composite_profile';
    profileShape = 'composite';
    renderer = 'renderCompositeProfile';
    presetId = 'composite_profile';
    features = ['multi_session_profiles', 'session_pocs', 'composite_poc', 'value_area_migration', 'hvn_lvn'];
    annotations = ['migracion_value_area', 'composite_poc_estructural'];
    highlightedZones = ['Desplazamiento del Value Area entre sesiones'];
    reasoning.push(
      'Al estudiar varias sesiones y la migración del valor, se selecciona el motor Composite Profile con POCs individuales y perfil acumulado.'
    );
  }
  // 6. Developing / Transitional Profile
  else if (developingScore >= 2.5 || combinedContexts.includes('expansion_to_balance')) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'developing';
    renderer = 'renderVolumeProfile';
    presetId = 'developing_profile';
    features = ['candlesticks', 'developing_profile', 'dynamic_dpoc', 'prior_closed_profile', 'vah_breakout'];
    annotations = ['perfil_previo_cerrado', 'dpoc_dinamico_nuevo'];
    highlightedZones = ['Nueva zona de aceptación en formación'];
    reasoning.push(
      'Se distingue visualmente un perfil cerrado anterior de un perfil dinámico todavía en desarrollo (dPOC y VA en construcción).'
    );
  }
  // 7. Auction Market Theory Structures (Balance->Expansion, Excess vs Poor, IB, Single Prints)
  else if (
    amtScore >= 2.8 ||
    combinedContexts.includes('balance_to_expansion') ||
    combinedContexts.includes('failed_auction')
  ) {
    chartType = 'auction_structure';
    profileShape = 'D';
    renderer = 'renderAuctionStructure';
    const isExcessPoor =
      scoreSignals(fields, ['excess', 'poor high', 'poor low', 'failed auction', 'previous day']) >= 2.5;
    presetId = isExcessPoor ? 'amt_excess_poor' : 'balance_to_expansion';
    features = isExcessPoor
      ? ['candlesticks', 'volume_profile', 'excess_high', 'poor_low', 'single_prints', 'pd_value_area']
      : ['candlesticks', 'volume_profile', 'initial_balance', 'initiative_buying', 'range_extension', 'single_prints'];
    annotations = isExcessPoor
      ? ['excess_high_rechazo', 'poor_low_incompleto', 'single_prints']
      : ['fase_balance_ib', 'ruptura_iniciativa', 'range_extension'];
    highlightedZones = isExcessPoor
      ? ['Cola de Excess arriba', 'Base plana Poor Low']
      : ['Caja Initial Balance', 'Zona de expansión'];
    reasoning.push(
      'El concepto pertenece a Auction Market Theory estructural, mostrando claramente fases de subasta, Initial Balance, extremos o Single Prints.'
    );
  }
  // 8. Multi-Distribution (3+ HVNs)
  else if (combinedContexts.includes('multi_distribution')) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'multi';
    renderer = 'renderVolumeProfile';
    presetId = 'multi_distribution';
    features = ['candlesticks', 'multi_distribution_profile', 'multiple_hvn', 'separating_lvn', 'local_pocs'];
    annotations = ['hvn_escalonados', 'lvn_fronteras'];
    highlightedZones = ['Tres o más zonas HVN separadas por LVNs'];
    reasoning.push(
      'La explicación describe tres o más zonas de aceptación escalonadas, eligiendo un perfil Multi-Distribution con HVNs y LVNs separadores.'
    );
  }
  // 9. Double Distribution (B-Shape)
  else if (combinedContexts.includes('double_distribution') || hasUppercaseB) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'B';
    renderer = 'renderVolumeProfile';
    presetId = 'B_shape_double';
    features = ['candlesticks', 'b_uppercase_profile', 'hvn_1', 'hvn_2', 'intermediate_lvn', 'local_pocs'];
    annotations = ['primera_aceptacion', 'lvn_intermedio', 'segunda_aceptacion'];
    highlightedZones = ['HVN Inferior', 'LVN Transicional', 'HVN Superior'];
    reasoning.push(
      'Se describe un cambio de equilibrio intradía con dos zonas diferenciadas de aceptación separadas por un LVN -> B-Shape (Doble Distribución).'
    );
  }
  // 10. Pullback to POC
  else if (combinedContexts.includes('pullback')) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'B';
    renderer = 'renderVolumeProfile';
    presetId = 'pullback_to_poc';
    features = ['candlesticks', 'volume_profile', 'poc_reference_line', 'pullback_sequence', 'reaction_wick'];
    annotations = ['ruptura_previa', 'linea_poc_objetivo', 'reaccion_en_poc'];
    highlightedZones = ['Zona de retesteo sobre el POC'];
    reasoning.push(
      'El concepto central es el retroceso hacia un nivel de alto volumen previo: se muestran velas de pullback alineadas con el POC y su reacción.'
    );
  }
  // 11. Persistent Trend -> Elongated Profile (Case 3: DO NOT force P-Shape)
  else if (
    hasTrend ||
    scoreSignals(fields, ['elongated', 'perfil alargado', 'poca rotacion', 'sin rotacion']) >= 2.2
  ) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'elongated';
    renderer = 'renderVolumeProfile';
    presetId = 'elongated_trend';
    features = ['candlesticks', 'elongated_profile', 'hh_hl_structure', 'lvn_acceleration'];
    annotations = ['estructura_tendencial', 'lvn_sin_campana'];
    highlightedZones = ['Distribución estrecha y extendida verticalmente'];
    reasoning.push(
      'Tendencia direccional persistente con poca rotación lateral -> perfil alargado (Elongated), evitando forzar una campana D o una P-Shape inexistente.'
    );
    if (combinedContexts.includes('acceptance_at_highs')) {
      warnings.push('Tendencia persistente detectada: se prioriza perfil alargado frente a P-Shape artificial.');
    }
  }
  // 12. b-Shape (Lower acceptance / Long Liquidation)
  else if (
    combinedContexts.includes('acceptance_at_lows') ||
    combinedContexts.includes('long_liquidation') ||
    combinedContexts.includes('bearish_expansion') ||
    hasLowercaseB
  ) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'b';
    renderer = 'renderVolumeProfile';
    presetId = 'b_shape_lower';
    features = ['candlesticks', 'b_shape_profile', 'lower_poc', 'lower_value_area', 'upper_low_volume_tail'];
    annotations = ['cola_superior_liquidacion', 'aceptacion_inferior'];
    highlightedZones = ['Value Area inferior', 'Cola superior de bajo volumen'];
    reasoning.push(
      'Expansión bajista / liquidación de largos con consolidación posterior abajo -> perfil b-Shape con POC en la zona inferior.'
    );
    warnings.push('Nota pedagógica: una b-Shape no implica automáticamente continuación bajista; validar respuesta en mínimos.');
  }
  // 13. P-Shape (Upper acceptance / Short Covering)
  else if (
    combinedContexts.includes('acceptance_at_highs') ||
    combinedContexts.includes('short_covering') ||
    combinedContexts.includes('bullish_expansion')
  ) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'P';
    renderer = 'renderVolumeProfile';
    presetId = 'p_shape_upper';
    features = ['candlesticks', 'p_shape_profile', 'upper_poc', 'upper_value_area', 'lower_low_volume_tail'];
    annotations = ['cola_inferior_impulso', 'aceptacion_superior'];
    highlightedZones = ['Value Area superior', 'Cola inferior de bajo volumen'];
    reasoning.push(
      'Movimiento alcista / short covering seguido de aceptación en niveles superiores -> perfil P-Shape con POC arriba y cola delgada abajo.'
    );
    warnings.push('Nota pedagógica: una P-Shape no debe interpretarse automáticamente como continuación alcista.');
  }
  // 14. Candlestick + POC focus
  else if (
    scoreSignals(fields, ['velas', 'candlestick', 'ohlc', 'mechas', 'swing high', 'swing low']) >= 2.5 &&
    scoreSignals(fields, ['poc', 'point of control']) >= 1.5
  ) {
    chartType = 'candlestick_volume_profile';
    profileShape = 'D';
    renderer = 'renderVolumeProfile';
    presetId = 'candlestick_poc';
    features = ['candlesticks', 'ohlc_swings', 'volume_profile', 'poc_magnet', 'support_resistance'];
    annotations = ['poc_eje_gravedad', 'swing_high_low'];
    highlightedZones = ['Nivel POC y extremos de rango'];
    reasoning.push(
      'Vincula la lectura de velas OHLC y swings con el POC como nivel de atracción y referencia.'
    );
  }
  // 15. Balanced Market (D-Shape)
  else {
    chartType = 'candlestick_volume_profile';
    profileShape = 'D';
    renderer = 'renderVolumeProfile';
    presetId = 'd_shape_balance';
    primaryContext = combinedContexts.includes('equilibrium_rotation') ? 'equilibrium_rotation' : 'balance';
    features = ['candlesticks', 'd_shape_profile', 'central_poc', 'vah', 'val', 'value_area'];
    annotations = ['rotation_inside_value', 'responsive_vah_val'];
    highlightedZones = ['Value Area (70%) centrada'];
    reasoning.push(
      'Contexto de equilibrio y rotación bidireccional -> Candlestick lateral + Volume Profile D-Shape simétrico con POC central y VAH/VAL.'
    );
  }

  return {
    chart_type: chartType,
    market_context: primaryContext,
    combined_contexts: combinedContexts,
    profile_shape: profileShape,
    data_source: 'synthetic',
    features,
    annotations,
    highlighted_zones: highlightedZones,
    confidence: topScore >= 4.0 || maxEngineScore >= 4.0 ? 'alta' : 'media',
    pedagogical_focus: input.pedagogicalGoal || input.primaryConcept,
    reasoning,
    warnings,
    recommended_renderer: renderer,
    preset_id: presetId,
  };
}

export const DSTRADEVisualDirector = {
  analyzeSlide,
};
