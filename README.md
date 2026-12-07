<p align="center">
  <strong>简体中文</strong> | <a href="README.en.md">English</a>
</p>

# minimized-ppt

**面向 AI 编程 Agent 的“图大字少字大”学术 PPT 排版规范与自动化风格审计 Skill。**

跨平台支持 **Linux / WSL / macOS / Windows**。把“大图占屏、短语去 bullet、16 pt 正文硬底线、可审计色板、同页递进、先脚本再看图门禁”固化为 Agent 可执行的 `.pptx` 工程标准，告别密密麻麻的字墙与默认模板味。

---

## 成品效果展示（均由本 Skill 生成后脱敏导出）

<table>
  <tr>
    <td width="50%" align="center">
      <a href="assets/showcase-01-architecture.png"><img src="assets/showcase-01-architecture.png" alt="Vector System Architecture" width="100%"/></a><br/>
      <sub><b>① 白底通栏 · 三段式矢量架构 + 左侧色条双栏</b><br/>图主导视野、无边框矢量流程图、16 pt+ 极简要点</sub>
    </td>
    <td width="50%" align="center">
      <a href="assets/showcase-02-benchmark-kpi.png"><img src="assets/showcase-02-benchmark-kpi.png" alt="Benchmark Chart and Giant KPIs" width="100%"/></a><br/>
      <sub><b>② 70/30 左大图 + 右侧巨型彩色 KPI + 底部结论</b><br/>对数实测对比图 + 40 pt 语义着色指标 + 1 句核心结论</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="assets/showcase-03-progressive-step.png"><img src="assets/showcase-03-progressive-step.png" alt="6-Step Progressive Stepper and Evidence Split" width="100%"/></a><br/>
      <sub><b>③ 同页 6 步递进条 + 局部红框放大 + JSON/规则对照</b><br/>高亮当前步骤、无动画依赖递进叙事、强对比工程红线</sub>
    </td>
    <td width="50%" align="center">
      <a href="assets/showcase-04-evidence-grid.png"><img src="assets/showcase-04-evidence-grid.png" alt="2x3 Visual Evidence Card Grid" width="100%"/></a><br/>
      <sub><b>④ 极简亮栏 · 2×3 视觉证据卡片网格</b><br/>高对比裁片实例 + 前后对照高亮 + 零文字拥挤</sub>
    </td>
  </tr>
</table>

---

## 一句话安装（直接让你的 Agent 装）

把下面这句话复制发给你的 AI Agent（Antigravity、Claude Code、Codex、Cursor 等）：

> 请读取 https://raw.githubusercontent.com/26kyo/minimized-ppt/main/AGENT_INSTALL.md ，帮我安装 `minimized-ppt` skill，装完运行自检并汇报结果。

---

## 核心规范一览（`13.333" × 7.50"` 16:9 基准）

| 维度 | 硬指标与设计约定 |
| :--- | :--- |
| **字体家族** | 英文统一 **`Arial`**（兼容 `Aptos`）；中文配 **`Microsoft YaHei`** / `Noto Sans CJK SC`；拒绝 `Calibri` / `等线` / `宋体` |
| **正文底线** | **`16–20 pt`**（**`16 pt` 硬底线**，Sparse JC 页优先 `18–20 pt`），行距 `1.35–1.5×`；紧凑表格/角标 `≥ 13 pt` |
| **视觉锚点** | 巨型指标/关键词 **`36–44 pt` Bold**；标题 `28–32 pt`（白底通栏）或 `21–24 pt` 结论式标题（深炭档馆） |
| **图幅与文字量** | 数据页图占 **45–75%**；单页目标 `≤ 120` 字符（硬上限 `200`）；保留 **25–35%** 留白 |
| **无 bullet 文案** | 默认不用项目符号墙；改用短句、箭头链 `→`、左侧色条、`01–04` 编号卡或 Booktabs 三线表 |
| **双主题体系** | 默认 **`白底通栏`**（`#FFFFFF` 底 + `#004D80` 顶栏 + 无边框插图）；备选 **`深炭档馆`**（`#14110E` 底 + 圆角白卡衬图） |
| **双门禁验收** | 1) `audit_ppt_style.py` 机审 TSV（`SMALL_TEXT` / `TEXT_HEAVY` / `LOW_FIG` / `STRAY_FONT` / `ASPECT_SQUISH` / `STRAY_PH` / `BULLET_WALL`）<br>2) 导出 PNG 后逐页人工/Agent 视觉检查，确保无截断、重叠或拉伸 |

---

## 手动安装与本地测试

1. 将 `minimized-ppt/` 复制到你的 Agent skills 目录（如 `~/.gemini/config/skills/minimized-ppt`、`~/.claude/skills/minimized-ppt`、`~/.codex/skills/minimized-ppt` 或 `~/.cursor/skills/minimized-ppt`）。
2. **使用 [`uv`](https://docs.astral.sh/uv/)（推荐）**：脚本内置 PEP 723 依赖声明，直接运行：
   ```bash
   uv run minimized-ppt/scripts/audit_ppt_style.py your_deck.pptx
   ```
3. **未使用 `uv`**：
   ```bash
   python3 -m venv minimized-ppt/.venv
   minimized-ppt/.venv/bin/pip install -r minimized-ppt/requirements.txt
   minimized-ppt/.venv/bin/python minimized-ppt/scripts/audit_ppt_style.py your_deck.pptx
   ```
4. **运行单元测试**（在临时目录动态生成样本，仓库内零测试用二进制文件）：
   ```bash
   uv run --with python-pptx --with Pillow python3 -m unittest discover -s tests -v
   ```

---

## 边界、可选配合与致谢

- **作用域边界**：本仓库为**独立净室 MIT 开源实现**，专注 PPT 版式设计、字号与留白约束及自动化审计门禁，**不包含科研数据绘图模块**。
- **推荐配合 [`26kyo/office-skill`](https://github.com/26kyo/office-skill)（可选）**：生成 `.pptx` 后可直接使用 `office_read.py --render` 完成省 Token 检视与 PNG 渲染门禁；不安装时亦可直接调用本机 `LibreOffice` + `pdftoppm` 完成视觉验收。
- **科研矢量配图（可选上游）**：如需按与 PPT 一致的色板自绘定量科研图件，可搭配任意科研绘图工作流（作者个人实践另搭配了参考 `nature-figure` 与 [`ChenLiu-1996/figures4papers`](https://github.com/ChenLiu-1996/figures4papers) 设计理念的独立绘图 Skill；本仓库**不包含**上述绘图工具的任何代码、模板或第三方素材）。
- **开源依赖**：`python-pptx` (MIT)、`Pillow` (HPND)，以及可选外部渲染工具 `LibreOffice` (MPL-2.0) 与 `Poppler` (GPL)。
