import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# Задание 1. Посещения библиотеки
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(days, visitors, marker="o")

ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.grid(True)

fig.tight_layout()
fig.savefig(charts / "01_library.png", dpi=150)
plt.close(fig)