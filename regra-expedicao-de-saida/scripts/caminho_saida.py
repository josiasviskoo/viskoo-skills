#!/usr/bin/env python3
"""Mostra o caminho de expedição de saída para uma data.

Uso:
  python3 caminho_saida.py              # hoje (fuso America/Sao_Paulo)
  python3 caminho_saida.py 2026-12-11   # uma data específica

Saída (uma linha):  saida/2026/12 - Dezembro/Semana 08-14
"""
import calendar
import sys
from datetime import date, datetime

MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
         "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]


def hoje_sp() -> date:
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    except Exception:
        return date.today()


def caminho(d: date) -> str:
    inicio = ((d.day - 1) // 7) * 7 + 1
    ultimo_dia = calendar.monthrange(d.year, d.month)[1]
    fim = min(inicio + 6, ultimo_dia)
    return f"saida/{d.year}/{d.month:02d} - {MESES[d.month - 1]}/Semana {inicio:02d}-{fim:02d}"


if __name__ == "__main__":
    d = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else hoje_sp()
    print(caminho(d))
