"""Transcreve um video ou audio e salva o resultado em JSON."""
import argparse
import json
from pathlib import Path

from faster_whisper import WhisperModel


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("arquivo", help="video ou audio, ex.: video.mp4")
    p.add_argument("--artista", required=True)
    p.add_argument("--url", required=True, help="link do post original")
    p.add_argument("--modelo", default="small", help="small ou medium")
    p.add_argument("--saida", default="resultado.json")
    a = p.parse_args()

    if not Path(a.arquivo).is_file():
        p.error(f"arquivo não encontrado: {a.arquivo}")

    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    segmentos, _ = modelo.transcribe(a.arquivo, language="pt")

    dados = {
        "artista": a.artista,
        "url": a.url,
        "transcricao": [
            {"inicio": round(s.start, 1), "fim": round(s.end, 1), "texto": s.text.strip()}
            for s in segmentos
        ],
        "revisao": {"status": "pendente"},
    }
    Path(a.saida).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Salvo em {a.saida}")


if __name__ == "__main__":
    main()
