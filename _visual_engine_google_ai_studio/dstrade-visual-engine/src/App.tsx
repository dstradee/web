/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { useState } from 'react';
import { Download } from 'lucide-react';
import { GalleryView } from './components/GalleryView';
import { VisualDirectorStudio } from './components/VisualDirectorStudio';
import { ApiAndValidatorsView } from './components/ApiAndValidatorsView';

type ActiveSection = 'galeria' | 'director' | 'api';

export default function App() {
  const [section, setSection] = useState<ActiveSection>('galeria');

  const handleDownloadStandalone = () => {
    const a = document.createElement('a');
    a.href = '/biblioteca_graficos_dstrade.html';
    a.download = 'biblioteca_graficos_dstrade.html';
    a.click();
  };

  return (
    <div className="min-h-screen bg-[#151B26] text-white flex flex-col">
      {/* Top Bar Contract: 3 zones separated by gap-8 */}
      <header className="border-b border-[#2C374D] bg-[#151B26] sticky top-0 z-30">
        <div className="max-w-[1440px] mx-auto px-3 sm:px-6 h-16 flex items-center justify-between gap-3 sm:gap-8">
          {/* Zone 1: Single-line Brand Title */}
          <a
            href="#galeria"
            onClick={(e) => {
              e.preventDefault();
              setSection('galeria');
            }}
            className="text-base sm:text-lg font-extrabold tracking-tight text-white whitespace-nowrap shrink-0"
          >
            DSTRADE
          </a>

          {/* Zone 2: Clean text navigation links */}
          <nav className="flex items-center gap-3 sm:gap-6" aria-label="Navegación principal">
            <button
              type="button"
              onClick={() => setSection('galeria')}
              className={`py-1 text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap shrink-0 cursor-pointer border-b-2 ${
                section === 'galeria'
                  ? 'text-white border-[#E06E47]'
                  : 'text-[#B8C0CC] border-transparent hover:text-white'
              }`}
            >
              Galería
            </button>
            <button
              type="button"
              onClick={() => setSection('director')}
              className={`py-1 text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap shrink-0 cursor-pointer border-b-2 ${
                section === 'director'
                  ? 'text-white border-[#E06E47]'
                  : 'text-[#B8C0CC] border-transparent hover:text-white'
              }`}
            >
              Director
            </button>
            <button
              type="button"
              onClick={() => setSection('api')}
              className={`py-1 text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap shrink-0 cursor-pointer border-b-2 ${
                section === 'api'
                  ? 'text-white border-[#E06E47]'
                  : 'text-[#B8C0CC] border-transparent hover:text-white'
              }`}
            >
              Validadores
            </button>
          </nav>

          {/* Zone 3: 1 Primary CTA Action */}
          <div className="shrink-0">
            <button
              type="button"
              onClick={handleDownloadStandalone}
              className="inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 text-xs font-bold text-white bg-[#E06E47] hover:bg-[#c95d38] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              <Download className="w-3.5 h-3.5" aria-hidden="true" />
              <span className="hidden sm:inline">Descargar HTML</span>
              <span className="sm:hidden">HTML</span>
            </button>
          </div>
        </div>
      </header>

      <main className="flex-1">
        {section === 'galeria' && <GalleryView />}
        {section === 'director' && <VisualDirectorStudio />}
        {section === 'api' && (
          <ApiAndValidatorsView onDownloadStandalone={handleDownloadStandalone} />
        )}
      </main>
    </div>
  );
}
