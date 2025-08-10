import argparse
from modules import melhorador_basico, melhorador_avancado

parser = argparse.ArgumentParser(description="IA Melhoradora de Imagem")
parser.add_argument("imagem", help="\input\imagem.png")
parser.add_argument("--modo", choices=["basico", "avancado"], default="basico", help="Modo de melhoria")
parser.add_argument("--saida", default="output/imagem_melhorada.jpg", help="Caminho da imagem de saída")
args = parser.parse_args()

if args.modo == "basico":
    melhorador_basico.melhorar(args.imagem, args.saida)
else:
    melhorador_avancado.melhorar(args.imagem, args.saida)