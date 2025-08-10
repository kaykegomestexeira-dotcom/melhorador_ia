# IA Melhoradora de Imagem

Projeto com dois modos:
- Básico (Pillow)
- Avançado (OpenCV + IA)

## Como usar:

Instale dependências:
```
pip install -r requirements.txt
```

Rode no terminal:
```
python main.py input/sua_imagem.jpg --modo basico
```

Ou rode a GUI:
```
python gui_app.py
```

Baixe o modelo IA (ESPCN_x4.pb) e coloque na pasta `models/`:
https://github.com/fannymonori/TF-ESPCN/raw/master/export/ESPCN_x4.pb