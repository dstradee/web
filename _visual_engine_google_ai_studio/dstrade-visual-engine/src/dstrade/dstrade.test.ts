import test from 'node:test';
import assert from 'node:assert/strict';

import {
  GALLERY_EXAMPLES,
  analyzeSlide,
  calculateCvdSeries,
  calculateVolumeProfileMetrics,
  computeFootprintCandle,
  renderDelta,
  renderExample,
  runVisualDirectorPipeline,
  validateChartPayload,
  validateDOM,
  validateDeltaCVD,
  validateFootprint,
  validateOHLC,
  validateVolumeProfile,
} from './index';

test('Volume Profile calculator computes exact POC and 70% Value Area', () => {
  const levels = [
    { price: 100, volume: 100 },
    { price: 101, volume: 300 },
    { price: 102, volume: 800 },
    { price: 103, volume: 1200 },
    { price: 104, volume: 750 },
    { price: 105, volume: 250 },
    { price: 106, volume: 100 },
  ];
  const metrics = calculateVolumeProfileMetrics(levels, 0.7);
  assert.equal(metrics.pocPrice, 103);
  assert.equal(metrics.pocVolume, 1200);
  assert.ok(metrics.vahPrice >= metrics.pocPrice);
  assert.ok(metrics.valPrice <= metrics.pocPrice);
  assert.ok(metrics.valueAreaPctActual >= 0.7);
  assert.equal(metrics.shapeDetected, 'D');
});

test('Footprint calculator respects configurable imbalance ratio & stacked minimum', () => {
  const raw = {
    index: 0,
    time: '10:00',
    open: 5400,
    high: 5401.25,
    low: 5400,
    close: 5401.25,
    levels: [
      { price: 5400.0, bid: 50, ask: 40 },
      { price: 5400.25, bid: 50, ask: 180 }, // 180 / 50 = 3.6x
      { price: 5400.5, bid: 55, ask: 200 }, // 200 / 50 = 4.0x
      { price: 5400.75, bid: 60, ask: 210 }, // 210 / 55 = 3.81x
      { price: 5401.0, bid: 80, ask: 120 },
    ],
  };

  const strict = computeFootprintCandle(raw, {
    imbalanceRatio: 3.5,
    minVolume: 100,
    stackedMinLevels: 3,
    showDeltaPerLevel: true,
    showVolumeTotals: true,
  });
  assert.equal(strict.stackedZones?.length, 1);
  assert.equal(strict.stackedZones?.[0].levelCount, 3);
  assert.equal(strict.totalDelta, strict.levels.reduce((a, b) => a + b.delta, 0));

  const ultraStrict = computeFootprintCandle(raw, {
    imbalanceRatio: 4.5,
    minVolume: 100,
    stackedMinLevels: 3,
    showDeltaPerLevel: true,
    showVolumeTotals: true,
  });
  assert.equal(ultraStrict.stackedZones?.length, 0);
});

test('Validators catch mathematical errors in OHLC, VP, Footprint, CVD, and DOM', () => {
  const badOhlc = validateOHLC([
    { index: 0, time: '09:30', open: 100, high: 99, low: 98, close: 101, volume: 100 },
  ]);
  assert.equal(badOhlc.valid, false);

  const badVp = validateVolumeProfile([{ price: 100, volume: -50 }], 0.7);
  assert.equal(badVp.valid, false);

  const badFp = validateFootprint({
    title: 'Bad',
    symbol: 'ES',
    timeframe: '5m',
    dataSource: 'synthetic',
    tickSize: 0.25,
    config: { imbalanceRatio: 3, minVolume: 50, stackedMinLevels: 3, showDeltaPerLevel: true, showVolumeTotals: true },
    candles: [
      {
        index: 0,
        time: '10:00',
        open: 100,
        high: 100.25,
        low: 100,
        close: 100.25,
        totalVolume: 999, // wrong
        totalDelta: 999, // wrong
        pocPrice: 100,
        levels: [
          { price: 100, bid: 40, ask: 60, volume: 100, delta: 20 },
          { price: 100.25, bid: 20, ask: 50, volume: 70, delta: 30 },
        ],
      },
    ],
  });
  assert.equal(badFp.valid, false);

  const badCvd = validateDeltaCVD({
    title: 'Bad CVD',
    symbol: 'ES',
    timeframe: '5m',
    dataSource: 'synthetic',
    initialCvd: 0,
    series: [
      { index: 0, time: '10:00', delta: 100, cvd: 500, priceHigh: 101, priceLow: 99, priceClose: 100 },
    ],
  });
  assert.equal(badCvd.valid, false);

  const badDom = validateDOM({
    title: 'Bad DOM',
    symbol: 'ES',
    snapshotTime: '10:00',
    dataSource: 'synthetic',
    lastPrice: 100,
    bestBid: 100.25,
    bestAsk: 100.0, // inverted spread
    tickSize: 0.25,
    levels: [],
  });
  assert.equal(badDom.valid, false);
});

test('DSTRADE Visual Director handles all key scenarios, combined states, and neutral fallback', () => {
  // Case 1: Balanced market -> D-Shape
  const c1 = analyzeSlide({
    title: 'Mercado en Balance',
    subtitle: 'Rotación entre VAH y VAL',
    explanation: 'El mercado está en equilibrio con rotación bidireccional simétrica.',
    teleprompterScript: 'Los compradores y vendedores aceptan este rango lateral.',
    primaryConcept: 'Balance y Rotación',
    secondaryConcepts: ['POC', 'Value Area'],
    pedagogicalGoal: 'Reconocer equilibrio lateral',
  });
  assert.equal(c1.profile_shape, 'D');
  assert.equal(c1.recommended_renderer, 'renderVolumeProfile');

  // Case 3: Persistent trend -> Elongated (NOT P-Shape even if P-Shape is negated in text!)
  const c3 = analyzeSlide({
    title: 'Tendencia Alcista Persistente',
    subtitle: 'Sin rotación lateral',
    explanation: 'En una tendencia alcista persistente con poca rotación no fuerces una P-Shape artificial.',
    teleprompterScript: 'Vemos máximos y mínimos crecientes de principio a fin.',
    primaryConcept: 'Tendencia Alcista',
    secondaryConcepts: ['Elongated Profile'],
    pedagogicalGoal: 'Mostrar perfil alargado en tendencia sostenida',
  });
  assert.equal(c3.profile_shape, 'elongated');
  assert.equal(c3.market_context, 'bullish_trend');

  // Case 7: Stacked Imbalance -> Footprint
  const c7 = analyzeSlide({
    title: 'Desequilibrio Consecutivo',
    subtitle: 'Lectura Bid x Ask',
    explanation: 'Buscamos tres niveles seguidos con stacked imbalance en la vela.',
    teleprompterScript: 'Mira la diagonal del Footprint.',
    primaryConcept: 'Stacked Imbalance',
    secondaryConcepts: ['Footprint'],
    pedagogicalGoal: 'Detectar agresividad institucional',
  });
  assert.equal(c7.chart_type, 'footprint');
  assert.equal(c7.recommended_renderer, 'renderFootprint');

  // Case 9: CVD Divergence
  const c9 = analyzeSlide({
    title: 'Divergencia en CVD',
    subtitle: 'No confirmación en máximos',
    explanation: 'El precio marca Higher High mientras el Cumulative Volume Delta cae.',
    teleprompterScript: 'Compara precio y CVD.',
    primaryConcept: 'Divergencia CVD',
    secondaryConcepts: ['Non-Confirmation'],
    pedagogicalGoal: 'Detectar falta de confirmación',
  });
  assert.equal(c9.recommended_renderer, 'renderCVD');

  // Combined context: bullish_expansion + pullback + footprint confirmation -> combined_chart
  const combined = analyzeSlide({
    title: 'Pullback al POC con Confirmación Footprint y CVD',
    subtitle: 'Lectura multi-capa',
    explanation: 'Tras la expansión alcista esperamos el pullback al POC y confirmamos en Footprint y CVD.',
    teleprompterScript: 'Unimos perfil, pullback al POC, footprint y CVD de forma simultánea.',
    primaryConcept: 'Análisis Combinado Order Flow',
    secondaryConcepts: ['Pullback al POC', 'Footprint', 'CVD'],
    pedagogicalGoal: 'Integrar macro y microestructura',
  });
  assert.equal(combined.chart_type, 'combined_chart');
  assert.ok(combined.combined_contexts.length >= 1);

  // Neutral fallback when input lacks directional or structural context
  const neutral = analyzeSlide({
    title: 'Bienvenida al Módulo',
    subtitle: 'Introducción general',
    explanation: 'Hoy veremos conceptos básicos de cómo funciona una gráfica.',
    teleprompterScript: 'Hola a todos, bienvenidos a esta clase introductoria.',
    primaryConcept: 'Introducción',
    secondaryConcepts: [],
    pedagogicalGoal: 'Presentar la lección',
  });
  assert.equal(neutral.market_context, 'neutral_mixed');
  assert.equal(neutral.confidence, 'baja_neutral');
  assert.equal(neutral.profile_shape, null);
});

test('All 18 gallery examples pass 100% of validators and render valid 1920x1080 SVG', () => {
  assert.ok(GALLERY_EXAMPLES.length >= 15);
  for (const ex of GALLERY_EXAMPLES) {
    const validation = validateChartPayload(ex.payloadType, ex.data);
    assert.equal(
      validation.valid,
      true,
      `Validation failed for ${ex.id}: ${validation.issues.map((i) => i.message).join('; ')}`
    );

    const rendered = renderExample(ex);
    assert.equal(rendered.width, 1920);
    assert.equal(rendered.height, 1080);
    assert.ok(rendered.svgString.startsWith('<svg '));
    assert.ok(rendered.svgString.includes('viewBox="0 0 1920 1080"'));
    assert.ok(rendered.svgString.includes('EJEMPLO DIDÁCTICO · DATOS SIMULADOS'));

    // Also confirm Visual Director pipeline routes coherently to exact matching preset
    const pipeline = runVisualDirectorPipeline(ex.input);
    assert.equal(
      pipeline.spec.preset_id,
      ex.id,
      `Director routed ${ex.id} -> ${pipeline.spec.preset_id}`
    );
    assert.equal(pipeline.spec.recommended_renderer, ex.rendererName);
  }

  // Also test renderDelta standalone
  const cvdEx = GALLERY_EXAMPLES.find((g) => g.id === 'cvd_divergence')!;
  const deltaOut = renderDelta(cvdEx.data as any);
  assert.equal(deltaOut.rendererName, 'renderDelta');
  assert.ok(deltaOut.svgString.includes('DELTA POR VELA'));
});

test('CVD series identity holds across synthetic calculation', () => {
  const series = calculateCvdSeries(
    [
      { index: 0, time: '09:30', delta: 200, priceHigh: 102, priceLow: 100, priceClose: 101 },
      { index: 1, time: '09:45', delta: -50, priceHigh: 101, priceLow: 99, priceClose: 100 },
    ],
    100
  );
  assert.equal(series[0].cvd, 300);
  assert.equal(series[1].cvd, 250);
});
