"""Desktop GUI launcher for Forensic Case Manager."""

from finforensic_core.gui import launch
from finforensic_case_manager.cases import analyze

if __name__ == "__main__":
    launch("Forensic Case Manager", analyze, db_path="finforensic-case-manager-cases.db")
