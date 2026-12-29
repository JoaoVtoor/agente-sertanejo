# Agente Sertanejo

Protótipo que transforma vídeos de cantores sertanejos em rascunhos de notícia, com revisão humana.

## Estado atual
Transcrição de vídeo/áudio para JSON. Próximo passo: gerar o rascunho com IA.

## Como usar
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python transcrever.py video.mp4 --artista "Nome" --url "https://..."
```
A primeira execução precisa de internet para baixar o modelo.

## Regras
- Não envie vídeos, fotos ou transcrições dos artistas para o repositório.
- Nenhuma notícia é publicada sem revisão humana.

## Licença
MIT (vale para o código, não para o conteúdo dos artistas).
