/**
 * DSTRADE Order Flow & Auction Market Theory Visual Library
 * Public modular API ready for both React workbench and standalone HTML / YouTube generator.
 */

export * from './types';
export * from './calculators';
export * from './validators';
export * from './visualDirector';
export * from './syntheticData';
export {
  DS_COLORS,
  renderAuctionStructure,
  renderCVD,
  renderCandlestick,
  renderCombinedChart,
  renderCompositeProfile,
  renderDOM,
  renderDelta,
  renderFootprint,
  renderVolumeProfile,
  serializeSvgNode,
} from './svgRenderers';

import {
  renderAuctionStructure,
  renderCVD,
  renderCandlestick,
  renderCombinedChart,
  renderCompositeProfile,
  renderDOM,
  renderDelta,
  renderFootprint,
  renderVolumeProfile,
} from './svgRenderers';
import { GALLERY_EXAMPLES } from './syntheticData';
import type {
  AuctionStructureData,
  CandlestickChartData,
  ChartRenderResult,
  CombinedChartData,
  CompositeProfileData,
  DOMData,
  DeltaCvdData,
  FootprintConfig,
  FootprintData,
  GalleryExample,
  ValidationResult,
  VisualDirectorInput,
  VisualSpec,
  VolumeProfileData,
} from './types';
import { validateChartPayload } from './validators';
import { analyzeSlide } from './visualDirector';

export function renderExample(
  example: GalleryExample,
  overrides?: { footprintConfig?: FootprintConfig; valueAreaPct?: number }
): ChartRenderResult {
  switch (example.payloadType) {
    case 'candlestick':
      return renderCandlestick(example.data as CandlestickChartData);
    case 'volume_profile': {
      const d = example.data as VolumeProfileData;
      return renderVolumeProfile(
        overrides?.valueAreaPct ? { ...d, valueAreaPct: overrides.valueAreaPct } : d
      );
    }
    case 'footprint': {
      const d = example.data as FootprintData;
      return renderFootprint(
        overrides?.footprintConfig ? { ...d, config: overrides.footprintConfig } : d
      );
    }
    case 'delta_cvd':
      return renderCVD(example.data as DeltaCvdData);
    case 'dom':
      return renderDOM(example.data as DOMData);
    case 'composite_profile': {
      const d = example.data as CompositeProfileData;
      return renderCompositeProfile(
        overrides?.valueAreaPct ? { ...d, valueAreaPct: overrides.valueAreaPct } : d
      );
    }
    case 'auction_structure': {
      const d = example.data as AuctionStructureData;
      return renderAuctionStructure(
        overrides?.valueAreaPct ? { ...d, valueAreaPct: overrides.valueAreaPct } : d
      );
    }
    case 'combined_chart': {
      const d = example.data as CombinedChartData;
      return renderCombinedChart({
        ...d,
        ...(overrides?.footprintConfig ? { footprintConfig: overrides.footprintConfig } : {}),
        ...(overrides?.valueAreaPct ? { valueAreaPct: overrides.valueAreaPct } : {}),
      });
    }
  }
}

export function runVisualDirectorPipeline(
  input: VisualDirectorInput,
  overrides?: { footprintConfig?: FootprintConfig; valueAreaPct?: number }
): {
  spec: VisualSpec;
  example: GalleryExample;
  render: ChartRenderResult;
  validation: ValidationResult;
} {
  const spec = analyzeSlide(input);
  const example =
    GALLERY_EXAMPLES.find((g) => g.id === spec.preset_id) ?? GALLERY_EXAMPLES[0];
  const render = renderExample(example, overrides);
  const validation = validateChartPayload(example.payloadType, example.data);
  return { spec, example, render, validation };
}
