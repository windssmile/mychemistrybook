# GPT复核 — 4.2 Lewis结构、形式电荷与共振

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[04-02-lewis-formal-charge-resonance.md](../../claude-review/04-chemical-bonding/04-02-lewis-formal-charge-resonance.md)（按本轮固定快照判读）。
- 当前原文：[04-02-lewis-formal-charge-resonance.md](../../content/chapters/04-chemical-bonding/04-02-lewis-formal-charge-resonance.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Fix the single-bond CO₂ ASCII drawing (extra lone pairs).

P0 采纳：单键CO2图每个O只保留三对孤对，共12个非键电子和4个成键电子；删除靠键侧多余冒号，不改变16电子的正确文字算法。

### 2. Replace ASCII Lewis drawings with rendered figures, or document the drawing conventions.

P1 采纳：正式Lewis图应使孤对、键和电荷可计数；省略孤对必须注明。可先用简洁矢量图，不必引入交互绘图系统。

### 3. Add an oxoacid skeleton example and an SCN⁻/OCN⁻ non-equivalent resonance example.

P2 部分采纳：补一个含氧酸骨架或非等价共振例即可；SCN−/OCN−二选一，注明贡献不等权，避免无机实例越加越多。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**04-02-lewis-formal-charge-resonance.md**

- L222：`:O:–C–:O:`
- L69：1. Lewis结构记录什么
- L211：4. 示例：由单键骨架到\(\ce{CO2}\)
- L320：6. 怎样用形式电荷比较候选结构
- L369：7. 一个Lewis图不够时：共振
- L417：8. 真实结构是共振杂化体

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
