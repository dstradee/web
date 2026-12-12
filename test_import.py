import sys
print('Python path:', sys.path)
try:
    import auto_editor
    print('auto_editor imported successfully')
except ImportError as e:
    print('ImportError:', e)
    for path in sys.path:
        if 'auto_editor' in path.lower():
            print('Found auto_editor at:', path)