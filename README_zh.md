<div align="center">

<img src="./assets/hero-banner.svg" width="100%" alt="research-figure — 顶会级 ML/AI 科研绘图、复杂架构图与无竖线三线表 Skill" />

<p>
  <a href="./README.md">English</a> · <b>简体中文</b>
  · <a href="#快速安装与使用">快速开始</a>
  · <a href="https://github.com/INWLY/research-taste">配套技能：research-taste</a>
  · <a href="./LICENSE">MIT</a>
</p>

</div>

**`research-figure`** 是一个可独立安装的科研绘图 Agent Skill，覆盖论文配图设计、实验数据绘图（Matplotlib）、复杂模型架构图（Python / SVG / HTML 转矢量 PDF / TikZ）、无竖线 LaTeX 三线表、PyTorch 伪代码与印刷字号审查。

本技能融合了 **何恺明（Kaiming He）的视觉克制美学** 与 **Princeton University · Zhuang Liu Lab 的 [`figure-guide`](https://github.com/zlab-princeton-internal/figure-guide)**（CC BY 4.0）。

> **需要问题发现、对照实验设计、CSV/JSONL 数据审计或论文写作？** 请搭配使用配套仓库 **[`INWLY/research-taste`](https://github.com/INWLY/research-taste)** — 两个 Skill 既可独立安装使用，也可在写论文时自动协同。

---

## 核心规范

> **扫读检验（Scanning Test）：** 一篇好论文，读者仅扫一眼关键图表与图注，甚至不读正文，就能明白你的核心主张与结论。

| 维度 | `research-figure` 规范 |
| :--- | :--- |
| **字体与字号** | 图表默认使用 **Arial / Helvetica** 无衬线字体（`apply_kaiming_style()` / `apply_zlab_style()`）；公式密集机制图可选衬线 `apply_paper_serif_style()`。图中字号需接近图注字号，并在 100% 缩放 PDF 与 `check_svg.py` 中核验。 |
| **Matplotlib 绘图** | 折线/散点优先横向矩形；Y 轴手动设置整洁刻度；浅灰虚线网格；柱图用直角矩形；热力图禁用红绿改用蓝橙/色盲友好色带；内置 `ZLAB_COLORS`、Kaiming 与 Morandi 色板。 |
| **架构图与流程图** | 主图（Fig. 1）保持简洁突出核心思想，完整流水线后置；默认纯黑细边框与短尖箭头；禁用 AI 生成 HTML 常见问题（全大写、满屏加粗、灰字灰弧线、厚阴影）。 |
| **LaTeX 表格** | **全部去除竖线（`|`）**，数值列等宽居中（`x{w}`），舒适行距（`\tablestyle`、`\shline`），句首大小写表头，**仅加粗每列最优值**。 |
| **导出与审查** | 图表统一导出**矢量 PDF**（`bbox_inches='tight'` / `pdfcrop`），附带可编辑 SVG 与预览 PNG；交付前必须目视检查渲染结果；绝不编造数据或误差带。 |

---

## 架构设计：按需加载

<p align="center">
  <img src="./assets/figure-workflow.svg" alt="research-figure 渐进式按需加载架构图" width="100%" />
</p>

---

## 图表与模板画廊

以下示例均使用**示意性合成数据**。投稿排版时请按实际栏宽检查字号，必要时拆开密集多面板图。

### 复杂模型框架图

**分层注入。** 三组视觉特征分别在语言模型第 4、8、12 层之后注入，右侧展开查询、键值、门控与残差。结构匹配的项目可将 `--demo` 替换为 `--config model.json`（支持 2–5 组层号、1–4 张配准图像）。

![视觉和语言双塔、分层注入、门控细节及图块对齐](./assets/layered_grounding.png)

**多尺度汇合。** 频谱、三个膨胀率响应、权重和输出由同一次模拟前向计算产生，下方展开滤波、感受野与跨尺度归一化。

![频域残差、并行膨胀滤波和尺度门控](./assets/temporal_pyramid.png)

### 动机图示例

同一片屋顶发生局部变化，整幅图也同时变亮。固定阈值后直接比较亮度会误报 50 个图块；扣除亮度差中位数后，这个模拟样本中的误报降到 0。

![白色轮廓标出变化区域，两张热图使用相同的色标和阈值](./assets/paper_motivation.png)

### `paper-serif` 模型架构与机制图（`paper_arch_kit.py --all`）

<p align="center">
  <img src="./assets/showcase_arch_wavelet_pipeline.png" alt="paper_arch_kit.py v2 生成的多阶段小波视频流水线图" width="100%" /><br/>
  <sub>纯白 TikZ 印刷风三阶段小波视频流水线：多级平滑波形、虚线公式标、零竖线 <code>booktabs</code> 预算表与关键帧缩略带。</sub>
</p>

<table>
  <tr>
    <th width="50%">循环流展开（Looped Flow Unrolling）</th>
    <th width="50%">SADL 总览框架图</th>
  </tr>
  <tr>
    <td align="center">
      <img src="./assets/showcase_arch_looped_flow.png" alt="paper_arch_kit.py 生成的循环流展开图" width="100%" /><br/>
      <sub>极细矢线与 STIX 数学符号呈现潜状态循环展开。</sub>
    </td>
    <td align="center">
      <img src="./assets/showcase_arch_sadl_overview.png" alt="paper_arch_kit.py v2 生成的 SADL 总览框架图" width="100%" /><br/>
      <sub>清晰标注 <code>× sg</code> 梯度截断支路的整体架构视图。</sub>
    </td>
  </tr>
</table>

### 莫兰迪表征几何与嵌入分布（`kaiming_plot_kit.py --embeddings`）

<p align="center">
  <img src="./assets/showcase_exp_pca_neural_geometry.png" alt="莫兰迪 PCA 双标图与 4 幅 3D 悬浮神经几何流形" width="100%" /><br/>
  <sub><b>莫兰迪 PCA 双标图与 3D 悬浮神经几何（<code>--neural-geometry</code>）</b> — 玫瑰–鼠尾草与鼠尾草–云雾双标图（雾感径向 KDE 晕染、放射状载荷向量与右侧 <code>Density</code> 色条 + 图例）；下行 4 幅无边框 3D 悬浮流形带环境光投影阴影。</sub>
</p>

<p align="center">
  <img src="./assets/showcase_exp_tsne_umap.png" alt="2×2 高密度 t-SNE 与 UMAP 分布图" width="100%" /><br/>
  <sub><b>2×2 高密度 t-SNE &amp; UMAP 套件（<code>--embeddings</code>）</b> — Arial 无衬线、每图 1,800+ 点与逐簇 KDE 柔雾：(a) 混叠基线，(b) 非对称有机簇与质心菱形，(c) 跨域 Source / Target 对齐，(d) 按预测熵 <i>H(y|x)</i> 着色的变宽连续潜流形。</sub>
</p>

### 实验、诊断与编辑级图表套件

<p align="center">
  <img src="./assets/showcase_exp_scaling_ebr.png" alt="缩放加速曲线、分组柱状图与误差堆叠分解" width="100%" /><br/>
  <sub><b>缩放加速与分解套件（<code>--academic</code>）</b> — 空心白芯标记、Logit 精度轴与加速比箭头（<code>8×</code> / <code>420×</code>）、分组柱及 100% 堆叠分解。</sub>
</p>

<p align="center">
  <img src="./assets/showcase_exp_radial_multimodal.png" alt="环形极坐标多指标柱状图、莫兰迪 3D PCA 与断轴点须图" width="100%" /><br/>
  <sub><b>多模态评估套件（<code>--academic</code>）</b> — (a) 环形极坐标多指标柱，(b) 莫兰迪 3D PCA 散点，(c) 断轴中位数 + 区间点须图。</sub>
</p>

<table>
  <tr>
    <th width="50%">理论子空间投影几何</th>
    <th width="50%">流式漂移告警与熵等高线</th>
  </tr>
  <tr>
    <td align="center">
      <img src="./assets/showcase_exp_theory_geometry.png" alt="理论子空间投影几何图" width="100%" /><br/>
      <sub><code>--more-academic</code>：切空间 / Jacobian 分量投影示意。</sub>
    </td>
    <td align="center">
      <img src="./assets/showcase_exp_streaming_diagnostics.png" alt="流式漂移告警与熵等高线诊断图" width="100%" /><br/>
      <sub><code>--more-academic</code>：Cramér–Rao 漂移追踪与熵等高线。</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="./assets/showcase_cvpr_plots.png" alt="CVPR 编辑级三联图" width="100%" /><br/>
  <sub><b>编辑级三联图（<code>--cvpr</code>）</b> — 雷达图、精度–延迟气泡前沿、深蓝主柱 + 斜纹消融柱。</sub>
</p>

<p align="center">
  <img src="./assets/showcase_data_gallery.png" alt="2×2 顶会数据可视化画廊" width="100%" /><br/>
  <sub><b>2×2 数据画廊（<code>--gallery</code>）</b> — 误差带 + 放大镜插图、对数 FLOPs 前沿、双向消融差值柱、分块余弦距离矩阵。</sub>
</p>

<table>
  <tr>
    <th width="50%">3D 等轴测张量切片（GroupNorm）</th>
    <th width="50%">非对称编解码架构（MAE）</th>
  </tr>
  <tr>
    <td align="center">
      <img src="./assets/showcase_groupnorm_cubes.png" alt="GroupNorm 3D 等轴测张量切片图" width="100%" /><br/>
      <sub><code>kaiming_diagram_kit.py --demo</code>：纯 Python 四立方体 <code>(N, C, H, W)</code> 切片图。</sub>
    </td>
    <td align="center">
      <img src="./assets/showcase_mae_architecture.png" alt="MAE 非对称编解码架构图" width="100%" /><br/>
      <sub><code>kaiming_diagram_kit.py --demo</code>：斜纹掩码网格、可见 Token 与梯度截断回路。</sub>
    </td>
  </tr>
</table>

<table>
  <tr>
    <th width="50%">破除迷思诊断图（ResNet Fig. 1 风格）</th>
    <th width="50%">双探针甜点扫描（MAE 风格）</th>
  </tr>
  <tr>
    <td align="center">
      <img src="./assets/archetype1_myth_killer.png" alt="破除迷思诊断图" width="100%" /><br/>
      <sub><code>kaiming_plot_kit.py --demo</code>：直标曲线与双向间距箭头。</sub>
    </td>
    <td align="center">
      <img src="./assets/archetype5_sweet_spot.png" alt="双探针甜点扫描图" width="100%" /><br/>
      <sub><code>kaiming_plot_kit.py --demo</code>：单一默认锚点连续扫描曲线。</sub>
    </td>
  </tr>
</table>

<details>
<summary><b>内置 LaTeX、HTML 与 SVG 模板（8 套）</b></summary>

- **[`templates/mae_comparison_table.tex`](./.agents/skills/research-figure/templates/mae_comparison_table.tex)** — MAE / zlab 单栏零竖线主对比表：`\tablestyle{4pt}{1.1}`、`\shline`、等宽居中 `x{w}` 列，仅加粗每列最优值。
- **[`templates/ablation_subtable.tex`](./.agents/skills/research-figure/templates/ablation_subtable.tex)** — `booktabs` + `subcaption` + `colortbl` 紧凑 3 列消融矩阵与灰底默认行。
- **[`templates/results_delta_table.tex`](./.agents/skills/research-figure/templates/results_delta_table.tex)** — 配色差值主结果表（浅蓝 `\poscell`、浅红 `\negcell`、灰色内联 95% CI、旋转分组表头、零竖线）。
- **[`templates/algorithm_pytorch.tex`](./.agents/skills/research-figure/templates/algorithm_pytorch.tex)** — 约 15 行 PyTorch 伪代码，`\codehl{...}` 高亮核心 1–3 行。
- **[`templates/conceptual_side_by_side.svg`](./.agents/skills/research-figure/templates/conceptual_side_by_side.svg)** — 严格符合 `figure-guide` 的并排范式对比模板（Arial、纯黑线条、Vero 浅底色块、零阴影）。
- **[`templates/diagram_explorer.html`](./.agents/skills/research-figure/templates/diagram_explorer.html)** — 4 套风格并排对比 HTML/SVG 布局探索页（极简流、新旧对比、Vero 色块、DyT 深底白字），配合 `scripts/html_to_pdf.py` 直出矢量 PDF。
- **[`templates/figure_layout_snippets.tex`](./.agents/skills/research-figure/templates/figure_layout_snippets.tex)** — LaTeX 版面代码片段（`\captionsetup{font=footnotesize}`、通栏 `figure*`、对称 `subfigure`、`wrapfigure` 与跨页四边闭合 `tcolorbox`）。
- **[`templates/tikz_diagram.tex`](./.agents/skills/research-figure/templates/tikz_diagram.tex)** — 独立 LaTeX/TikZ 残差与 stop-grad 模块模板。

</details>

<details>
<summary><b>规范手册与自动化审查脚本</b></summary>

- **[`references/figure-guide-rules.md`](./.agents/skills/research-figure/references/figure-guide-rules.md)** — 完整 9 节 `figure-guide` 核心规范手册（CC BY 4.0）。
- **`scripts/check_svg.py --figure-guide`** — 自动审查排版字号、无衬线字体、纯黑主色、投影、全大写与过度加粗。
- **`scripts/check_latex_table.py`** — 自动审查三线表零竖线、`\arraystretch >= 1.0`、图注置下、仅加粗单列最优与小数位数一致。
- **`scripts/html_to_pdf.py`** — 调用无头 Chrome/Edge 将 HTML/SVG 直出为**真矢量 PDF**（可选 `pdfcrop`）。
- **`plot_zlab_template()`、`set_round_yticks()`、`validate_zlab_plot()`** — `scripts/kaiming_plot_kit.py` 新增的 `figure-guide` 绘图与审计原语。

</details>

---

## 快速安装与使用

### 1. 全局安装

**Windows（PowerShell）：**
```powershell
git clone https://github.com/INWLY/research-figure.git
cd research-figure

foreach ($base in @("$env:USERPROFILE\.gemini\config\skills", "$env:USERPROFILE\.agents\skills")) {
  $dest = Join-Path $base "research-figure"
  New-Item -ItemType Directory -Force $base | Out-Null
  Remove-Item -Recurse -Force $dest -ErrorAction SilentlyContinue
  Copy-Item -Recurse .\.agents\skills\research-figure $dest
}
```

**macOS / Linux（bash）：**
```bash
git clone https://github.com/INWLY/research-figure.git
cd research-figure

mkdir -p ~/.gemini/config/skills ~/.agents/skills
rm -rf ~/.gemini/config/skills/research-figure ~/.agents/skills/research-figure
cp -r .agents/skills/research-figure ~/.gemini/config/skills/research-figure
cp -r .agents/skills/research-figure ~/.agents/skills/research-figure
```

### 2. 运行绘图引擎与测试

```bash
# 复杂模型架构与机制示例
uv run --with matplotlib --with numpy .agents/skills/research-figure/scripts/layered_grounding.py --demo --outdir demo_figs/complex
uv run --with matplotlib --with numpy .agents/skills/research-figure/scripts/temporal_pyramid.py --outdir demo_figs/complex
uv run --with matplotlib --with numpy .agents/skills/research-figure/scripts/paper_arch_kit.py --all --outdir demo_figs/arch

# 实验数据图、zlab 风格（apply_zlab_style / ZLAB_COLORS）与莫兰迪几何套件
uv run --with matplotlib --with numpy .agents/skills/research-figure/scripts/kaiming_plot_kit.py --all --outdir demo_figs/plots

# 编程式 SVG 架构图引擎（GroupNorm 3D 立方体 + MAE -> SVG + 2× PNG）
uv run --with resvg-py .agents/skills/research-figure/scripts/kaiming_diagram_kit.py --demo --outdir demo_figs/svg

# 印刷栏宽字号检查与单元测试
python .agents/skills/research-figure/scripts/check_svg.py path/to/figure.svg --width 3.25 --min-pt 6.5
uv run --with matplotlib --with numpy python -m unittest discover -s tests -v
```

---

## 仓库结构

```text
research-figure/
├── README.md
├── README_zh.md
├── LICENSE                                  # MIT 开源协议
├── assets/                                  # Banner、架构图与示例图表画廊
├── tests/                                   # 架构、绘图、论文与表格/排版测试
│   ├── test_architecture.py
│   ├── test_figures.py
│   ├── test_paper.py
│   └── test_layout.py
└── .agents/skills/research-figure/          # 可直接安装的 Agent Skill 本体
    ├── SKILL.md                             # 扫读检验与路由入口
    ├── references/
    │   ├── paper-figures.md                 # 论文配图、图注排版、版面节奏与布局探索
    │   ├── complex-architecture.md          # 极简/复杂模型图与反 AI-HTML 规范
    │   └── visuals-and-tables.md            # Arial/zlab/Kaiming/Morandi 绘图与制表规范
    ├── scripts/
    │   ├── architecture.py
    │   ├── check_svg.py
    │   ├── kaiming_diagram_kit.py
    │   ├── kaiming_plot_kit.py              # v7（新增 apply_zlab_style 与 ZLAB_COLORS）
    │   ├── layered_grounding.py
    │   ├── paper_arch_kit.py
    │   ├── paper_canvas.py
    │   ├── paper_example.py
    │   └── temporal_pyramid.py
    └── templates/
        ├── mae_comparison_table.tex
        ├── ablation_subtable.tex
        ├── results_delta_table.tex
        ├── algorithm_pytorch.tex
        ├── conceptual_side_by_side.svg
        └── tikz_diagram.tex
```

---

## 致谢与参考来源

- 视觉克制美学与经典图表范式灵感来自 **何恺明（Kaiming He）** 代表作（ResNet、GroupNorm、MoCo、MAE）。
- 字体、架构图、绘图、表格、图注、版面与导出规范部分融合自 **Princeton University · Zhuang Liu Lab**：[`zlab-princeton-internal/figure-guide`](https://github.com/zlab-princeton-internal/figure-guide)（CC BY 4.0）。
- 配套问题发现、数据审计与论文写作技能：[`INWLY/research-taste`](https://github.com/INWLY/research-taste)。

## 开源协议

基于 [MIT License](./LICENSE) 开源。
