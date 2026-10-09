# GPT复核 — 1.5 理想气体与分压

日期：2026-10-08。结论：**需要补充或局部澄清；保留原有主线**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[01-05-ideal-gas-partial-pressure.md](../../claude-review/01-chemical-language/01-05-ideal-gas-partial-pressure.md)（按本轮固定快照判读）。
- 当前原文：[01-05-ideal-gas-partial-pressure.md](../../content/chapters/01-chemical-language/01-05-ideal-gas-partial-pressure.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Add a short kinetic-molecular theory section (KE–T relation, u_rms).

P2 部分采纳：补平均平动能与温度的定性连接，可在提高框给均方根速率；完整气体动理论不属于本节计量主线。

### 2. Add Graham's law with one example.

不采纳为核心：Graham逸出定律是可选扩展，缺它不妨碍分压和气体计量；如加需区分逸出与一般扩散，不能当通用扩散速率定律。

### 3. Add the compressibility factor Z (one paragraph, optionally a van der Waals advanced box).

P1 部分采纳：在真实气体边界补Z=pV/(nRT)、Z=1的意义和一个数据点；van der Waals方程及推导暂不加入。

### 4. Add a gas-phase limiting-reagent example.

P2 可选：气体限量问题可作为1.4与1.5的合并练习，替换一道现有计量题，保持正文长度。

### 5. Fix the 298.15 vs 298.2 K significant-figure presentation, or state the convention.

P1 部分采纳：说明摄氏到开尔文的偏移是精确值、计算保留保护位、最终精度跟随输入；不机械把所有298.15改成298.2，更不改标准温度298.15 K。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**01-05-ideal-gas-partial-pressure.md**

- L83：1. 气体状态必须同时说明哪些量
- L144：2. 理想气体模型
- L331：4. “标准状况摩尔体积”为什么要说明标准
- L671：9. 真实气体何时偏离理想模型

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
