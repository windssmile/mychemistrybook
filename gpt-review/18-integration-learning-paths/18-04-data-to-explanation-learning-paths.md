# GPT复核 — 18.4 从实验数据到化学解释

日期：2026-10-08。结论：**需要补充或局部澄清；保留原有主线**。本文件是拟修订清单，未修改书稿。

## 依据与范围

- Claude评审：[18-04-data-to-explanation-learning-paths.md](../../claude-review/18-integration-learning-paths/18-04-data-to-explanation-learning-paths.md)（按本轮固定快照判读）。
- 当前原文：[18-04-data-to-explanation-learning-paths.md](../../content/chapters/18-integration-learning-paths/18-04-data-to-explanation-learning-paths.md)。
- 课程约束：[课程基线](../../docs/curriculum-baseline.md)：大一、96核心单元、提高内容不成为核心隐性前提。
- 证据层级：原文定位与章节边界对照；有具体数值者见核验记录。未对本节每一道题逐式独立复算，也未进行浏览器渲染或目标读者盲学。

## 逐项裁决

编号对应Claude原报告的Action items顺序；合并意见已在同一项中拆清范围。P0为明确纠错，P1为重要教学补全，P2为选读或编辑优化；“不采纳”不等于全节无需修改。

### 1. Add two or three small numeric data sets with worked answers.

P1 部分采纳：先补一套6—8点校准/残差完整数据与答案，再给一套迁移数据；教学模拟数据明确标模拟，不冒充实测。异常点要求比较保留/排除及理由，不能默认删掉改善R²。

### 2. Add an uncertainty-propagation example.

P1 采纳：补c=A/(εl)的不确定度示例，先给独立量的传播条件并区分标准不确定度、有效数字与系统偏差；相关输入不能直接平方和。

### 3. Move §17–§18 to the course guide or a closing page.

P2 部分采纳：课程说明放总入口，末章保留短的学后诊断与路线链接；本章标题本就包含学习路线，不能仅因两主题就判定位置错误。8周模板可作为课程说明附页主版本，避免重复维护。

### 4. Add example figures (residuals, Beer–Lambert deviation, PXRD broadening).

P1 采纳：先让校准曲线与残差图共用上述数据，展示系统弯曲；PXRD展宽作提高示意并标仪器等多种贡献，不把峰宽唯一解释为晶粒大小。

## 当前原文定位

下列行号针对本轮书稿快照，便于实施时回查；不是已提交的修改。

**18-04-data-to-explanation-learning-paths.md**

- L45：1. 证据链的五个台阶
- L99：3. 测量质量的五个不同概念
- L140：5. 数据处理必须可逆或可追踪
- L165：6. 拟合优度不是机理证据的终点
- L258：9. 磁性数据：从响应到电子结构
- L304：11. 平衡常数：不仅要拟合，还要物料闭合
- L397：15. 计算与机器学习结果的证据边界
- L423：16. 一页化学解释模板

## 实施边界

保留本节现有正确概念与主线。新增实测数据必须在实施前核对物种、相态、温度、标准态和来源；本报告提议的数据类别不等于全部数值已经审定。图示保留文字替代，新增图后用对应读图题验证。优先替换重复段落和题目，再考虑扩写或拆课。

[返回总清单](../README.md) · [来源与计算核验](../verification.md)
