import re, json
import sys

for ep_name in ['2026-W51_Ep1_I_Studied_Order_Flow_Trading_for_5_Years_Footprint', 
                '2026-W51_Ep2_How_I_Read_Stacked_Imbalances_on_a_Footprint']:
    path = 'X:\\DSTRADE\\_plantilla_yt\\episodios\\' + ep_name + '\\episodio_actual.js'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    match = re.search(r'window\.EPISODIO_EXTERNO\s*=\s*(\{.*?\});', content, re.DOTALL)
    if match:
        ep = json.loads(match.group(1))
        total = 0
        print('=== ' + ep_name + ' ===')
        print('Titulo:', ep['titulo'])
        print('Slides:', len(ep['diapositivas']))
        for i, slide in enumerate(ep['diapositivas']):
            guion = slide.get('guion_teleprompter', '')
            words = len(guion.split())
            total += words
            print('  ' + str(i+1) + '. ' + slide['tipo'] + ': ' + slide['titulo'] + ' (' + str(words) + ' words)')
        print('TOTAL:', total, 'words')
        # Check glossary
        for slide in ep['diapositivas']:
            if slide['tipo'] == 'definition-card':
                print('  Glosario:')
                for d in slide['datos']['definiciones']:
                    print('  - ' + d['termino'] + ': ' + d['descripcion'][:80] + '...')
        print()
        # Check for fonetica
        for slide in ep['diapositivas']:
            if slide['tipo'] == 'definition-card':
                for d in slide['datos']['definiciones']:
                    if 'fonetica' in d:
                        print('WARNING: fonetica still present in ' + d['termino'])
        # Check for English titles
        if 'HOW I READ' in ep['titulo'].upper() or 'I STUDIED' in ep['titulo'].upper():
            print('WARNING: English title detected')
        print('---')
