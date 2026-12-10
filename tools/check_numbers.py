"""核对手册里例题的数值（只用 numpy）：python tools/check_numbers.py
每条 check(说明, 算出的值, 书上写的值, 容差)，不符合就报出来。"""
import numpy as np
bad = 0
def check(name, got, book, tol):
    global bad
    ok = abs(got - book) <= tol
    bad += not ok
    print(('OK  ' if ok else 'BAD ') + f'{name}: 算得 {got:.5g}，书上 {book}')
def root(f, a, b):
    fa = f(a)
    for _ in range(200):
        c = (a + b) / 2; fc = f(c)
        if (fc > 0) == (fa > 0): a, fa = c, fc
        else: b = c
    return (a + b) / 2
def sym_modes(n1, n2, a, lam, tm=False):
    k0 = 2 * np.pi / lam; V = k0 * a * np.sqrt(n1**2 - n2**2); r = (n1 / n2)**2 if tm else 1
    out = []
    for m in range(int(2 * V / np.pi) + 1):
        u = root(lambda u: r * np.sqrt(V**2 - u**2) - u * np.tan(u - m * np.pi / 2), m * np.pi / 2 + 1e-12, min((m + 1) * np.pi / 2, V) - 1e-12)
        out.append((u, np.sqrt(V**2 - u**2), np.sqrt(n1**2 - (u / (k0 * a))**2)))
    return V, out
d = np.degrees
# 第 3 章、第 8 章：全反射
n1, n2, th = 1.5, 1.0, np.radians(60); s = np.sqrt(n1**2 * np.sin(th)**2 - n2**2)
check('临界角 1.5/1.0', d(np.arcsin(n2 / n1)), 41.8, 0.05)
check('phi_TE 60°', d(2 * np.arctan(s / (n1 * np.cos(th)))), 95.7, 0.05)
check('phi_TM 60°', d(2 * np.arctan((n1 / n2)**2 * s / (n1 * np.cos(th)))), 136.2, 0.05)
check('穿透深度 μm', 1 / (2 * np.pi * s), 0.19, 0.005)
check('临界角 1.47/1.46', d(np.arcsin(1.46 / 1.47)), 83.3, 0.05)
check('临界角 Si/SiO2', d(np.arcsin(1.444 / 3.48)), 24.5, 0.05)
# 第 5 章：对称三模波导
V, ms = sym_modes(1.5, 1.45, 3.0, 1.55)
check('V', V, 4.67, 0.005)
for (u, w, ne), bu, bw, bn in zip(ms, [1.291, 2.561, 3.772], [4.489, 3.906, 2.754], [1.4962, 1.4851, 1.4676]):
    check('u', u, bu, 0.001); check('w', w, bw, 0.001); check('neff', ne, bn, 0.00006)
_, mt = sym_modes(1.5, 1.45, 3.0, 1.55, tm=True)
for (u, w, ne), bn in zip(mt, [1.4962, 1.4849, 1.4672]):
    check('neff TM', ne, bn, 0.00006)
check('TE0 穿透深度', 3 / ms[0][1], 0.67, 0.005)
check('TE2 穿透深度', 3 / ms[2][1], 1.09, 0.005)
check('单模芯厚 μm', 1.55 / (2 * np.sqrt(1.5**2 - 1.45**2)), 2.02, 0.005)
for m, b in zip([1, 2, 3], [4.61, 2.30, 1.54]):
    check(f'截止波长 m={m}', 2 * 6 * np.sqrt(1.5**2 - 1.45**2) / m, b, 0.005)
check('ray angle TE0', d(np.arcsin(ms[0][2] / 1.5)), 85.9, 0.05)
check('拍长 μm', np.pi / (2 * np.pi / 1.55 * (ms[0][2] - ms[1][2])), 70, 0.5)
# 单模厚度
check('石英单模 1.55', 1.55 / (2 * np.sqrt(1.47**2 - 1.46**2)), 4.53, 0.005)
check('石英单模 1.3', 1.3 / (2 * np.sqrt(1.47**2 - 1.46**2)), 3.80, 0.005)
check('SOI 单模', 1.55 / (2 * np.sqrt(3.48**2 - 1.444**2)), 0.245, 0.0005)
# SOI 220 nm
V, ms = sym_modes(3.48, 1.444, 0.11, 1.55); _, mt = sym_modes(3.48, 1.444, 0.11, 1.55, tm=True)
check('SOI V', V, 1.412, 0.0005); check('SOI TE0 neff', ms[0][2], 2.852, 0.0005)
check('SOI TM0 neff', mt[0][2], 2.056, 0.0005); check('SOI 穿透深度', 0.11 / ms[0][1], 0.10, 0.005)
# 非对称截止
n1, n2, n3, lam = 1.5, 1.45, 1.0, 1.55; k0 = 2 * np.pi / lam; NA = np.sqrt(n1**2 - n2**2)
for m, b in zip(range(3), [0.78, 2.80, 4.82]):
    check(f'非对称截止 m={m}', (m * np.pi + np.arctan(np.sqrt((n2**2 - n3**2) / NA**2))) / (k0 * NA), b, 0.005)
for m, b in zip(range(2), [0.91, 2.92]):
    check(f'非对称 TM 截止 m={m}', (m * np.pi + np.arctan((n1 / n3)**2 * np.sqrt((n2**2 - n3**2) / NA**2))) / (k0 * NA), b, 0.005)
# 第零章：石英与硅的折射率差、NA、单模厚度之比
check('折射率差之比', (3.48 - 1.444) / (1.47 - 1.46), 200, 5)
check('NA 之比', np.sqrt(3.48**2 - 1.444**2) / np.sqrt(1.47**2 - 1.46**2), 18, 0.6)
# 第零章图 0.2：V=3.8、半厚 0.5 的对称波导，k tan(ka)=alpha（偶）、-k cot(ka)=alpha（奇）
for k, al, odd in [(2.477, 7.185, 0), (4.886, 5.821, 1), (7.049, 2.840, 0)]:
    check(f'图0.2 k^2+alpha^2 (k={k})', k**2 + al**2, 7.6**2, 0.05)
    check(f'图0.2 alpha (k={k})', -k / np.tan(k * 0.5) if odd else k * np.tan(k * 0.5), al, 0.01)
check('图0.1 alpha', 1.8 * np.tan(0.9), 2.27, 0.005)
# FDTD
check('Courant Δt fs', 40e-9 / (3e8 * np.sqrt(3)) * 1e15, 0.077, 0.0005)
print('全部通过' if not bad else f'{bad} 处不符')
