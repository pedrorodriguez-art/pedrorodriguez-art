"""Coloca o chapéu do Gandalf na cabeça da cobrinha gerada pelo Platane/snk.

O snk desenha a cabeça como <rect class="s s0"> e a anima com a regra CSS .s0.
Inserimos um <g> com as mesmas classes logo depois da cabeça: assim o chapéu
herda exatamente a mesma animação e acompanha a cobra pelo grid.

Uso: python gandalf_hat.py arquivo1.svg [arquivo2.svg ...]
"""
import re
import sys

HAT = (
    '<g class="s s0" style="fill:none">'
    # aba do chapéu
    '<ellipse cx="8" cy="2.6" rx="11.5" ry="2.6" '
    'style="fill:#8b929c;stroke:#3f444b;stroke-width:0.8"/>'
    # cone com a ponta caída para o lado, como o do Gandalf, o Cinzento
    '<path d="M1.6 2.2 L6.4 -9 Q8.4 -14.5 15.5 -15.5 Q11.2 -11.5 11.6 -6.5 L14.4 2.2 Z" '
    'style="fill:#a3aab3;stroke:#3f444b;stroke-width:0.8;stroke-linejoin:round"/>'
    # faixa do chapéu
    '<path d="M3.1 -1.4 Q8 0.4 13.2 -1.4 L13.8 0.6 Q8 2.4 2.5 0.6 Z" '
    'style="fill:#5b616a"/>'
    "</g>"
)

HEAD = re.compile(r'<rect class="s s0"[^>]*/>')


def add_hat(path: str) -> None:
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    if "gandalf-hat" in svg:
        return
    svg, n = HEAD.subn(lambda m: m.group(0) + "<!-- gandalf-hat -->" + HAT, svg, count=1)
    if n != 1:
        sys.exit(f"Cabeça da cobra não encontrada em {path}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Chapéu colocado em {path}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        add_hat(p)
