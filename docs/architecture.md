# HZ Reverse Engineering Lab

Initial MVP: ideal battery ID voltage divider. Future modules: PMIC sequencing, charging, RF, display, protocols, experimental measurements and hardware adapters. Keep measured data distinct from simulated values. Device-specific conclusions require verified schematics or measurements. Never connect unprotected GPIO directly to unknown rails.

Run: `pip install -r requirements.txt`, then `streamlit run app.py`.
Tests: `python -m unittest discover -s tests`.
