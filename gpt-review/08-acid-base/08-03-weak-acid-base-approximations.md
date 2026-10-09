# GPT复核 — 8.3 弱酸弱碱与近似

日期：2026-10-08。结论：**需要修改：含确定纠错**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[08-03-weak-acid-base-approximations.md](../../claude-review/08-acid-base/08-03-weak-acid-base-approximations.md)（按本轮固定快照判读）。
- 当前原文：[08-03-weak-acid-base-approximations.md](../../content/chapters/08-acid-base/08-03-weak-acid-base-approximations.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Add a pK_a/pK_b table of common inorganic weak acids and bases; use real species in exercises.

P1 采纳：提供精选有来源的无机弱酸碱常数并配一题，注明温度、介质和条件常数；不按相近数值给所有匿名酸硬命名。

### 2. Name acetic acid in §4; fix pH to 2.875 or keep x unrounded.

P0 部分采纳：用未截断x=0.001332670973得pH=2.875；若保留1.33×10−3作显示值说明它已舍入。命名乙酸需把1.80×10−5标为所取近似数据。

### 3. Add HF and/or B(OH)₃ as inorganic case studies.

P1 部分采纳：HF作无机弱酸例；硼酸可作Lewis水解机制对照，不应机械写成直接解离一个H的同类模板。

### 4. Compact the model-boundary sections.

P2 部分采纳：将重复近似边界汇总为一表，保留水贡献和活度边界，避免让近似验证沦为可跳过的提高内容。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**08-03-weak-acid-base-approximations.md**

- L239：`\mathrm{pH}\approx2.876`
- L212：4. 弱酸精确二次解示例
- L252：5. 小\(x\)近似怎样得到
- L522：10. 弱碱示例
- L693：14. 何时水自偶电离不能忽略

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
