"""Monta a pasta publico/ com o que vai para o site, a partir de publicado.txt."""
import re
import shutil
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
conteudo = raiz / "content"
destino = raiz / "publico"

linhas = (raiz / "publicado.txt").read_text(encoding="utf-8").splitlines()
paginas = [l.strip() for l in linhas if l.strip() and not l.strip().startswith("#")]

shutil.rmtree(destino, ignore_errors=True)
if not paginas:
    shutil.copytree(conteudo, destino)
    raise SystemExit

destino.mkdir()
inicial = Path(paginas[0]).stem
liberadas = {Path(p).stem for p in paginas}


def ajustar_link(m):
    alvo, apelido = m.group(1), m.group(2)
    nome = alvo.split("#")[0].strip()
    texto = apelido or nome
    if nome == inicial:
        return f"[[index|{texto}]]"
    # link para página ainda não liberada vira texto comum
    return m.group(0) if nome in liberadas else texto


for i, caminho in enumerate(paginas):
    texto = (conteudo / caminho).read_text(encoding="utf-8")
    for anexo in re.findall(r"!\[\[([^\]|#]+)", texto):
        for arquivo in conteudo.rglob(Path(anexo.strip()).name):
            copia = destino / arquivo.relative_to(conteudo)
            copia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(arquivo, copia)
            liberadas.add(anexo.strip())
    texto = re.sub(r"(?<!!)\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", ajustar_link, texto)
    saida = destino / ("index.md" if i == 0 else caminho)
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(texto, encoding="utf-8")
