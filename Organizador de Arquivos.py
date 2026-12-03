
import os
import shutil
import logging
from pathlib import Path
from datetime import datetime


# ==========================================
# CONFIGURAÇÕES
# ==========================================

NOME_PASTA_DESTINO = "arquivos organizados"
NOME_LOG = "log.txt"


def configurar_log(pasta_destino):
    """Configura o relatório de execução."""

    caminho_log = pasta_destino / NOME_LOG

    logging.basicConfig(
        filename=str(caminho_log),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%d/%m/%Y %H:%M:%S",
        encoding="utf-8",
        force=True
    )

    return caminho_log


def obter_nome_disponivel(destino):
    """
    Evita sobrescrever arquivos existentes.
    Exemplo:
    arquivo.pdf
    arquivo(2).pdf
    arquivo(3).pdf
    """

    if not destino.exists():
        return destino

    contador = 2

    while True:
        novo_nome = (
            destino.parent /
            f"{destino.stem}({contador}){destino.suffix}"
        )

        if not novo_nome.exists():
            return novo_nome

        contador += 1


def organizar_arquivos():
    """Organiza os arquivos do diretório do script."""

    # Identifica automaticamente a pasta do programa
    diretorio_atual = Path(__file__).resolve().parent

    # Cria a pasta principal de destino
    pasta_destino = diretorio_atual / NOME_PASTA_DESTINO
    pasta_destino.mkdir(exist_ok=True)

    # Configura o relatório
    configurar_log(pasta_destino)

    # Identifica o próprio script
    caminho_script = Path(__file__).resolve()

    # Contadores
    total_movidos = 0
    total_erros = 0

    logging.info("=" * 50)
    logging.info("INÍCIO DA ORGANIZAÇÃO DE ARQUIVOS")
    logging.info(f"Diretório analisado: {diretorio_atual}")
    logging.info("=" * 50)

    print("\n========================================")
    print("       ORGANIZADOR DE ARQUIVOS")
    print("========================================")
    print("\nAnalisando diretório...")
    print(f"Diretório: {diretorio_atual}\n")

    # Lista os arquivos do diretório principal
    arquivos = list(diretorio_atual.iterdir())

    for arquivo in arquivos:

        try:

            # Ignora diretórios
            if not arquivo.is_file():
                continue

            # Não move o próprio script
            if arquivo.resolve() == caminho_script:
                continue

            # Ignora o relatório e a pasta de destino
            if arquivo.name == NOME_LOG:
                continue

            # Identifica a extensão
            extensao = arquivo.suffix.lower().lstrip(".")

            # Define pasta para arquivos sem extensão
            if not extensao:
                extensao = "sem extensão"

            # Cria a pasta da extensão
            pasta_extensao = pasta_destino / extensao
            pasta_extensao.mkdir(parents=True, exist_ok=True)

            # Define o destino original
            destino = pasta_extensao / arquivo.name

            # Evita substituir arquivos existentes
            destino = obter_nome_disponivel(destino)

            # Move o arquivo
            shutil.move(str(arquivo), str(destino))

            total_movidos += 1

            mensagem = (
                f"MOVIDO: {arquivo.name} -> "
                f"{extensao}/{destino.name}"
            )

            print(f"[OK] {mensagem}")
            logging.info(mensagem)

        except Exception as erro:

            total_erros += 1

            mensagem = (
                f"ERRO ao processar {arquivo.name}: {erro}"
            )

            print(f"[ERRO] {mensagem}")
            logging.error(mensagem)

    # Finaliza o relatório
    logging.info("=" * 50)
    logging.info("ORGANIZAÇÃO FINALIZADA")
    logging.info(f"Total de arquivos movidos: {total_movidos}")
    logging.info(f"Total de erros: {total_erros}")
    logging.info("=" * 50)

    print("\n========================================")
    print("       ORGANIZAÇÃO CONCLUÍDA!")
    print("========================================")
    print(f"\nArquivos movidos: {total_movidos}")
    print(f"Erros encontrados: {total_erros}")
    print(f"\nRelatório salvo em: {pasta_destino / NOME_LOG}")


# ==========================================
# EXECUÇÃO PRINCIPAL
# ==========================================

if __name__ == "__main__":

    try:
        organizar_arquivos()

    except Exception as erro:
        print(f"\nErro inesperado: {erro}")

    input("\nPressione ENTER para fechar...")
