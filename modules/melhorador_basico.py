from PIL import Image, ImageEnhance, ImageFilter

def melhorar(caminho_entrada, caminho_saida):
    imagem = Image.open(caminho_entrada)

    imagem = ImageEnhance.Brightness(imagem).enhance(1.2)
    imagem = ImageEnhance.Contrast(imagem).enhance(1.2)
    imagem = ImageEnhance.Sharpness(imagem).enhance(1.3)
    imagem = imagem.filter(ImageFilter.SMOOTH_MORE)

    imagem.save(caminho_saida)
    print(f"✅ Imagem melhorada (básico) salva em: {caminho_saida}")