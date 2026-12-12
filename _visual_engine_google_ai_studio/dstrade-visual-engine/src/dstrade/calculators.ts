/**
 * DSTRADE Visual Engine — Pure Calculation Engine
 * Volume Profile POC / Value Area (70%), HVN / LVN detection,
 * Footprint diagonal Bid×Ask imbalances & stacked imbalances,
 * and Delta / CVD calculations.
 */

import type {
  DeltaCvdPoint,
  FootprintCandle,
  FootprintConfig,
  FootprintPriceLevel,
  ProfileShape,
  StackedImbalanceZone,
  VolumeLevel,
  VolumeProfileMetrics,
} from './types';

export function roundPrice(value: number, tickSize = 0.25): number {
  const factor = 1 / tickSize;
  return Math.round(value * factor) / factor;
}

/**
 * Sorts volume levels in ascending price order and merges duplicate prices.
 */
export function normalizeVolumeLevels(levels: VolumeLevel[]): VolumeLevel[] {
  const map = new Map<number, VolumeLevel>();
  for (const lvl of levels) {
    const existing = map.get(lvl.price);
    if (existing) {
      existing.volume += lvl.volume;
      if (lvl.buyVolume !== undefined || existing.buyVolume !== undefined) {
        existing.buyVolume = (existing.buyVolume ?? 0) + (lvl.buyVolume ?? 0);
      }
      if (lvl.sellVolume !== undefined || existing.sellVolume !== undefined) {
        existing.sellVolume = (existing.sellVolume ?? 0) + (lvl.sellVolume ?? 0);
      }
      if (lvl.developing) existing.developing = true;
    } else {
      map.set(lvl.price, { ...lvl });
    }
  }
  return Array.from(map.values()).sort((a, b) => a.price - b.price);
}

/**
 * Computes POC, Value Area (using standard two-row outward expansion from POC),
 * HVN peaks, LVN troughs, and local POCs.
 *
 * NOTE: Volume Profile measures traded volume by price (NOT TPO/time by price).
 */
export function calculateVolumeProfileMetrics(
  rawLevels: VolumeLevel[],
  valueAreaPct = 0.7
): VolumeProfileMetrics {
  const levels = normalizeVolumeLevels(rawLevels);
  if (levels.length === 0) {
    return {
      totalVolume: 0,
      pocPrice: 0,
      pocIndex: 0,
      pocVolume: 0,
      vahPrice: 0,
      valPrice: 0,
      vahIndex: 0,
      valIndex: 0,
      valueAreaVolume: 0,
      valueAreaPctTarget: valueAreaPct,
      valueAreaPctActual: 0,
      hvnPrices: [],
      lvnPrices: [],
      localPocs: [],
      shapeDetected: 'neutral',
    };
  }

  const totalVolume = levels.reduce((acc, l) => acc + Math.max(0, l.volume), 0);
  const clampedTarget = Math.min(0.95, Math.max(0.5, valueAreaPct));

  // Weighted mean price used purely as deterministic tie-breaker for identical POC volumes
  const weightedMean =
    totalVolume > 0
      ? levels.reduce((acc, l) => acc + l.price * Math.max(0, l.volume), 0) / totalVolume
      : levels[Math.floor(levels.length / 2)].price;

  let pocIndex = 0;
  let pocVolume = -1;
  for (let i = 0; i < levels.length; i++) {
    const v = Math.max(0, levels[i].volume);
    if (
      v > pocVolume ||
      (v === pocVolume &&
        Math.abs(levels[i].price - weightedMean) <
          Math.abs(levels[pocIndex].price - weightedMean))
    ) {
      pocVolume = v;
      pocIndex = i;
    }
  }

  // Standard 2-row outward expansion from POC until >= target% of total volume is captured
  let lowIdx = pocIndex;
  let highIdx = pocIndex;
  let accVol = Math.max(0, levels[pocIndex].volume);
  const targetVol = totalVolume * clampedTarget;

  while (accVol < targetVol && (lowIdx > 0 || highIdx < levels.length - 1)) {
    const upStep1 = highIdx + 1 < levels.length ? Math.max(0, levels[highIdx + 1].volume) : -1;
    const upStep2 = highIdx + 2 < levels.length ? Math.max(0, levels[highIdx + 2].volume) : 0;
    const upPair = upStep1 >= 0 ? upStep1 + upStep2 : -1;
    const upCount = highIdx + 2 < levels.length ? 2 : highIdx + 1 < levels.length ? 1 : 0;

    const downStep1 = lowIdx - 1 >= 0 ? Math.max(0, levels[lowIdx - 1].volume) : -1;
    const downStep2 = lowIdx - 2 >= 0 ? Math.max(0, levels[lowIdx - 2].volume) : 0;
    const downPair = downStep1 >= 0 ? downStep1 + downStep2 : -1;
    const downCount = lowIdx - 2 >= 0 ? 2 : lowIdx - 1 >= 0 ? 1 : 0;

    if (upCount === 0 && downCount === 0) break;

    if (upPair > downPair) {
      for (let k = 0; k < upCount; k++) {
        highIdx++;
        accVol += Math.max(0, levels[highIdx].volume);
      }
    } else if (downPair > upPair) {
      for (let k = 0; k < downCount; k++) {
        lowIdx--;
        accVol += Math.max(0, levels[lowIdx].volume);
      }
    } else {
      // Exact tie: include 1 row from each side if available to stay balanced
      if (upCount > 0) {
        highIdx++;
        accVol += Math.max(0, levels[highIdx].volume);
      }
      if (accVol < targetVol && downCount > 0) {
        lowIdx--;
        accVol += Math.max(0, levels[lowIdx].volume);
      }
    }
  }

  // Detect local HVNs (smoothed 3-bar peaks) and LVNs (smoothed valleys between HVNs)
  const smoothed = levels.map((_, i) => {
    const prev = levels[Math.max(0, i - 1)].volume;
    const curr = levels[i].volume;
    const next = levels[Math.min(levels.length - 1, i + 1)].volume;
    return prev * 0.25 + curr * 0.5 + next * 0.25;
  });

  const avgVol = totalVolume / levels.length;
  const hvnIndices: number[] = [];
  for (let i = 1; i < smoothed.length - 1; i++) {
    if (
      smoothed[i] >= smoothed[i - 1] &&
      smoothed[i] >= smoothed[i + 1] &&
      levels[i].volume >= avgVol * 1.15
    ) {
      if (hvnIndices.length === 0 || i - hvnIndices[hvnIndices.length - 1] >= 3) {
        hvnIndices.push(i);
      } else if (levels[i].volume > levels[hvnIndices[hvnIndices.length - 1]].volume) {
        hvnIndices[hvnIndices.length - 1] = i;
      }
    }
  }

  // Ensure POC region always appears as an HVN
  if (hvnIndices.length === 0) {
    hvnIndices.push(pocIndex);
  }

  const lvnPrices: number[] = [];
  // Local LVNs strictly between adjacent HVNs
  for (let h = 0; h < hvnIndices.length - 1; h++) {
    let minIdx = hvnIndices[h] + 1;
    for (let i = hvnIndices[h] + 1; i < hvnIndices[h + 1]; i++) {
      if (levels[i].volume < levels[minIdx].volume) {
        minIdx = i;
      }
    }
    if (levels[minIdx].volume <= avgVol * 0.9) {
      lvnPrices.push(levels[minIdx].price);
    }
  }

  // Local POCs mapped to exact raw max around each HVN window
  const localPocs = hvnIndices.map((idx) => {
    let best = idx;
    for (let k = Math.max(0, idx - 2); k <= Math.min(levels.length - 1, idx + 2); k++) {
      if (levels[k].volume > levels[best].volume) best = k;
    }
    return levels[best].price;
  });

  // Deduplicate local POCs
  const uniqueLocalPocs = Array.from(new Set(localPocs)).sort((a, b) => a - b);

  // Detect profile shape heuristically (for metadata consistency checks)
  const pocRatio = levels.length > 1 ? pocIndex / (levels.length - 1) : 0.5;
  let shapeDetected: ProfileShape = 'D';
  if (uniqueLocalPocs.length >= 3 && lvnPrices.length >= 2) {
    shapeDetected = 'multi';
  } else if (uniqueLocalPocs.length === 2 && lvnPrices.length >= 1) {
    shapeDetected = 'B';
  } else {
    const maxVol = pocVolume || 1;
    const wideLevels = levels.filter((l) => l.volume >= maxVol * 0.55).length;
    const vaSpanRatio = (highIdx - lowIdx + 1) / levels.length;
    if (vaSpanRatio >= 0.62 && wideLevels / levels.length >= 0.45 && Math.abs(pocRatio - 0.5) < 0.25) {
      shapeDetected = 'elongated';
    } else if (pocRatio >= 0.62) {
      shapeDetected = 'P';
    } else if (pocRatio <= 0.38) {
      shapeDetected = 'b';
    } else {
      shapeDetected = 'D';
    }
  }

  return {
    totalVolume,
    pocPrice: levels[pocIndex].price,
    pocIndex,
    pocVolume,
    vahPrice: levels[highIdx].price,
    valPrice: levels[lowIdx].price,
    vahIndex: highIdx,
    valIndex: lowIdx,
    valueAreaVolume: accVol,
    valueAreaPctTarget: clampedTarget,
    valueAreaPctActual: totalVolume > 0 ? accVol / totalVolume : 0,
    hvnPrices: hvnIndices.map((idx) => levels[idx].price),
    lvnPrices,
    localPocs: uniqueLocalPocs,
    shapeDetected,
  };
}

/**
 * Merges multiple session volume profiles into a single composite profile.
 */
export function buildCompositeLevels(sessionLevels: VolumeLevel[][]): VolumeLevel[] {
  const combined: VolumeLevel[] = [];
  for (const levels of sessionLevels) {
    for (const l of levels) {
      combined.push({ ...l });
    }
  }
  return normalizeVolumeLevels(combined);
}

/**
 * Calculates diagonal Bid×Ask imbalances, stacked imbalances,
 * candle POC, total volume, and delta consistently from raw bid/ask pairs.
 */
export function computeFootprintCandle(
  raw: {
    index: number;
    time: string;
    open: number;
    high: number;
    low: number;
    close: number;
    note?: string;
    levels: Array<{ price: number; bid: number; ask: number; absorption?: boolean; exhaustion?: boolean }>;
  },
  config: FootprintConfig
): FootprintCandle {
  // Always sort ascending for diagonal indexing (ask[i] vs bid[i-1], bid[i] vs ask[i+1])
  const sorted = [...raw.levels].sort((a, b) => a.price - b.price);

  let totalVolume = 0;
  let totalDelta = 0;
  let pocIdx = 0;
  let maxLvlVol = -1;

  const computed: FootprintPriceLevel[] = sorted.map((lvl, i) => {
    const bid = Math.max(0, Math.round(lvl.bid));
    const ask = Math.max(0, Math.round(lvl.ask));
    const volume = bid + ask;
    const delta = ask - bid;

    totalVolume += volume;
    totalDelta += delta;

    if (volume > maxLvlVol) {
      maxLvlVol = volume;
      pocIdx = i;
    }

    // Diagonal comparison
    const diagBidBelow = i > 0 ? Math.max(0, Math.round(sorted[i - 1].bid)) : 0;
    const diagAskAbove = i < sorted.length - 1 ? Math.max(0, Math.round(sorted[i + 1].ask)) : 0;

    const buyImbalance =
      ask >= config.minVolume &&
      (diagBidBelow === 0 ? ask >= config.minVolume * 1.5 : ask / diagBidBelow >= config.imbalanceRatio);

    const sellImbalance =
      bid >= config.minVolume &&
      (diagAskAbove === 0 ? bid >= config.minVolume * 1.5 : bid / diagAskAbove >= config.imbalanceRatio);

    return {
      price: lvl.price,
      bid,
      ask,
      volume,
      delta,
      buyImbalance: buyImbalance && i > 0, // lowest price has no diagonal bid below
      sellImbalance: sellImbalance && i < sorted.length - 1, // highest price has no diagonal ask above
      isCandlePoc: false,
      absorption: lvl.absorption,
      exhaustion: lvl.exhaustion,
    };
  });

  if (computed.length > 0) {
    computed[pocIdx].isCandlePoc = true;
  }

  // Detect consecutive stacked imbalances
  const stackedZones: StackedImbalanceZone[] = [];
  const detectRuns = (dir: 'buy' | 'sell') => {
    let runStart = -1;
    let runLen = 0;
    for (let i = 0; i <= computed.length; i++) {
      const hasImb =
        i < computed.length &&
        (dir === 'buy' ? Boolean(computed[i].buyImbalance) : Boolean(computed[i].sellImbalance));
      if (hasImb) {
        if (runStart === -1) runStart = i;
        runLen++;
      } else {
        if (runLen >= config.stackedMinLevels && runStart !== -1) {
          stackedZones.push({
            direction: dir,
            startPrice: computed[runStart].price,
            endPrice: computed[i - 1].price,
            levelCount: runLen,
            label:
              dir === 'buy'
                ? `Stacked Buy ×${runLen}`
                : `Stacked Sell ×${runLen}`,
          });
        }
        runStart = -1;
        runLen = 0;
      }
    }
  };
  detectRuns('buy');
  detectRuns('sell');

  return {
    index: raw.index,
    time: raw.time,
    open: raw.open,
    high: raw.high,
    low: raw.low,
    close: raw.close,
    levels: computed,
    totalVolume,
    totalDelta,
    pocPrice: computed[pocIdx]?.price ?? raw.close,
    stackedZones,
    note: raw.note,
  };
}

/**
 * Recomputes CVD series from per-candle deltas to guarantee exact arithmetic identity.
 */
export function calculateCvdSeries(
  rawPoints: Array<{
    index: number;
    time: string;
    delta: number;
    priceHigh: number;
    priceLow: number;
    priceClose: number;
    note?: string;
    swing?: 'HH' | 'HL' | 'LH' | 'LL';
  }>,
  initialCvd = 0
): DeltaCvdPoint[] {
  let running = initialCvd;
  return rawPoints.map((pt) => {
    running += pt.delta;
    return {
      ...pt,
      cvd: running,
    };
  });
}
