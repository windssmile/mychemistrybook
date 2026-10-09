# GPT复核 — 6.5 Gibbs自由能与自发性

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[06-05-gibbs-spontaneity.md](../../claude-review/06-thermochemistry-thermodynamics/06-05-gibbs-spontaneity.md)（按本轮固定快照判读）。
- 当前原文：[06-05-gibbs-spontaneity.md](../../content/chapters/06-thermochemistry-thermodynamics/06-05-gibbs-spontaneity.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. **Fix the three unbalanced-brace formulas** (add the missing `}`).

P0 采纳：三处non-PV功符号各补一个右花括号；保留by/on符号约定。已确认源代码括号不平衡，修订后仍需MathJax实际渲染验收。

### 2. Add a G vs extent-of-reaction figure.

P1 采纳：G–反应进度曲线标定温定压条件和最低点，区分有限ΔG与局部反应Gibbs能ΔrG。

### 3. Give a concrete non-pV work example (fuel cell / ΔG = −nFE preview).

P1 采纳：一个可逆燃料电池最大电功示例，定义产水物态和每摩尔H2基准；仅预告nFE，详算链接10.3。

### 4. Illustrate the four ΔH/ΔS cases with real reactions.

P2 部分采纳：可加四符号组合的真实反应，但注明温度和物态；3O2→2O3是实际反应，不应沿用评审中的“假想”称呼。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**06-05-gibbs-spontaneity.md**

- L476：`w_{\mathrm{non\text{-}PV,max,by}`
- L484：`w_{\mathrm{non\text{-}PV,rev,on}`
- L741：`w_{\mathrm{non\text{-}PV,max,by}`
- L185：3. 三种符号
- L336：8. 标准量不直接等于实际方向
- L438：11. “自发”不等于“进行完全”
- L471：13. Gibbs能与非膨胀功
- L531：15. 一套可靠的Gibbs判断流程

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
