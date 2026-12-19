"""Finaliser les quatre graphiques natifs du candidat Office reconstruit."""
from pathlib import Path
from link_chart_workbooks import finalize
ROOT=Path(__file__).resolve().parents[1]
if __name__=='__main__':
    (ROOT/'deliverables/soumission_finale').mkdir(exist_ok=True)
    finalize(ROOT/'slides/build/Kawkab_candidate.pptx',ROOT/'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx')
