# topconf-paper-figure

<p align="center">
  <a href="README.md">English</a> | <b>简体中文</b>
</p>

> **专为顶会论文（ICML · NeurIPS · ICLR · CVPR · ACL）打造的「零 AI 味」纯矢量主架构图 / 流程图 Agent Skill**
>
> 从论文方法源码（`.tex`）或草稿描述出发，直接生成**可编辑纯矢量 `.svg`** 与 **100% 无损矢量 `.pdf`**，内置双栏印刷尺寸定标与强制逐像素视觉验收闭环。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-1B6B5F.svg)](SKILL.md)
[![Pure Vector](https://img.shields.io/badge/Export-100%25%20%E7%BA%AF%E7%9F%A2%E9%87%8F%20SVG%20%E2%86%92%20PDF-4A3F8C.svg)](scripts/svg_tool.py)

![示例 1：多尺度开放词汇视觉定位与掩码分割 — 版式 A（上主线 + 下双局部解剖）](examples/demo_pipeline.png)
*示例 1 — 版式 A：顶部主线 + 底部双局部解剖（[`examples/build_demo_pipeline.py`](examples/build_demo_pipeline.py)）：经典 CVPR 多尺度开放词汇定位与指代掩码分割（`Swin/ViT + FPN P3–P5 -> N×Bi-Fusion -> Top-K 查询筛选 -> Decoder -> 动态掩码 Z_obj ⊗ P3 与检测框双头`），融合实景桌面照与半透明掩码/绿框预测、`4×4` 图文注意力矩阵 + 残差跨注意力模块、匈牙利二分图匹配与多任务 GIoU/Mask 损失（`188` 条纯矢量路径 + 1 张实景图、`0` 滤镜）。*

![示例 2：4 尺度混合 CNN–ViT 脑部 MRI 分割 U-Net — 版式 B（左主线 + 右局部解剖）](examples/medical_pipeline.png)
*示例 2 — 版式 B：左整体主线 + 右局部解剖（[`examples/build_medical_pipeline.py`](examples/build_medical_pipeline.py)）：经典 MICCAI 4 尺度混合 CNN–Transformer U-Net（`Enc 1–3 -> 3D Swin-ViT 瓶颈 -> Dec 3–1`），含 3 级空间注意力跳跃门控（`⊕`）、多尺度深度监督抽头（`ŷ₁, ŷ₂, ŷ₃`）、真实轴位 FLAIR MRI 病灶掩码 + 边缘不确定性光环（`Û`），右侧展开残差门控模块与韦恩图 Dice + Hausdorff 边界距离（`d_H`）几何（`142` 条矢量路径 + 1 张 MRI 切片、`0` 滤镜）。*

![示例 3：FiLM-CFG 3D 视动扩散策略（Diffusion Policy）— 版式 C（形态优先横向流）](examples/agent_pipeline.png)
*示例 3 — 版式 C：形态优先横向多阶段流（[`examples/build_agent_pipeline.py`](examples/build_agent_pipeline.py)）：经典 CoRL / NeurIPS 具身 3D 扩散策略，融合 3D 机器人 VLA 条件器（`2D+3D Fusion`、`Horizon Window`、`FiLM Proj φ`）、多视角 RGB + 3D 点云 + 6 自由度关节条输入、`N×Diffusion DiT` 迭代 DDIM 去噪（`T -> 0`）、无分类器引导（CFG）向量偏转图与噪声衰减调度，以及 6-DoF 末端轨迹与夹爪开合时序闭环控制（`136` 条矢量路径 + 2 张视觉素材、`0` 滤镜）。*

![v2.0 科学对象纯矢量原语库与柔和学术容器（风格 2）总览](examples/primitives_gallery.png)
*内置纯矢量科学原语总览 · 图表 1（[`references/svg_primitives.py`](references/svg_primitives.py) · [`examples/build_primitives_gallery.py`](examples/build_primitives_gallery.py)）：3D 特征/量化魔方/线框张量块、带内嵌 `❄️`/`🔥` 角标的梯形编解码器、LoRA 双梯形沙漏、高斯先验与纯矢量能量等高线下坡轨迹、内嵌 2D 矩阵热力图（全矩阵/Cholesky 下三角/对角/块对角）的视觉化公式、连续滑块门控、特殊 Token 高亮条、粗细两级箭头与风格 2 柔和标题栏容器（`346` 条纯矢量路径、`0` 位图、`0` 滤镜）。*

![v3.0 全方向 LLM 纯矢量原语图鉴（覆盖 8 大主流 LLM 研究方向）](examples/llm_primitives_catalog.png)
*v3.0 全方向 LLM 纯矢量原语图鉴 · 图表 2（[`examples/build_llm_primitives_catalog.py`](examples/build_llm_primitives_catalog.py)）：取材自 NeurIPS / ICML / ICLR / ACL 真实中稿主图，新增 20 个 LLM 专属纯矢量原语——因果/Attention Sink/Flash 分块注意力掩码、RoPE/MrRoPE 频谱条、Mamba/SSD 分块下三角矩阵、Top-k MoE + 共享专家 + 内嵌 Softmax 路由器、StreamingLLM 与 PagedAttention KV-Cache 内存布局、投机解码并行验证条、2:4 半结构化稀疏网格、SRAM ↔ HBM 内存墙、GRPO 组采样优势、MCTS/ToT 推理搜索树、DPO 偏好分叉、双分布融合曲线、文档堆 → 向量库 → GraphRAG 知识图谱、Agent 工具调用胶囊与 ReAct 循环环、多模态交错 Token 丝带及内嵌诊断小曲线（`503` 条纯矢量路径、`0` 位图、`0` 滤镜）。*

---

## 为什么做这个 Skill？

大多数直接用 AI 生成的论文架构图，审稿人一眼就能看出浓浓的 **“AI / SaaS 仪表盘味”**：
- 2×3 大圆角便当盒（Bento）卡片、彩色标题栏、滥用渐变与阴影滤镜（不仅显廉价，还会导致导出 PDF 时被光栅化为模糊位图块）；
- 彩虹配色与乱飞的箭头、同一颜色混用于完全不同语义的模块；
- 把正文里所有超参（$\lambda_1, \lambda_2, \mu, \beta$）硬塞进小方框，读者看 10 秒都抓不住重点；
- 画布宽度随手拉到 `1600+ px`，插进 LaTeX 双栏后字号缩成 `3 pt` 根本看不清，还经常出现隐蔽的并线短接、白底截断虚线或孤立标点。

**`topconf-paper-figure`** 将真实顶会 Oral / Best Paper 的人工矢量图（Illustrator / TikZ 审美）沉淀为可执行、可复用的 Agent Skill：

- **6 大顶会经典版式矩阵（A–F 速查选型）**：按论文方法拓扑自动选用 **A（上主线 + 下双局部解剖）**、**B（左主线 + 右局部放大）**、**C（紧凑横向流）**、**D（上总览/推理 + 下两阶段训练）**、**E（上主干 + 下单模块/特征演化放大带）** 或 **F（多列纵向泳道）**，兼顾“0.5 秒直觉印象”与“顶会级学术纵深”。
- **48 个全方向 LLM / 科学纯矢量原语库 + 视觉化公式**：全面覆盖 **8 大主流 LLM 顶会研究方向**——核心注意力/RoPE/FlashAttention、稀疏 MoE 与 Mamba/SSM、KV-Cache（StreamingLLM/PagedAttention）与 SRAM/HBM 内存墙、投机解码与 2:4 稀疏/量化、RLHF/DPO/GRPO 与 MCTS/ToT 推理树、RAG/向量库/GraphRAG、分角色 ReAct/工具调用 Agent（`agent_mark`、计算器/通用工具胶囊）、以及多模态交错 Token 丝带与示意/实测双模式小曲线；外加 3D 魔方张量、外形与训练状态解耦的 `module_block`/梯形编解码器、支持有向流向的 LoRA 沙漏及**内嵌严格对称/实测矩阵热力图的视觉化公式**。
- **顶会图库风格匹配仿照**：工作流内置从 [topconf-paper-figure-gallery.cn](https://topconf-paper-figure-gallery.cn/) 检索并挑选 **1–2 张与当前论文方法拓扑最匹配的真实顶会主图**，提炼并仿照其分区框架、线条层次与模块语言，绝不套用千篇一律的 AI 模板。
- **双风格学术审美（彻底去 AI 味）**：同时支持 **风格 1（极简锐利技术风，`rx <= 3`，ICML / NeurIPS 偏爱）** 与 **风格 2（柔和学术容器风，外框 `rx = 8–10` + 浅色平铺标题条 + 粗灰宏观阶段过渡箭头，CVPR / AAAI / MICCAI / IJCV 常见）**；两种风格均严格禁止 `<filter>` 阴影滤镜、霓虹渐变与空洞文字卡片。
- **语义配色严格统一（同物同色、异物异色）**：低饱和柔和学术色板，每种颜色严格绑定唯一语义——冻结底座（天蓝）、可训练模块（淡粉）、反事实/对比信号（暖橙虚线）、并列 Loss 目标（淡紫）、离线合并部署模型（青绿），底部配水平居中的单行色卡图例。
- **真实场景具象化 + 内置纯矢量小人/小动物图标库**：拒绝空洞的 `"Input x"` 占位框，按论文领域自动融入真实具象案例——视觉/多模态顶会直接嵌入真实 VQA 实景图与问答对、医学影像直接嵌入真实脱敏 MRI/CT 切片与 ECG 波形、Agent 工作用大尺寸精致机器人/小狐狸代表智能体与路由器；配套醒目尺寸（`1.2–1.5×`）纯矢量图标库（**猫头鹰、小猫、小狐狸、机器人、教授/学生/医生头像、❄、🔥、🛡、✓/✗、⚡**）。
- **紧凑少留白 + 创新点 3 级视觉高亮（Tier 1 / 2 / 3）**：双栏主图默认压缩至 **`1080 × 445–475 px`**、容器内边距 `10–12 px`、模块间隙 `8–14 px`，配套 `svg_tool.py density` 自动检测空间填充率与空洞；核心创新模块（Tier 1）强制放大 `1.35×–1.6×` 并用**纯矢量双层柔光外环 + `1.8–2.2 px` 加粗主色框（`highlight_frame` / `highlight=True`）+ 加粗主干箭头**突出视觉 C 位，常规底座细线退后，0.5 秒一眼锁定核心贡献。
- **无损矢量导出 + 嵌套缩放/单双栏审计 + 强制逐像素 QA 闭环**：内置跨平台工具脚本 [`scripts/svg_tool.py`](scripts/svg_tool.py) 与 [`scripts/svg_audit.py`](scripts/svg_audit.py)，支持 macOS / Linux / Windows 自动按 **`Chrome / Edge / Chromium → Inkscape → rsvg-convert → CairoSVG`** 降级导出纯矢量 PDF；完整解析 `viewBox` 与嵌套 `<g transform>` 印刷字号（支持 `--width 220 --width-source columnwidth --strict` 单栏严格检查与 `--pdf` 文字层/位图层复核），配套 **33 项自动化验收回归测试**（[`docs/VALIDATION.md`](docs/VALIDATION.md)）。

---

## 一键安装

兼容 **Antigravity、Claude Code、Codex、Gemini CLI、OpenCode** 及所有支持标准 `SKILL.md` 的 AI 编程助手：

```bash
# Antigravity（全局安装）
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.gemini/config/skills/topconf-paper-figure

# Claude Code（全局安装）
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.claude/skills/topconf-paper-figure

# Codex（全局安装）
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.agents/skills/topconf-paper-figure

# Gemini CLI（全局安装）
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.gemini/skills/topconf-paper-figure

# OpenCode（全局安装）
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.config/opencode/skills/topconf-paper-figure
```

也可以仅安装在当前论文项目目录内（项目级生效）：

```bash
git clone https://github.com/Tai-Jing/topconf-paper-figure .agents/skills/topconf-paper-figure
```

---

## 仓库目录结构

```text
topconf-paper-figure/
├── SKILL.md                        # 核心 Agent Skill 工作流、硬性规范与 QA 协议
├── README.md                       # 英文文档
├── README_CN.md                    # 简体中文文档（本文件）
├── references/
│   ├── style_guide.md              # 反 AI 味设计规范、一色一义色板、印刷字号公式与 QA 检查表
│   ├── figure_decisions.md         # 首图用途分流、公平并列对照与文本/多模态证据规则
│   ├── figure_plan.py              # 用途判断、并列面板槽位对齐与证据片段定位辅助
│   └── svg_primitives.py           # 48 个可复用纯矢量 SVG 原语（3D 张量、LLM 全方向原语、学术微图标）
├── scripts/
│   ├── svg_tool.py                 # 跨平台 CLI 工具：lint / export / render-png / density / zoom / check-pdf
│   └── svg_audit.py                # 真实栏宽、嵌套变换字号与 PDF 文字/位图层静态审计器
├── tests/
│   └── test_acceptance.py          # 33 项自动化验收与回归测试（T01–T09）
└── examples/
    ├── assets/                     # 高对比无版权领域视觉锚点素材（桌面实景照、脑部 FLAIR MRI、3D 机器人）
    ├── build_demo_pipeline.py      # 示例 1（版式 A · 视觉/CV）：多尺度开放词汇定位与掩码分割脚本
    ├── demo_pipeline.{svg,pdf,png} # 示例 1 可编辑 SVG、无损 PDF 与高清预览
    ├── build_medical_pipeline.py   # 示例 2（版式 B · 医学影像）：4 尺度混合 Swin-UNet + 深度监督脚本
    ├── medical_pipeline.{svg,pdf,png}
    ├── build_agent_pipeline.py     # 示例 3（版式 C · 具身智能/机器人）：FiLM-CFG 3D 扩散策略脚本
    ├── agent_pipeline.{svg,pdf,png}
    ├── build_primitives_gallery.py     # 纯矢量科学原语与风格 2 容器总览脚本（图表 1）
    ├── primitives_gallery.{svg,pdf,png}
    ├── build_llm_primitives_catalog.py # v3.0 全方向 LLM 纯矢量原语图鉴脚本（图表 2 · 覆盖 8 大方向）
    └── llm_primitives_catalog.{svg,pdf,png}
```

---

## 工具脚本用法（`scripts/svg_tool.py`）

支持 `uv run`（内置 PEP 723 依赖声明）或任意 Python 3.10+ 环境（`lint` 与 `export` 仅需标准库；`render-png` / `zoom` / `check-pdf` 需 `pymupdf` 与 `pillow`）：

```bash
# 1. 静态检查 SVG：检测 <filter> 光栅化、大圆角、嵌套变换及印刷字号
#    （单栏插图可传入真实栏宽：--width 220 --width-source columnwidth --strict）
python3 scripts/svg_tool.py lint --input examples/demo_pipeline.svg --textwidth-pt 486

# 2. 导出 100% 无损纯矢量 PDF（自动降级：Chrome -> Inkscape -> rsvg-convert -> CairoSVG）
python3 scripts/svg_tool.py export --input examples/demo_pipeline.svg --output examples/demo_pipeline.pdf

# 3. 渲染高清 PNG 并自动检测空间填充率（防止大片无效留白）
python3 scripts/svg_tool.py render-png --input examples/demo_pipeline.pdf --output examples/demo_pipeline.png --dpi 260
python3 scripts/svg_tool.py density --input examples/demo_pipeline.png

# 4. 局部放大密集连线走廊（归一化坐标 x0,y0,x1,y1），排查并线与对齐瑕疵
python3 scripts/svg_tool.py zoom --input examples/demo_pipeline.png --box 0.34,0.0,0.62,1.0 --output /tmp/zoom_qa.png

# 5. 检查编译后的论文 PDF 对应页面，并核查正文页数边界（如 ICML 8 页上限）
python3 scripts/svg_tool.py check-pdf --input main.pdf --page 5 --boundary-page 8 --output /tmp/page5.png
```

---

## 对话调用示例

安装完成后，在论文项目中直接这样向 Agent 提问即可触发：

> 请使用 `topconf-paper-figure` 技能，先阅读我的 `chapters/methodology.tex` 核对真实架构名称（例如 Attention 还是 SSM）、模块名与符号流向，帮我重新设计并绘制论文主架构图（Figure 2）。要求导出可编辑 `figures/pipeline.svg` 和无损矢量 `figures/pipeline.pdf`，编译进 `main.pdf`，并对整图、密集连线局部放大图以及论文对应页做逐像素验收。

如果在还没有 `.tex` 的构思阶段，也可以直接把方法步骤发给 Agent：

> 请使用 `topconf-paper-figure` 技能，根据我下面这 4 个阶段的方法描述画一张 ICML 风格无 AI 味纯矢量主架构图（`.svg` + 无损 `.pdf`），确保同物同色、零遮挡并做好局部放大自查：……

---

## 开源协议

MIT © [Tai-Jing](https://github.com/Tai-Jing)
