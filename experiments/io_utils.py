"""Funkcje pomocnicze do zapisu i wyświetlania wyników"""

import csv
from pathlib import Path
from typing import Dict, List


def save_summary_csv(rows: List[Dict[str, object]], output_path: Path) -> None:
    """Zapis podsumowania eksperymentów do pliku CSV w kodowaniu UTF-8"""
    if not rows:
        return
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def print_summary_table(rows: List[Dict[str, object]]) -> None:
    """Wypisanie czytelnego zestawienia wyników eksperymentów"""
    for row in rows:
        print(
            f"[{row['Eksperyment']:12s}] {row['Wariant']:38s} | "
            f"Zwrot: {row['Sredni_zwrot']:16s} | "
            f"Win: {row['Skutecznosc_proc']:13s} | "
            f"Kroki: {row['Dlugosc_epizodu']:12s} | "
            f"Przedmioty: {row['Zebrane_przedmioty']} | "
            f"Q: {row['Rozmiar_Q']}"
        )
