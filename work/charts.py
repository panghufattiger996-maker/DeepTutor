# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm
import os

FONT = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
FONT_B = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
for p in (FONT, FONT_B):
    if os.path.exists(p):
        fm.fontManager.addfont(p)
plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False

NAVY = "#0F2A4A"
BLUE = "#2563EB"
CYAN = "#06B6D4"
GRAY = "#64748B"
LIGHT = "#E2E8F0"

DIMS = ["编程基础", "前端技术", "工程实践", "项目经验", "沟通表达", "自主学习"]
NOW = [65, 55, 35, 30, 45, 75]
GOAL = [82, 85, 75, 80, 70, 85]


def radar(save, transparent=False, with_goal=False, title=""):
    N = len(DIMS)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]
    fig = plt.figure(figsize=(6.4, 5.4), dpi=220)
    ax = fig.add_subplot(111, polar=True)
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_ylim(0, 100)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(DIMS, fontsize=12.5, color=NAVY)
    ax.tick_params(axis="x", pad=16)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=8.5, color="#94A3B8")
    ax.grid(color="#CBD5E1", linewidth=0.8, alpha=0.9)
    ax.spines["polar"].set_color("#CBD5E1")

    now = NOW + NOW[:1]
    ax.plot(angles, now, color=BLUE, linewidth=2.4, label="当前水平")
    ax.fill(angles, now, color=BLUE, alpha=0.22)
    ax.scatter(angles[:-1], NOW, color=BLUE, s=26, zorder=5)

    if with_goal:
        goal = GOAL + GOAL[:1]
        ax.plot(angles, goal, color=CYAN, linewidth=2.2, linestyle=(0, (4, 2)), label="目标水平")
        ax.fill(angles, goal, color=CYAN, alpha=0.10)

    if with_goal:
        leg = ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False, fontsize=11)
        for t in leg.get_texts():
            t.set_color(NAVY)
    if title:
        ax.set_title(title, fontsize=15, color=NAVY, pad=22, fontweight="bold")
    fig.subplots_adjust(left=0.13, right=0.87, top=0.86, bottom=0.16)
    fig.savefig(save, transparent=transparent, facecolor="white")
    plt.close(fig)


def timeline(save, transparent=False):
    fig, ax = plt.subplots(figsize=(11.6, 3.5), dpi=220)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 10)
    ax.axis("off")
    phases = [
        (4, 27, "基础夯实期", "2027.02 — 2027.06", "前端三件套 · Git · 响应式\n完成 2 个静态站点"),
        (28, 51, "框架进阶期", "2027.07 — 2027.12", "Vue3 + TypeScript · Vite\n完成后台管理系统"),
        (52, 75, "全栈实战期", "2028.01 — 2028.08", "Node.js · 数据库 · 部署\n全栈项目 + 实习"),
        (76, 97, "冲刺求职期", "2028.09 — 2029.06", "工程化 · 性能优化 · 作品集\n实习转正 / 秋招"),
    ]
    ax.plot([3, 98], [5.0, 5.0], color=LIGHT, linewidth=5, solid_capstyle="round", zorder=1)
    colors = [BLUE, "#3B82F6", CYAN, "#0891B2"]
    for i, (x0, x1, name, time, desc) in enumerate(phases):
        c = colors[i]
        ax.add_patch(plt.Rectangle((x0, 4.55), x1 - x0, 0.9, color=c, zorder=3, alpha=0.95))
        ax.text((x0 + x1) / 2, 7.15, name, ha="center", va="center", fontsize=13, color=NAVY, fontweight="bold")
        ax.text((x0 + x1) / 2, 6.35, time, ha="center", va="center", fontsize=9, color=GRAY)
        ax.text((x0 + x1) / 2, 2.95, desc, ha="center", va="center", fontsize=8.6, color="#334155", linespacing=1.7)
        ax.scatter([x0], [5.0], s=110, color="white", edgecolor=c, linewidth=3, zorder=5)
    ax.scatter([98], [5.0], s=110, color="white", edgecolor="#0891B2", linewidth=3, zorder=5)
    ax.text(98, 7.15, "职场", ha="center", va="center", fontsize=11, color=GRAY)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    fig.savefig(save, transparent=transparent, facecolor="white")
    plt.close(fig)


def gapbars(save, transparent=False):
    fig, ax = plt.subplots(figsize=(7.6, 4.2), dpi=220)
    y = np.arange(len(DIMS))
    h = 0.34
    ax.barh(y + h / 2, NOW, height=h, color="#94A3B8", label="当前", zorder=3)
    ax.barh(y - h / 2, GOAL, height=h, color=BLUE, label="目标", zorder=3)
    for i in range(len(DIMS)):
        ax.text(NOW[i] + 1.2, i + h / 2, str(NOW[i]), va="center", fontsize=9, color="#475569")
        ax.text(GOAL[i] + 1.2, i - h / 2, str(GOAL[i]), va="center", fontsize=9, color=BLUE)
    ax.set_yticks(y)
    ax.set_yticklabels(DIMS, fontsize=11, color=NAVY)
    ax.set_xlim(0, 100)
    ax.set_xlabel("能力水平（百分制自评）", fontsize=10, color=GRAY)
    ax.grid(axis="x", color="#E2E8F0", zorder=0)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(axis="y", length=0)
    leg = ax.legend(loc="lower right", frameon=False, fontsize=10)
    for t in leg.get_texts():
        t.set_color(NAVY)
    fig.tight_layout()
    fig.savefig(save, transparent=transparent, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    radar("assets/radar_now.png")
    radar("assets/radar_gap.png", with_goal=True)
    radar("assets/ppt_radar.png", transparent=True, with_goal=True)
    timeline("assets/timeline.png")
    timeline("assets/ppt_timeline.png", transparent=True)
    gapbars("assets/gap.png")
    print("charts done")
