import cv2
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(message)s'
)

def melhorar(
    caminho_entrada: str,
    caminho_saida: str,
    modelo_path: str = "modules/ESPCN_x4.pb",
    modelo_nome: str = "espcn",
    scale: int = 4
) -> None:
    """
    Melhora a resolução da imagem usando super-resolução via OpenCV DNN SuperRes.

    Args:
        caminho_entrada (str): Caminho da imagem de entrada.
        caminho_saida (str): Caminho para salvar a imagem melhorada.
        modelo_path (str, opcional): Caminho do modelo pré-treinado. Default é 'models/ESPCN_x4.pb'.
        modelo_nome (str, opcional): Nome do modelo (ex: 'espcn', 'fsrcnn', 'lapsrn', etc). Default 'espcn'.
        scale (int, opcional): Fator de upscale (2, 3, 4). Default 4.

    Raises:
        FileNotFoundError: Se o arquivo do modelo não existir.
        ValueError: Se a imagem de entrada não for válida.
    """
    logging.info(f"Verificando existência do modelo em: {modelo_path}")
    if not os.path.isfile(modelo_path):
        raise FileNotFoundError(f"⚠️ Modelo não encontrado em '{modelo_path}'. Baixe e posicione corretamente.")

    logging.info(f"Carregando modelo '{modelo_nome}' com escala {scale}x...")
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(modelo_path)
    sr.setModel(modelo_nome, scale)

    logging.info(f"Lendo imagem de entrada: {caminho_entrada}")
    imagem = cv2.imread(caminho_entrada)
    if imagem is None:
        raise ValueError(f"❌ Erro ao carregar a imagem: '{caminho_entrada}'. Verifique se o caminho está correto e se o arquivo é uma imagem válida.")

    logging.info("Executando upsample (super-resolução)...")
    resultado = sr.upsample(imagem)

    # Criar pasta de saída caso não exista
    pasta_saida = os.path.dirname(caminho_saida)
    if pasta_saida and not os.path.exists(pasta_saida):
        logging.info(f"Criando pasta de saída: {pasta_saida}")
        os.makedirs(pasta_saida, exist_ok=True)

    logging.info(f"Salvando imagem melhorada em: {caminho_saida}")
    sucesso = cv2.imwrite(caminho_saida, resultado)
    if not sucesso:
        raise IOError(f"Erro ao salvar a imagem em '{caminho_saida}'.")

    logging.info("🚀 Imagem melhorada salva com sucesso!")

# Exemplo de uso:
if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Uso: python melhorador_avancado.py <imagem_entrada> <imagem_saida> [<modelo_path>] [<modelo_nome>] [<scale>]")
        print("Exemplo: python melhorador_avancado.py input.jpg output.jpg models/ESPCN_x4.pb espcn 4")
        sys.exit(1)

    entrada = sys.argv[1]
    saida = sys.argv[2]
    modelo = sys.argv[3] if len(sys.argv) > 3 else "models/ESPCN_x4.pb"
    nome_modelo = sys.argv[4] if len(sys.argv) > 4 else "espcn"
    escala = int(sys.argv[5]) if len(sys.argv) > 5 else 4

    melhorar(entrada, saida, modelo, nome_modelo, escala)
