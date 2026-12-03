📁 Organizador Automático de Arquivos

Um script desenvolvido em Python para organizar automaticamente arquivos de um diretório, separando-os em pastas de acordo com suas extensões.

O programa automatiza a organização de documentos, imagens, vídeos, planilhas e outros tipos de arquivos, mantendo o diretório principal mais limpo e organizado.

🚀 Funcionalidades
Organização automática: identifica e separa os arquivos conforme suas extensões.
Criação de diretórios: cria automaticamente uma pasta para cada tipo de arquivo.
Proteção contra sobrescrita: identifica arquivos com nomes duplicados e gera nomes alternativos.
Tratamento de erros: registra possíveis falhas durante a movimentação dos arquivos.
Relatório de execução: gera um arquivo de log com informações sobre o processamento.
Identificação automática do diretório: utiliza a localização do próprio script como referência.
Preservação do script: impede que o próprio programa seja movido durante a organização.
🛠️ Tecnologias utilizadas
Python 3
os
shutil
logging
pathlib
datetime

Todas as bibliotecas utilizadas são nativas do Python, não sendo necessária a instalação de dependências externas.

📂 Estrutura do projeto

Após a execução, os arquivos serão organizados automaticamente na seguinte estrutura:

text
projeto/
│
├── organizador.py
├── arquivos organizados/
│   │
│   ├── pdf/
│   │   ├── documento.pdf
│   │   └── relatorio.pdf
│   │
│   ├── jpg/
│   │   └── imagem.jpg
│   │
│   ├── png/
│   │   └── foto.png
│   │
│   ├── txt/
│   │   └── anotacoes.txt
│   │
│   ├── sem extensão/
│   │   └── arquivo
│   │
│   └── log.txt
│
├── planilha.xlsx
├── apresentacao.pptx
└── video.mp4


Observação: a estrutura acima é ilustrativa. As pastas são criadas conforme os tipos de arquivos encontrados.

▶️ Como utilizar
1. Pré-requisitos

Ter o Python 3 instalado no computador.

Download: https://www.python.org/downloads/

2. Baixar o projeto

Clone o repositório:

bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git


Ou faça o download dos arquivos diretamente pelo GitHub.

3. Executar o programa

Acesse o diretório do projeto pelo terminal e execute:

bash
python organizador.py


No Windows, também é possível utilizar:

bash
py organizador.py

4. Resultado

Após a execução, o programa irá:

Identificar os arquivos presentes no diretório do script.
Criar a pasta arquivos organizados.
Identificar a extensão de cada arquivo.
Criar subpastas de acordo com cada extensão.
Mover os arquivos para suas respectivas pastas.
Gerar um relatório chamado log.txt.

Ao finalizar, o programa apresenta no terminal a quantidade de arquivos movidos e eventuais erros encontrados.

📋 Proteção contra arquivos duplicados

Para evitar a substituição de arquivos com nomes iguais, o programa verifica se já existe um arquivo com o mesmo nome no destino.

Caso exista, um novo nome é gerado automaticamente.

Exemplo:

text
documento.pdf
documento(2).pdf
documento(3).pdf
documento(4).pdf


Dessa forma, arquivos existentes não são sobrescritos durante a organização.

📄 Relatório de execução

O programa gera automaticamente um arquivo log.txt dentro da pasta arquivos organizados.

O relatório registra:

Data e horário da execução.
Diretório analisado.
Arquivos movimentados.
Erros encontrados.
Total de arquivos processados com sucesso.

Exemplo:

text
03/12/2026 10:30:15 - INFO - INÍCIO DA ORGANIZAÇÃO DE ARQUIVOS
03/12/2026 10:30:15 - INFO - MOVIDO: documento.pdf -> pdf/documento.pdf
03/12/2026 10:30:15 - INFO - MOVIDO: imagem.jpg -> jpg/imagem.jpg
03/12/2026 10:30:16 - INFO - ORGANIZAÇÃO FINALIZADA
03/12/2026 10:30:16 - INFO - Total de arquivos movidos: 2
03/12/2026 10:30:16 - INFO - Total de erros: 0

⚙️ Personalização

É possível alterar facilmente o nome da pasta de destino e do arquivo de log diretamente nas configurações do código:

python
NOME_PASTA_DESTINO = "arquivos organizados"
NOME_LOG = "log.txt"


Basta modificar os valores conforme sua preferência.

⚠️ Observações importantes
O programa organiza somente os arquivos presentes no diretório principal do script.
Subdiretórios existentes não são percorridos.
Os arquivos são efetivamente movidos, e não copiados.
Recomenda-se manter um backup dos arquivos importantes antes da primeira execução.
A pasta de destino é preservada durante as execuções seguintes, permitindo reutilizar a estrutura criada.
🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de automatizar tarefas de organização de arquivos, reduzir atividades manuais e aplicar conceitos de programação Python, manipulação de diretórios, movimentação de arquivos, tratamento de exceções e geração de logs.

👨‍💻 Autor

Desenvolvido por SEU NOME.

⭐ Se este projeto foi útil, considere deixar uma estrela no repositório!
