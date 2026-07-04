import os
import re

# Caminhos principais
project_path = r'c:\Users\Leo\Documents\DEV\blog-leob'
pages_path = os.path.join(project_path, 'pages')
posts_path = os.path.join(project_path, 'posts')

# 1. Corrigir páginas na pasta pages/
print('Corrigindo páginas na pasta pages/...')
if os.path.exists(pages_path):
    for filename in os.listdir(pages_path):
        if not filename.endswith('.html'):
            continue
        file_path = os.path.join(pages_path, filename)
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        original = content
        
        # Corrigir caminhos
        # Caminhos para ../
        content = re.sub(r'href="index\.html', r'href="../index.html"', content)
        content = re.sub(r'href="index\.html#featured-articles', r'href="../index.html#featured-articles"', content)
        content = re.sub(r'src="images/', r'src="../images/"', content)
        content = re.sub(r'href="pdfs/', r'href="../pdfs/"', content)
        content = re.sub(r'src="pdfs/', r'src="../pdfs/"', content)
        content = re.sub(r'onerror="this\.src=\'images/', r'onerror="this.src=\'../images/', content)
        
        # Corrigir links entre páginas na mesma pasta
        content = re.sub(r'href="../about\.html', r'href="about.html"', content)
        content = re.sub(r'href="../biblioteca\.html', r'href="biblioteca.html"', content)
        content = re.sub(r'href="../contact\.html', r'href="contact.html"', content)
        content = re.sub(r'href="../admin\.html', r'href="admin.html"', content)
        content = re.sub(r'href="../generator\.html', r'href="generator.html"', content)
        
        if content != original:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'✅ Corrigido: pages/{filename}')

# 2. Corrigir posts na pasta posts/
print('\nCorrigindo posts na pasta posts/...')
if os.path.exists(posts_path):
    for filename in os.listdir(posts_path):
        if not filename.endswith('.html') or filename == 'index.json':
            continue
        file_path = os.path.join(posts_path, filename)
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        original = content
        
        # Corrigir caminhos para pages/
        content = re.sub(r'href="\.\./biblioteca\.html', r'href="../pages/biblioteca.html"', content)
        content = re.sub(r'href="\.\./about\.html', r'href="../pages/about.html"', content)
        content = re.sub(r'href="\.\./contact\.html', r'href="../pages/contact.html"', content)
        content = re.sub(r'href="\.\./admin\.html', r'href="../pages/admin.html"', content)
        
        # Corrigir imagens
        content = re.sub(r'src="\.\./images/[^\.]+\.(webp|png|jpg|jpeg)', r'src="../images/loading.png"', content)
        
        if content != original:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'✅ Corrigido: posts/{filename}')

print('\n✅ Todas as correções finalizadas!')