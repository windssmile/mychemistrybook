# GPT复核 — 5.3 晶格、晶胞与密堆积

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[05-03-lattice-unit-cell-close-packing.md](../../claude-review/05-intermolecular-solids/05-03-lattice-unit-cell-close-packing.md)（按本轮固定快照判读）。
- 当前原文：[05-03-lattice-unit-cell-close-packing.md](../../content/chapters/05-intermolecular-solids/05-03-lattice-unit-cell-close-packing.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Fix the HCP cell statement (2 atoms per hexagonal unit cell).

P0 采纳但限定图形：平行六面体六方晶胞含2原子，常画的大六棱柱为3倍体积并含6原子；两个计数各有对象，不能把所有6都替换成2。IUCr来源支持此区分。

### 2. Correct Exercise 7 to 7.84 g cm⁻³.

P0 采纳：给定M=55.8、a=287 pm计算得7.8391，按3位有效数字改7.84 g/cm³；中间体积不先截断。

### 3. Add unit-cell, stacking and void figures.

P1 采纳：补立方晶胞、AB/ABC堆积和空隙图，边界共享关系必须可读，HCP图与前述晶胞口径一致。

### 4. Add a crystal-system / Bravais-lattice table.

P2 部分采纳：补Bravais晶格术语和七晶系查阅表即可，14种晶格全图置提高；避免把完整晶体学扩为必修。

### 5. Use real metals (Cu, Fe, Mg) in examples; add a radius-from-a calculation and a Bragg numerical example.

P1 部分采纳：用Cu或Fe真实数据替换一个匿名例并加反求半径；Bragg算例可选，不能拿教学虚构a值直接贴Cu标签。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**05-03-lattice-unit-cell-close-packing.md**

- L420：`常用HCP常规六方胞含6个球；其原胞结构基元含2个球。理想比例：`
- L854：`\rho\approx7.85\ \mathrm{g\,cm^{-3}}`
- L71：1. 晶格不是晶体中的“原子网”
- L120：2. 晶胞：描述周期性的平行六面体
- L260：5. 体心立方结构（BCC）
- L373：7. 三种立方结构对照
- L396：8. 密堆积层：HCP与CCP/FCC
- L442：9. 密堆积中的空隙
- L580：11. 配位数、化学式和晶胞数不是同一个量

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
