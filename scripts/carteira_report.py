#!/usr/bin/env python3
"""carteira-report — KPIs e alertas a partir de CSV simples.

carteira.csv:
  cliente,receita_12m,inadimplente,exito_nominal,prob_exito
  ACME,180000,12000,400000,0.6

Uso: python3 carteira_report.py --csv carteira.csv
"""
import argparse, csv

p = argparse.ArgumentParser(); p.add_argument("--csv", required=True)
rows = list(csv.DictReader(open(p.parse_args().csv)))

receita = sum(float(r["receita_12m"]) for r in rows)
inad = sum(float(r["inadimplente"]) for r in rows)
exito_nom = sum(float(r["exito_nominal"]) for r in rows)
exito_pond = sum(float(r["exito_nominal"]) * float(r["prob_exito"]) for r in rows)
top = max(rows, key=lambda r: float(r["receita_12m"]))
conc = float(top["receita_12m"]) / receita if receita else 0

print(f"receita 12m:        R$ {receita:,.0f}")
print(f"inadimplência:      R$ {inad:,.0f} ({inad/receita:.1%})")
print(f"êxito nominal:      R$ {exito_nom:,.0f}")
print(f"êxito PONDERADO:    R$ {exito_pond:,.0f}  ← use este no planejamento")
print(f"concentração top-1: {top['cliente']} = {conc:.1%}")
print("ALERTAS:")
if conc > 0.25: print(f"  🚨 concentração top-1 acima de 25% ({top['cliente']})")
if receita and inad / receita > 0.10: print("  🚨 inadimplência acima de 10%")
if exito_pond > receita * 0.5: print("  ⚠️ dependência alta de êxito futuro")
