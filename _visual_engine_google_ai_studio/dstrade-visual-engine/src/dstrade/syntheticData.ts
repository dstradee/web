/**
 * DSTRADE Visual Engine — Coherent Synthetic Market Data & 18-Preset Gallery
 * Every dataset is mathematically consistent (OHLC, Volume Profile, Footprint,
 * CVD, DOM) and explicitly tagged as «EJEMPLO DIDÁCTICO · DATOS SIMULADOS».
 */

import { calculateCvdSeries, computeFootprintCandle, roundPrice } from './calculators';
import type {
  AuctionStructureData,
  Candle,
  CandlestickChartData,
  CombinedChartData,
  CompositeProfileData,
  DOMData,
  DeltaCvdData,
  FootprintConfig,
  FootprintData,
  GalleryExample,
  VolumeLevel,
  VolumeProfileData,
} from './types';

function makeCandles(
  rows: Array<[string, number, number, number, number, number, number?, Candle['tag']?]>
): Candle[] {
  return rows.map(([time, open, high, low, close, volume, delta, tag], index) => ({
    index,
    time,
    open,
    high,
    low,
    close,
    volume,
    delta,
    tag,
  }));
}

/** Helper to generate realistic bell/skew/double volume distributions by price */
function buildProfileFromCurve(
  minPrice: number,
  maxPrice: number,
  step: number,
  weightFn: (price: number, ratio: number) => number,
  scale = 1000,
  developingFn?: (price: number) => boolean
): VolumeLevel[] {
  const levels: VolumeLevel[] = [];
  const count = Math.round((maxPrice - minPrice) / step) + 1;
  for (let i = 0; i < count; i++) {
    const price = roundPrice(minPrice + i * step, step);
    const ratio = count > 1 ? i / (count - 1) : 0.5;
    const raw = Math.max(40, Math.round(weightFn(price, ratio) * scale));
    const buyRatio = 0.45 + Math.sin(i * 1.1) * 0.08;
    const buyVolume = Math.round(raw * buyRatio);
    const sellVolume = raw - buyVolume;
    levels.push({
      price,
      volume: raw,
      buyVolume,
      sellVolume,
      developing: developingFn ? developingFn(price) : false,
    });
  }
  return levels;
}

const gauss = (x: number, mu: number, sigma: number) =>
  Math.exp(-0.5 * Math.pow((x - mu) / sigma, 2));

// ─── 1. D-Shape Balanceado ────────────────────────────────────────────────────
const dShapeCandles = makeCandles([
  ['09:30', 5421.0, 5424.5, 5419.5, 5423.5, 1850, 140],
  ['09:45', 5423.5, 5426.5, 5422.0, 5425.5, 1620, 190],
  ['10:00', 5425.5, 5426.0, 5421.0, 5422.0, 2140, -210],
  ['10:15', 5422.0, 5423.0, 5418.0, 5419.0, 1980, -240],
  ['10:30', 5419.0, 5420.0, 5417.5, 5419.5, 1740, 85],
  ['10:45', 5419.5, 5424.0, 5419.0, 5423.0, 2290, 260],
  ['11:00', 5423.0, 5425.5, 5421.5, 5424.5, 1890, 110],
  ['11:15', 5424.5, 5426.5, 5421.5, 5422.0, 2050, -135],
  ['11:30', 5422.0, 5423.5, 5418.5, 5419.5, 1810, -170],
  ['11:45', 5419.5, 5422.5, 5418.0, 5422.0, 2110, 195],
  ['12:00', 5422.0, 5424.5, 5420.5, 5423.0, 1950, 90],
  ['12:15', 5423.0, 5424.0, 5420.5, 5421.5, 1760, -60],
]);

const dShapeLevels = buildProfileFromCurve(
  5417.0,
  5427.0,
  0.5,
  (_p, r) => 0.14 + 0.96 * gauss(r, 0.5, 0.2),
  2400
);

const dShapeData: VolumeProfileData = {
  title: 'Volume Profile D-Shape · Mercado en Balance',
  subtitle: 'Distribución simétrica con rotación bidireccional entre VAH y VAL',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Sesión Balanceada',
  dataSource: 'synthetic',
  shape: 'D',
  valueAreaPct: 0.7,
  tickSize: 0.5,
  levels: dShapeLevels,
  candles: dShapeCandles,
  annotations: [
    {
      id: 'rot-zone',
      type: 'zone',
      label: 'Área de Rotación (70% VA)',
      sublabel: 'Aceptación justa entre compradores y vendedores',
      priceStart: 5419.5,
      priceEnd: 5424.5,
      tone: 'blue',
    },
    {
      id: 'rej-high',
      type: 'callout',
      label: 'Respuesta vendedora en VAH',
      priceStart: 5426.0,
      indexStart: 1,
      tone: 'bear',
    },
    {
      id: 'rej-low',
      type: 'callout',
      label: 'Respuesta compradora en VAL',
      priceStart: 5418.0,
      indexStart: 4,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'La forma de D indica consenso de valor: el precio rota alrededor del POC central y los extremos reciben respuesta contraria (Responsive Activity).',
};

// ─── 2. P-Shape con Aceptación Superior ───────────────────────────────────────
const pShapeCandles = makeCandles([
  ['09:30', 5408.0, 5411.5, 5407.5, 5411.0, 1320, 310],
  ['09:45', 5411.0, 5416.0, 5410.5, 5415.5, 1480, 420, 'BO'],
  ['10:00', 5415.5, 5421.5, 5415.0, 5421.0, 1690, 510],
  ['10:15', 5421.0, 5425.5, 5420.0, 5424.5, 2340, 340, 'HH'],
  ['10:30', 5424.5, 5426.5, 5422.5, 5423.5, 2510, -110],
  ['10:45', 5423.5, 5426.0, 5421.5, 5425.0, 2280, 140],
  ['11:00', 5425.0, 5427.0, 5423.0, 5424.0, 2640, -75],
  ['11:15', 5424.0, 5426.5, 5422.0, 5425.5, 2410, 165],
  ['11:30', 5425.5, 5426.5, 5422.5, 5423.5, 2190, -90],
  ['11:45', 5423.5, 5426.0, 5422.0, 5424.5, 2320, 95],
]);

const pShapeLevels = buildProfileFromCurve(
  5407.0,
  5427.0,
  1.0,
  (_p, r) => (r < 0.55 ? 0.16 + 0.18 * gauss(r, 0.35, 0.18) : 0.25 + 0.95 * gauss(r, 0.82, 0.12)),
  2600
);

const pShapeData: VolumeProfileData = {
  title: 'Volume Profile P-Shape · Aceptación Superior',
  subtitle: 'Impulso alcista / Short Covering con reubicación de valor en la zona alta',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Estructura P',
  dataSource: 'synthetic',
  shape: 'P',
  valueAreaPct: 0.7,
  tickSize: 1.0,
  levels: pShapeLevels,
  candles: pShapeCandles,
  annotations: [
    {
      id: 'tail-low',
      type: 'zone',
      label: 'Cola inferior de bajo volumen',
      sublabel: 'Desplazamiento rápido con escasa negociación',
      priceStart: 5408.0,
      priceEnd: 5417.0,
      tone: 'orange',
    },
    {
      id: 'upper-acc',
      type: 'callout',
      label: 'Nueva aceptación superior (POC arriba)',
      priceStart: 5425.0,
      indexStart: 6,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'El volumen se concentra arriba tras un rally inicial. Puede representar re-acumulación alcista o cierre forzado de cortos (Short Covering).',
  biasWarning:
    'Precaución didáctica: una P-Shape NO garantiza continuación alcista automática; requiere validar si hay absorción o falta de nuevos compradores arriba.',
};

// ─── 3. b-Shape con Aceptación Inferior ───────────────────────────────────────
const bLowerCandles = makeCandles([
  ['09:30', 5434.0, 5435.0, 5430.0, 5430.5, 1290, -340],
  ['09:45', 5430.5, 5431.0, 5424.5, 5425.0, 1510, -480, 'BO'],
  ['10:00', 5425.0, 5425.5, 5419.5, 5420.0, 1740, -520],
  ['10:15', 5420.0, 5421.0, 5416.0, 5417.5, 2410, -210, 'LL'],
  ['10:30', 5417.5, 5419.5, 5415.0, 5418.5, 2590, 95],
  ['10:45', 5418.5, 5420.0, 5416.0, 5416.5, 2360, -140],
  ['11:00', 5416.5, 5419.0, 5415.0, 5417.5, 2710, 60],
  ['11:15', 5417.5, 5419.5, 5415.5, 5416.5, 2450, -110],
  ['11:30', 5416.5, 5419.0, 5415.5, 5418.0, 2240, 80],
  ['11:45', 5418.0, 5419.5, 5416.0, 5417.0, 2380, -70],
]);

const bLowerLevels = buildProfileFromCurve(
  5415.0,
  5435.0,
  1.0,
  (_p, r) => (r > 0.45 ? 0.16 + 0.16 * gauss(r, 0.68, 0.18) : 0.25 + 0.96 * gauss(r, 0.14, 0.12)),
  2650
);

const bLowerData: VolumeProfileData = {
  title: 'Volume Profile b-Shape · Aceptación Inferior',
  subtitle: 'Liquidación bajista seguida de equilibrio y aceptación en precios bajos',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Estructura b',
  dataSource: 'synthetic',
  shape: 'b',
  valueAreaPct: 0.7,
  tickSize: 1.0,
  levels: bLowerLevels,
  candles: bLowerCandles,
  annotations: [
    {
      id: 'tail-high',
      type: 'zone',
      label: 'Cola superior de rechazo / liquidación',
      sublabel: 'Long Liquidation sin aceptación arriba',
      priceStart: 5424.0,
      priceEnd: 5434.0,
      tone: 'orange',
    },
    {
      id: 'lower-acc',
      type: 'callout',
      label: 'Aceptación inferior (POC abajo)',
      priceStart: 5417.0,
      indexStart: 6,
      tone: 'bear',
    },
  ],
  pedagogicalNote:
    'Muestra caída rápida por liquidación de largos o iniciativa vendedora y posterior consolidación de valor abajo.',
  biasWarning:
    'Precaución didáctica: una b-Shape NO debe leerse automáticamente como continuación bajista; puede señalar agotamiento vendedor.',
};

// ─── 4. B-Shape Doble Distribución ────────────────────────────────────────────
const doubleDistCandles = makeCandles([
  ['09:30', 5413.0, 5416.0, 5412.0, 5415.0, 2100, 120],
  ['09:45', 5415.0, 5416.5, 5412.5, 5413.5, 2450, -90],
  ['10:00', 5413.5, 5415.5, 5411.5, 5414.5, 2610, 80],
  ['10:15', 5414.5, 5416.0, 5413.0, 5415.5, 2240, 150],
  ['10:30', 5415.5, 5421.5, 5415.0, 5421.0, 1380, 440, 'BO'],
  ['10:45', 5421.0, 5426.5, 5420.5, 5426.0, 1460, 410],
  ['11:00', 5426.0, 5429.5, 5425.0, 5428.5, 2490, 180, 'HH'],
  ['11:15', 5428.5, 5430.0, 5426.0, 5427.0, 2720, -120],
  ['11:30', 5427.0, 5429.5, 5425.5, 5428.5, 2580, 110],
  ['11:45', 5428.5, 5430.5, 5426.5, 5428.0, 2440, -45],
]);

const doubleDistLevels = buildProfileFromCurve(
  5411.0,
  5431.0,
  1.0,
  (_p, r) => 0.14 + 0.92 * gauss(r, 0.18, 0.09) + 0.96 * gauss(r, 0.84, 0.09),
  2600
);

const doubleDistData: VolumeProfileData = {
  title: 'Volume Profile B-Shape · Doble Distribución',
  subtitle: 'Dos zonas de aceptación diferenciadas separadas por un LVN de transición',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Doble Equilibrio',
  dataSource: 'synthetic',
  shape: 'B',
  valueAreaPct: 0.7,
  tickSize: 1.0,
  levels: doubleDistLevels,
  candles: doubleDistCandles,
  annotations: [
    {
      id: 'hvn1',
      type: 'zone',
      label: '1ª Área de Aceptación (HVN Inferior)',
      priceStart: 5412.5,
      priceEnd: 5416.0,
      tone: 'blue',
    },
    {
      id: 'lvn-mid',
      type: 'horizontal_line',
      label: 'LVN Separador (Transición Rápida)',
      priceStart: 5421.0,
      tone: 'orange',
      dashed: true,
    },
    {
      id: 'hvn2',
      type: 'zone',
      label: '2ª Área de Aceptación (HVN Superior)',
      priceStart: 5426.0,
      priceEnd: 5429.5,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'El mercado rompe el primer equilibrio, cruza con rapidez el nodo de bajo volumen (LVN) y construye un segundo consenso de valor arriba.',
};

// ─── 5. Perfil Alargado de Tendencia (Elongated) ─────────────────────────────
const elongatedCandles = makeCandles([
  ['09:30', 5402.0, 5406.5, 5401.5, 5406.0, 1450, 380],
  ['09:45', 5406.0, 5411.0, 5405.5, 5410.5, 1620, 420, 'HH'],
  ['10:00', 5410.5, 5412.5, 5408.5, 5411.5, 1380, 140, 'HL'],
  ['10:15', 5411.5, 5417.5, 5411.0, 5417.0, 1790, 510, 'HH'],
  ['10:30', 5417.0, 5422.5, 5416.5, 5421.5, 1710, 460],
  ['10:45', 5421.5, 5424.0, 5419.5, 5423.0, 1490, 190, 'HL'],
  ['11:00', 5423.0, 5429.5, 5422.5, 5428.5, 1840, 530, 'HH'],
  ['11:15', 5428.5, 5434.5, 5428.0, 5434.0, 1910, 590],
  ['11:30', 5434.0, 5436.0, 5431.5, 5435.0, 1520, 210, 'HL'],
  ['11:45', 5435.0, 5441.5, 5434.5, 5440.5, 1960, 620, 'HH'],
]);

const elongatedLevels = buildProfileFromCurve(
  5402.0,
  5441.0,
  1.5,
  (_p, r) => {
    // Narrow elongated profile with modest pauses (no artificial single bell)
    const base = 0.42 + 0.14 * Math.sin(r * Math.PI * 5);
    const lvnDip = Math.abs(r - 0.35) < 0.06 || Math.abs(r - 0.68) < 0.06 ? -0.18 : 0;
    return Math.max(0.18, base + lvnDip);
  },
  1650
);

const elongatedData: VolumeProfileData = {
  title: 'Elongated / Trend Profile · Tendencia Persistente',
  subtitle: 'Expansión direccional continua con escasa rotación y múltiples LVNs',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Mercado Tendencial',
  dataSource: 'synthetic',
  shape: 'elongated',
  valueAreaPct: 0.7,
  tickSize: 1.5,
  levels: elongatedLevels,
  candles: elongatedCandles,
  annotations: [
    {
      id: 'trend-axis',
      type: 'trend_line',
      label: 'Estructura HH / HL sin rotación prolongada',
      priceStart: 5402.0,
      priceEnd: 5435.0,
      indexStart: 0,
      indexEnd: 9,
      tone: 'bull',
    },
    {
      id: 'lvn-trend',
      type: 'callout',
      label: 'LVN de aceleración tendencial',
      priceStart: 5429.0,
      indexStart: 7,
      tone: 'orange',
    },
  ],
  pedagogicalNote:
    'En tendencias persistentes el volumen se reparte de forma estrecha y vertical. Nunca debe forzarse una campana D ni una P-Shape artificial.',
};

// ─── 6. Composite Profile (Multi-Sesión + Value Migration) ────────────────────
const compositeData: CompositeProfileData = {
  title: 'Composite Volume Profile · Value Migration',
  subtitle: 'Comparativa multi-sesión con migración alcista del Value Area y Composite POC',
  symbol: 'ES · Futuros S&P 500',
  dataSource: 'synthetic',
  valueAreaPct: 0.7,
  tickSize: 1.0,
  migrationLabel: 'Value Migration Alcista (+14.0 pts en 3 sesiones)',
  migrationDirection: 'up',
  sessions: [
    {
      id: 's1',
      label: 'Sesión D-2',
      dateLabel: 'Lun 08',
      shape: 'D',
      levels: buildProfileFromCurve(5402, 5434, 1.0, (p) => 0.08 + 0.9 * gauss(p, 5410, 3.2), 1800),
    },
    {
      id: 's2',
      label: 'Sesión D-1',
      dateLabel: 'Mar 09',
      shape: 'P',
      levels: buildProfileFromCurve(5402, 5434, 1.0, (p) => 0.08 + 0.92 * gauss(p, 5418, 3.0), 2100),
    },
    {
      id: 's3',
      label: 'Sesión Hoy',
      dateLabel: 'Mié 10',
      shape: 'D',
      levels: buildProfileFromCurve(5402, 5434, 1.0, (p) => 0.08 + 0.95 * gauss(p, 5425, 3.1), 2350),
    },
  ],
  pedagogicalNote:
    'Cada sesión traslada su VAH, POC y VAL progresivamente hacia arriba. El perfil compuesto a la derecha revela los HVNs estructurales globales.',
};

// ─── 7. Developing / Transitional Profile ─────────────────────────────────────
const developingCandles = makeCandles([
  ['09:30', 5415.0, 5418.0, 5414.0, 5417.0, 1850, 120],
  ['09:45', 5417.0, 5421.0, 5416.5, 5420.5, 1980, 290],
  ['10:00', 5420.5, 5424.5, 5420.0, 5424.0, 1640, 410, 'BO'],
  ['10:15', 5424.0, 5429.0, 5423.5, 5428.0, 2110, 380],
  ['10:30', 5428.0, 5431.0, 5426.5, 5429.5, 2450, 190],
  ['10:45', 5429.5, 5431.5, 5427.5, 5428.5, 2390, -80],
  ['11:00', 5428.5, 5430.5, 5427.0, 5430.0, 2260, 140],
]);

const priorCompletedLevels = buildProfileFromCurve(
  5410.0,
  5432.0,
  1.0,
  (p) => (p <= 5422 ? 0.15 + 0.92 * gauss(p, 5416, 2.5) : 0.04),
  2200
);

const developingCurrentLevels = buildProfileFromCurve(
  5410.0,
  5432.0,
  1.0,
  (p) => (p >= 5424 ? 0.2 + 0.85 * gauss(p, 5429, 2.1) : 0.18 * gauss(p, 5418, 2.2)),
  2050,
  (p) => p >= 5424
);

const developingData: VolumeProfileData = {
  title: 'Transitional / Developing Profile · En Formación',
  subtitle: 'Distribución previa completa vs nuevo nodo de aceptación en desarrollo',
  symbol: 'ES · Futuros S&P 500',
  timeframe: 'Intradía en curso · 11:00 EST',
  dataSource: 'synthetic',
  shape: 'developing',
  isDeveloping: true,
  valueAreaPct: 0.7,
  tickSize: 1.0,
  levels: developingCurrentLevels,
  priorLevels: priorCompletedLevels,
  priorLabel: 'Distribución previa cerrada (POC 5416)',
  currentLabel: 'Perfil en desarrollo (dPOC 5429)',
  candles: developingCandles,
  annotations: [
    {
      id: 'bo-va',
      type: 'horizontal_line',
      label: 'Ruptura de VAH previo (5420.00)',
      priceStart: 5420.0,
      tone: 'orange',
      dashed: true,
    },
    {
      id: 'dpoc-new',
      type: 'callout',
      label: 'dPOC dinámico migrando arriba',
      priceStart: 5429.0,
      indexStart: 5,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'Un perfil en desarrollo mantiene un dPOC y una Value Area dinámicos: el volumen actual está reubicándose por encima de la distribución previa.',
};

// ─── 8. Candlestick con POC y Niveles de Referencia ───────────────────────────
const candlePocCandles = makeCandles([
  ['09:30', 5414.0, 5417.0, 5413.0, 5416.5, 1900, 210],
  ['09:45', 5416.5, 5421.0, 5416.0, 5420.0, 2200, 310],
  ['10:00', 5420.0, 5423.5, 5419.5, 5422.5, 2400, 180, 'SWING_H'],
  ['10:15', 5422.5, 5423.0, 5418.0, 5419.0, 2050, -240],
  ['10:30', 5419.0, 5420.5, 5416.5, 5417.5, 2120, -160, 'SWING_L'],
  ['10:45', 5417.5, 5421.5, 5417.0, 5421.0, 2310, 270],
  ['11:00', 5421.0, 5424.5, 5420.5, 5424.0, 2480, 340, 'HH'],
  ['11:15', 5424.0, 5425.0, 5421.5, 5422.5, 2140, -95],
  ['11:30', 5422.5, 5424.0, 5419.5, 5420.5, 2290, -140],
  ['11:45', 5420.5, 5423.5, 5419.5, 5423.0, 2360, 220],
]);

const candlePocLevels = buildProfileFromCurve(
  5413.0,
  5425.0,
  0.5,
  (p) => 0.18 + 0.94 * gauss(p, 5420.5, 2.2),
  2500
);

const candlePocData: VolumeProfileData = {
  title: 'Candlestick + POC · Imanes de Liquidez y Consenso',
  subtitle: 'Lectura conjunta de acción del precio OHLC y el Point of Control de volumen',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · OHLC + VP',
  dataSource: 'synthetic',
  shape: 'D',
  valueAreaPct: 0.7,
  tickSize: 0.5,
  levels: candlePocLevels,
  candles: candlePocCandles,
  annotations: [
    {
      id: 'poc-magnet',
      type: 'horizontal_line',
      label: 'POC Estructural (5420.50) · Eje de Gravedad',
      priceStart: 5420.5,
      tone: 'orange',
    },
    {
      id: 'res-lvl',
      type: 'horizontal_line',
      label: 'Resistencia / VAH Test',
      priceStart: 5424.5,
      tone: 'bear',
      dashed: true,
    },
  ],
  pedagogicalNote:
    'El POC marca el precio con mayor volumen negociado. Las velas muestran cómo el precio tiende a orbitar y testear este eje de equilibrio.',
};

// ─── 9. Pullback al POC ───────────────────────────────────────────────────────
const pullbackCandles = makeCandles([
  ['09:30', 5414.0, 5417.0, 5413.5, 5416.5, 2200, 150],
  ['09:45', 5416.5, 5418.0, 5415.0, 5417.5, 2540, 190],
  ['10:00', 5417.5, 5419.5, 5416.5, 5418.0, 2780, 120],
  ['10:15', 5418.0, 5424.5, 5417.5, 5424.0, 2150, 520, 'BO'],
  ['10:30', 5424.0, 5429.5, 5423.5, 5428.5, 1940, 410, 'HH'],
  ['10:45', 5428.5, 5429.5, 5424.0, 5424.5, 1420, -180],
  ['11:00', 5424.5, 5425.0, 5419.5, 5420.5, 1360, -150],
  ['11:15', 5420.5, 5422.5, 5417.25, 5422.0, 2490, 390, 'PB'],
  ['11:30', 5422.0, 5427.5, 5421.5, 5427.0, 2120, 460, 'HL'],
  ['11:45', 5427.0, 5432.0, 5426.5, 5431.5, 2340, 540, 'HH'],
]);

const pullbackLevels = buildProfileFromCurve(
  5413.5,
  5432.0,
  0.5,
  (p) => 0.14 + 0.95 * gauss(p, 5417.5, 1.8) + 0.45 * gauss(p, 5427.5, 2.0),
  2600
);

const pullbackData: VolumeProfileData = {
  title: 'Pullback al POC · Testeo y Reacción Compradora',
  subtitle: 'Retroceso de bajo volumen hacia el POC previo con rechazo en mecha inferior',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Setup Pullback',
  dataSource: 'synthetic',
  shape: 'B',
  valueAreaPct: 0.7,
  tickSize: 0.5,
  levels: pullbackLevels,
  candles: pullbackCandles,
  annotations: [
    {
      id: 'poc-line',
      type: 'horizontal_line',
      label: 'POC Base (5417.50) · Zona de Reentrada',
      priceStart: 5417.5,
      tone: 'orange',
    },
    {
      id: 'pb-reaction',
      type: 'callout',
      label: 'Reacción + mecha rechazo en POC',
      priceStart: 5417.25,
      indexStart: 7,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'Tras el breakout, el retroceso pierde volumen vendedor hasta tocar el POC anterior (5417.50), donde reaparece demanda agresiva y deja mecha de rechazo.',
};

// ─── 10. Footprint con Stacked Imbalance ──────────────────────────────────────
const defaultFpConfig: FootprintConfig = {
  imbalanceRatio: 3.0,
  minVolume: 90,
  stackedMinLevels: 3,
  showDeltaPerLevel: true,
  showVolumeTotals: true,
};

const stackedFootprintRaw = [
  {
    index: 0,
    time: '15:00',
    open: 5420.0,
    high: 5421.25,
    low: 5419.5,
    close: 5420.75,
    levels: [
      { price: 5419.5, bid: 85, ask: 42 },
      { price: 5419.75, bid: 112, ask: 96 },
      { price: 5420.0, bid: 164, ask: 185 },
      { price: 5420.25, bid: 190, ask: 215 },
      { price: 5420.5, bid: 142, ask: 168 },
      { price: 5420.75, bid: 94, ask: 120 },
      { price: 5421.0, bid: 78, ask: 92 },
      { price: 5421.25, bid: 54, ask: 38 },
    ],
  },
  {
    index: 1,
    time: '15:05',
    open: 5420.75,
    high: 5421.75,
    low: 5420.25,
    close: 5421.25,
    levels: [
      { price: 5420.25, bid: 95, ask: 64 },
      { price: 5420.5, bid: 132, ask: 148 },
      { price: 5420.75, bid: 188, ask: 204 },
      { price: 5421.0, bid: 210, ask: 235 },
      { price: 5421.25, bid: 145, ask: 190 },
      { price: 5421.5, bid: 110, ask: 98 },
      { price: 5421.75, bid: 68, ask: 55 },
    ],
  },
  {
    index: 2,
    time: '15:10',
    open: 5421.25,
    high: 5423.5,
    low: 5421.0,
    close: 5423.25,
    note: 'Ruptura con Stacked Buy Imbalance',
    levels: [
      { price: 5421.0, bid: 88, ask: 62 },
      { price: 5421.25, bid: 64, ask: 110 },
      { price: 5421.5, bid: 72, ask: 245 }, // 245 / 64 = 3.83x
      { price: 5421.75, bid: 68, ask: 288 }, // 288 / 72 = 4.00x
      { price: 5422.0, bid: 75, ask: 312 }, // 312 / 68 = 4.59x
      { price: 5422.25, bid: 82, ask: 294 }, // 294 / 75 = 3.92x
      { price: 5422.5, bid: 140, ask: 220 },
      { price: 5422.75, bid: 165, ask: 198 },
      { price: 5423.0, bid: 152, ask: 205 },
      { price: 5423.25, bid: 118, ask: 164 },
      { price: 5423.5, bid: 96, ask: 68 },
    ],
  },
  {
    index: 3,
    time: '15:15',
    open: 5423.25,
    high: 5424.25,
    low: 5422.5,
    close: 5424.0,
    levels: [
      { price: 5422.5, bid: 92, ask: 75 },
      { price: 5422.75, bid: 118, ask: 155 },
      { price: 5423.0, bid: 154, ask: 210 },
      { price: 5423.25, bid: 184, ask: 242 },
      { price: 5423.5, bid: 170, ask: 228 },
      { price: 5423.75, bid: 130, ask: 185 },
      { price: 5424.0, bid: 112, ask: 162 },
      { price: 5424.25, bid: 88, ask: 64 },
    ],
  },
];

const stackedFootprintData: FootprintData = {
  title: 'Footprint Bid × Ask · Stacked Imbalance Alcista',
  subtitle: 'Desequilibrio comprador consecutivo (Ask[i] ≥ 3.0 × Bid[i−1]) en vela de ruptura',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '5m · Footprint Diagonal',
  dataSource: 'synthetic',
  tickSize: 0.25,
  config: defaultFpConfig,
  candles: stackedFootprintRaw.map((c) => computeFootprintCandle(c, defaultFpConfig)),
  annotations: [
    {
      id: 'fp-stack',
      type: 'bracket',
      label: 'Stacked Buy Imbalance (4 niveles consecutivos)',
      priceStart: 5421.5,
      priceEnd: 5422.25,
      indexStart: 2,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'La agresividad compradora supera por ≥3x al Bid diagonal inferior en cuatro ticks consecutivos, validando desequilibrio institucional.',
};

// ─── 11. Absorption en Footprint ──────────────────────────────────────────────
const absorptionFpRaw = [
  {
    index: 0,
    time: '10:30',
    open: 5429.0,
    high: 5430.5,
    low: 5428.75,
    close: 5430.25,
    levels: [
      { price: 5428.75, bid: 75, ask: 48 },
      { price: 5429.0, bid: 110, ask: 145 },
      { price: 5429.25, bid: 135, ask: 198 },
      { price: 5429.5, bid: 160, ask: 224 },
      { price: 5429.75, bid: 140, ask: 188 },
      { price: 5430.0, bid: 120, ask: 172 },
      { price: 5430.25, bid: 95, ask: 140 },
      { price: 5430.5, bid: 82, ask: 64 },
    ],
  },
  {
    index: 1,
    time: '10:35',
    open: 5430.25,
    high: 5431.75,
    low: 5430.0,
    close: 5431.25,
    levels: [
      { price: 5430.0, bid: 88, ask: 72 },
      { price: 5430.25, bid: 122, ask: 175 },
      { price: 5430.5, bid: 148, ask: 230 },
      { price: 5430.75, bid: 165, ask: 260 },
      { price: 5431.0, bid: 184, ask: 295 },
      { price: 5431.25, bid: 210, ask: 340 },
      { price: 5431.5, bid: 240, ask: 390 },
      { price: 5431.75, bid: 195, ask: 280 },
    ],
  },
  {
    index: 2,
    time: '10:40',
    open: 5431.25,
    high: 5432.25,
    low: 5430.75,
    close: 5431.0,
    note: 'Absorción vendedora pasiva en máximos',
    levels: [
      { price: 5430.75, bid: 160, ask: 92 },
      { price: 5431.0, bid: 210, ask: 185 },
      { price: 5431.25, bid: 245, ask: 265 },
      { price: 5431.5, bid: 290, ask: 485, absorption: true },
      { price: 5431.75, bid: 310, ask: 615, absorption: true },
      { price: 5432.0, bid: 275, ask: 560, absorption: true },
      { price: 5432.25, bid: 180, ask: 145, exhaustion: true },
    ],
  },
  {
    index: 3,
    time: '10:45',
    open: 5431.0,
    high: 5431.25,
    low: 5428.75,
    close: 5429.0,
    note: 'Reversión tras absorción',
    levels: [
      { price: 5428.75, bid: 142, ask: 68 },
      { price: 5429.0, bid: 215, ask: 110 },
      { price: 5429.25, bid: 240, ask: 85 },
      { price: 5429.5, bid: 275, ask: 78 },
      { price: 5429.75, bid: 260, ask: 72 },
      { price: 5430.0, bid: 230, ask: 95 },
      { price: 5430.25, bid: 198, ask: 112 },
      { price: 5430.5, bid: 164, ask: 105 },
      { price: 5430.75, bid: 138, ask: 90 },
      { price: 5431.0, bid: 120, ask: 82 },
      { price: 5431.25, bid: 95, ask: 54 },
    ],
  },
];

const absorptionFootprintData: FootprintData = {
  title: 'Absorción en Footprint · Volumen Alto sin Desplazamiento',
  subtitle: 'Compras agresivas masivas absorbidas por órdenes límite Ask en 5431.50–5432.00',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '5m · Absorción Institucional',
  dataSource: 'synthetic',
  tickSize: 0.25,
  config: defaultFpConfig,
  candles: absorptionFpRaw.map((c) => computeFootprintCandle(c, defaultFpConfig)),
  annotations: [
    {
      id: 'abs-zone',
      type: 'zone',
      label: 'Zona de Absorción (1.660+ compras bloqueadas)',
      priceStart: 5431.5,
      priceEnd: 5432.0,
      indexStart: 2,
      tone: 'orange',
    },
  ],
  pedagogicalNote:
    'Pese a un Delta positivo muy fuerte arriba (Ask 485/615/560), el precio no logra cerrar sobre 5432.00 y revierte con Stacked Sell Imbalance en la vela siguiente.',
};

// ─── 12. CVD Divergente ───────────────────────────────────────────────────────
const cvdDivCandles = makeCandles([
  ['13:00', 5420.0, 5424.0, 5419.5, 5423.5, 1650, 380],
  ['13:15', 5423.5, 5428.5, 5423.0, 5428.0, 1890, 510],
  ['13:30', 5428.0, 5434.5, 5427.5, 5433.5, 2240, 640, 'HH'],
  ['13:45', 5433.5, 5434.0, 5429.5, 5430.5, 1720, -490],
  ['14:00', 5430.5, 5432.0, 5428.5, 5429.5, 1580, -340, 'HL'],
  ['14:15', 5429.5, 5435.0, 5429.0, 5434.0, 1790, 290],
  ['14:30', 5434.0, 5439.5, 5433.5, 5437.0, 1980, 190],
  ['14:45', 5437.0, 5441.5, 5436.0, 5437.5, 2340, -180, 'HH'],
  ['15:00', 5437.5, 5438.0, 5432.5, 5433.0, 2110, -560],
  ['15:15', 5433.0, 5433.5, 5427.0, 5428.0, 2290, -640],
]);

const cvdDivSeries = calculateCvdSeries(
  cvdDivCandles.map((c) => ({
    index: c.index,
    time: c.time,
    delta: c.delta ?? 0,
    priceHigh: c.high,
    priceLow: c.low,
    priceClose: c.close,
    swing: c.tag === 'HH' || c.tag === 'HL' ? c.tag : undefined,
  })),
  120
);

const cvdDivergenceData: DeltaCvdData = {
  title: 'Divergencia Bajista en CVD · Non-Confirmation',
  subtitle: 'Precio marca Higher High (5441.50) mientras el Cumulative Volume Delta cae (Lower High)',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Precio vs Delta & CVD',
  dataSource: 'synthetic',
  initialCvd: 120,
  candles: cvdDivCandles,
  series: cvdDivSeries,
  divergence: {
    type: 'bearish_divergence',
    startIndex: 2,
    endIndex: 7,
    label: 'Divergencia Bajista CVD (Agotamiento / Absorción)',
    explanation:
      'El segundo máximo de precio (+7.0 pts más alto) se produce con mucha menos iniciativa compradora acumulada: vendedores pasivos absorben el empuje.',
  },
  pedagogicalNote:
    'La no-confirmación del CVD advierte que la subida de 14:15–14:45 carece de respaldo agresivo neto y antecede la rotación bajista.',
};

// ─── 13. DOM con Concentración de Liquidez ────────────────────────────────────
const domData: DOMData = {
  title: 'DOM & Liquidez · Wall Pasivo, Pulling/Stacking y Tape',
  subtitle: 'Separación estricta entre liquidez pasiva en el libro y volumen ya ejecutado',
  symbol: 'ES · Profundidad de Mercado (10 niveles)',
  snapshotTime: '10:42:18 EST',
  dataSource: 'synthetic',
  lastPrice: 5425.0,
  bestBid: 5424.75,
  bestAsk: 5425.0,
  tickSize: 0.25,
  levels: [
    { price: 5427.5, bidSize: 0, askSize: 165, bidChange: 0, askChange: 15, executedBid: 0, executedAsk: 12 },
    { price: 5427.25, bidSize: 0, askSize: 192, bidChange: 0, askChange: 24, executedBid: 0, executedAsk: 28 },
    {
      price: 5427.0,
      bidSize: 0,
      askSize: 640,
      bidChange: 0,
      askChange: 210,
      executedBid: 0,
      executedAsk: 45,
      tag: 'wall_ask',
      note: 'Liquidity Wall + Stacking (+210)',
    },
    { price: 5426.75, bidSize: 0, askSize: 148, bidChange: 0, askChange: -12, executedBid: 0, executedAsk: 62 },
    { price: 5426.5, bidSize: 0, askSize: 124, bidChange: 0, askChange: 0, executedBid: 0, executedAsk: 94 },
    {
      price: 5426.25,
      bidSize: 0,
      askSize: 185,
      bidChange: 0,
      askChange: 45,
      executedBid: 18,
      executedAsk: 310,
      tag: 'absorption',
      note: 'Absorción parcial en Ask',
    },
    { price: 5426.0, bidSize: 0, askSize: 112, bidChange: 0, askChange: -35, executedBid: 42, executedAsk: 195 },
    { price: 5425.75, bidSize: 0, askSize: 96, bidChange: 0, askChange: -18, executedBid: 68, executedAsk: 154 },
    { price: 5425.5, bidSize: 0, askSize: 108, bidChange: 0, askChange: 10, executedBid: 115, executedAsk: 220 },
    { price: 5425.25, bidSize: 0, askSize: 84, bidChange: 0, askChange: -22, executedBid: 132, executedAsk: 265 },
    {
      price: 5425.0,
      bidSize: 0,
      askSize: 94,
      bidChange: 0,
      askChange: 12,
      executedBid: 210,
      executedAsk: 380,
      tag: 'poc',
      note: 'Último cruce (Best Ask)',
    },
    {
      price: 5424.75,
      bidSize: 142,
      askSize: 0,
      bidChange: 32,
      askChange: 0,
      executedBid: 245,
      executedAsk: 164,
      note: 'Best Bid',
    },
    { price: 5424.5, bidSize: 168, askSize: 0, bidChange: 18, askChange: 0, executedBid: 190, executedAsk: 110 },
    {
      price: 5424.25,
      bidSize: 72,
      askSize: 0,
      bidChange: -145,
      askChange: 0,
      executedBid: 124,
      executedAsk: 68,
      tag: 'pulling',
      note: 'Pulling Bid (−145 retirados)',
    },
    {
      price: 5424.0,
      bidSize: 385,
      askSize: 0,
      bidChange: 90,
      askChange: 0,
      executedBid: 98,
      executedAsk: 42,
      tag: 'wall_bid',
      note: 'Soporte pasivo Bid',
    },
    { price: 5423.75, bidSize: 154, askSize: 0, bidChange: 12, askChange: 0, executedBid: 54, executedAsk: 18 },
    { price: 5423.5, bidSize: 138, askSize: 0, bidChange: 0, askChange: 0, executedBid: 28, executedAsk: 10 },
  ],
  pedagogicalNote:
    'La columna izquierda/derecha muestra órdenes límite pasivas en reposo (cancelables, p. ej. Pulling −145). La columna central derecha muestra volumen ya ejecutado (irreversible).',
};

// ─── 14. Gráfico Combinado Completo ───────────────────────────────────────────
const combinedCandles = makeCandles([
  ['09:30', 5416.0, 5419.0, 5415.0, 5418.0, 1950, 140],
  ['09:45', 5418.0, 5420.5, 5416.5, 5417.5, 2140, -110],
  ['10:00', 5417.5, 5420.0, 5416.0, 5419.5, 2280, 190],
  ['10:15', 5419.5, 5424.5, 5419.0, 5424.0, 2410, 480, 'BO'],
  ['10:30', 5424.0, 5426.5, 5422.5, 5425.5, 2180, 260],
  ['10:45', 5425.5, 5427.0, 5422.0, 5422.5, 1840, -210],
  ['11:00', 5422.5, 5424.5, 5419.5, 5423.5, 2650, 420, 'PB'],
  ['11:15', 5423.5, 5428.5, 5423.0, 5428.0, 2320, 460, 'HH'],
  ['11:30', 5428.0, 5431.5, 5427.0, 5430.5, 2190, 340],
]);

const combinedProfile = buildProfileFromCurve(
  5415.0,
  5431.5,
  0.5,
  (p) => 0.16 + 0.9 * gauss(p, 5419.5, 2.1) + 0.55 * gauss(p, 5426.0, 2.0),
  2450
);

const combinedFpCandles = [
  computeFootprintCandle(
    {
      index: 5,
      time: '10:45',
      open: 5425.5,
      high: 5427.0,
      low: 5422.0,
      close: 5422.5,
      levels: [
        { price: 5422.0, bid: 120, ask: 88 },
        { price: 5422.5, bid: 185, ask: 96 },
        { price: 5423.0, bid: 210, ask: 112 },
        { price: 5423.5, bid: 195, ask: 140 },
        { price: 5424.0, bid: 170, ask: 145 },
        { price: 5424.5, bid: 140, ask: 132 },
        { price: 5425.0, bid: 115, ask: 124 },
        { price: 5425.5, bid: 98, ask: 110 },
        { price: 5426.0, bid: 84, ask: 92 },
        { price: 5426.5, bid: 72, ask: 64 },
        { price: 5427.0, bid: 65, ask: 48 },
      ],
    },
    defaultFpConfig
  ),
  computeFootprintCandle(
    {
      index: 6,
      time: '11:00',
      open: 5422.5,
      high: 5424.5,
      low: 5419.5,
      close: 5423.5,
      note: 'Reacción en POC con absorción y giro',
      levels: [
        { price: 5419.5, bid: 245, ask: 180, absorption: true },
        { price: 5420.0, bid: 210, ask: 240, absorption: true },
        { price: 5420.5, bid: 78, ask: 275 },
        { price: 5421.0, bid: 82, ask: 310 },
        { price: 5421.5, bid: 85, ask: 295 },
        { price: 5422.0, bid: 110, ask: 240 },
        { price: 5422.5, bid: 145, ask: 215 },
        { price: 5423.0, bid: 162, ask: 210 },
        { price: 5423.5, bid: 138, ask: 192 },
        { price: 5424.0, bid: 110, ask: 124 },
        { price: 5424.5, bid: 92, ask: 76 },
      ],
    },
    defaultFpConfig
  ),
];

const combinedData: CombinedChartData = {
  title: 'Vista Integrada Order Flow · Precio + VP + Footprint + CVD',
  subtitle: 'Sincronización completa: contexto estructural, microestructura de vela y flujo neto',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m + Zoom 5m',
  dataSource: 'synthetic',
  tickSize: 0.5,
  valueAreaPct: 0.7,
  candles: combinedCandles,
  profileLevels: combinedProfile,
  footprintCandles: combinedFpCandles,
  footprintConfig: defaultFpConfig,
  initialCvd: 80,
  cvdSeries: calculateCvdSeries(
    combinedCandles.map((c) => ({
      index: c.index,
      time: c.time,
      delta: c.delta ?? 0,
      priceHigh: c.high,
      priceLow: c.low,
      priceClose: c.close,
    })),
    80
  ),
  focusLabel: 'Vela clave 11:00 · Pullback al POC con Stacked Buy Imbalance',
  pedagogicalNote:
    'Combina la macroestructura (Balance → Breakout → Pullback al POC), la microestructura (absorción + stacked buy) y la confirmación de flujo (CVD ascendente).',
};

// ─── 15. Transición de Balance a Expansión ────────────────────────────────────
const balToExpCandles = makeCandles([
  ['09:30', 5418.0, 5420.5, 5416.5, 5419.5, 2040, 90],
  ['09:45', 5419.5, 5421.0, 5417.0, 5417.5, 2310, -130],
  ['10:00', 5417.5, 5420.0, 5416.5, 5419.0, 2180, 110],
  ['10:15', 5419.0, 5421.5, 5417.5, 5420.5, 2450, 160],
  ['10:30', 5420.5, 5421.5, 5418.0, 5419.0, 2290, -85],
  ['10:45', 5419.0, 5426.0, 5418.5, 5425.5, 1980, 540, 'BO'],
  ['11:00', 5425.5, 5431.0, 5424.5, 5430.5, 2150, 490, 'HH'],
  ['11:15', 5430.5, 5433.5, 5429.0, 5432.5, 2240, 310],
  ['11:30', 5432.5, 5435.0, 5430.5, 5434.0, 2380, 260, 'HH'],
]);

const balToExpLevels = buildProfileFromCurve(
  5416.5,
  5435.0,
  0.5,
  (p) => 0.14 + 0.96 * gauss(p, 5419.0, 1.6) + 0.52 * gauss(p, 5431.0, 2.1),
  2500
);

const balToExpData: AuctionStructureData = {
  title: 'Transición de Balance a Expansión (AMT)',
  subtitle: 'Fase de equilibrio inicial seguida de Initiative Buying y Range Extension',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Balance → Imbalance',
  dataSource: 'synthetic',
  concept: 'balance_imbalance',
  tickSize: 0.5,
  candles: balToExpCandles,
  profileLevels: balToExpLevels,
  valueAreaPct: 0.7,
  ibHigh: 5421.5,
  ibLow: 5416.5,
  singlePrintRange: [5422.5, 5424.5],
  annotations: [
    {
      id: 'bal-box',
      type: 'zone',
      label: 'Fase 1: Balance (Rotación IB)',
      priceStart: 5416.5,
      priceEnd: 5421.5,
      indexStart: 0,
      indexEnd: 4,
      tone: 'blue',
    },
    {
      id: 'init-bo',
      type: 'callout',
      label: 'Initiative Buying rompe IBH',
      priceStart: 5425.5,
      indexStart: 5,
      tone: 'orange',
    },
    {
      id: 'range-ext',
      type: 'zone',
      label: 'Fase 2: Expansión y Range Extension',
      priceStart: 5425.5,
      priceEnd: 5435.0,
      indexStart: 5,
      indexEnd: 8,
      tone: 'bull',
    },
  ],
  pedagogicalNote:
    'La subasta pasa de rotación equilibrada dentro del Initial Balance a expansión direccional por actividad iniciativa fuera del valor previo.',
  legendItems: [
    { label: 'IBH / IBL', color: '#4EA1F3', detail: 'Rango de Balance Inicial (09:30–10:30)' },
    { label: 'Initiative Buying', color: '#E06E47', detail: 'Ruptura agresiva fuera del área de valor' },
    { label: 'Single Prints', color: '#E5A93B', detail: 'Desplazamiento rápido con bajo volumen' },
  ],
};

// ─── 16. Multi-Distribution Profile (3+ HVNs) ─────────────────────────────────
const multiDistCandles = makeCandles([
  ['09:30', 5408.0, 5412.0, 5407.5, 5411.0, 2100, 110],
  ['09:45', 5411.0, 5412.5, 5408.5, 5410.0, 2350, -90],
  ['10:00', 5410.0, 5418.0, 5409.5, 5417.5, 1320, 390, 'BO'],
  ['10:15', 5417.5, 5423.5, 5417.0, 5422.5, 2240, 140],
  ['10:30', 5422.5, 5424.5, 5420.5, 5422.0, 2510, -60],
  ['10:45', 5422.0, 5424.0, 5420.0, 5423.0, 2410, 95],
  ['11:00', 5423.0, 5431.0, 5422.5, 5430.5, 1410, 420, 'BO'],
  ['11:15', 5430.5, 5436.5, 5430.0, 5435.5, 2320, 150],
  ['11:30', 5435.5, 5437.5, 5433.5, 5435.0, 2610, -80],
  ['11:45', 5435.0, 5437.0, 5433.0, 5436.0, 2390, 110],
]);

const multiDistLevels = buildProfileFromCurve(
  5407.0,
  5438.0,
  1.0,
  (p) =>
    0.1 +
    0.85 * gauss(p, 5410.0, 1.4) +
    0.92 * gauss(p, 5422.5, 1.5) +
    0.96 * gauss(p, 5435.5, 1.4),
  2450
);

const multiDistData: VolumeProfileData = {
  title: 'Multi-Distribution Profile · Múltiples Equilibrios',
  subtitle: 'Tres o más nodos HVN de aceptación escalonados separados por claros LVNs',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Múltiples Distribuciones',
  dataSource: 'synthetic',
  shape: 'multi',
  valueAreaPct: 0.7,
  tickSize: 1.0,
  levels: multiDistLevels,
  candles: multiDistCandles,
  annotations: [
    { id: 'lvn-a', type: 'horizontal_line', label: 'LVN 1 (5416.00)', priceStart: 5416.0, tone: 'orange', dashed: true },
    { id: 'lvn-b', type: 'horizontal_line', label: 'LVN 2 (5429.00)', priceStart: 5429.0, tone: 'orange', dashed: true },
  ],
  pedagogicalNote:
    'Identifica cada escalón de equilibrio (HVN + POC local) y las fronteras de bajo volumen (LVN) donde el mercado rechazó permanecer.',
};

// ─── 17. AMT: Excess High vs Poor Low & Failed Auction ────────────────────────
const amtExcessCandles = makeCandles([
  ['09:30', 5418.0, 5422.5, 5416.0, 5421.5, 1940, 210],
  ['09:45', 5421.5, 5424.0, 5419.0, 5420.0, 2120, -110],
  ['10:00', 5420.0, 5421.5, 5416.0, 5416.5, 2240, -190],
  ['10:15', 5416.5, 5419.5, 5416.0, 5419.0, 2380, 140], // Poor Low doble suelo exacto 5416.0
  ['10:30', 5419.0, 5426.5, 5418.5, 5426.0, 2050, 420],
  ['10:45', 5426.0, 5434.5, 5425.5, 5427.5, 1890, -290, 'REV'], // Excess High mecha larga de rechazo
  ['11:00', 5427.5, 5428.5, 5422.5, 5423.5, 2140, -310],
  ['11:15', 5423.5, 5425.0, 5419.0, 5420.0, 2210, -240],
]);

const amtExcessLevels = buildProfileFromCurve(
  5416.0,
  5434.5,
  0.5,
  (p) => (p > 5428.5 ? 0.1 : 0.18 + 0.92 * gauss(p, 5421.5, 2.4)),
  2400
);

const amtExcessData: AuctionStructureData = {
  title: 'AMT · Excess High, Poor Low y Failed Auction',
  subtitle: 'Diferenciación entre rechazo firme (cola larga de exceso) y extremo débil sin exceso',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Auction Market Theory',
  dataSource: 'synthetic',
  concept: 'excess_vs_poor',
  tickSize: 0.5,
  candles: amtExcessCandles,
  profileLevels: amtExcessLevels,
  valueAreaPct: 0.7,
  ibHigh: 5424.0,
  ibLow: 5416.0,
  pdVah: 5425.0,
  pdPoc: 5420.5,
  pdVal: 5416.5,
  singlePrintRange: [5429.0, 5434.5],
  annotations: [
    {
      id: 'excess-h',
      type: 'callout',
      label: 'Excess High (Mecha rechazo + Single Prints)',
      priceStart: 5434.5,
      indexStart: 5,
      tone: 'bear',
    },
    {
      id: 'poor-l',
      type: 'callout',
      label: 'Poor Low (Mínimo romo sin rechazo en 5416.00)',
      priceStart: 5416.0,
      indexStart: 3,
      tone: 'amber',
    },
  ],
  pedagogicalNote:
    'Un Excess High muestra rechazo agresivo claro del precio por encima del valor (subasta completada arriba). Un Poor Low plano suele quedar pendiente de re-testeo.',
  legendItems: [
    { label: 'Excess High', color: '#E05353', detail: 'Cola larga con Single Prints = rechazo firme' },
    { label: 'Poor Low', color: '#E5A93B', detail: 'Doble mínimo plano sin cola = subasta inacabada' },
    { label: 'pdVAH / pdPOC', color: '#B8C0CC', detail: 'Niveles de referencia de la sesión anterior' },
  ],
};

// ─── 18. Contexto Mixto / Neutral (Sin sesgo inventado) ────────────────────────
const neutralCandles = makeCandles([
  ['09:30', 5420.0, 5422.5, 5418.5, 5421.0, 1540, 40],
  ['09:45', 5421.0, 5423.0, 5419.5, 5420.0, 1490, -55],
  ['10:00', 5420.0, 5422.0, 5418.0, 5420.5, 1610, 25],
  ['10:15', 5420.5, 5423.5, 5419.0, 5421.5, 1580, 60],
  ['10:30', 5421.5, 5422.5, 5418.5, 5419.5, 1520, -45],
  ['10:45', 5419.5, 5422.0, 5418.5, 5420.5, 1470, 30],
]);

const neutralCandlestickData: CandlestickChartData = {
  title: 'Contexto Neutral / Indecisión · Sin Sesgo Direccional',
  subtitle: 'Representación objetiva cuando la explicación pedagógica no define tendencia o flujo',
  symbol: 'ES · Futuros S&P 500',
  timeframe: '15m · Referencia Neutral',
  dataSource: 'synthetic',
  tickSize: 0.5,
  candles: neutralCandles,
  referenceLevels: [
    { price: 5423.5, label: 'Techo de rango', color: '#7F8B9E', dashed: true },
    { price: 5420.5, label: 'Punto medio neutral', color: '#B8C0CC', dashed: true },
    { price: 5418.0, label: 'Suelo de rango', color: '#7F8B9E', dashed: true },
  ],
  pedagogicalNote:
    'Cuando no existe evidencia direccional suficiente en el guion, el Director Visual evita inventar rupturas o sesgos y muestra una referencia neutral.',
};

// ─── Galería Completa (18 Ejemplos Pedagógicos) ──────────────────────────────
export const GALLERY_EXAMPLES: GalleryExample[] = [
  {
    id: 'd_shape_balance',
    index: 1,
    category: 'volume_profile',
    shortTitle: 'D-Shape Balanceado',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: dShapeData,
    whyChosen:
      'La explicación describe equilibrio, rotación bidireccional y consenso entre compradores y vendedores -> Volume Profile D-Shape simétrico con POC central, VAH/VAL y zona de rotación.',
    input: {
      title: 'Equilibrio del Mercado y Perfil en D',
      subtitle: 'Cómo identificar rotación y aceptación justa de precios',
      explanation:
        'Cuando compradores y vendedores están de acuerdo en el valor justo, el precio rota lateralmente entre los límites del Value Area formando una campana simétrica alrededor del POC.',
      teleprompterScript:
        'Fíjate en cómo el mercado no logra escapar ni por arriba ni por abajo. Cada vez que toca el VAH aparecen ventas pasivas y en el VAL responden compradores, dibujando una distribución en D perfecta.',
      primaryConcept: 'Equilibrio y Balance',
      secondaryConcepts: ['Volume Profile', 'POC', 'Value Area', 'Rotación'],
      pedagogicalGoal: 'Enseñar a reconocer un mercado en balance mediante su distribución simétrica.',
    },
  },
  {
    id: 'p_shape_upper',
    index: 2,
    category: 'volume_profile',
    shortTitle: 'P-Shape Aceptación Superior',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: pShapeData,
    whyChosen:
      'Combina expansión alcista inicial / short covering con aceptación posterior arriba -> P-Shape con cola inferior delgada y advertencia explícita contra el sesgo alcista automático.',
    input: {
      title: 'La Distribución en P y la Aceptación Superior',
      subtitle: 'Short covering y reubicación del valor en máximos',
      explanation:
        'Tras un impulso alcista rápido que deja una cola de bajo volumen abajo, el precio se detiene y acepta niveles superiores, concentrando el POC y el Value Area arriba.',
      teleprompterScript:
        'Mucho cuidado con interpretar toda P-Shape como continuación alcista automática. Muchas veces se produce por un short covering donde los cortos cierran posiciones arriba sin nuevos compradores reales.',
      primaryConcept: 'P-Shape y Aceptación en Máximos',
      secondaryConcepts: ['Short Covering', 'Expansión alcista', 'Cola inferior'],
      pedagogicalGoal: 'Distinguir la reubicación de valor arriba evitando errores de interpretación direccional.',
    },
  },
  {
    id: 'b_shape_lower',
    index: 3,
    category: 'volume_profile',
    shortTitle: 'b-Shape Aceptación Inferior',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: bLowerData,
    whyChosen:
      'Expansión bajista / long liquidation con consolidación de volumen en la zona baja -> b-Shape con cola superior fina y POC inferior.',
    input: {
      title: 'Perfil en b minúscula y Liquidación de Largos',
      subtitle: 'Desplazamiento bajista seguido de aceptación inferior',
      explanation:
        'Cuando se ejecuta una liquidación rápida de posiciones largas o venta iniciativa, el mercado cae velozmente dejando poco volumen arriba y construye equilibrio en la parte inferior.',
      teleprompterScript:
        'Observa la forma de b minúscula: la cola superior muestra por dónde cayó rápido el precio y el bloque inferior indica dónde se negoció el mayor consenso posterior.',
      primaryConcept: 'b-Shape y Aceptación en Mínimos',
      secondaryConcepts: ['Long Liquidation', 'Expansión bajista', 'POC inferior'],
      pedagogicalGoal: 'Comprender la estructura b-Shape sin asumir automáticamente continuidad bajista.',
    },
  },
  {
    id: 'B_shape_double',
    index: 4,
    category: 'volume_profile',
    shortTitle: 'B-Shape Doble Distribución',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: doubleDistData,
    whyChosen:
      'Explica dos zonas de aceptación separadas por un cambio de equilibrio intradía -> B-Shape con dos HVNs, dos POC locales y un LVN separador.',
    input: {
      title: 'Doble Distribución: Cambio de Equilibrio',
      subtitle: 'Dos áreas de valor diferenciadas separadas por un LVN',
      explanation:
        'Una sesión puede tener dos equilibrios distintos: una primera zona de aceptación abajo, un desplazamiento rápido por un LVN y una segunda zona de aceptación arriba.',
      teleprompterScript:
        'Aquí tenemos dos campanas en el mismo día. Fíjate en el nodo de bajo volumen en el centro que separa los dos POC locales: ahí es donde el mercado rechazó quedarse.',
      primaryConcept: 'Doble Distribución',
      secondaryConcepts: ['HVN', 'LVN', 'B-Shape', 'POC local'],
      pedagogicalGoal: 'Mostrar cómo se lee una sesión con dos zonas de consenso separadas.',
    },
  },
  {
    id: 'elongated_trend',
    index: 5,
    category: 'volume_profile',
    shortTitle: 'Perfil Alargado de Tendencia',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: elongatedData,
    whyChosen:
      'Tendencia alcista persistente con poca rotación -> Elongated / Trend Profile vertical sin forzar una P-Shape artificial.',
    input: {
      title: 'Tendencia Persistente y Perfil Alargado',
      subtitle: 'Por qué un día tendencial no forma campana',
      explanation:
        'En una tendencia alcista sostenida el precio avanza sin pausas prolongadas. Como casi no hay rotación lateral, el perfil queda estrecho y estirado verticalmente.',
      teleprompterScript:
        'No fuerces una P-Shape cuando estás ante una tendencia limpia de principio a fin. El mercado genera máximos y mínimos crecientes con varios LVNs de aceleración.',
      primaryConcept: 'Tendencia Alcista Persistente',
      secondaryConcepts: ['Elongated Profile', 'Expansión direccional', 'LVN'],
      pedagogicalGoal: 'Diferenciar una tendencia sostenida (perfil alargado) de una P-Shape.',
    },
  },
  {
    id: 'composite_profile',
    index: 6,
    category: 'volume_profile',
    shortTitle: 'Composite Profile',
    rendererName: 'renderCompositeProfile',
    payloadType: 'composite_profile',
    data: compositeData,
    whyChosen:
      'Compara múltiples sesiones para estudiar Value Migration y nodos estructurales -> Composite Profile con perfiles individuales y perfil acumulado.',
    input: {
      title: 'Composite Profile y Value Migration',
      subtitle: 'Comparación de varias sesiones y desplazamiento del valor',
      explanation:
        'Al combinar varias sesiones observamos si el Value Area y el POC migran progresivamente al alza o a la baja, y detectamos HVNs y LVNs estructurales del perfil compuesto.',
      teleprompterScript:
        'Mira las tres sesiones lado a lado: el POC y el Value Area suben día tras día. A la derecha, el perfil compuesto resume dónde se concentró todo el volumen acumulado.',
      primaryConcept: 'Value Migration y Composite Profile',
      secondaryConcepts: ['Multi-sesión', 'Composite POC', 'HVN', 'LVN'],
      pedagogicalGoal: 'Enseñar a comparar valor entre sesiones y leer un perfil compuesto.',
    },
  },
  {
    id: 'developing_profile',
    index: 7,
    category: 'volume_profile',
    shortTitle: 'Developing Profile',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: developingData,
    whyChosen:
      'Diferencia un perfil cerrado previo de una distribución dinámica todavía en desarrollo -> Developing Profile con dPOC dinámico y ruptura de VAH.',
    input: {
      title: 'Perfil en Desarrollo vs Perfil Cerrado',
      subtitle: 'El dPOC dinámico y la migración intradía en tiempo real',
      explanation:
        'Mientras la sesión sigue abierta, el Value Area y el POC son dinámicos. Podemos ver cómo el volumen rompe una distribución previa y empieza a formar aceptación más arriba.',
      teleprompterScript:
        'No trates un perfil en formación como si ya estuviera terminado. Observa cómo el dPOC acaba de saltar de 5416 a 5429 tras romper el VAH previo.',
      primaryConcept: 'Developing Profile',
      secondaryConcepts: ['dPOC dinámico', 'Transición', 'Ruptura de distribución'],
      pedagogicalGoal: 'Distinguir gráficamente un perfil completo de uno en construcción.',
    },
  },
  {
    id: 'candlestick_poc',
    index: 8,
    category: 'candlestick',
    shortTitle: 'Candlestick con POC',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: candlePocData,
    whyChosen:
      'Relaciona velas OHLC, swings y resistencia con el eje de gravedad del POC -> Candlestick + Volume Profile alineado.',
    input: {
      title: 'Acción del Precio y el POC como Eje de Gravedad',
      subtitle: 'Lectura combinada de velas japonesas y Point of Control',
      explanation:
        'Las velas OHLC muestran la trayectoria y mechas de rechazo, mientras el Volume Profile revela el POC donde mayor negociación ha ocurrido.',
      teleprompterScript:
        'Las velas te enseñan los máximos y mínimos, pero al proyectar el POC horizontal ves exactamente hacia dónde tiende a gravitar el precio cuando pierde momento.',
      primaryConcept: 'Candlestick y POC',
      secondaryConcepts: ['OHLC', 'Swing High', 'Swing Low', 'Soporte y Resistencia'],
      pedagogicalGoal: 'Conectar la lectura básica de velas con el nivel de mayor volumen.',
    },
  },
  {
    id: 'pullback_to_poc',
    index: 9,
    category: 'candlestick',
    shortTitle: 'Pullback al POC',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: pullbackData,
    whyChosen:
      'Escenario combinado de expansión previa + retroceso al POC + reacción alcista -> Candlestick secuencia pullback + Volume Profile con línea POC y callout.',
    input: {
      title: 'El Pullback al POC tras un Breakout',
      subtitle: 'Retroceso ordenado hacia la zona de mayor volumen previo',
      explanation:
        'Tras una expansión alcista, el precio corrige de forma ordenada sin presión vendedora hasta testear el POC anterior, donde los compradores defienden el nivel.',
      teleprompterScript:
        'Este es uno de los contextos más claros en Order Flow: ruptura limpia, retroceso con poco volumen directo al POC de la base y mecha de reacción inmediata.',
      primaryConcept: 'Pullback al POC',
      secondaryConcepts: ['Breakout', 'Expansión alcista', 'Reacción en soporte'],
      pedagogicalGoal: 'Mostrar el comportamiento técnico de un retroceso al POC.',
    },
  },
  {
    id: 'footprint_stacked',
    index: 10,
    category: 'footprint',
    shortTitle: 'Footprint Stacked Imbalance',
    rendererName: 'renderFootprint',
    payloadType: 'footprint',
    data: stackedFootprintData,
    whyChosen:
      'Explica desequilibrios consecutivos Bid×Ask en diagonal -> Footprint Chart con celdas resaltadas y corchete configurable de Stacked Imbalance.',
    input: {
      title: 'Stacked Imbalances en el Footprint',
      subtitle: 'Cómo detectar agresividad institucional consecutiva Bid × Ask',
      explanation:
        'Cuando el Ask supera en diagonal al Bid por un ratio configurable durante tres o más niveles seguidos dentro de una vela, hablamos de Stacked Imbalance.',
      teleprompterScript:
        'Si abrimos el interior de esta vela de ruptura vemos cuatro niveles seguidos donde las compras agresivas al Ask triplican o cuadruplican al Bid diagonal.',
      primaryConcept: 'Stacked Imbalance',
      secondaryConcepts: ['Footprint', 'Bid x Ask', 'Imbalance diagonal'],
      pedagogicalGoal: 'Visualizar desequilibrios consecutivos y su cálculo configurable.',
    },
  },
  {
    id: 'footprint_absorption',
    index: 11,
    category: 'footprint',
    shortTitle: 'Absorption en Footprint',
    rendererName: 'renderFootprint',
    payloadType: 'footprint',
    data: absorptionFootprintData,
    whyChosen:
      'Estudia alto volumen agresivo bloqueado sin avance de precio -> Footprint con zona de absorción exacta, delta de nivel y giro posterior.',
    input: {
      title: 'Absorción Institucional en Máximos',
      subtitle: 'Mucho volumen agresivo ejecutado sin progreso del precio',
      explanation:
        'La absorción ocurre cuando compradores agresivos golpean el Ask con cientos de contratos en un nivel, pero órdenes límite pasivas absorben todo el flujo impidiendo que el precio suba.',
      teleprompterScript:
        'Mira la vela de las 10:40: más de 1.600 contratos comprados al Ask en solo tres ticks y la vela cierra por debajo de su apertura. Eso es absorción pura.',
      primaryConcept: 'Absorción en Footprint',
      secondaryConcepts: ['Volumen ejecutado', 'Exhaustion', 'Reversión'],
      pedagogicalGoal: 'Enseñar la discrepancia entre esfuerzo de volumen y falta de resultado en precio.',
    },
  },
  {
    id: 'cvd_divergence',
    index: 12,
    category: 'delta_cvd',
    shortTitle: 'CVD Divergente',
    rendererName: 'renderCVD',
    payloadType: 'delta_cvd',
    data: cvdDivergenceData,
    whyChosen:
      'Compara máximos del precio vs máximos del Cumulative Volume Delta -> Precio + Histograma Delta + Línea CVD con trazado de divergencia.',
    input: {
      title: 'Divergencia en CVD y No-Confirmación',
      subtitle: 'Cuando el precio hace nuevos máximos sin respaldo de flujo neto',
      explanation:
        'Si el precio marca un Higher High pero el Cumulative Volume Delta dibuja un Lower High, significa que el avance se sostiene por falta de liquidez o absorción, no por demanda agresiva.',
      teleprompterScript:
        'Compara los dos picos: en el precio el segundo máximo es más alto, pero abajo el CVD está claramente más bajo. La falta de confirmación anticipa el giro.',
      primaryConcept: 'Divergencia CVD',
      secondaryConcepts: ['Cumulative Volume Delta', 'Higher High', 'Non-Confirmation'],
      pedagogicalGoal: 'Vincular la lectura del precio con la confirmación o divergencia del CVD.',
    },
  },
  {
    id: 'dom_liquidity',
    index: 13,
    category: 'dom',
    shortTitle: 'DOM Concentración de Liquidez',
    rendererName: 'renderDOM',
    payloadType: 'dom',
    data: domData,
    whyChosen:
      'Analiza libro de órdenes, muros de liquidez y pulling/stacking -> DOM profesional separando claramente liquidez pasiva vs volumen ejecutado.',
    input: {
      title: 'Lectura del DOM: Liquidez Pasiva vs Tape',
      subtitle: 'Liquidity Walls, Pulling y Stacking en el libro de órdenes',
      explanation:
        'En el DOM debemos separar lo que es liquidez pasiva pendiente de ejecutarse (que puede añadirse o retirarse con pulling/stacking) del volumen que ya se ha cruzado en el mercado.',
      teleprompterScript:
        'Observa el muro de 640 contratos en 5427.00 con stacking de +210, mientras abajo retiran 145 contratos en el Bid. Eso es intención pasiva, no volumen ejecutado.',
      primaryConcept: 'DOM y Liquidez',
      secondaryConcepts: ['Liquidity Wall', 'Pulling and Stacking', 'Pasivo vs Ejecutado'],
      pedagogicalGoal: 'Enseñar a leer profundidad de mercado sin confundir órdenes límite con tape.',
    },
  },
  {
    id: 'combined_full',
    index: 14,
    category: 'combinado',
    shortTitle: 'Gráfico Combinado Completo',
    rendererName: 'renderCombinedChart',
    payloadType: 'combined_chart',
    data: combinedData,
    whyChosen:
      'Integra contexto estructural (Velas + Volume Profile), microestructura (Footprint Zoom) y confirmación (Delta + CVD) en un único cuadro sincronizado.',
    input: {
      title: 'Lectura Multi-Capa de Order Flow',
      subtitle: 'Uniendo contexto de perfil, microestructura Footprint y confirmación CVD',
      explanation:
        'Para tomar decisiones completas combinamos el mapa de valor del Volume Profile, el zoom Footprint en la vela del pullback al POC y la tendencia del CVD.',
      teleprompterScript:
        'Aquí tienes las tres capas trabajando juntas: primero el contexto en el perfil, segundo la entrada en el Footprint del pullback y tercero el CVD confirmando la dirección.',
      primaryConcept: 'Análisis Combinado Order Flow',
      secondaryConcepts: ['Volume Profile', 'Pullback al POC', 'Footprint', 'CVD'],
      pedagogicalGoal: 'Demostrar la coherencia simultánea entre macroestructura y microestructura.',
    },
  },
  {
    id: 'balance_to_expansion',
    index: 15,
    category: 'amt',
    shortTitle: 'Transición Balance → Expansión',
    rendererName: 'renderAuctionStructure',
    payloadType: 'auction_structure',
    data: balToExpData,
    whyChosen:
      'Explica transición de fase equilibrada a desequilibrio direccional -> Estructura AMT con Initial Balance (IBH/IBL), Initiative Buying y Range Extension.',
    input: {
      title: 'De Balance a Expansión: El Ciclo de la Subasta',
      subtitle: 'Initial Balance, Initiative Buying y Range Extension',
      explanation:
        'Los mercados alternan fases de equilibrio y desequilibrio. Cuando la iniciativa compradora rompe el Initial Balance con volumen y velocidad, se inicia una fase de expansión.',
      teleprompterScript:
        'Fíjate en la caja inicial de balance. En cuanto aparece actividad iniciativa por encima del IBH, el mercado extiende el rango dejando single prints atrás.',
      primaryConcept: 'Transición de Balance a Expansión',
      secondaryConcepts: ['Initial Balance', 'Range Extension', 'Initiative Buying', 'Single Prints'],
      pedagogicalGoal: 'Explicar la transición dinámica entre rotación y tendencia en AMT.',
    },
  },
  {
    id: 'multi_distribution',
    index: 16,
    category: 'volume_profile',
    shortTitle: 'Multi-Distribution Profile',
    rendererName: 'renderVolumeProfile',
    payloadType: 'volume_profile',
    data: multiDistData,
    whyChosen:
      'Sesión con tres o más equilibrios sucesivos -> Multi-Distribution Profile con 3 HVNs, POC global, POC locales y 2 LVNs separadores.',
    input: {
      title: 'Múltiples Distribuciones en Tendencia Escalonada',
      subtitle: 'Tres o más zonas HVN separadas por nodos de bajo volumen',
      explanation:
        'Cuando el mercado avanza por impulsos y pausas repetidas, forma tres o más áreas de volumen diferenciadas con LVNs bien marcados entre ellas.',
      teleprompterScript:
        'Aquí no hay solo dos distribuciones, sino tres escalones completos de volumen. Cada LVN actúa como frontera natural entre zonas de aceptación.',
      primaryConcept: 'Múltiples Distribuciones',
      secondaryConcepts: ['HVN', 'LVN', 'POC local', 'Equilibrio escalonado'],
      pedagogicalGoal: 'Identificar múltiples nodos HVN/LVN y diferenciarlos de una doble distribución.',
    },
  },
  {
    id: 'amt_excess_poor',
    index: 17,
    category: 'amt',
    shortTitle: 'AMT: Excess vs Poor High/Low',
    rendererName: 'renderAuctionStructure',
    payloadType: 'auction_structure',
    data: amtExcessData,
    whyChosen:
      'Compara extremos completados (Excess High con cola y Single Prints) frente a extremos débiles (Poor Low plano) + Previous Day Value Area.',
    input: {
      title: 'Excess High vs Poor Low en Auction Market Theory',
      subtitle: 'Cómo saber si una subasta ha terminado correctamente en un extremo',
      explanation:
        'Un Excess High muestra rechazo firme mediante una cola alargada y single prints. En cambio, un Poor Low plano sin rechazo suele indicar una subasta incompleta.',
      teleprompterScript:
        'Mira la diferencia entre arriba y abajo: arriba el precio fue rechazado con violencia dejando exceso; abajo chocó dos veces en el mismo tick dejando un Poor Low.',
      primaryConcept: 'Excess High y Poor Low',
      secondaryConcepts: ['Failed Auction', 'Single Prints', 'Previous Day Value Area', 'Rechazo'],
      pedagogicalGoal: 'Enseñar la lectura estructural de extremos en Auction Market Theory.',
    },
  },
  {
    id: 'neutral_mixed',
    index: 18,
    category: 'candlestick',
    shortTitle: 'Contexto Neutral / Mixto',
    rendererName: 'renderCandlestick',
    payloadType: 'candlestick',
    data: neutralCandlestickData,
    whyChosen:
      'Ejemplo de control del Director Visual: ante una explicación sin contexto direccional claro, evita inventar sesgos y elige una referencia neutral limpia.',
    input: {
      title: 'Introducción a la Lectura de Precios',
      subtitle: 'Conceptos generales de subasta sin sesgo direccional',
      explanation:
        'En esta diapositiva introductoria solo recordamos qué es una vela y cómo se marcan niveles de referencia dentro de una sesión cualquiera.',
      teleprompterScript:
        'Antes de entrar en patrones avanzados, observa simplemente cómo representamos los rangos de precio de forma objetiva y limpia.',
      primaryConcept: 'Lectura básica de precios',
      secondaryConcepts: ['Referencia neutral'],
      pedagogicalGoal: 'Presentar una referencia visual neutra sin forzar señales inexistentes.',
    },
  },
];
