import React from 'react';
import type { SvgNode } from '../dstrade/types';

function toCamelAttr(attr: string): string {
  const map: Record<string, string> = {
    'stroke-width': 'strokeWidth',
    'stroke-dasharray': 'strokeDasharray',
    'stroke-opacity': 'strokeOpacity',
    'fill-opacity': 'fillOpacity',
    'font-size': 'fontSize',
    'font-weight': 'fontWeight',
    'font-family': 'fontFamily',
    'text-anchor': 'textAnchor',
    'letter-spacing': 'letterSpacing',
    viewBox: 'viewBox',
  };
  return map[attr] ?? attr;
}

function parseStyleString(styleStr: string): React.CSSProperties {
  const result: Record<string, string> = {};
  for (const decl of styleStr.split(';')) {
    const colonIdx = decl.indexOf(':');
    if (colonIdx === -1) continue;
    const prop = decl.slice(0, colonIdx).trim();
    const val = decl.slice(colonIdx + 1).trim();
    if (!prop || !val) continue;
    const camel = prop.replace(/-([a-z])/g, (_, ch: string) => ch.toUpperCase());
    result[camel] = val;
  }
  return result as React.CSSProperties;
}

function mapAttrs(attrs?: Record<string, string | number | undefined>): Record<string, unknown> {
  if (!attrs) return {};
  const mapped: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined) continue;
    if (k === 'xmlns') continue; // React handles SVG namespace automatically
    if (k === 'style' && typeof v === 'string') {
      mapped.style = parseStyleString(v);
    } else {
      mapped[toCamelAttr(k)] = v;
    }
  }
  return mapped;
}

export const SvgTreeView: React.FC<{ node: SvgNode; className?: string }> = ({ node, className }) => {
  const renderNode = (n: SvgNode, key?: string | number): React.ReactNode => {
    const props: Record<string, unknown> = mapAttrs(n.attrs);
    if (key !== undefined) props.key = key;
    if (n.tag === 'svg' && className) {
      props.className = className;
    }
    const children: React.ReactNode[] = [];
    if (n.text !== undefined) children.push(n.text);
    if (n.children) {
      n.children.forEach((child, idx) => {
        children.push(renderNode(child, idx));
      });
    }
    return React.createElement(n.tag, props, ...children);
  };

  return <>{renderNode(node)}</>;
};
