# 来源、独立重算与证据边界

日期：2026-10-08。本轮是修改必要性复核，不是正式科学审定；正文未改。

## 独立重算

下列计算使用书稿题设，而不是为逼近真实物性修改输入。可运行 `python3 gpt-review/check_review.py` 重现关键值。

| 位置 | 题设运算 | 重算值 | 裁决 |
|---|---|---:|---|
| 1.2 | 2×14.01+8×1.008+32.06+4×16.00 | 132.144 g/mol | 原132.164确错，分母同步改；按精度报132.14 |
| 1章章末 | 8.00−0.0500×100.1 | 2.995 g | 约3.00 g；不要先舍入剩余物质的量 |
| 5.3 | 2×55.8/(NA×(287 pm)³) | 7.839125 g/cm³ | 三位有效数字7.84 |
| 5章章末 | 4×107.9/(6.022×10²³×(4.08×10⁻⁸ cm)³) | 10.552617 g/cm³ | 三位有效数字10.6；真实Ag密度不是此题判分基准 |
| 7.3 | R ln5/(1/300−1/330) | 44.156860 kJ/mol | 按题目采用3位有效数字为44.2 |
| 8.3 | Ka=1.80×10⁻⁵、C=0.100二次解 | x=0.001332670973 M；pH=2.875277 | 报2.875；2.876来自先截断x |
| 8.4练习5 | Ka1=0.001、C=0.100二次解 | x=0.009512492197 M；pH=2.021706 | 补约2.02，并注明忽略水与第二步 |
| 8.4弱酸盐例 | √((10⁻¹⁴/1.80×10⁻⁵)×0.100) | pH≈8.872364 | 统一保护位，报8.872 |

6.5的L476、L484、L741以及6.6的L487，均可直接确认non-PV功下标少一个右花括号。这是源代码证据；本轮未运行MathJax，不能报告“页面渲染已修复”。

## 外部核验与本轮裁决

### HCP的两种计数对象

IUCr教学资料在“Possible lattice types”中将HCP描述为六方晶格加两球基元。这支持原胞含2原子的表述；常见大六棱柱图的体积为三倍、计数6并不因此错。拟修的是“常规胞”术语与图形/体积的对应，不是把所有6替换成2。[IUCr：Close-packed structures](https://www.iucr.org/what-we-do/education/pamphlets/close-packed-structures)

### 0.1的ACS题录

出版社2019年第58卷第15期目录列出“What IS Inorganic Chemistry?”及DOI 10.1021/acs.inorgchem.9b02015，二者匹配。Claude要求核验的疑点已解决，不需把该引用作为错误删除。这里只核对题录，不声称阅读全文或验证所有论点。[ACS期目录](https://pubs.acs.org/toc/inocaj/58/15)

### 0.2的RSC题录

当前原文L757写Vosniadou et al.。DOI 10.1039/C9RP00297A对应的是Kadioglu-Akbulut C.与Uzuntiryaki-Kondakci E.的2021年论文，题为 *Implementation of self-regulatory instruction to promote students’ achievement and learning strategies in the high school chemistry classroom*，22卷、12–29页。出版社检索结果和作者机构记录一致；RSC全文直连返回403，因此本轮依据题录与机构摘要更正归属，未审读全文。[RSC论文入口](https://pubs.rsc.org/en/content/articlehtml/2021/rp/c9rp00297a)、[作者机构研究记录](https://avesis.metu.edu.tr/yayin/24b4a373-26fd-452f-b555-b0ead82aea54/implementation-of-self-regulatory-instruction-to-promote-students-achievement-and-learning-strategies-in-the-high-school-chemistry-classroom)

### 9.2的Gold Book链接

IUPAC官方检索条目明确R05156为rate of reaction。当前9.2标为reaction quotient，引用标题与对象不匹配；7.1使用它引用反应速率则正确。尚未核定一个专门的reaction quotient替代条目，不能编造编号。1.2的摩尔质量链接本轮未成功核实，仍标待核验。[IUPAC：rate of reaction](https://goldbook.iupac.org/terms/view/R05156)

### 7.3新增分布解释的边界

NIST列出的Maxwell密度含速度平方因子，而不只是一个指数项。由此可知三维速度/平动能分布的阈值以上比例需要对完整密度积分；将exp(−Ea/RT)直接作为该比例是过度简化。该判断是根据分布形式作出的数学推论，评审仅要求避免引入错误，不拟在核心正文推导完整积分。[NIST：Maxwell Probability Density Function](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/maxpdf.htm)

### 14.2固氮酶

Mo依赖型固氮酶每还原一个N2并放出H2，至少需要8个电子与16个ATP的耦合循环。拟将“可能生成H2”改为限定这一体系的必要伴随过程，同时保留真实过程可有额外能耗的边界。不能由最小反应账本推出所有生物固氮实际都恰好消耗16 ATP。[PNAS原始研究：Electron transfer precedes ATP hydrolysis during nitrogenase catalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3799366/)

### 15.4 XeF3−

NIST明确列出XeF3−及F−+XeF2的气相研究，并引用2007年论文 *Bonding and electronic structure of XeF3−*，DOI 10.1021/ja065038b。因此，不可将“非典型凝聚相物种”扩大成“不存在”或“XeF2不可能接受氟离子”。拟补气相范围，或改用更典型的XeF5−。这不意味着本轮证实了常温普通溶剂中稳定XeF3−盐。[NIST物种记录](https://webbook.nist.gov/cgi/cbook.cgi?ID=B6867&Mask=186C)、[JACS原始论文](https://doi.org/10.1021/ja065038b)

XeF5−已有独立晶体结构论文，可作为替换实例的来源，但正式配图和具体实验条件仍需查原文。[JACS：The pentafluoroxenate(IV) anion](https://pubs.acs.org/doi/10.1021/ja00009a021)

## 未直接采用的Claude候选数据

- O2²−振动频率在12.3、14.5评审分别给约842与770 cm⁻¹，必须先确定具体盐、环境和来源。
- 单离子水合焓、晶格内能/焓、半径、标准电势不可跨约定直接横比。
- CaCO3分解温度、工业温压、单程转化率和单位电耗不是脱离条件的常数。
- 1 M总氨不能不经验证视作1 M自由氨；用总浓度算AgCl溶解度须检查配体消耗。
- H2S第二解离常数、Al(OH)3固相Ksp和强酸负pKa在选源时需额外说明。
- 硫代硫酸根位点氧化态的不同算法尚未完成专项核验，不采纳“所有写法随意等价”的新增说法。

## 当前确认了什么

确认的是：上述原文缺陷仍存在、列出的重算值、特定引用归属以及若干建议与现有章节的重复。没有将Claude的“全部计算正确”评级直接当作GPT逐题验算结果；也没有把未查到某数据自动判为教材科学错误。

[返回总清单](README.md)
