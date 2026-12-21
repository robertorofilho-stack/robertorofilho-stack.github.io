#!/usr/bin/env python3
"""Acha a posição da peça na mesa que gasta MENOS suporte (técnica "vira e inclina").

Origem: Reel do Aquele 3D (DgvfTzzhew8, 12/2026) — mini Jesus sentado: 42% do plástico em suporte; de cabeça pra baixo
reto: 18%; de cabeça pra baixo inclinado 22°: 1%, e 8 min mais rápido. A regra: procurar a posição em que menos coisa fica
no ar; parte que vira "rampa" (até ~45° da vertical) se sustenta sozinha. O script faz isso por força bruta: testa
centenas de posições, estima o plástico de suporte de cada uma e devolve as melhores, com o aviso de brim quando a base
de apoio fica pequena.

Uso:
  python3 orientar.py peca.stl                 # ranking das 5 melhores posições
  python3 orientar.py peca.stl --salvar        # grava peca-orientada.stl já girada (é só abrir no fatiador)
  python3 orientar.py peca.3mf --angulo 50     # impressora/filamento que aguenta balanço de 50°
Opções: --angulo (balanço máx. sem suporte, graus da vertical; padrão 45) · --posicoes (padrão 600) · --top (padrão 5)

Limites honestos: estimativa geométrica (área em balanço × altura até a mesa), não fatiamento real; não enxerga ponte
nem detalhe menor que a malha; o fatiador dá o número final. Use para escolher a posição, confira no fatiador.
"""
import argparse, math, os, sys

import numpy as np
import trimesh


def direcoes(n):
    """n direções quase uniformes na esfera (espiral de Fibonacci) + os 6 eixos, para não perder as posições 'retas'."""
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = math.pi * (1 + 5 ** 0.5) * i
    d = np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
    return np.vstack([np.eye(3), -np.eye(3), d])


def avaliar(malha, R, angulo):
    v = malha.vertices @ R[:3, :3].T
    n = malha.face_normals @ R[:3, :3].T
    zmin = v[:, 2].min()
    tri = v[malha.faces]
    cz = tri[:, :, 2].mean(1) - zmin
    area = malha.area_faces
    na_mesa = (tri[:, :, 2].max(1) - zmin < 0.6) & (n[:, 2] < -0.8)
    balanco = (n[:, 2] < -math.sin(math.radians(angulo))) & ~na_mesa & (cz > 0.3)
    # plástico de suporte ≈ área projetada da face em balanço × altura até a mesa (suporte em árvore gasta menos;
    # o número serve para COMPARAR posições, não como gramas)
    vol_sup = float((area[balanco] * -n[balanco, 2] * cz[balanco]).sum()) * 0.25
    contato = float(area[na_mesa].sum())
    altura = float(v[:, 2].max() - zmin)
    return vol_sup, contato, altura


def euler(R):
    x, y, z = trimesh.transformations.euler_from_matrix(R, "sxyz")
    return [round(math.degrees(a)) for a in (x, y, z)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo"); ap.add_argument("--angulo", type=float, default=45)
    ap.add_argument("--posicoes", type=int, default=600); ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--salvar", action="store_true")
    a = ap.parse_args()
    malha = trimesh.load(a.arquivo, force="mesh")
    if malha.is_empty:
        sys.exit("arquivo sem malha")
    vol = abs(float(malha.volume)) if malha.is_volume else float(malha.convex_hull.volume)
    base = None
    res = []
    for d in direcoes(a.posicoes):
        R = trimesh.geometry.align_vectors(d, [0, 0, -1])
        sup, contato, altura = avaliar(malha, R, a.angulo)
        pct = 100 * sup / (sup + vol)
        res.append((pct, contato, altura, R))
    original = avaliar(malha, np.eye(4), a.angulo)
    pct0 = 100 * original[0] / (original[0] + vol)
    hmax = max(r[2] for r in res)
    # nota: suporte manda; altura entra leve (mais alto = mais camadas = mais tempo); base minúscula é penalizada
    def nota(r):
        apoio = r[1]
        risco = 100 if apoio < 10 else 6 if apoio < 40 else 1.5 if apoio < 80 else 0  # começar numa ponta não imprime
        return r[0] + 3 * r[2] / hmax + risco
    res.sort(key=nota)
    estavel = min((r for r in res if r[1] >= 100), key=lambda r: r[0] + 3 * r[2] / hmax, default=None)
    # tira posições quase iguais do ranking
    escolhidas = []
    for r in res:
        if all(np.degrees(np.arccos(np.clip(abs(np.trace(r[3][:3, :3].T @ e[3][:3, :3]) - 1) / 2, -1, 1))) > 12
               for e in escolhidas):
            escolhidas.append(r)
        if len(escolhidas) == a.top:
            break
    print(f"{os.path.basename(a.arquivo)} · balanço máx. {a.angulo:.0f}° · {len(res)} posições testadas")
    print(f"  como veio do arquivo: ~{pct0:.0f}% do plástico em suporte, altura {original[2]:.0f} mm, "
          f"apoio {original[1]:.0f} mm²")
    for k, (pct, contato, altura, R) in enumerate(escolhidas, 1):
        x, y, z = euler(R)
        aviso = "  ⚠ apoio pequeno: liga o BRIM" if contato < 80 else ""
        print(f"  {k}. girar X {x}° · Y {y}° · Z {z}° → ~{pct:.0f}% suporte, altura {altura:.0f} mm, "
              f"apoio {contato:.0f} mm²{aviso}")
    if estavel is not None and all(estavel[3] is not e[3] for e in escolhidas):
        x, y, z = euler(estavel[3])
        print(f"  mais estável (apoio ≥ 100 mm²): girar X {x}° · Y {y}° · Z {z}° → ~{estavel[0]:.0f}% suporte, "
              f"altura {estavel[2]:.0f} mm, apoio {estavel[1]:.0f} mm²")
    if a.salvar:
        R = escolhidas[0][3]
        m = malha.copy(); m.apply_transform(R)
        m.apply_translation([0, 0, -m.bounds[0][2]])
        saida = os.path.splitext(a.arquivo)[0] + "-orientada.stl"
        m.export(saida)
        print(f"  gravado: {saida} (já na melhor posição; no fatiador é só abrir, sem girar)")


if __name__ == "__main__":
    main()
