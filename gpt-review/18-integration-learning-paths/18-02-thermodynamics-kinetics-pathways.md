# GPT复核 — 18.2 热力学、动力学与反应路径

日期：2026-10-08。结论：**需要补充或局部澄清；保留原有主线**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[18-02-thermodynamics-kinetics-pathways.md](../../claude-review/18-integration-learning-paths/18-02-thermodynamics-kinetics-pathways.md)（按本轮固定快照判读）。
- 当前原文：[18-02-thermodynamics-kinetics-pathways.md](../../content/chapters/18-integration-learning-paths/18-02-thermodynamics-kinetics-pathways.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Add two or three worked numerical cases (diamond/graphite, Eyring sensitivity, Haber–Bosch K(T)).

P1 部分采纳：优先加Eyring敏感性与K(T)/k(T)对照两例。298 K时5.7 kJ/mol约对应10倍而非多个数量级，须给温度及相同前因子假设。金刚石/石墨保留定性亚稳例：纯固相活度约1，不能把K≈3解释为两固体3:1，也不能臆设势垒预测寿命。

### 2. Add the integrated van 't Hoff equation.

P1 采纳：补ln(K2/K1)=−ΔrH°/R(1/T2−1/T1)，注明温区内ΔrH°近似不变；主讲与7章统一。微分关系本身不要求焓不变，近似限制应放在积分式旁。

### 3. Replace the ASCII energy diagram with a figure.

P1 采纳：将现有ASCII替换为标清初末态、过渡态、正逆势垒的图；保留“最高峰不能无条件认定控速步骤”的原文边界，不把反应坐标画成时间轴。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**18-02-thermodynamics-kinetics-pathways.md**

- L296：10. 电化学：电势不等于电流
- L374：13. “没有观察到反应”的六类解释

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
