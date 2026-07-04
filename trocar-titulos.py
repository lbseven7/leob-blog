import os
import re

# Caminho da pasta artigos
artigos_path = r'c:\Users\Leo\Documents\DEV\blog-leob\artigos'

# Padrão para encontrar o título no frontmatter
title_pattern = re.compile(r'^title:.*$', re.MULTILINE)

# Percorrer todos os arquivos .md na pasta
for file_name in os.listdir(artigos_path):
    if file_name.endswith('.md'):
        file_path = os.path.join(artigos_path, file_name)
        
        # Ler o conteúdo do arquivo
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Substituir o título
        content = title_pattern.sub('title: "Escrevendo..."', content)
        
        # Se houve alteração, salvar
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'Título alterado: {file_name}')

print('\nProcesso concluído! Todos os títulos nos arquivos .md da pasta "artigos" foram alterados para "Escrevendo...".')