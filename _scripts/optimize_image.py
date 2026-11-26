#!/usr/bin/env python3
"""
Optimizador de imágenes para DSTRADE
Convierte imágenes a WebP (preferido) o PNG comprimido para uso en la Wiki web.
Uso: python optimize_image.py <input_path> [output_path] [--category <categoria>]
"""

import os
import sys
import argparse
from pathlib import Path
from PIL import Image
import hashlib
from datetime import datetime

# Categorías válidas
VALID_CATEGORIES = ['backtest', 'real', 'mentor', 'curso']

# Configuración de compresión
WEBP_QUALITY = 80
WEBP_METHOD = 6
PNG_COMPRESS_LEVEL = 6
MAX_DIMENSION = 1920  # Redimensionar si supera este ancho/alto


def get_category_from_path(input_path: str) -> str:
    """Intenta deducir la categoría desde la ruta del archivo."""
    path_str = str(input_path).lower()
    for cat in VALID_CATEGORIES:
        if cat in path_str:
            return cat
    return 'curso'  # default


def generate_output_filename(input_path: str, category: str, output_dir: Path) -> Path:
    """Genera nombre de archivo único basado en hash y timestamp."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    # Hash corto del contenido para unicidad
    with open(input_path, 'rb') as f:
        file_hash = hashlib.md5(f.read()).hexdigest()[:8]
    return output_dir / f"{timestamp}_{file_hash}.webp"


def optimize_image(input_path: str, output_path: str = None, category: str = None, max_dim: int = MAX_DIMENSION) -> dict:
    """
    Optimiza una imagen para la Wiki DSTRADE.
    
    Args:
        input_path: Ruta de la imagen original
        output_path: Ruta de salida (opcional, se auto-genera si no se da)
        category: Categoría (backtest, real, mentor, curso)
        max_dim: Dimensión máxima (ancho o alto)
    
    Returns:
        dict con info del resultado
    """
    input_path = Path(input_path)
    
    if not input_path.exists():
        return {'error': f'Archivo no encontrado: {input_path}', 'success': False}
    
    # Determinar categoría
    if category is None:
        category = get_category_from_path(str(input_path))
    
    if category not in VALID_CATEGORIES:
        return {'error': f'Categoría inválida: {category}. Válidas: {VALID_CATEGORIES}', 'success': False}
    
    # Directorio de salida
    assets_root = Path(r'X:\DSTRADE\99_ASSETS')
    output_dir = assets_root / category
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar ruta de salida si no se proporciona
    if output_path is None:
        output_path = generate_output_filename(str(input_path), category, output_dir)
    else:
        output_path = Path(output_path)
        if output_path.suffix.lower() not in ['.webp', '.png']:
            output_path = output_path.with_suffix('.webp')
    
    try:
        # Abrir imagen
        with Image.open(input_path) as img:
            original_size = input_path.stat().st_size
            original_format = img.format
            original_mode = img.mode
            original_dims = img.size
            
            # Convertir a RGB si es necesario (WebP no soporta RGBA con transparencia en algunos casos)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Crear fondo blanco para transparencias
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Redimensionar si es muy grande
            if max(img.size) > max_dim:
                img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
            
            # Guardar como WebP (preferido) o PNG
            if output_path.suffix.lower() == '.webp':
                img.save(output_path, 'WEBP', quality=WEBP_QUALITY, method=WEBP_METHOD)
            else:
                img.save(output_path, 'PNG', compress_level=PNG_COMPRESS_LEVEL, optimize=True)
            
            optimized_size = output_path.stat().st_size
            compression_ratio = (1 - optimized_size / original_size) * 100
            
            # Ruta relativa web para usar en markdown
            web_path = f"/99_ASSETS/{category}/{output_path.name}"
            
            return {
                'success': True,
                'input_path': str(input_path),
                'output_path': str(output_path),
                'web_path': web_path,
                'category': category,
                'original_size_kb': round(original_size / 1024, 1),
                'optimized_size_kb': round(optimized_size / 1024, 1),
                'compression_pct': round(compression_ratio, 1),
                'original_dims': original_dims,
                'optimized_dims': img.size,
                'format': 'WEBP' if output_path.suffix.lower() == '.webp' else 'PNG'
            }
            
    except Exception as e:
        return {'error': f'Error optimizando imagen: {str(e)}', 'success': False}


def main():
    parser = argparse.ArgumentParser(description='Optimiza imágenes para DSTRADE Wiki')
    parser.add_argument('input', help='Ruta de la imagen original')
    parser.add_argument('output', nargs='?', help='Ruta de salida (opcional)')
    parser.add_argument('--category', '-c', choices=VALID_CATEGORIES, 
                        help=f'Categoría: {", ".join(VALID_CATEGORIES)}')
    parser.add_argument('--max-dim', type=int, default=MAX_DIMENSION,
                        help=f'Dimensión máxima (default: {MAX_DIMENSION})')
    parser.add_argument('--batch', '-b', action='store_true',
                        help='Procesar todas las imágenes en el directorio input')
    
    args = parser.parse_args()
    
    if args.batch:
        input_dir = Path(args.input)
        if not input_dir.is_dir():
            print(f"Error: {input_dir} no es un directorio")
            sys.exit(1)
        
        image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif', '.webp'}
        files = [f for f in input_dir.iterdir() if f.suffix.lower() in image_extensions]
        
        print(f"Procesando {len(files)} imagenes en {input_dir}...")
        for f in files:
            result = optimize_image(str(f), category=args.category, max_dim=args.max_dim)
            if result['success']:
                print(f"  [OK] {f.name} -> {result['web_path']} ({result['compression_pct']}% comprimido)")
            else:
                print(f"  [ERR] {f.name} -> {result['error']}")
    else:
        result = optimize_image(args.input, args.output, args.category, args.max_dim)
        if result['success']:
            print(f"[OK] Optimizado correctamente:")
            print(f"   Entrada:  {result['input_path']} ({result['original_size_kb']} KB, {result['original_dims'][0]}x{result['original_dims'][1]})")
            print(f"   Salida:   {result['output_path']} ({result['optimized_size_kb']} KB, {result['optimized_dims'][0]}x{result['optimized_dims'][1]})")
            print(f"   Web path: {result['web_path']}")
            print(f"   Formato:  {result['format']}")
            print(f"   Compresion: {result['compression_pct']}%")
        else:
            print(f"[ERR] Error: {result['error']}")
            sys.exit(1)


if __name__ == '__main__':
    main()