import shutil
from pathlib import Path
from datetime import datetime


pasta_organizada = Path("Arquivos Organizados") # Pasta a qual os arquivos ficarão organizados
arquivo_log = Path("log.txt") # Log de eventos do script, aqui é registrado o que foi feito com cada arquivo
arquivos_qtd = 0
extensoes_encontradas = []

for arquivo in Path('1.Arquivos').iterdir(): # 1.Arquivos é a pasta que contém os arquivos a serem organizados
    arquivos_qtd += 1
    extensao = arquivo.suffix[1:]
    if extensao not in extensoes_encontradas:
        extensoes_encontradas.append(extensao)
    subpasta = pasta_organizada / extensao

    if not subpasta.exists():
        subpasta.mkdir(exist_ok=True, parents=True)

    destino = subpasta / arquivo.name
    shutil.move(arquivo, destino)
    with open(arquivo_log, 'a', encoding='utf-8') as log:
        agora = datetime.now()
        log.write(agora.strftime(f"%d/%m/%Y %H:%M:%S - Movido o arquivo {arquivo.name} para a pasta {destino.parent}\n"))

print(f"Arquivos organizados: {arquivos_qtd}")
print(f"Extensões encontradas: ")
for extensao in extensoes_encontradas:
    print(f"- {extensao}")

