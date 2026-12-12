/**
 * DSTRADE Visual Engine — Core Data Schemas & Types
 * Pure TypeScript definitions decoupled from React / DOM so the engine
 * compiles both inside the web workbench and standalone HTML deliverable.
 */

export type MarketContextTag =
  | 'balance'
  | 'equilibrium_rotation'
  | 'bullish_expansion'
  | 'bearish_expansion'
  | 'bullish_trend'
  | 'bearish_trend'
  | 'balance_to_expansion'
  | 'expansion_to_balance'
  | 'acceptance_at_highs'
  | 'acceptance_at_lows'
  | 'price_rejection'
  | 'failed_auction'
  | 'breakout'
  | 'failed_breakout'
  | 'pullback'
  | 'reversal'
  | 'absorption'
  | 'short_covering'
  | 'long_liquidation'
  | 'double_distribution'
  | 'multi_distribution'
  | 'neutral_mixed';

export type ChartType =
  | 'candlestick'
  | 'volume_profile'
  | 'candlestick_volume_profile'
  | 'footprint'
  | 'delta_cvd'
  | 'candlestick_cvd'
  | 'dom'
  | 'composite_profile'
  | 'auction_structure'
  | 'combined_chart';

export type ProfileShape =
  | 'D'
  | 'P'
  | 'b'
  | 'B'
  | 'elongated'
  | 'multi'
  | 'composite'
  | 'developing'
  | 'neutral';

export type AnnotationType =
  | 'zone'
  | 'horizontal_line'
  | 'trend_line'
  | 'callout'
  | 'swing_marker'
  | 'arrow'
  | 'bracket'
  | 'divergence_line';

export interface ChartAnnotation {
  id: string;
  type: AnnotationType;
  label: string;
  sublabel?: string;
  priceStart?: number;
  priceEnd?: number;
  indexStart?: number;
  indexEnd?: number;
  color?: string;
  tone?: 'orange' | 'bull' | 'bear' | 'blue' | 'amber' | 'neutral';
  dashed?: boolean;
  /** Optional semantic tag linking annotation to pedagogical objective */
  concept?: string;
}

export interface Candle {
  index: number;
  time: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
  delta?: number;
  tag?: 'HH' | 'HL' | 'LH' | 'LL' | 'BO' | 'PB' | 'REV' | 'SWING_H' | 'SWING_L' | 'ABS';
}

export interface VolumeLevel {
  price: number;
  volume: number;
  buyVolume?: number;
  sellVolume?: number;
  /** True when the price belongs to a developing/uncompleted session slice */
  developing?: boolean;
}

export interface VolumeProfileMetrics {
  totalVolume: number;
  pocPrice: number;
  pocIndex: number;
  pocVolume: number;
  vahPrice: number;
  valPrice: number;
  vahIndex: number;
  valIndex: number;
  valueAreaVolume: number;
  valueAreaPctTarget: number;
  valueAreaPctActual: number;
  hvnPrices: number[];
  lvnPrices: number[];
  localPocs: number[];
  shapeDetected: ProfileShape;
}

export interface VolumeProfileData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  shape: ProfileShape;
  isDeveloping?: boolean;
  valueAreaPct: number;
  tickSize: number;
  levels: VolumeLevel[];
  /** Optional prior completed profile for developing / transition comparison */
  priorLevels?: VolumeLevel[];
  priorLabel?: string;
  currentLabel?: string;
  /** Optional companion candle sequence aligned in price */
  candles?: Candle[];
  annotations?: ChartAnnotation[];
  pedagogicalNote?: string;
  /** Explicit warning against simplistic shape bias (e.g., P-Shape != always bullish) */
  biasWarning?: string;
}

export interface FootprintConfig {
  imbalanceRatio: number; // e.g., 3.0 = 300%
  minVolume: number; // minimum contracts on dominant side to flag imbalance
  stackedMinLevels: number; // e.g., 3 consecutive levels
  showDeltaPerLevel: boolean;
  showVolumeTotals: boolean;
}

export interface FootprintPriceLevel {
  price: number;
  bid: number;
  ask: number;
  volume: number;
  delta: number;
  buyImbalance?: boolean;
  sellImbalance?: boolean;
  isCandlePoc?: boolean;
  absorption?: boolean;
  exhaustion?: boolean;
}

export interface StackedImbalanceZone {
  direction: 'buy' | 'sell';
  startPrice: number;
  endPrice: number;
  levelCount: number;
  label: string;
}

export interface FootprintCandle {
  index: number;
  time: string;
  open: number;
  high: number;
  low: number;
  close: number;
  levels: FootprintPriceLevel[];
  totalVolume: number;
  totalDelta: number;
  pocPrice: number;
  stackedZones?: StackedImbalanceZone[];
  note?: string;
}

export interface FootprintData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  tickSize: number;
  config: FootprintConfig;
  candles: FootprintCandle[];
  annotations?: ChartAnnotation[];
  pedagogicalNote?: string;
}

export interface DeltaCvdPoint {
  index: number;
  time: string;
  delta: number;
  cvd: number;
  priceHigh: number;
  priceLow: number;
  priceClose: number;
  note?: string;
  swing?: 'HH' | 'HL' | 'LH' | 'LL';
}

export interface DeltaCvdData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  initialCvd: number;
  candles?: Candle[];
  series: DeltaCvdPoint[];
  divergence?: {
    type: 'bearish_divergence' | 'bullish_divergence' | 'confirmation' | 'non_confirmation';
    startIndex: number;
    endIndex: number;
    label: string;
    explanation: string;
  };
  annotations?: ChartAnnotation[];
  pedagogicalNote?: string;
}

export interface DOMLevel {
  price: number;
  /** Passive resting bid limit orders */
  bidSize: number;
  /** Passive resting ask limit orders */
  askSize: number;
  /** Net change in resting bid liquidity (+stacking / -pulling) */
  bidChange: number;
  /** Net change in resting ask liquidity (+stacking / -pulling) */
  askChange: number;
  /** Executed market sell orders hitting bid (tape volume) */
  executedBid: number;
  /** Executed market buy orders lifting ask (tape volume) */
  executedAsk: number;
  tag?: 'wall_bid' | 'wall_ask' | 'absorption' | 'pulling' | 'stacking' | 'poc' | 'interest';
  note?: string;
}

export interface DOMData {
  title: string;
  subtitle?: string;
  symbol: string;
  snapshotTime: string;
  dataSource: 'synthetic' | 'real';
  lastPrice: number;
  bestBid: number;
  bestAsk: number;
  tickSize: number;
  levels: DOMLevel[];
  pedagogicalNote?: string;
}

export interface CompositeSession {
  id: string;
  label: string;
  dateLabel: string;
  shape: ProfileShape;
  levels: VolumeLevel[];
  candles?: Candle[];
}

export interface CompositeProfileData {
  title: string;
  subtitle?: string;
  symbol: string;
  dataSource: 'synthetic' | 'real';
  valueAreaPct: number;
  tickSize: number;
  sessions: CompositeSession[];
  migrationLabel: string;
  migrationDirection: 'up' | 'down' | 'lateral' | 'mixed';
  pedagogicalNote?: string;
}

export type AuctionConcept =
  | 'balance_imbalance'
  | 'acceptance_rejection'
  | 'initiative_responsive'
  | 'value_migration'
  | 'auction_rotation'
  | 'failed_auction'
  | 'excess_vs_poor'
  | 'initial_balance_extension'
  | 'opening_types'
  | 'single_prints_lvn_hvn'
  | 'pd_value_area';

export interface AuctionStructureData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  concept: AuctionConcept;
  tickSize: number;
  candles: Candle[];
  profileLevels: VolumeLevel[];
  valueAreaPct: number;
  ibHigh?: number;
  ibLow?: number;
  pdVah?: number;
  pdPoc?: number;
  pdVal?: number;
  singlePrintRange?: [number, number];
  annotations: ChartAnnotation[];
  pedagogicalNote?: string;
  legendItems?: Array<{ label: string; color: string; detail: string }>;
}

export interface CandlestickChartData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  tickSize: number;
  candles: Candle[];
  referenceLevels?: Array<{ price: number; label: string; color?: string; dashed?: boolean }>;
  annotations?: ChartAnnotation[];
  pedagogicalNote?: string;
}

export interface CombinedChartData {
  title: string;
  subtitle?: string;
  symbol: string;
  timeframe: string;
  dataSource: 'synthetic' | 'real';
  tickSize: number;
  valueAreaPct: number;
  candles: Candle[];
  profileLevels: VolumeLevel[];
  footprintCandles: FootprintCandle[];
  footprintConfig: FootprintConfig;
  cvdSeries: DeltaCvdPoint[];
  initialCvd: number;
  focusLabel: string;
  annotations?: ChartAnnotation[];
  pedagogicalNote?: string;
}

/** Input structure accepted by DSTRADE Visual Director */
export interface VisualDirectorInput {
  title: string;
  subtitle: string;
  explanation: string;
  teleprompterScript: string;
  primaryConcept: string;
  secondaryConcepts: string[];
  pedagogicalGoal: string;
}

/** Structured output specification produced by DSTRADE Visual Director */
export interface VisualSpec {
  chart_type: ChartType;
  market_context: MarketContextTag;
  combined_contexts: MarketContextTag[];
  profile_shape: ProfileShape | null;
  data_source: 'synthetic' | 'real';
  features: string[];
  annotations: string[];
  highlighted_zones: string[];
  confidence: 'alta' | 'media' | 'baja_neutral';
  pedagogical_focus: string;
  reasoning: string[];
  warnings: string[];
  recommended_renderer:
    | 'renderCandlestick'
    | 'renderVolumeProfile'
    | 'renderFootprint'
    | 'renderDelta'
    | 'renderCVD'
    | 'renderDOM'
    | 'renderCompositeProfile'
    | 'renderAuctionStructure'
    | 'renderCombinedChart';
  preset_id: string;
}

export interface ValidationIssue {
  code: string;
  severity: 'error' | 'warning';
  field: string;
  message: string;
}

export interface ValidationResult {
  valid: boolean;
  checked: string[];
  issues: ValidationIssue[];
  summary: string;
}

/** Pure virtual SVG node tree (zero dangerouslySetInnerHTML, 100% XSS-safe) */
export interface SvgNode {
  tag: string;
  attrs?: Record<string, string | number | undefined>;
  text?: string;
  children?: SvgNode[];
}

export interface ChartRenderResult {
  width: number;
  height: number;
  rendererName: string;
  title: string;
  svgTree: SvgNode;
  svgString: string;
  metricsSummary: Array<{ label: string; value: string }>;
}

export type GalleryCategory =
  | 'todos'
  | 'volume_profile'
  | 'candlestick'
  | 'footprint'
  | 'delta_cvd'
  | 'dom'
  | 'amt'
  | 'combinado';

export interface GalleryExample {
  id: string;
  index: number;
  category: Exclude<GalleryCategory, 'todos'>;
  shortTitle: string;
  input: VisualDirectorInput;
  rendererName: VisualSpec['recommended_renderer'];
  payloadType:
    | 'candlestick'
    | 'volume_profile'
    | 'footprint'
    | 'delta_cvd'
    | 'dom'
    | 'composite_profile'
    | 'auction_structure'
    | 'combined_chart';
  data:
    | CandlestickChartData
    | VolumeProfileData
    | FootprintData
    | DeltaCvdData
    | DOMData
    | CompositeProfileData
    | AuctionStructureData
    | CombinedChartData;
  /** Optional explicit spec override note (director computes real spec live) */
  whyChosen: string;
}
