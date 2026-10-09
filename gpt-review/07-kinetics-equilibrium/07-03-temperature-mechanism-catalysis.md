# GPT复核 — 7.3 温度、机理与催化

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[07-03-temperature-mechanism-catalysis.md](../../claude-review/07-kinetics-equilibrium/07-03-temperature-mechanism-catalysis.md)（按本轮固定快照判读）。
- 当前原文：[07-03-temperature-mechanism-catalysis.md](../../content/chapters/07-kinetics-equilibrium/07-03-temperature-mechanism-catalysis.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Add reaction-energy-profile figures (with/without catalyst; with intermediate).

P1 采纳：补单步、多步、有无催化剂的反应坐标图，纵轴明确是势能、焓还是Gibbs能，不把Ea与ΔG‡混标。

### 2. Add a Maxwell–Boltzmann distribution figure and the fraction-above-E_a calculation.

P1 部分采纳并纠偏：可加两温度能量分布示意，但exp(−Ea/RT)不等于三维Maxwell–Boltzmann分布阈值以上的精确面积；原建议的“比例计算”不可照抄，只作Arrhenius因子比较或按明确分布积分。

### 3. Add the 2NO + O₂ pre-equilibrium example.

P2 部分采纳：预平衡模型放提高，给推导条件和适用温区；2NO+O2的总级数不直接证明某唯一机理。

### 4. Name real inorganic catalysts in §13.

P1 采纳：补Fe、V2O5等两三个具名催化体系并链接14.2/14.6/16.2，不重复元素章全流程。

### 5. Correct Example 1 to 44.2 kJ mol⁻¹.

P0 采纳：300→330 K、速率常数五倍给Ea=44.1569 kJ/mol，报44.2；仅改尾数与中间精度，不改正确公式。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**07-03-temperature-mechanism-catalysis.md**

- L237：`E_a\approx44.1\ \mathrm{kJ\,mol^{-1}}`
- L152：3. 为什么升温常使反应变快
- L328：8. 中间体与催化剂
- L417：11. “最慢一步决定速率”的边界
- L457：13. 三类催化的共同结构
- L497：15. 一套可靠的机理判断流程

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
