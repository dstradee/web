/**
 * DSTRADE Visual Engine — Broadcast-Grade 1920×1080 SVG Renderers
 * Pure TypeScript functions producing deterministic SvgNode AST + SVG XML strings.
 * Palette: BG #151B26 · Panel #1E2636 · Orange #E06E47 · White #FFFFFF · Gray #B8C0CC
 */

import {
  buildCompositeLevels,
  calculateVolumeProfileMetrics,
  computeFootprintCandle,
  normalizeVolumeLevels,
} from './calculators';
import type {
  AuctionStructureData,
  Candle,
  CandlestickChartData,
  ChartAnnotation,
  ChartRenderResult,
  CombinedChartData,
  CompositeProfileData,
  DOMData,
  DeltaCvdData,
  FootprintCandle,
  FootprintData,
  SvgNode,
  VolumeLevel,
  VolumeProfileData,
} from './types';

export const DS_COLORS = {
  bg: '#151B26',
  panel: '#1E2636',
  panelAlt: '#192130',
  border: '#2C374D',
  grid: '#242F42',
  orange: '#E06E47',
  white: '#FFFFFF',
  gray: '#B8C0CC',
  muted: '#7F8B9E',
  bull: '#27B884',
  bear: '#E05353',
  blue: '#4EA1F3',
  amber: '#E5A93B',
} as const;

const FONT_SANS = "'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif";
const FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace";

function el(
  tag: string,
  attrs?: Record<string, string | number | undefined>,
  children?: SvgNode[],
  text?: string
): SvgNode {
  return { tag, attrs, children, text };
}

function escapeXml(str: string): string {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export function serializeSvgNode(node: SvgNode): string {
  const attrsStr = node.attrs
    ? Object.entries(node.attrs)
        .filter(([, v]) => v !== undefined)
        .map(([k, v]) => ` ${k}="${escapeXml(String(v))}"`)
        .join('')
    : '';
  const hasChildren = node.children && node.children.length > 0;
  const hasText = node.text !== undefined && node.text !== '';
  if (!hasChildren && !hasText) {
    return `<${node.tag}${attrsStr}/>`;
  }
  const inner = [
    hasText ? escapeXml(node.text as string) : '',
    hasChildren ? node.children!.map(serializeSvgNode).join('') : '',
  ].join('');
  return `<${node.tag}${attrsStr}>${inner}</${node.tag}>`;
}

function fmtPrice(p: number, tickSize = 0.25): string {
  const decimals = tickSize < 0.1 ? 3 : tickSize < 1 ? 2 : 2;
  return p.toFixed(decimals);
}

function fmtNum(n: number): string {
  return Math.round(n).toLocaleString('en-US');
}

function toneColor(tone?: ChartAnnotation['tone']): string {
  switch (tone) {
    case 'bull':
      return DS_COLORS.bull;
    case 'bear':
      return DS_COLORS.bear;
    case 'blue':
      return DS_COLORS.blue;
    case 'amber':
      return DS_COLORS.amber;
    case 'neutral':
      return DS_COLORS.gray;
    case 'orange':
    default:
      return DS_COLORS.orange;
  }
}

function buildLinearScaler(minVal: number, maxVal: number, topY: number, bottomY: number) {
  const span = Math.max(1e-6, maxVal - minVal);
  return {
    toY: (v: number) => bottomY - ((v - minVal) / span) * (bottomY - topY),
    minVal,
    maxVal,
  };
}

function generateTicks(minVal: number, maxVal: number, targetCount = 8): number[] {
  const span = maxVal - minVal;
  if (span <= 0) return [minVal];
  const rawStep = span / targetCount;
  const pow = Math.pow(10, Math.floor(Math.log10(rawStep)));
  const norm = rawStep / pow;
  const niceNorm = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
  const step = niceNorm * pow;
  const start = Math.ceil(minVal / step) * step;
  const ticks: number[] = [];
  for (let v = start; v <= maxVal + 1e-6; v += step) {
    ticks.push(Math.round(v * 1000) / 1000);
  }
  return ticks;
}

/** Shared 1920x1080 broadcast frame wrapper */
function wrapFrame(opts: {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  pedagogicalNote?: string;
  biasWarning?: string;
  badgeLabel?: string;
  children: SvgNode[];
}): SvgNode {
  const {
    title,
    subtitle,
    symbol,
    timeframe,
    dataSource,
    pedagogicalNote,
    biasWarning,
    badgeLabel,
    children,
  } = opts;

  const sourceTag =
    dataSource === 'synthetic' ? 'EJEMPLO DIDÁCTICO · DATOS SIMULADOS' : 'DATOS HISTÓRICOS VERIFICADOS';

  const footerText = biasWarning
    ? `${pedagogicalNote ? pedagogicalNote + ' · ' : ''}${biasWarning}`
    : pedagogicalNote || 'DSTRADE Order Flow & Auction Market Theory · Especificación visual estructurada 1920×1080.';

  return el(
    'svg',
    {
      xmlns: 'http://www.w3.org/2000/svg',
      viewBox: '0 0 1920 1080',
      width: '100%',
      height: '100%',
      style: `background:${DS_COLORS.bg};font-family:${FONT_SANS};`,
    },
    [
      // Outer canvas background
      el('rect', { x: 0, y: 0, width: 1920, height: 1080, fill: DS_COLORS.bg }),

      // Header band
      el('rect', { x: 40, y: 24, width: 1840, height: 84, rx: 8, fill: DS_COLORS.panel, stroke: DS_COLORS.border, 'stroke-width': 1 }),
      // Brand bar left indicator (subtle geometric mark)
      el('rect', { x: 60, y: 44, width: 6, height: 44, rx: 3, fill: DS_COLORS.orange }),
      el('text', {
        x: 80,
        y: 62,
        fill: DS_COLORS.white,
        'font-size': 24,
        'font-weight': 700,
        'letter-spacing': '0.01em',
      }, undefined, title),
      el('text', {
        x: 80,
        y: 89,
        fill: DS_COLORS.gray,
        'font-size': 15,
        'font-weight': 500,
      }, undefined, subtitle || `${symbol} · ${timeframe}`),

      // Right header metadata (unboxed clean typography + subtle source indicator)
      el('text', {
        x: 1854,
        y: 57,
        fill: DS_COLORS.orange,
        'font-size': 13,
        'font-weight': 700,
        'text-anchor': 'end',
        'letter-spacing': '0.06em',
      }, undefined, sourceTag),
      el('text', {
        x: 1854,
        y: 86,
        fill: DS_COLORS.gray,
        'font-size': 14,
        'font-weight': 600,
        'text-anchor': 'end',
        'font-family': FONT_MONO,
      }, undefined, `${symbol} · ${timeframe}${badgeLabel ? ` · ${badgeLabel}` : ''}`),

      // Main chart panel background
      el('rect', {
        x: 40,
        y: 124,
        width: 1840,
        height: 848,
        rx: 10,
        fill: DS_COLORS.panel,
        stroke: DS_COLORS.border,
        'stroke-width': 1,
      }),

      // Plot contents
      ...children,

      // Bottom Pedagogical Footer
      el('rect', {
        x: 40,
        y: 988,
        width: 1840,
        height: 64,
        rx: 8,
        fill: DS_COLORS.panelAlt,
        stroke: DS_COLORS.border,
        'stroke-width': 1,
      }),
      el('text', {
        x: 64,
        y: 1025,
        fill: DS_COLORS.orange,
        'font-size': 13,
        'font-weight': 700,
        'letter-spacing': '0.05em',
      }, undefined, 'CLAVE PEDAGÓGICA'),
      el('text', {
        x: 230,
        y: 1025,
        fill: biasWarning ? DS_COLORS.amber : DS_COLORS.gray,
        'font-size': 14,
        'font-weight': 500,
      }, undefined, footerText.length > 152 ? `${footerText.slice(0, 149)}…` : footerText),
    ]
  );
}

function drawGridAndPriceAxis(opts: {
  plotX: number;
  plotY: number;
  plotW: number;
  plotH: number;
  minPrice: number;
  maxPrice: number;
  tickSize: number;
  rightTags?: Array<{ price: number; label: string; color: string }>;
}): { nodes: SvgNode[]; toY: (p: number) => number } {
  const { plotX, plotY, plotW, plotH, minPrice, maxPrice, tickSize, rightTags } = opts;
  const scaler = buildLinearScaler(minPrice, maxPrice, plotY, plotY + plotH);
  const ticks = generateTicks(minPrice, maxPrice, 8);
  const nodes: SvgNode[] = [];

  for (const t of ticks) {
    const y = scaler.toY(t);
    nodes.push(
      el('line', {
        x1: plotX,
        y1: y,
        x2: plotX + plotW,
        y2: y,
        stroke: DS_COLORS.grid,
        'stroke-width': 1,
      }),
      el('text', {
        x: plotX + plotW + 14,
        y: y + 4,
        fill: DS_COLORS.muted,
        'font-size': 13,
        'font-family': FONT_MONO,
      }, undefined, fmtPrice(t, tickSize))
    );
  }

  // Right price axis separator
  nodes.push(
    el('line', {
      x1: plotX + plotW,
      y1: plotY,
      x2: plotX + plotW,
      y2: plotY + plotH,
      stroke: DS_COLORS.border,
      'stroke-width': 1,
    })
  );

  // Highlighted price tags (POC, VAH, VAL, Last)
  if (rightTags) {
    const usedY: number[] = [];
    for (const tag of rightTags) {
      let y = scaler.toY(tag.price);
      // Avoid vertical collision between price tags
      for (const prevY of usedY) {
        if (Math.abs(y - prevY) < 22) {
          y = y < prevY ? prevY - 22 : prevY + 22;
        }
      }
      usedY.push(y);
      nodes.push(
        el('rect', {
          x: plotX + plotW + 4,
          y: y - 11,
          width: 112,
          height: 22,
          rx: 4,
          fill: tag.color,
        }),
        el('text', {
          x: plotX + plotW + 60,
          y: y + 4,
          fill: '#111622',
          'font-size': 11,
          'font-weight': 700,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, `${tag.label} ${fmtPrice(tag.price, tickSize)}`)
      );
    }
  }

  return { nodes, toY: scaler.toY };
}

function drawCandles(opts: {
  candles: Candle[];
  plotX: number;
  plotW: number;
  plotBottom: number;
  toY: (p: number) => number;
  showTimeAxis?: boolean;
}): SvgNode[] {
  const { candles, plotX, plotW, plotBottom, toY, showTimeAxis = true } = opts;
  if (candles.length === 0) return [];
  const slotW = plotW / candles.length;
  const bodyW = Math.max(10, Math.min(34, slotW * 0.56));
  const nodes: SvgNode[] = [];

  candles.forEach((c, i) => {
    const cx = plotX + slotW * (i + 0.5);
    const isBull = c.close >= c.open;
    const col = isBull ? DS_COLORS.bull : DS_COLORS.bear;
    const yHigh = toY(c.high);
    const yLow = toY(c.low);
    const yOpen = toY(c.open);
    const yClose = toY(c.close);
    const bodyTop = Math.min(yOpen, yClose);
    const bodyH = Math.max(3, Math.abs(yClose - yOpen));

    nodes.push(
      el('line', {
        x1: cx,
        y1: yHigh,
        x2: cx,
        y2: yLow,
        stroke: col,
        'stroke-width': 2,
      }),
      el('rect', {
        x: cx - bodyW / 2,
        y: bodyTop,
        width: bodyW,
        height: bodyH,
        rx: 2,
        fill: col,
        stroke: col,
        'stroke-width': 1,
      })
    );

    if (c.tag) {
      const above = c.tag === 'HH' || c.tag === 'LH' || c.tag === 'SWING_H' || c.tag === 'BO' || c.tag === 'REV';
      const labelY = above ? yHigh - 12 : yLow + 18;
      const tagCol =
        c.tag === 'BO' || c.tag === 'PB'
          ? DS_COLORS.orange
          : c.tag === 'HH' || c.tag === 'HL'
          ? DS_COLORS.bull
          : c.tag === 'REV' || c.tag === 'LH' || c.tag === 'LL'
          ? DS_COLORS.bear
          : DS_COLORS.blue;
      nodes.push(
        el('rect', {
          x: cx - 22,
          y: labelY - 12,
          width: 44,
          height: 16,
          rx: 3,
          fill: '#151B26',
          stroke: tagCol,
          'stroke-width': 1,
        }),
        el('text', {
          x: cx,
          y: labelY,
          fill: tagCol,
          'font-size': 10,
          'font-weight': 700,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, c.tag)
      );
    }

    if (showTimeAxis) {
      nodes.push(
        el('text', {
          x: cx,
          y: plotBottom + 24,
          fill: DS_COLORS.muted,
          'font-size': 12,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, c.time)
      );
    }
  });

  return nodes;
}

function drawAnnotations(opts: {
  annotations?: ChartAnnotation[];
  plotX: number;
  plotW: number;
  candleCount: number;
  toY: (p: number) => number;
}): SvgNode[] {
  const { annotations, plotX, plotW, candleCount, toY } = opts;
  if (!annotations || annotations.length === 0) return [];
  const nodes: SvgNode[] = [];
  const slotW = candleCount > 0 ? plotW / candleCount : plotW;

  annotations.forEach((ann) => {
    const col = ann.color || toneColor(ann.tone);
    if (ann.type === 'zone' && ann.priceStart !== undefined && ann.priceEnd !== undefined) {
      const y1 = toY(Math.max(ann.priceStart, ann.priceEnd));
      const y2 = toY(Math.min(ann.priceStart, ann.priceEnd));
      const x1 = ann.indexStart !== undefined ? plotX + slotW * ann.indexStart : plotX;
      const x2 = ann.indexEnd !== undefined ? plotX + slotW * (ann.indexEnd + 1) : plotX + plotW;
      nodes.push(
        el('rect', {
          x: x1,
          y: y1,
          width: Math.max(20, x2 - x1),
          height: Math.max(6, y2 - y1),
          fill: col,
          'fill-opacity': 0.1,
          stroke: col,
          'stroke-width': 1,
          'stroke-dasharray': '5 4',
        }),
        el('text', {
          x: x1 + 12,
          y: y1 + 18,
          fill: col,
          'font-size': 13,
          'font-weight': 700,
        }, undefined, ann.label)
      );
    } else if (ann.type === 'horizontal_line' && ann.priceStart !== undefined) {
      const y = toY(ann.priceStart);
      nodes.push(
        el('line', {
          x1: plotX,
          y1: y,
          x2: plotX + plotW,
          y2: y,
          stroke: col,
          'stroke-width': 1.8,
          'stroke-dasharray': ann.dashed ? '6 5' : undefined,
        }),
        el('rect', {
          x: plotX + 14,
          y: y - 22,
          width: Math.min(340, ann.label.length * 7.8 + 20),
          height: 20,
          rx: 4,
          fill: '#151B26',
          'fill-opacity': 0.9,
          stroke: col,
          'stroke-width': 1,
        }),
        el('text', {
          x: plotX + 24,
          y: y - 8,
          fill: col,
          'font-size': 12,
          'font-weight': 600,
        }, undefined, ann.label)
      );
    } else if (
      ann.type === 'trend_line' &&
      ann.priceStart !== undefined &&
      ann.priceEnd !== undefined &&
      ann.indexStart !== undefined &&
      ann.indexEnd !== undefined
    ) {
      const x1 = plotX + slotW * (ann.indexStart + 0.5);
      const y1 = toY(ann.priceStart);
      const x2 = plotX + slotW * (ann.indexEnd + 0.5);
      const y2 = toY(ann.priceEnd);
      nodes.push(
        el('line', {
          x1,
          y1,
          x2,
          y2,
          stroke: col,
          'stroke-width': 2.5,
          'stroke-dasharray': '8 5',
        }),
        el('text', {
          x: (x1 + x2) / 2,
          y: (y1 + y2) / 2 - 14,
          fill: col,
          'font-size': 13,
          'font-weight': 700,
          'text-anchor': 'middle',
        }, undefined, ann.label)
      );
    } else if (ann.type === 'callout' && ann.priceStart !== undefined) {
      const cx =
        ann.indexStart !== undefined
          ? plotX + slotW * (ann.indexStart + 0.5)
          : plotX + plotW * 0.5;
      const cy = toY(ann.priceStart);
      const isNearTop = cy < 260;
      const boxW = Math.min(340, ann.label.length * 7.5 + 24);
      const boxX = Math.max(plotX + 8, Math.min(plotX + plotW - boxW - 8, cx - boxW / 2));
      const boxY = isNearTop ? cy + 28 : cy - 48;
      nodes.push(
        el('circle', { cx, cy, r: 5, fill: col, stroke: DS_COLORS.bg, 'stroke-width': 2 }),
        el('line', {
          x1: cx,
          y1: cy,
          x2: boxX + boxW / 2,
          y2: isNearTop ? boxY : boxY + 26,
          stroke: col,
          'stroke-width': 1.5,
        }),
        el('rect', {
          x: boxX,
          y: boxY,
          width: boxW,
          height: 26,
          rx: 4,
          fill: '#151B26',
          stroke: col,
          'stroke-width': 1.2,
        }),
        el('text', {
          x: boxX + boxW / 2,
          y: boxY + 17,
          fill: DS_COLORS.white,
          'font-size': 12,
          'font-weight': 600,
          'text-anchor': 'middle',
        }, undefined, ann.label)
      );
    }
  });

  return nodes;
}

function drawVolumeProfileBars(opts: {
  levels: VolumeLevel[];
  xStart: number;
  maxBarW: number;
  toY: (p: number) => number;
  tickSize: number;
  valueAreaPct: number;
  isDeveloping?: boolean;
  align?: 'left' | 'right';
  showLabels?: boolean;
  labelPrefix?: string;
}): { nodes: SvgNode[]; metrics: ReturnType<typeof calculateVolumeProfileMetrics> } {
  const {
    levels,
    xStart,
    maxBarW,
    toY,
    tickSize,
    valueAreaPct,
    isDeveloping = false,
    align = 'left',
    showLabels = true,
    labelPrefix = '',
  } = opts;
  const sorted = normalizeVolumeLevels(levels);
  const metrics = calculateVolumeProfileMetrics(sorted, valueAreaPct);
  const maxVol = Math.max(1, ...sorted.map((l) => l.volume));
  const nodes: SvgNode[] = [];

  // Calculate bar height from adjacent tick spacing
  let barH = 14;
  if (sorted.length > 1) {
    const dy = Math.abs(toY(sorted[0].price) - toY(sorted[1].price));
    barH = Math.max(4, Math.min(26, dy * 0.78));
  }

  // Value Area shaded band
  const yVah = toY(metrics.vahPrice);
  const yVal = toY(metrics.valPrice);
  nodes.push(
    el('rect', {
      x: xStart,
      y: yVah - barH / 2,
      width: maxBarW,
      height: Math.max(10, yVal - yVah + barH),
      fill: isDeveloping ? DS_COLORS.orange : DS_COLORS.blue,
      'fill-opacity': 0.08,
      stroke: isDeveloping ? DS_COLORS.orange : DS_COLORS.blue,
      'stroke-width': 1,
      'stroke-dasharray': isDeveloping ? '5 4' : undefined,
    })
  );

  // Histogram bars
  sorted.forEach((lvl) => {
    const y = toY(lvl.price);
    const w = Math.max(4, (lvl.volume / maxVol) * (maxBarW - 16));
    const isPoc = Math.abs(lvl.price - metrics.pocPrice) < tickSize * 0.25;
    const inVA = lvl.price >= metrics.valPrice - 1e-6 && lvl.price <= metrics.vahPrice + 1e-6;
    const isLocalPoc = metrics.localPocs.some((lp) => Math.abs(lp - lvl.price) < tickSize * 0.25);

    const fill = isPoc
      ? DS_COLORS.orange
      : isLocalPoc && !isPoc
      ? DS_COLORS.amber
      : inVA
      ? isDeveloping
        ? '#E06E47'
        : '#4EA1F3'
      : '#3A4863';

    const fillOpacity = isPoc ? 0.95 : inVA ? (isDeveloping ? 0.6 : 0.72) : 0.45;
    const bx = align === 'left' ? xStart : xStart + maxBarW - w;

    nodes.push(
      el('rect', {
        x: bx,
        y: y - barH / 2,
        width: w,
        height: barH,
        rx: 2,
        fill,
        'fill-opacity': fillOpacity,
        stroke: isDeveloping && lvl.developing ? DS_COLORS.orange : undefined,
        'stroke-width': isDeveloping && lvl.developing ? 1 : undefined,
        'stroke-dasharray': isDeveloping && lvl.developing ? '3 2' : undefined,
      })
    );
  });

  // VAH / VAL / POC reference lines
  const drawRefLine = (price: number, color: string, label: string, dashed: boolean) => {
    const y = toY(price);
    nodes.push(
      el('line', {
        x1: xStart,
        y1: y,
        x2: xStart + maxBarW,
        y2: y,
        stroke: color,
        'stroke-width': dashed ? 1.5 : 2.2,
        'stroke-dasharray': dashed ? '5 4' : undefined,
      })
    );
    if (showLabels) {
      const labelTxt = `${labelPrefix}${label} ${fmtPrice(price, tickSize)}`;
      const pillW = labelTxt.length * 7 + 12;
      nodes.push(
        el('rect', {
          x: xStart + maxBarW - pillW - 4,
          y: y - 18,
          width: pillW,
          height: 16,
          rx: 3,
          fill: DS_COLORS.bg,
          'fill-opacity': 0.92,
          stroke: color,
          'stroke-width': 0.8,
        }),
        el('text', {
          x: xStart + maxBarW - 10,
          y: y - 6,
          fill: color,
          'font-size': 10.5,
          'font-weight': 700,
          'text-anchor': 'end',
          'font-family': FONT_MONO,
        }, undefined, labelTxt)
      );
    }
  };

  drawRefLine(metrics.vahPrice, DS_COLORS.blue, 'VAH', true);
  drawRefLine(metrics.valPrice, DS_COLORS.blue, 'VAL', true);
  drawRefLine(metrics.pocPrice, DS_COLORS.orange, isDeveloping ? 'dPOC' : 'POC', false);

  return { nodes, metrics };
}

// ─── 1. renderCandlestick() ───────────────────────────────────────────────────
export function renderCandlestick(data: CandlestickChartData): ChartRenderResult {
  const candles = data.candles;
  const minP = Math.min(...candles.map((c) => c.low), ...(data.referenceLevels?.map((r) => r.price) ?? [Infinity]));
  const maxP = Math.max(...candles.map((c) => c.high), ...(data.referenceLevels?.map((r) => r.price) ?? [-Infinity]));
  const pad = Math.max((maxP - minP) * 0.14, data.tickSize * 4);

  const plotX = 96;
  const plotY = 160;
  const plotW = 1624;
  const plotH = 740;

  const { nodes: gridNodes, toY } = drawGridAndPriceAxis({
    plotX,
    plotY,
    plotW,
    plotH,
    minPrice: minP - pad,
    maxPrice: maxP + pad,
    tickSize: data.tickSize,
  });

  const refNodes: SvgNode[] = [];
  (data.referenceLevels ?? []).forEach((ref) => {
    const y = toY(ref.price);
    const col = ref.color || DS_COLORS.gray;
    refNodes.push(
      el('line', {
        x1: plotX,
        y1: y,
        x2: plotX + plotW,
        y2: y,
        stroke: col,
        'stroke-width': 1.5,
        'stroke-dasharray': ref.dashed ? '6 5' : undefined,
      }),
      el('text', {
        x: plotX + 12,
        y: y - 7,
        fill: col,
        'font-size': 12,
        'font-weight': 600,
      }, undefined, `${ref.label} (${fmtPrice(ref.price, data.tickSize)})`)
    );
  });

  const candleNodes = drawCandles({
    candles,
    plotX,
    plotW,
    plotBottom: plotY + plotH,
    toY,
  });

  const annNodes = drawAnnotations({
    annotations: data.annotations,
    plotX,
    plotW,
    candleCount: candles.length,
    toY,
  });

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: 'Motor Candlestick OHLC',
    children: [...gridNodes, ...refNodes, ...candleNodes, ...annNodes],
  });

  const last = candles[candles.length - 1];
  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderCandlestick',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Velas OHLC', value: String(candles.length) },
      { label: 'Último cierre', value: last ? fmtPrice(last.close, data.tickSize) : '—' },
      { label: 'Rango total', value: `${fmtPrice(minP, data.tickSize)} – ${fmtPrice(maxP, data.tickSize)}` },
    ],
  };
}

// ─── 2. renderVolumeProfile() ─────────────────────────────────────────────────
export function renderVolumeProfile(data: VolumeProfileData): ChartRenderResult {
  const levels = normalizeVolumeLevels(data.levels);
  const metrics = calculateVolumeProfileMetrics(levels, data.valueAreaPct);
  const candles = data.candles ?? [];
  const allPrices = [
    ...levels.map((l) => l.price),
    ...candles.flatMap((c) => [c.high, c.low]),
    ...(data.priorLevels?.map((l) => l.price) ?? []),
  ];
  const minP = Math.min(...allPrices);
  const maxP = Math.max(...allPrices);
  const pad = Math.max((maxP - minP) * 0.12, data.tickSize * 3);

  const plotX = 96;
  const plotY = 160;
  const plotH = 740;
  const hasPrior = Boolean(data.priorLevels && data.priorLevels.length > 0);
  const candlesW = candles.length > 0 ? (hasPrior ? 820 : 1080) : 0;
  const priorW = hasPrior ? 340 : 0;
  const vpW = candles.length > 0 ? (hasPrior ? 430 : 520) : 1600;
  const totalPlotW = candlesW + priorW + vpW + (hasPrior ? 30 : 20);

  const rightTags = [
    { price: metrics.pocPrice, label: data.isDeveloping ? 'dPOC' : 'POC', color: DS_COLORS.orange },
    { price: metrics.vahPrice, label: 'VAH', color: DS_COLORS.blue },
    { price: metrics.valPrice, label: 'VAL', color: DS_COLORS.blue },
  ];

  const { nodes: gridNodes, toY } = drawGridAndPriceAxis({
    plotX,
    plotY,
    plotW: totalPlotW,
    plotH,
    minPrice: minP - pad,
    maxPrice: maxP + pad,
    tickSize: data.tickSize,
    rightTags,
  });

  const nodes: SvgNode[] = [...gridNodes];

  // Extend POC / VAH / VAL faintly across the entire chart for visual alignment
  const drawGlobalLevel = (price: number, color: string, dashed: boolean) => {
    const y = toY(price);
    nodes.push(
      el('line', {
        x1: plotX,
        y1: y,
        x2: plotX + totalPlotW,
        y2: y,
        stroke: color,
        'stroke-width': dashed ? 1.2 : 1.6,
        'stroke-opacity': 0.55,
        'stroke-dasharray': dashed ? '6 5' : undefined,
      })
    );
  };
  drawGlobalLevel(metrics.vahPrice, DS_COLORS.blue, true);
  drawGlobalLevel(metrics.valPrice, DS_COLORS.blue, true);
  drawGlobalLevel(metrics.pocPrice, DS_COLORS.orange, false);

  if (candles.length > 0) {
    nodes.push(
      ...drawCandles({
        candles,
        plotX,
        plotW: candlesW,
        plotBottom: plotY + plotH,
        toY,
      })
    );
    nodes.push(
      ...drawAnnotations({
        annotations: data.annotations,
        plotX,
        plotW: candlesW,
        candleCount: candles.length,
        toY,
      })
    );
  }

  let nextX = plotX + candlesW + 16;

  // Optional prior closed profile (for Developing / Transitional comparison)
  if (hasPrior && data.priorLevels) {
    const priorRes = drawVolumeProfileBars({
      levels: data.priorLevels,
      xStart: nextX,
      maxBarW: priorW,
      toY,
      tickSize: data.tickSize,
      valueAreaPct: data.valueAreaPct,
      isDeveloping: false,
      align: 'left',
      labelPrefix: 'Prev ',
    });
    nodes.push(...priorRes.nodes);
    nodes.push(
      el('text', {
        x: nextX + priorW / 2,
        y: plotY + 18,
        fill: DS_COLORS.gray,
        'font-size': 12,
        'font-weight': 700,
        'text-anchor': 'middle',
      }, undefined, data.priorLabel || 'Perfil Previo Cerrado')
    );
    nextX += priorW + 20;
  }

  // Main Volume Profile histogram (rightTags already displays POC/VAH/VAL on price axis)
  const vpRes = drawVolumeProfileBars({
    levels,
    xStart: nextX,
    maxBarW: vpW,
    toY,
    tickSize: data.tickSize,
    valueAreaPct: data.valueAreaPct,
    isDeveloping: Boolean(data.isDeveloping),
    align: 'left',
    showLabels: false,
  });
  nodes.push(...vpRes.nodes);

  // Mark LVNs & local POCs for B-Shape / multi-distribution / elongated
  if (data.shape === 'B' || data.shape === 'multi' || data.shape === 'elongated') {
    metrics.lvnPrices.slice(0, 3).forEach((lvn, idx) => {
      const y = toY(lvn);
      nodes.push(
        el('line', {
          x1: nextX,
          y1: y,
          x2: nextX + vpW,
          y2: y,
          stroke: DS_COLORS.amber,
          'stroke-width': 1.4,
          'stroke-dasharray': '4 3',
        }),
        el('text', {
          x: nextX + vpW - 8,
          y: y - 4,
          fill: DS_COLORS.amber,
          'font-size': 11,
          'font-weight': 700,
          'text-anchor': 'end',
          'font-family': FONT_MONO,
        }, undefined, `LVN${idx + 1} ${fmtPrice(lvn, data.tickSize)}`)
      );
    });
    if (data.shape === 'B' || data.shape === 'multi') {
      metrics.localPocs.forEach((lp, idx) => {
        if (Math.abs(lp - metrics.pocPrice) > data.tickSize * 0.5) {
          const y = toY(lp);
          nodes.push(
            el('text', {
              x: nextX + 8,
              y: y + 4,
              fill: DS_COLORS.amber,
              'font-size': 11,
              'font-weight': 700,
              'font-family': FONT_MONO,
            }, undefined, `POC local ${idx + 1}: ${fmtPrice(lp, data.tickSize)}`)
          );
        }
      });
    }
  }

  // Profile shape caption header inside VP panel
  const shapeNames: Record<string, string> = {
    D: 'D-SHAPE · BALANCE',
    P: 'P-SHAPE · ACEPTACIÓN SUPERIOR',
    b: 'b-SHAPE · ACEPTACIÓN INFERIOR',
    B: 'B-SHAPE · DOBLE DISTRIBUCIÓN',
    elongated: 'ELONGATED · TENDENCIA',
    multi: 'MULTI-DISTRIBUTION · HVN/LVN',
    developing: 'DEVELOPING PROFILE · EN FORMACIÓN',
    composite: 'COMPOSITE PROFILE',
    neutral: 'NEUTRAL PROFILE',
  };

  nodes.push(
    el('text', {
      x: nextX + vpW / 2,
      y: plotY + 18,
      fill: data.isDeveloping ? DS_COLORS.orange : DS_COLORS.white,
      'font-size': 13,
      'font-weight': 700,
      'text-anchor': 'middle',
      'letter-spacing': '0.04em',
    }, undefined, data.currentLabel || shapeNames[data.shape] || 'VOLUME PROFILE')
  );

  // Info summary pill inside VP top-left corner (clean unboxed metrics row)
  nodes.push(
    el('text', {
      x: nextX + 8,
      y: plotY + plotH + 24,
      fill: DS_COLORS.gray,
      'font-size': 12,
      'font-family': FONT_MONO,
    }, undefined, `Vol Total: ${fmtNum(metrics.totalVolume)} · VA (${Math.round(metrics.valueAreaPctActual * 100)}%): ${fmtPrice(metrics.valPrice, data.tickSize)}–${fmtPrice(metrics.vahPrice, data.tickSize)}`)
  );

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    biasWarning: data.biasWarning,
    badgeLabel: `VP ${data.shape.toUpperCase()}`,
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderVolumeProfile',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Estructura', value: shapeNames[data.shape] || data.shape },
      { label: data.isDeveloping ? 'dPOC' : 'POC', value: fmtPrice(metrics.pocPrice, data.tickSize) },
      { label: 'VAH / VAL', value: `${fmtPrice(metrics.vahPrice, data.tickSize)} / ${fmtPrice(metrics.valPrice, data.tickSize)}` },
      { label: 'Cobertura VA', value: `${(metrics.valueAreaPctActual * 100).toFixed(1)}%` },
    ],
  };
}

// ─── 3. renderFootprint() ─────────────────────────────────────────────────────
export function renderFootprint(data: FootprintData): ChartRenderResult {
  // Always recompute imbalances from current configurable config so live changes reflect immediately
  const candles: FootprintCandle[] = data.candles.map((c) =>
    computeFootprintCandle(
      {
        index: c.index,
        time: c.time,
        open: c.open,
        high: c.high,
        low: c.low,
        close: c.close,
        note: c.note,
        levels: c.levels.map((l) => ({
          price: l.price,
          bid: l.bid,
          ask: l.ask,
          absorption: l.absorption,
          exhaustion: l.exhaustion,
        })),
      },
      data.config
    )
  );

  const allPrices = candles.flatMap((c) => c.levels.map((l) => l.price));
  const minP = Math.min(...allPrices);
  const maxP = Math.max(...allPrices);
  const tickCount = Math.max(1, Math.round((maxP - minP) / data.tickSize) + 1);

  const plotX = 96;
  const plotY = 176;
  const plotW = 1624;
  const plotH = 684;

  const rowH = Math.min(34, plotH / (tickCount + 1));
  const contentH = rowH * tickCount;
  const topOffset = plotY + (plotH - contentH) / 2;

  const priceToRowY = (p: number) => {
    const stepsFromTop = Math.round((maxP - p) / data.tickSize);
    return topOffset + stepsFromTop * rowH;
  };

  const nodes: SvgNode[] = [];

  // Config banner above Footprint matrix
  nodes.push(
    el('text', {
      x: plotX,
      y: 156,
      fill: DS_COLORS.gray,
      'font-size': 13,
      'font-family': FONT_MONO,
    }, undefined, `Parámetros Imbalance: Ratio ≥ ${data.config.imbalanceRatio.toFixed(1)}x · MinVol ${data.config.minVolume} · Stacked ≥ ${data.config.stackedMinLevels} niveles consecutivos`)
  );

  // Horizontal price rows + right price ladder
  for (let s = 0; s < tickCount; s++) {
    const p = maxP - s * data.tickSize;
    const y = topOffset + s * rowH;
    nodes.push(
      el('line', {
        x1: plotX,
        y1: y + rowH / 2,
        x2: plotX + plotW,
        y2: y + rowH / 2,
        stroke: DS_COLORS.grid,
        'stroke-width': 1,
      }),
      el('text', {
        x: plotX + plotW + 14,
        y: y + rowH / 2 + 4,
        fill: DS_COLORS.muted,
        'font-size': 12,
        'font-family': FONT_MONO,
      }, undefined, fmtPrice(p, data.tickSize))
    );
  }

  const slotW = plotW / Math.max(1, candles.length);
  const cellW = Math.min(280, slotW * 0.78);

  candles.forEach((c, idx) => {
    const cx = plotX + slotW * (idx + 0.5);
    const leftX = cx - cellW / 2;
    const isBull = c.close >= c.open;
    const barCol = isBull ? DS_COLORS.bull : DS_COLORS.bear;

    // Candle spine on left edge of footprint box
    const yTop = priceToRowY(c.high);
    const yBot = priceToRowY(c.low) + rowH;
    const yOpen = priceToRowY(c.open) + rowH / 2;
    const yClose = priceToRowY(c.close) + rowH / 2;
    nodes.push(
      el('line', {
        x1: leftX - 14,
        y1: yTop,
        x2: leftX - 14,
        y2: yBot,
        stroke: barCol,
        'stroke-width': 2,
      }),
      el('rect', {
        x: leftX - 20,
        y: Math.min(yOpen, yClose),
        width: 12,
        height: Math.max(6, Math.abs(yClose - yOpen)),
        rx: 2,
        fill: barCol,
      })
    );

    const maxLvlVol = Math.max(1, ...c.levels.map((l) => l.volume));

    // Levels Bid x Ask + Delta
    c.levels.forEach((lvl) => {
      const ry = priceToRowY(lvl.price);
      const volRatio = lvl.volume / maxLvlVol;

      // Background heatmap cell
      nodes.push(
        el('rect', {
          x: leftX,
          y: ry + 1,
          width: cellW,
          height: rowH - 2,
          rx: 3,
          fill: lvl.absorption ? DS_COLORS.orange : '#232D40',
          'fill-opacity': lvl.absorption ? 0.24 : 0.35 + volRatio * 0.4,
          stroke: lvl.isCandlePoc
            ? DS_COLORS.orange
            : lvl.absorption
            ? DS_COLORS.amber
            : DS_COLORS.border,
          'stroke-width': lvl.isCandlePoc ? 2 : 1,
        })
      );

      // Bid value (left)
      nodes.push(
        el('text', {
          x: leftX + cellW * 0.24,
          y: ry + rowH / 2 + 4,
          fill: lvl.sellImbalance ? DS_COLORS.bear : DS_COLORS.gray,
          'font-size': 13,
          'font-weight': lvl.sellImbalance ? 700 : 500,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.bid))
      );

      // Divider "x"
      nodes.push(
        el('text', {
          x: leftX + cellW * 0.44,
          y: ry + rowH / 2 + 4,
          fill: DS_COLORS.muted,
          'font-size': 11,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, '×')
      );

      // Ask value (center-right)
      nodes.push(
        el('text', {
          x: leftX + cellW * 0.64,
          y: ry + rowH / 2 + 4,
          fill: lvl.buyImbalance ? DS_COLORS.bull : DS_COLORS.white,
          'font-size': 13,
          'font-weight': lvl.buyImbalance ? 700 : 600,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.ask))
      );

      // Delta per level
      if (data.config.showDeltaPerLevel) {
        const dCol = lvl.delta > 0 ? DS_COLORS.bull : lvl.delta < 0 ? DS_COLORS.bear : DS_COLORS.muted;
        nodes.push(
          el('text', {
            x: leftX + cellW - 10,
            y: ry + rowH / 2 + 4,
            fill: dCol,
            'font-size': 11,
            'font-weight': 600,
            'text-anchor': 'end',
            'font-family': FONT_MONO,
          }, undefined, lvl.delta > 0 ? `+${lvl.delta}` : String(lvl.delta))
        );
      }

      if (lvl.absorption) {
        nodes.push(
          el('text', {
            x: leftX + cellW + 8,
            y: ry + rowH / 2 + 4,
            fill: DS_COLORS.orange,
            'font-size': 11,
            'font-weight': 700,
          }, undefined, 'ABS')
        );
      }
      if (lvl.exhaustion) {
        nodes.push(
          el('text', {
            x: leftX + cellW + 8,
            y: ry + rowH / 2 + 4,
            fill: DS_COLORS.amber,
            'font-size': 11,
            'font-weight': 700,
          }, undefined, 'EXH')
        );
      }
    });

    // Stacked imbalance bracket on right side of candle
    (c.stackedZones ?? []).forEach((sz) => {
      const y1 = priceToRowY(sz.endPrice) + 2;
      const y2 = priceToRowY(sz.startPrice) + rowH - 2;
      const col = sz.direction === 'buy' ? DS_COLORS.bull : DS_COLORS.bear;
      const bx = leftX + cellW + 10;
      nodes.push(
        el('path', {
          d: `M ${bx} ${y1} L ${bx + 10} ${y1} L ${bx + 10} ${y2} L ${bx} ${y2}`,
          fill: 'none',
          stroke: col,
          'stroke-width': 2.5,
        }),
        el('text', {
          x: bx + 16,
          y: (y1 + y2) / 2 + 4,
          fill: col,
          'font-size': 12,
          'font-weight': 700,
        }, undefined, sz.label)
      );
    });

    // Candle note above
    if (c.note) {
      nodes.push(
        el('text', {
          x: cx,
          y: yTop - 12,
          fill: DS_COLORS.orange,
          'font-size': 12,
          'font-weight': 700,
          'text-anchor': 'middle',
        }, undefined, c.note)
      );
    }

    // Footer summary per Footprint candle (Time, Total Volume, Total Delta)
    const footerY = plotY + plotH + 14;
    const dCol = c.totalDelta >= 0 ? DS_COLORS.bull : DS_COLORS.bear;
    nodes.push(
      el('rect', {
        x: leftX,
        y: footerY,
        width: cellW,
        height: 46,
        rx: 4,
        fill: '#151B26',
        stroke: DS_COLORS.border,
        'stroke-width': 1,
      }),
      el('text', {
        x: cx,
        y: footerY + 17,
        fill: DS_COLORS.gray,
        'font-size': 12,
        'font-weight': 600,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, `${c.time} · Vol ${fmtNum(c.totalVolume)}`),
      el('text', {
        x: cx,
        y: footerY + 36,
        fill: dCol,
        'font-size': 13,
        'font-weight': 700,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, `Δ ${c.totalDelta >= 0 ? '+' : ''}${c.totalDelta} · POC ${fmtPrice(c.pocPrice, data.tickSize)}`)
    );
  });

  const stackedTotal = candles.reduce((acc, c) => acc + (c.stackedZones?.length ?? 0), 0);
  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: `Footprint ${data.config.imbalanceRatio.toFixed(1)}x`,
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderFootprint',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Velas Footprint', value: String(candles.length) },
      { label: 'Ratio Imbalance', value: `${data.config.imbalanceRatio.toFixed(1)}x` },
      { label: 'Stacked Detectados', value: String(stackedTotal) },
    ],
  };
}

// ─── 4 & 5. renderDelta() & renderCVD() ───────────────────────────────────────
export function renderDelta(data: DeltaCvdData): ChartRenderResult {
  return renderDeltaCvdInternal(data, 'delta');
}

export function renderCVD(data: DeltaCvdData): ChartRenderResult {
  return renderDeltaCvdInternal(data, 'cvd');
}

function renderDeltaCvdInternal(data: DeltaCvdData, mode: 'delta' | 'cvd'): ChartRenderResult {
  const series = data.series;
  const candles = data.candles ?? [];
  const plotX = 96;
  const plotW = 1624;

  // Top Price Panel
  const priceTop = 156;
  const priceH = 420;
  const minP = Math.min(...series.map((s) => s.priceLow), ...candles.map((c) => c.low));
  const maxP = Math.max(...series.map((s) => s.priceHigh), ...candles.map((c) => c.high));
  const pPad = Math.max((maxP - minP) * 0.14, 0.5);

  const { nodes: priceGrid, toY: priceToY } = drawGridAndPriceAxis({
    plotX,
    plotY: priceTop,
    plotW,
    plotH: priceH,
    minPrice: minP - pPad,
    maxPrice: maxP + pPad,
    tickSize: 0.5,
  });

  const nodes: SvgNode[] = [...priceGrid];

  if (candles.length > 0) {
    nodes.push(
      ...drawCandles({
        candles,
        plotX,
        plotW,
        plotBottom: priceTop + priceH,
        toY: priceToY,
        showTimeAxis: false,
      })
    );
  }

  // Bottom Delta + CVD Panel
  const cvdTop = 612;
  const cvdH = 290;
  const maxAbsDelta = Math.max(100, ...series.map((s) => Math.abs(s.delta)));
  const cvdVals = series.map((s) => s.cvd);
  const minCvd = Math.min(0, ...cvdVals);
  const maxCvd = Math.max(0, ...cvdVals);
  const cvdPad = Math.max((maxCvd - minCvd) * 0.15, 100);
  const cvdScaler = buildLinearScaler(minCvd - cvdPad, maxCvd + cvdPad, cvdTop, cvdTop + cvdH);

  nodes.push(
    el('rect', {
      x: plotX,
      y: cvdTop,
      width: plotW,
      height: cvdH,
      fill: '#171E2B',
      stroke: DS_COLORS.border,
      'stroke-width': 1,
    }),
    el('text', {
      x: plotX + 14,
      y: cvdTop + 22,
      fill: DS_COLORS.orange,
      'font-size': 12,
      'font-weight': 700,
    }, undefined, mode === 'delta' ? 'DELTA POR VELA' : 'DELTA POR VELA + CUMULATIVE VOLUME DELTA (CVD)')
  );

  // Zero baseline for delta histogram
  const deltaMidY = cvdTop + cvdH * 0.55;
  nodes.push(
    el('line', {
      x1: plotX,
      y1: deltaMidY,
      x2: plotX + plotW,
      y2: deltaMidY,
      stroke: DS_COLORS.border,
      'stroke-width': 1,
      'stroke-dasharray': '4 4',
    })
  );

  const slotW = plotW / Math.max(1, series.length);
  const barW = Math.max(12, Math.min(36, slotW * 0.46));

  const cvdPoints: Array<{ x: number; y: number }> = [];

  series.forEach((pt, i) => {
    const cx = plotX + slotW * (i + 0.5);
    const dHeight = (Math.abs(pt.delta) / maxAbsDelta) * (cvdH * 0.36);
    const isPos = pt.delta >= 0;
    const dCol = isPos ? DS_COLORS.bull : DS_COLORS.bear;

    // Delta bar
    nodes.push(
      el('rect', {
        x: cx - barW / 2,
        y: isPos ? deltaMidY - dHeight : deltaMidY,
        width: barW,
        height: Math.max(3, dHeight),
        rx: 2,
        fill: dCol,
        'fill-opacity': 0.5,
      }),
      el('text', {
        x: cx,
        y: isPos ? deltaMidY - dHeight - 6 : deltaMidY + dHeight + 14,
        fill: dCol,
        'font-size': 11,
        'font-weight': 600,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, isPos ? `+${pt.delta}` : String(pt.delta))
    );

    const cy = cvdScaler.toY(pt.cvd);
    cvdPoints.push({ x: cx, y: cy });

    // Time label
    nodes.push(
      el('text', {
        x: cx,
        y: cvdTop + cvdH + 22,
        fill: DS_COLORS.muted,
        'font-size': 12,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, pt.time)
    );
  });

  // CVD Polyline
  if (mode === 'cvd' && cvdPoints.length > 1) {
    const pathD = cvdPoints.map((p, idx) => `${idx === 0 ? 'M' : 'L'} ${p.x} ${p.y}`).join(' ');
    nodes.push(
      el('path', {
        d: pathD,
        fill: 'none',
        stroke: DS_COLORS.orange,
        'stroke-width': 3,
      })
    );
    cvdPoints.forEach((p, i) => {
      nodes.push(
        el('circle', {
          cx: p.x,
          cy: p.y,
          r: 4.5,
          fill: DS_COLORS.orange,
          stroke: DS_COLORS.bg,
          'stroke-width': 1.5,
        })
      );
      if (series[i].swing) {
        nodes.push(
          el('text', {
            x: p.x,
            y: p.y - 12,
            fill: DS_COLORS.white,
            'font-size': 11,
            'font-weight': 700,
            'text-anchor': 'middle',
            'font-family': FONT_MONO,
          }, undefined, `CVD ${series[i].cvd}`)
        );
      }
    });
  }

  // Divergence comparison lines across price & CVD panels
  if (data.divergence) {
    const { startIndex, endIndex, label, explanation } = data.divergence;
    const sPt = series[startIndex];
    const ePt = series[endIndex];
    if (sPt && ePt) {
      const x1 = plotX + slotW * (startIndex + 0.5);
      const x2 = plotX + slotW * (endIndex + 0.5);
      const py1 = priceToY(sPt.priceHigh);
      const py2 = priceToY(ePt.priceHigh);
      const cy1 = cvdScaler.toY(sPt.cvd);
      const cy2 = cvdScaler.toY(ePt.cvd);

      nodes.push(
        // Price Higher High line
        el('line', {
          x1,
          y1: py1,
          x2,
          y2: py2,
          stroke: DS_COLORS.bull,
          'stroke-width': 2.5,
          'stroke-dasharray': '7 4',
        }),
        el('text', {
          x: (x1 + x2) / 2,
          y: Math.min(py1, py2) - 12,
          fill: DS_COLORS.bull,
          'font-size': 13,
          'font-weight': 700,
          'text-anchor': 'middle',
        }, undefined, `Precio: Higher High (${fmtPrice(sPt.priceHigh, 0.5)} → ${fmtPrice(ePt.priceHigh, 0.5)})`),
        // CVD Lower High line
        el('line', {
          x1,
          y1: cy1,
          x2,
          y2: cy2,
          stroke: DS_COLORS.bear,
          'stroke-width': 2.5,
          'stroke-dasharray': '7 4',
        }),
        el('text', {
          x: (x1 + x2) / 2,
          y: Math.min(cy1, cy2) - 10,
          fill: DS_COLORS.bear,
          'font-size': 13,
          'font-weight': 700,
          'text-anchor': 'middle',
        }, undefined, `${label} (${sPt.cvd} → ${ePt.cvd})`),
        el('text', {
          x: plotX + plotW - 14,
          y: cvdTop + 22,
          fill: DS_COLORS.gray,
          'font-size': 12,
          'text-anchor': 'end',
        }, undefined, explanation.slice(0, 95))
      );
    }
  }

  // CVD Right axis scale
  const cvdTicks = generateTicks(minCvd, maxCvd, 5);
  cvdTicks.forEach((t) => {
    const y = cvdScaler.toY(t);
    nodes.push(
      el('text', {
        x: plotX + plotW + 14,
        y: y + 4,
        fill: DS_COLORS.muted,
        'font-size': 12,
        'font-family': FONT_MONO,
      }, undefined, String(Math.round(t)))
    );
  });

  const lastCvd = series[series.length - 1]?.cvd ?? 0;
  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: mode === 'delta' ? 'Delta' : 'Delta + CVD',
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: mode === 'delta' ? 'renderDelta' : 'renderCVD',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'CVD Inicial', value: String(data.initialCvd) },
      { label: 'CVD Final', value: String(lastCvd) },
      { label: 'Estado Flujo', value: data.divergence ? data.divergence.label : 'Confirmación' },
    ],
  };
}

// ─── 6. renderDOM() ───────────────────────────────────────────────────────────
export function renderDOM(data: DOMData): ChartRenderResult {
  const levels = [...data.levels].sort((a, b) => b.price - a.price);
  const startX = 90;
  const startY = 178;
  const totalW = 1740;
  const rowH = Math.min(40, 740 / Math.max(1, levels.length));

  // Columns: Pulling/Stacking Bid | Passive Bid | Price | Passive Ask | Pulling/Stacking Ask | Executed Tape (Bid x Ask) | Notes
  const cols = {
    bidChg: { x: startX, w: 140, label: 'Δ BID (Pull/Stack)' },
    bid: { x: startX + 145, w: 290, label: 'LIQUIDEZ PASIVA BID' },
    price: { x: startX + 440, w: 150, label: 'PRECIO' },
    ask: { x: startX + 595, w: 290, label: 'LIQUIDEZ PASIVA ASK' },
    askChg: { x: startX + 890, w: 140, label: 'Δ ASK (Pull/Stack)' },
    tape: { x: startX + 1055, w: 300, label: 'VOLUMEN EJECUTADO (TAPE)' },
    notes: { x: startX + 1370, w: 370, label: 'LECTURA ESTRUCTURAL' },
  };

  const nodes: SvgNode[] = [];

  // Separation banner emphasizing Passive Book vs Executed Tape
  nodes.push(
    el('rect', {
      x: cols.bidChg.x,
      y: 138,
      width: 1030,
      height: 26,
      rx: 4,
      fill: '#182234',
      stroke: DS_COLORS.blue,
      'stroke-width': 1,
    }),
    el('text', {
      x: cols.bidChg.x + 515,
      y: 155,
      fill: DS_COLORS.blue,
      'font-size': 12,
      'font-weight': 700,
      'text-anchor': 'middle',
      'letter-spacing': '0.06em',
    }, undefined, 'LIBRO PASIVO · ÓRDENES LÍMITE EN REPOSO (CANCELABLES)'),

    el('rect', {
      x: cols.tape.x,
      y: 138,
      width: 300,
      height: 26,
      rx: 4,
      fill: '#231C1E',
      stroke: DS_COLORS.orange,
      'stroke-width': 1,
    }),
    el('text', {
      x: cols.tape.x + 150,
      y: 155,
      fill: DS_COLORS.orange,
      'font-size': 12,
      'font-weight': 700,
      'text-anchor': 'middle',
      'letter-spacing': '0.06em',
    }, undefined, 'EJECUTADO (IRREVERSIBLE)')
  );

  // Column headers
  Object.values(cols).forEach((c) => {
    nodes.push(
      el('text', {
        x: c.x + c.w / 2,
        y: startY + 14,
        fill: DS_COLORS.gray,
        'font-size': 11,
        'font-weight': 700,
        'text-anchor': 'middle',
        'letter-spacing': '0.04em',
      }, undefined, c.label)
    );
  });

  const maxPassive = Math.max(1, ...levels.map((l) => Math.max(l.bidSize, l.askSize)));
  const maxTape = Math.max(1, ...levels.map((l) => l.executedBid + l.executedAsk));

  levels.forEach((lvl, idx) => {
    const y = startY + 26 + idx * rowH;
    const isLast = Math.abs(lvl.price - data.lastPrice) < data.tickSize * 0.25;
    const isWall = lvl.tag === 'wall_ask' || lvl.tag === 'wall_bid';

    nodes.push(
      el('rect', {
        x: startX,
        y,
        width: totalW,
        height: rowH - 3,
        rx: 3,
        fill: isLast ? '#273247' : isWall ? '#22283A' : '#18202F',
        stroke: isLast ? DS_COLORS.orange : isWall ? DS_COLORS.amber : DS_COLORS.grid,
        'stroke-width': isLast ? 1.5 : 1,
      })
    );

    // Bid change (pulling/stacking)
    if (lvl.bidChange !== 0) {
      const col = lvl.bidChange > 0 ? DS_COLORS.bull : DS_COLORS.amber;
      nodes.push(
        el('text', {
          x: cols.bidChg.x + cols.bidChg.w / 2,
          y: y + rowH / 2 + 3,
          fill: col,
          'font-size': 12,
          'font-weight': 700,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, lvl.bidChange > 0 ? `+${lvl.bidChange}` : String(lvl.bidChange))
      );
    }

    // Passive Bid bar (right-aligned toward price)
    if (lvl.bidSize > 0) {
      const bw = Math.max(8, (lvl.bidSize / maxPassive) * (cols.bid.w - 75));
      nodes.push(
        el('rect', {
          x: cols.bid.x + cols.bid.w - bw - 4,
          y: y + 4,
          width: bw,
          height: rowH - 11,
          rx: 2,
          fill: DS_COLORS.bull,
          'fill-opacity': lvl.tag === 'wall_bid' ? 0.65 : 0.35,
        }),
        el('text', {
          x: cols.bid.x + cols.bid.w - 12,
          y: y + rowH / 2 + 3,
          fill: DS_COLORS.white,
          'font-size': 13,
          'font-weight': 700,
          'text-anchor': 'end',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.bidSize))
      );
    }

    // Price column
    nodes.push(
      el('text', {
        x: cols.price.x + cols.price.w / 2,
        y: y + rowH / 2 + 3,
        fill: isLast ? DS_COLORS.orange : DS_COLORS.white,
        'font-size': 13,
        'font-weight': 700,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, fmtPrice(lvl.price, data.tickSize))
    );

    // Passive Ask bar (left-aligned away from price)
    if (lvl.askSize > 0) {
      const aw = Math.max(8, (lvl.askSize / maxPassive) * (cols.ask.w - 75));
      nodes.push(
        el('rect', {
          x: cols.ask.x + 4,
          y: y + 4,
          width: aw,
          height: rowH - 11,
          rx: 2,
          fill: DS_COLORS.bear,
          'fill-opacity': lvl.tag === 'wall_ask' ? 0.72 : 0.35,
        }),
        el('text', {
          x: cols.ask.x + 12,
          y: y + rowH / 2 + 3,
          fill: DS_COLORS.white,
          'font-size': 13,
          'font-weight': 700,
          'text-anchor': 'start',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.askSize))
      );
    }

    // Ask change
    if (lvl.askChange !== 0) {
      const col = lvl.askChange > 0 ? DS_COLORS.bear : DS_COLORS.amber;
      nodes.push(
        el('text', {
          x: cols.askChg.x + cols.askChg.w / 2,
          y: y + rowH / 2 + 3,
          fill: col,
          'font-size': 12,
          'font-weight': 700,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, lvl.askChange > 0 ? `+${lvl.askChange}` : String(lvl.askChange))
      );
    }

    // Executed tape bar & values
    const totTape = lvl.executedBid + lvl.executedAsk;
    if (totTape > 0) {
      const tw = Math.max(6, (totTape / maxTape) * (cols.tape.w - 130));
      nodes.push(
        el('rect', {
          x: cols.tape.x + 8,
          y: y + 6,
          width: tw,
          height: rowH - 15,
          rx: 2,
          fill: lvl.executedAsk >= lvl.executedBid ? DS_COLORS.bull : DS_COLORS.bear,
          'fill-opacity': 0.35,
        }),
        el('text', {
          x: cols.tape.x + cols.tape.w - 10,
          y: y + rowH / 2 + 3,
          fill: DS_COLORS.gray,
          'font-size': 12,
          'font-weight': 600,
          'text-anchor': 'end',
          'font-family': FONT_MONO,
        }, undefined, `${lvl.executedBid} × ${lvl.executedAsk}`)
      );
    }

    // Notes
    if (lvl.note) {
      const noteCol =
        lvl.tag === 'wall_ask' || lvl.tag === 'wall_bid'
          ? DS_COLORS.amber
          : lvl.tag === 'absorption'
          ? DS_COLORS.orange
          : lvl.tag === 'pulling'
          ? DS_COLORS.blue
          : DS_COLORS.white;
      nodes.push(
        el('text', {
          x: cols.notes.x + 8,
          y: y + rowH / 2 + 3,
          fill: noteCol,
          'font-size': 12,
          'font-weight': 600,
        }, undefined, lvl.note)
      );
    }
  });

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.snapshotTime,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: 'DOM Pasivo vs Tape',
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderDOM',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Best Bid / Ask', value: `${fmtPrice(data.bestBid, data.tickSize)} / ${fmtPrice(data.bestAsk, data.tickSize)}` },
      { label: 'Último cruce', value: fmtPrice(data.lastPrice, data.tickSize) },
      { label: 'Niveles DOM', value: String(levels.length) },
    ],
  };
}

// ─── 7. renderCompositeProfile() ──────────────────────────────────────────────
export function renderCompositeProfile(data: CompositeProfileData): ChartRenderResult {
  const compositeLevels = buildCompositeLevels(data.sessions.map((s) => s.levels));
  const compMetrics = calculateVolumeProfileMetrics(compositeLevels, data.valueAreaPct);

  const allPrices = compositeLevels.map((l) => l.price);
  const minP = Math.min(...allPrices);
  const maxP = Math.max(...allPrices);
  const pad = Math.max((maxP - minP) * 0.1, data.tickSize * 2);

  const plotX = 96;
  const plotY = 165;
  const plotH = 735;
  const plotW = 1624;

  const { nodes: gridNodes, toY } = drawGridAndPriceAxis({
    plotX,
    plotY,
    plotW,
    plotH,
    minPrice: minP - pad,
    maxPrice: maxP + pad,
    tickSize: data.tickSize,
    rightTags: [
      { price: compMetrics.pocPrice, label: 'cPOC', color: DS_COLORS.orange },
      { price: compMetrics.vahPrice, label: 'cVAH', color: DS_COLORS.blue },
      { price: compMetrics.valPrice, label: 'cVAL', color: DS_COLORS.blue },
    ],
  });

  const nodes: SvgNode[] = [...gridNodes];
  const sessionCount = data.sessions.length;
  const sessionColW = Math.floor(1040 / Math.max(1, sessionCount)) - 20;
  const sessionPocs: Array<{ x: number; y: number; poc: number }> = [];

  data.sessions.forEach((sess, idx) => {
    const sx = plotX + idx * (sessionColW + 20);
    const res = drawVolumeProfileBars({
      levels: sess.levels,
      xStart: sx,
      maxBarW: sessionColW,
      toY,
      tickSize: data.tickSize,
      valueAreaPct: data.valueAreaPct,
      align: 'left',
    });
    nodes.push(...res.nodes);
    nodes.push(
      el('text', {
        x: sx + sessionColW / 2,
        y: plotY + 18,
        fill: DS_COLORS.white,
        'font-size': 13,
        'font-weight': 700,
        'text-anchor': 'middle',
      }, undefined, `${sess.label} · ${sess.dateLabel}`),
      el('text', {
        x: sx + sessionColW / 2,
        y: plotY + plotH + 24,
        fill: DS_COLORS.gray,
        'font-size': 12,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, `POC ${fmtPrice(res.metrics.pocPrice, data.tickSize)} · VA ${fmtPrice(res.metrics.valPrice, data.tickSize)}–${fmtPrice(res.metrics.vahPrice, data.tickSize)}`)
    );
    sessionPocs.push({
      x: sx + sessionColW * 0.5,
      y: toY(res.metrics.pocPrice),
      poc: res.metrics.pocPrice,
    });
  });

  // Value Migration connecting arrows across Session POCs
  for (let i = 0; i < sessionPocs.length - 1; i++) {
    const a = sessionPocs[i];
    const b = sessionPocs[i + 1];
    nodes.push(
      el('line', {
        x1: a.x,
        y1: a.y,
        x2: b.x,
        y2: b.y,
        stroke: DS_COLORS.orange,
        'stroke-width': 2.5,
        'stroke-dasharray': '6 4',
      }),
      el('circle', { cx: a.x, cy: a.y, r: 5, fill: DS_COLORS.orange }),
      el('circle', { cx: b.x, cy: b.y, r: 5, fill: DS_COLORS.orange })
    );
  }

  // Migration callout banner
  nodes.push(
    el('text', {
      x: plotX + 520,
      y: plotY + 42,
      fill: DS_COLORS.orange,
      'font-size': 13,
      'font-weight': 700,
      'text-anchor': 'middle',
    }, undefined, data.migrationLabel)
  );

  // Composite combined profile on the right
  const compX = plotX + 1090;
  const compW = 520;
  const compRes = drawVolumeProfileBars({
    levels: compositeLevels,
    xStart: compX,
    maxBarW: compW,
    toY,
    tickSize: data.tickSize,
    valueAreaPct: data.valueAreaPct,
    align: 'left',
    labelPrefix: 'Comp ',
  });
  nodes.push(...compRes.nodes);
  nodes.push(
    el('text', {
      x: compX + compW / 2,
      y: plotY + 18,
      fill: DS_COLORS.orange,
      'font-size': 14,
      'font-weight': 700,
      'text-anchor': 'middle',
      'letter-spacing': '0.04em',
    }, undefined, 'COMPOSITE PROFILE ACUMULADO'),
    el('text', {
      x: compX + compW / 2,
      y: plotY + plotH + 24,
      fill: DS_COLORS.gray,
      'font-size': 12,
      'text-anchor': 'middle',
      'font-family': FONT_MONO,
    }, undefined, `Vol Acumulado: ${fmtNum(compMetrics.totalVolume)} · Composite POC ${fmtPrice(compMetrics.pocPrice, data.tickSize)}`)
  );

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: `${data.sessions.length} Sesiones`,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: 'Composite Profile',
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderCompositeProfile',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Sesiones', value: String(data.sessions.length) },
      { label: 'Composite POC', value: fmtPrice(compMetrics.pocPrice, data.tickSize) },
      { label: 'Migración', value: data.migrationLabel },
    ],
  };
}

// ─── 8. renderAuctionStructure() ──────────────────────────────────────────────
export function renderAuctionStructure(data: AuctionStructureData): ChartRenderResult {
  const levels = normalizeVolumeLevels(data.profileLevels);
  const metrics = calculateVolumeProfileMetrics(levels, data.valueAreaPct);
  const allPrices = [
    ...data.candles.flatMap((c) => [c.high, c.low]),
    ...levels.map((l) => l.price),
    ...(data.ibHigh ? [data.ibHigh] : []),
    ...(data.ibLow ? [data.ibLow] : []),
    ...(data.pdVah ? [data.pdVah] : []),
    ...(data.pdVal ? [data.pdVal] : []),
  ];
  const minP = Math.min(...allPrices);
  const maxP = Math.max(...allPrices);
  const pad = Math.max((maxP - minP) * 0.14, data.tickSize * 3);

  const plotX = 96;
  const plotY = 160;
  const plotH = 740;
  const candlesW = 1120;
  const vpW = 480;
  const totalPlotW = candlesW + vpW + 24;

  const rightTags = [
    { price: metrics.pocPrice, label: 'POC', color: DS_COLORS.orange },
    ...(data.ibHigh ? [{ price: data.ibHigh, label: 'IBH', color: DS_COLORS.blue }] : []),
    ...(data.ibLow ? [{ price: data.ibLow, label: 'IBL', color: DS_COLORS.blue }] : []),
  ];

  const { nodes: gridNodes, toY } = drawGridAndPriceAxis({
    plotX,
    plotY,
    plotW: totalPlotW,
    plotH,
    minPrice: minP - pad,
    maxPrice: maxP + pad,
    tickSize: data.tickSize,
    rightTags,
  });

  const nodes: SvgNode[] = [...gridNodes];

  // Previous Day Value Area (pdVAH / pdPOC / pdVAL)
  if (data.pdVah !== undefined && data.pdVal !== undefined) {
    const drawPdLine = (price: number, label: string) => {
      const y = toY(price);
      nodes.push(
        el('line', {
          x1: plotX,
          y1: y,
          x2: plotX + candlesW,
          y2: y,
          stroke: DS_COLORS.muted,
          'stroke-width': 1.2,
          'stroke-dasharray': '3 4',
        }),
        el('text', {
          x: plotX + candlesW - 10,
          y: y - 5,
          fill: DS_COLORS.gray,
          'font-size': 11,
          'text-anchor': 'end',
          'font-family': FONT_MONO,
        }, undefined, `${label} ${fmtPrice(price, data.tickSize)}`)
      );
    };
    drawPdLine(data.pdVah, 'pdVAH');
    if (data.pdPoc !== undefined) drawPdLine(data.pdPoc, 'pdPOC');
    drawPdLine(data.pdVal, 'pdVAL');
  }

  // Initial Balance Box
  if (data.ibHigh !== undefined && data.ibLow !== undefined) {
    const yHigh = toY(data.ibHigh);
    const yLow = toY(data.ibLow);
    nodes.push(
      el('line', { x1: plotX, y1: yHigh, x2: plotX + totalPlotW, y2: yHigh, stroke: DS_COLORS.blue, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }),
      el('line', { x1: plotX, y1: yLow, x2: plotX + totalPlotW, y2: yLow, stroke: DS_COLORS.blue, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' })
    );
  }

  // Single Prints band
  if (data.singlePrintRange) {
    const y1 = toY(Math.max(data.singlePrintRange[0], data.singlePrintRange[1]));
    const y2 = toY(Math.min(data.singlePrintRange[0], data.singlePrintRange[1]));
    nodes.push(
      el('rect', {
        x: plotX,
        y: y1,
        width: candlesW + vpW + 24,
        height: Math.max(8, y2 - y1),
        fill: DS_COLORS.amber,
        'fill-opacity': 0.1,
      }),
      el('text', {
        x: plotX + candlesW - 12,
        y: (y1 + y2) / 2 + 4,
        fill: DS_COLORS.amber,
        'font-size': 12,
        'font-weight': 700,
        'text-anchor': 'end',
      }, undefined, 'SINGLE PRINTS · DESPLAZAMIENTO RÁPIDO')
    );
  }

  nodes.push(
    ...drawCandles({
      candles: data.candles,
      plotX,
      plotW: candlesW,
      plotBottom: plotY + plotH,
      toY,
    }),
    ...drawAnnotations({
      annotations: data.annotations,
      plotX,
      plotW: candlesW,
      candleCount: data.candles.length,
      toY,
    })
  );

  // Companion Volume Profile
  const vpRes = drawVolumeProfileBars({
    levels,
    xStart: plotX + candlesW + 20,
    maxBarW: vpW,
    toY,
    tickSize: data.tickSize,
    valueAreaPct: data.valueAreaPct,
    align: 'left',
    showLabels: false,
  });
  nodes.push(...vpRes.nodes);

  // Legend row inside top of plot
  if (data.legendItems && data.legendItems.length > 0) {
    let lx = plotX + 12;
    data.legendItems.forEach((item) => {
      nodes.push(
        el('rect', { x: lx, y: plotY + 6, width: 10, height: 10, rx: 2, fill: item.color }),
        el('text', {
          x: lx + 16,
          y: plotY + 15,
          fill: DS_COLORS.gray,
          'font-size': 12,
          'font-weight': 600,
        }, undefined, `${item.label}: ${item.detail}`)
      );
      lx += Math.max(240, (item.label.length + item.detail.length) * 6.8 + 44);
    });
  }

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: 'Auction Market Theory',
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderAuctionStructure',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'Concepto AMT', value: data.concept },
      { label: 'POC', value: fmtPrice(metrics.pocPrice, data.tickSize) },
      { label: 'IB Range', value: data.ibHigh && data.ibLow ? `${fmtPrice(data.ibLow, data.tickSize)}–${fmtPrice(data.ibHigh, data.tickSize)}` : '—' },
    ],
  };
}

// ─── 9. renderCombinedChart() ─────────────────────────────────────────────────
export function renderCombinedChart(data: CombinedChartData): ChartRenderResult {
  const levels = normalizeVolumeLevels(data.profileLevels);
  const metrics = calculateVolumeProfileMetrics(levels, data.valueAreaPct);
  const minP = Math.min(...data.candles.map((c) => c.low), ...levels.map((l) => l.price));
  const maxP = Math.max(...data.candles.map((c) => c.high), ...levels.map((l) => l.price));
  const pad = Math.max((maxP - minP) * 0.14, data.tickSize * 2);

  // Left-Top: Candles + Volume Profile | Left-Bottom: Delta + CVD | Right: Footprint Zoom
  const leftX = 80;
  const priceTop = 160;
  const priceH = 440;
  const candleW = 790;
  const vpW = 280;
  const leftTotalW = candleW + vpW + 16;

  const { nodes: gridNodes, toY } = drawGridAndPriceAxis({
    plotX: leftX,
    plotY: priceTop,
    plotW: leftTotalW,
    plotH: priceH,
    minPrice: minP - pad,
    maxPrice: maxP + pad,
    tickSize: data.tickSize,
    rightTags: [{ price: metrics.pocPrice, label: 'POC', color: DS_COLORS.orange }],
  });

  const nodes: SvgNode[] = [...gridNodes];

  // Global POC line
  nodes.push(
    el('line', {
      x1: leftX,
      y1: toY(metrics.pocPrice),
      x2: leftX + leftTotalW,
      y2: toY(metrics.pocPrice),
      stroke: DS_COLORS.orange,
      'stroke-width': 1.8,
      'stroke-dasharray': '5 4',
    })
  );

  nodes.push(
    ...drawCandles({
      candles: data.candles,
      plotX: leftX,
      plotW: candleW,
      plotBottom: priceTop + priceH,
      toY,
      showTimeAxis: false,
    })
  );

  const vpRes = drawVolumeProfileBars({
    levels,
    xStart: leftX + candleW + 14,
    maxBarW: vpW,
    toY,
    tickSize: data.tickSize,
    valueAreaPct: data.valueAreaPct,
    align: 'left',
    showLabels: false,
  });
  nodes.push(...vpRes.nodes);

  // Left-Bottom: Synchronized Delta + CVD
  const cvdTop = 640;
  const cvdH = 260;
  const maxAbsD = Math.max(100, ...data.cvdSeries.map((s) => Math.abs(s.delta)));
  const minCvd = Math.min(0, ...data.cvdSeries.map((s) => s.cvd));
  const maxCvd = Math.max(0, ...data.cvdSeries.map((s) => s.cvd));
  const cvdScaler = buildLinearScaler(minCvd - 100, maxCvd + 100, cvdTop + 26, cvdTop + cvdH - 18);

  nodes.push(
    el('rect', {
      x: leftX,
      y: cvdTop,
      width: leftTotalW,
      height: cvdH,
      rx: 6,
      fill: '#171E2B',
      stroke: DS_COLORS.border,
      'stroke-width': 1,
    }),
    el('text', {
      x: leftX + 14,
      y: cvdTop + 22,
      fill: DS_COLORS.orange,
      'font-size': 12,
      'font-weight': 700,
    }, undefined, 'DELTA POR VELA & CUMULATIVE VOLUME DELTA (CVD)')
  );

  const slotW = candleW / Math.max(1, data.cvdSeries.length);
  const deltaMid = cvdTop + cvdH * 0.62;
  const cvdPts: Array<{ x: number; y: number }> = [];

  data.cvdSeries.forEach((pt, i) => {
    const cx = leftX + slotW * (i + 0.5);
    const dh = (Math.abs(pt.delta) / maxAbsD) * (cvdH * 0.28);
    const pos = pt.delta >= 0;
    nodes.push(
      el('rect', {
        x: cx - 12,
        y: pos ? deltaMid - dh : deltaMid,
        width: 24,
        height: Math.max(3, dh),
        rx: 2,
        fill: pos ? DS_COLORS.bull : DS_COLORS.bear,
        'fill-opacity': 0.55,
      }),
      el('text', {
        x: cx,
        y: cvdTop + cvdH + 22,
        fill: DS_COLORS.muted,
        'font-size': 11,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, pt.time)
    );
    cvdPts.push({ x: cx, y: cvdScaler.toY(pt.cvd) });
  });

  if (cvdPts.length > 1) {
    nodes.push(
      el('path', {
        d: cvdPts.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x} ${p.y}`).join(' '),
        fill: 'none',
        stroke: DS_COLORS.orange,
        'stroke-width': 2.8,
      })
    );
  }

  // Right Panel: Footprint Zoom on Key Candles
  const fpBoxX = 1316;
  const fpBoxY = 160;
  const fpBoxW = 540;
  const fpBoxH = 740;

  nodes.push(
    el('rect', {
      x: fpBoxX,
      y: fpBoxY,
      width: fpBoxW,
      height: fpBoxH,
      rx: 8,
      fill: '#171E2B',
      stroke: DS_COLORS.border,
      'stroke-width': 1,
    }),
    el('text', {
      x: fpBoxX + 20,
      y: fpBoxY + 28,
      fill: DS_COLORS.white,
      'font-size': 14,
      'font-weight': 700,
    }, undefined, 'ZOOM MICROESTRUCTURA FOOTPRINT'),
    el('text', {
      x: fpBoxX + 20,
      y: fpBoxY + 48,
      fill: DS_COLORS.orange,
      'font-size': 12,
      'font-weight': 600,
    }, undefined, data.focusLabel)
  );

  const fpCandles = data.footprintCandles.map((c) =>
    computeFootprintCandle(
      {
        index: c.index,
        time: c.time,
        open: c.open,
        high: c.high,
        low: c.low,
        close: c.close,
        note: c.note,
        levels: c.levels.map((l) => ({
          price: l.price,
          bid: l.bid,
          ask: l.ask,
          absorption: l.absorption,
          exhaustion: l.exhaustion,
        })),
      },
      data.footprintConfig
    )
  );

  const fpMinP = Math.min(...fpCandles.flatMap((c) => c.levels.map((l) => l.price)));
  const fpMaxP = Math.max(...fpCandles.flatMap((c) => c.levels.map((l) => l.price)));
  const fpRows = Math.max(1, Math.round((fpMaxP - fpMinP) / data.tickSize) + 1);
  const fpRowH = Math.min(36, (fpBoxH - 125) / fpRows);
  const fpStartY = fpBoxY + 88;
  const fpColW = (fpBoxW - 108) / Math.max(1, fpCandles.length);

  // Full contiguous right-side price ladder & gridlines for Footprint Zoom
  for (let s = 0; s < fpRows; s++) {
    const p = fpMaxP - s * data.tickSize;
    const ry = fpStartY + s * fpRowH;
    nodes.push(
      el('line', {
        x1: fpBoxX + 16,
        y1: ry + fpRowH / 2,
        x2: fpBoxX + fpBoxW - 72,
        y2: ry + fpRowH / 2,
        stroke: DS_COLORS.grid,
        'stroke-width': 1,
      }),
      el('text', {
        x: fpBoxX + fpBoxW - 14,
        y: ry + fpRowH / 2 + 4,
        fill: DS_COLORS.muted,
        'font-size': 11,
        'text-anchor': 'end',
        'font-family': FONT_MONO,
      }, undefined, fmtPrice(p, data.tickSize))
    );
  }

  fpCandles.forEach((fc, idx) => {
    const fx = fpBoxX + 20 + idx * (fpColW + 12);
    const cellW = fpColW - 8;

    nodes.push(
      el('text', {
        x: fx + cellW / 2,
        y: fpStartY - 12,
        fill: DS_COLORS.gray,
        'font-size': 12,
        'font-weight': 700,
        'text-anchor': 'middle',
        'font-family': FONT_MONO,
      }, undefined, `${fc.time} · Δ ${fc.totalDelta >= 0 ? '+' : ''}${fc.totalDelta}`)
    );

    fc.levels.forEach((lvl) => {
      const steps = Math.round((fpMaxP - lvl.price) / data.tickSize);
      const ry = fpStartY + steps * fpRowH;
      nodes.push(
        el('rect', {
          x: fx,
          y: ry + 1,
          width: cellW,
          height: fpRowH - 3,
          rx: 3,
          fill: lvl.absorption ? DS_COLORS.orange : '#212B3E',
          'fill-opacity': lvl.absorption ? 0.28 : 0.72,
          stroke: lvl.isCandlePoc ? DS_COLORS.orange : DS_COLORS.border,
          'stroke-width': lvl.isCandlePoc ? 1.8 : 1,
        }),
        el('text', {
          x: fx + cellW * 0.28,
          y: ry + fpRowH / 2 + 4,
          fill: lvl.sellImbalance ? DS_COLORS.bear : DS_COLORS.gray,
          'font-size': 12,
          'font-weight': lvl.sellImbalance ? 700 : 500,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.bid)),
        el('text', {
          x: fx + cellW * 0.48,
          y: ry + fpRowH / 2 + 4,
          fill: DS_COLORS.muted,
          'font-size': 10,
          'text-anchor': 'middle',
        }, undefined, '×'),
        el('text', {
          x: fx + cellW * 0.7,
          y: ry + fpRowH / 2 + 4,
          fill: lvl.buyImbalance ? DS_COLORS.bull : DS_COLORS.white,
          'font-size': 12,
          'font-weight': lvl.buyImbalance ? 700 : 600,
          'text-anchor': 'middle',
          'font-family': FONT_MONO,
        }, undefined, String(lvl.ask))
      );
    });
  });

  const svgTree = wrapFrame({
    title: data.title,
    subtitle: data.subtitle,
    symbol: data.symbol,
    timeframe: data.timeframe,
    dataSource: data.dataSource,
    pedagogicalNote: data.pedagogicalNote,
    badgeLabel: 'Combinado 4 Capas',
    children: nodes,
  });

  return {
    width: 1920,
    height: 1080,
    rendererName: 'renderCombinedChart',
    title: data.title,
    svgTree,
    svgString: serializeSvgNode(svgTree),
    metricsSummary: [
      { label: 'POC Perfil', value: fmtPrice(metrics.pocPrice, data.tickSize) },
      { label: 'CVD Final', value: String(data.cvdSeries[data.cvdSeries.length - 1]?.cvd ?? 0) },
      { label: 'Zoom Footprint', value: `${fpCandles.length} velas` },
    ],
  };
}
