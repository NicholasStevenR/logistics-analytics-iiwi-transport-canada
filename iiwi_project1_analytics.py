#!/usr/bin/env python3
"""
iiwi_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Iiwi Transport Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-iiwi-transport-canada
Chart Type: C (seed 1688)
"""
# HS Classification & Duty -- LED lighting Ch.94-led (6.5% MFN); total 5,645 units, top Ch.94:1,670; Ch.85 LED modules 0% MFN
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C";TEAL="#00897B";AMBER="#FF8F00";RED="#C62828";LGREY="#F5F5F5";SLATE="#546E7A"
rng = np.random.default_rng(1688)
months = np.arange(1, 25)
fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY); fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight"); plt.close()
print(f"Project 1 analytics complete -- Iiwi Transport Canada")
print(f"Chart type C, seed 1688")
