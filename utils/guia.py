from xhtml2pdf import pisa
from io import BytesIO

html_content = r"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <style>
        @page {
            size: A4;
            margin: 20mm;
            background-color: #fdfbf7;
        }
        body {
            font-family: 'Helvetica', sans-serif;
            color: #333;
            line-height: 1.6;
            margin: 0;
            padding: 0;
        }
        h1 { color: #2c3e50; border-bottom: 2px solid #bdc3c7; padding-bottom: 10px; }
        h2 { color: #34495e; margin-top: 25px; border-left: 4px solid #7f8c8d; padding-left: 10px; }
        h3 { color: #7f8c8d; }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            background: #fff;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }
        th { background-color: #ecf0f1; }
        code {
            background-color: #f4f4f4;
            padding: 2px 5px;
            border-radius: 3px;
            font-family: monospace;
            color: #d63384;
        }
        pre {
            background-color: #272822;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            font-size: 0.9em;
        }
        .highlight { background-color: #fff3cd; padding: 10px; border-radius: 5px; border-left: 4px solid #ffeeba; }
    </style>
</head>
<body>
    <h1>Guia Completo: Como Usar o Blog Leo Barbosa Art Studio</h1>
    <p>Bem-vindo ao seu novo blog de arte! Este guia vai te ajudar a criar, editar e publicar conteúdos com facilidade — tudo organizado para focar no que realmente importa: compartilhar suas técnicas, tutoriais e inspirações artísticas.</p>

    <h2>1. Estrutura do Blog</h2>
    <p>Antes de começar, é importante entender onde cada componente do seu blog está localizado:</p>
    <table>
        <tr><th>Pasta/Arquivo</th><th>Descrição</th></tr>
        <tr><td><code>/artigos/</code></td><td>Arquivos Markdown (.md) — local de escrita dos artigos.</td></tr>
        <tr><td><code>/posts/</code></td><td>Arquivos HTML gerados e <code>index.json</code>.</td></tr>
        <tr><td><code>/pages/</code></td><td>Páginas fixas: Sobre, Contato, Biblioteca.</td></tr>
        <tr><td><code>/images/</code></td><td>Imagens do blog.</td></tr>
        <tr><td><code>index.html</code></td><td>Página inicial do blog.</td></tr>
        <tr><td><code>convert.js</code></td><td>Motor que transforma Markdown em HTML.</td></tr>
    </table>

    <h2>2. Criando um Novo Artigo</h2>
    <h3>Passo 1: Escreva em Markdown</h3>
    <ol>
        <li>Acesse a pasta <code>/artigos/</code>.</li>
        <li>Crie um arquivo com o nome do seu artigo (ex: <code>tutorial-pintura.md</code>).</li>
        <li>Adicione o <i>frontmatter</i> no topo do arquivo.</li>
    </ol>

    <h3>Passo 2: Gere o HTML</h3>
    <p>Abra o terminal na pasta raiz (<code>c:\Users\Leo\Documents\DEV\blog-leob</code>) e execute:</p>
    <pre>node convert.js</pre>
    <p>O script processará automaticamente a criação do HTML, atualizará o <code>index.json</code> e atualizará a página inicial.</p>

    <h2>3. Editando Páginas Fixas</h2>
    <ul>
        <li><strong>Página Inicial:</strong> <code>index.html</code></li>
        <li><strong>Sobre Mim:</strong> <code>pages/about.html</code></li>
        <li><strong>Contato:</strong> <code>pages/contact.html</code></li>
        <li><strong>Biblioteca:</strong> <code>pages/biblioteca.html</code></li>
    </ul>

    <h2>4. Visualização</h2>
    <p>Você pode abrir o <code>index.html</code> diretamente no navegador ou utilizar a extensão <em>Live Server</em> do VS Code para uma visualização em tempo real.</p>

    <h2>5. Dicas de Gerenciamento</h2>
    <h3>Imagens</h3>
    <p>Ao inserir imagens, atente-se ao caminho relativo:</p>
    <ul>
        <li>Em <code>/posts/</code>: <code>../images/nome.png</code></li>
        <li>Em <code>/pages/</code>: <code>../images/nome.png</code></li>
        <li>Na <code>index.html</code>: <code>images/nome.png</code></li>
    </ul>

    <h2>6. Conclusão</h2>
    <p>Agora você tem o domínio do seu espaço criativo. O blog foi desenhado para ser simples e intuitivo. Continue criando e compartilhando sua arte!</p>
    <p><em>— Leo Barbosa Art Studio</em></p>
</body>
</html>
"""

def convert_html_to_pdf(source_html, output_filename):
    result_file = open(output_filename, "w+b")
    pisa_status = pisa.CreatePDF(
        source_html,
        dest=result_file
    )
    result_file.close()
    return pisa_status.err

if __name__ == "__main__":
    convert_html_to_pdf(html_content, "Guia_Blog_Leo_Barbosa.pdf")
    print("✅ PDF gerado com sucesso: Guia_Blog_Leo_Barbosa.pdf")