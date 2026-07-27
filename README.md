# JPEG2GIF tool

App Flask de arquivo único que junta um lote de JPEGs num GIF animado: upload em
batch, reordenação por drag-and-drop, delay entre frames e loop configuráveis.

Quatro cópias autocontidas lado a lado, não um histórico de package:

| Pasta | O que muda |
|---|---|
| `JPEG2GIF tool v0.1/` | `imageio.mimsave`, duração em segundos |
| `JPEG2GIF tool v0.2/` | ≈ v0.1 |
| `JPEG2GIF tool v0.3/` | + validação de extensão, + assets estáticos |
| `JPEG2GIF tool v0.4/` | **atual** — `PIL.Image.save`, duração em ms, README próprio |

```bash
cd "JPEG2GIF tool v0.4"
pip install -r requirements.txt
python JPEG2GIF.py       # http://127.0.0.1:5000
```

## Não está no repositório

- `static/sf-font/` — as fontes **SF Pro** são da Apple e a licença não permite
  redistribuição. Baixe em [developer.apple.com/fonts](https://developer.apple.com/fonts/)
  e coloque os `.otf` nessa pasta; sem elas o CSS cai na fonte de sistema.
- `static/uploads/` e `gifs/` — artefatos de runtime, recriados a cada execução.

## Avisos

Servidor de desenvolvimento com `debug=True` e `secret_key` fixa: rode local,
não exponha. Os uploads nunca são limpos e `gifs/output.gif` é caminho único
sobrescrito a cada geração — sem isolamento entre sessões simultâneas.
