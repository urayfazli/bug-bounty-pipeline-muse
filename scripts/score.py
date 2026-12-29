#!/usr/bin/env python3
"""Skor peluang program: score.py <reward_usd> <difficulty 1-10> <competition 1-10> <window_days> <cost_usd>
Skor = (reward / (difficulty*competition)) * window_factor - cost. Nilai peluang pakai angka, bukan kesan."""
import sys
reward, diff, comp, window, cost = map(float, sys.argv[1:6])
wf = 1.0 if window >= 90 else 0.7 if window >= 30 else 0.4
score = (reward / max(diff * comp, 1)) * wf - cost
print(f"score={score:.2f} window_factor={wf} verdict={'LIBAS' if score > 5 else 'pertimbangkan' if score > 0 else 'parkir'}")
