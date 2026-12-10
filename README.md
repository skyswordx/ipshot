# 集成光学 · 入门手册（ipshot）

集成光学（集成光子技术）的零基础入门和开卷速查手册，适合黑白打印。

- **源文件**：`tex/`（ctexbook，XeLaTeX 编译）
- **排版模板**：复用 [Triwalt/modernshot](https://github.com/Triwalt/modernshot) 的版式、五种框、题型索引、决策树、术语表和编译脚本

- **下载最新版 PDF**：<https://github.com/skyswordx/ipshot/releases/latest/download/ipshot.pdf>

## 内容

正文（第 0 到 7 章）只依据新版讲义；新版相对旧版的新增和改动列在书前的对照表里，正文中标【新版新增】。

- 第零章「零基础入门」：五个核心概念（约束靠全反射、模式是驻波乘行波、模式方程是相位自洽、$V$ 决定模式数、数值方法是把麦克斯韦方程摆到网格上），加一个六条的数学预备包
- 第 1 章 绪论：定义、历史、材料平台对比、应用
- 第 2 章 电磁场基础：麦克斯韦方程、边界条件、时谐场、平面波
- 第 3 章 界面反射与全反射：Snell、Fresnel、临界角、全反射相移、倏逝波
- 第 4 章 平板波导射线法：自洽条件、传播常数、有效折射率、导模条件
- 第 5 章 平板波导波动方程法：Helmholtz 方程、TE/TM 特征方程、图解法、模式数与单模、截止、$b$–$V$ 曲线、场分布、正交与模式展开
- 第 6 章 数值方法：方法分类、FDTD 与 FMM 对比、中心差分、Yee 网格、更新公式、PML、光源、流程
- 第 7 章 综合例题与答题模板
- 附录 A 旧版讲义的后续内容（新版尚未讲到，只作预习）：条形波导、耦合模理论、无源器件、有源器件
- 书前的题型索引（题型对应的讲解页和例题页），书末的术语表（按拼音，英文缩写按字母，符号写在术语名后）和关键词索引

框分五类：【公式】【套路】【易错】【直觉】【例】，靠图标、文字标签和边框样式区分。课件出处写作 `[I1-s页]`、`[I2-s页]`、`[N-s页]`、`[25-…]`，页码按课件右下角印的数字。标「补充」的内容不在课件里。

## 编译

需要 TeX Live（XeLaTeX、makeindex、ctex、tcolorbox、pgfplots）、Noto Serif CJK SC / Noto Sans CJK SC 字体，以及 Python 包 `pypinyin`。

```
python tools/make_glossary.py tex   # 改了 tex/gloss-*.tex 后重新生成术语表
python tools/check_numbers.py      # 核对例题数值
python tex/build.py tex             # 整本编译，输出 tex/build/main.pdf
python tex/build.py tex ch05-wave   # 快速模式：只排给定的章，输出 tex/build/fast.pdf
```

TeX Live 不在 PATH 里时，用环境变量 `TEXBIN` 指定可执行文件目录。仓库不保存 PDF。

## 参与贡献

欢迎同学一起改：发现错误、讲得不清楚的地方、课件页码对不上，都可以提 Issue；想直接改的，fork 后提 Pull Request。

- 改动只动 `tex/` 下的源文件，提交前整本编译一遍，确认没有报错和未定义引用；有数值测试的仓库请顺手跑一遍测试。
- 文风：写成连贯的段落，不用破折号，不用引号制造语气；公式、数字和课件页码改动时请在 PR 里说明依据（课件哪一页）。
- 和课件不一致的地方保留课件的说法，在【易错】框里注明常见数据和依据，不直接替换。
- 仓库不保存 PDF，编译好的版本见 Releases。
