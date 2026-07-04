import os
import shutil
import re

# Caminho do projeto
project_path = r'c:\Users\Leo\Documents\DEV\blog-leob'
pages_path = os.path.join(project_path, 'pages')

# 1. Criar pasta pages se não existir
if not os.path.exists(pages_path):
    os.makedirs(pages_path)
    print(f'✅ Pasta criada: {pages_path}')

# 2. Arquivos para mover para pages/
files_to_move = [
    'about.html',
    'admin.html',
    'biblioteca.html',
    'contact.html',
    'generator.html'
]

# Mover os arquivos
print('\nMovendo arquivos...')
for filename in files_to_move:
    src = os.path.join(project_path, filename)
    if os.path.exists(src):
        dst = os.path.join(pages_path, filename)
        shutil.move(src, dst)
        print(f'✅ {filename} -> pages/{filename}')
    else:
        print(f'⚠️ Arquivo não encontrado: {filename}')

# 3. Atualizar links no index.html
print('\nAtualizando links em index.html...')
index_path = os.path.join(project_path, 'index.html')
if os.path.exists(index_path):
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Atualizar todos os links para pages/
    replacements = {
        'href="about.html"': 'href="pages/about.html"',
        'href="biblioteca.html"': 'href="pages/biblioteca.html"',
        'href="contact.html"': 'href="pages/contact.html"',
        'href="admin.html"': 'href="pages/admin.html"',
        'href="generator.html"': 'href="pages/generator.html"',
        'href="../index.html"': 'href="index.html"'
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print('✅ index.html atualizado!')

print('\n🎉 Primeira parte concluída! Agora execute o segundo script!')