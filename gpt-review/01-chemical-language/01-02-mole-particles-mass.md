# GPT复核 — 1.2 摩尔：连接粒子与宏观测量

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[01-02-mole-particles-mass.md](../../claude-review/01-chemical-language/01-02-mole-particles-mass.md)（按本轮固定快照判读）。
- 当前原文：[01-02-mole-particles-mass.md](../../content/chapters/01-chemical-language/01-02-mole-particles-mass.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Fix 132.164 → 132.144 in Example 3.

P0 采纳：算式和质量分数分母两处132.164均改为132.144；最后显示132.14 g/mol，保留氮质量分数21.20%。水的18.016可作中间值，最终按给定精度报18.02。

### 2. Add a worked example for molecular formula from empirical formula + molar mass.

P1 采纳：在最简式之后补一个由实测摩尔质量求整数倍数的例题；用已有CH2O路线即可，不必新增章节。

### 3. Add an isotope-averaging example.

P1 采纳：补二同位素加权平均算例，明确给的是同位素质量而非把质量数当精确质量，并标明丰度条件。

### 4. Optionally add a hydrate (CuSO₄·xH₂O) exercise.

P2 可选：水合物失水题可替换一题重复换算；必须给完全失水且无分解的假设，否则不唯一确定水合数。

### 5. Verify the Gold Book molar mass link.

待核验：先核对原链接对应条目。不能把尚未确认的Gold Book链接列为已证实错误；无法核实则换到已核实的SI/计量资料。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**01-02-mole-particles-mass.md**

- L517：`=132.164\ \mathrm{g\,mol^{-1}}`
- L530：`\frac{28.02}{132.164}`
- L127：2. 摩尔和阿伏伽德罗常数
- L280：4. 摩尔质量把物质的量连接到质量
- L557：7. 由组成数据求最简式

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
