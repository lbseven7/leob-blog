import os
import re

project_path = r'c:\Users\Leo\Documents\DEV\blog-leob'

# Percorrer todos os arquivos HTML
for root, dirs, files in os.walk(project_path):
    for filename in files:
        if not filename.endswith('.html'):
            continue
        file_path = os.path.join(root, filename)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            if '@theme' in content:
                print(f'Encontrado @theme em {os.path.relpath(file_path, project_path)}')
                content = re.sub(r'@theme\s*\{', r':root {', content)
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f'✅ Corrigido')
        except Exception as e:
            print(f'⚠️ Erro em {filename}: {e}')

print('\n✅ Verificação concluída!')