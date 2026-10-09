# GPT书稿复核与拟修订总清单

日期：2026-10-08。**结论：需要有选择地修订，保留现有教材主线，不建议照单全收Claude的扩写建议。此轮只保存评审与计划，没有修改书稿、图表、导航或发布状态。**

## 本轮覆盖范围

初始可见评审约到第14章；工作期间Claude补齐了后续文件，因此本轮纳入当前已有全部117份输入：**96个核心小节、19份章综述、首页/课程说明与全书总评**。本轮输入SHA-256见[input-manifest.json](input-manifest.json)，后续版本变化不自动视为已复核。

- [首页与课程说明裁决](00-front-matter.md)
- [Claude全书总评裁决](claude-summary-review.md)

本轮复核是对Claude建议的必要性裁决，不是全书独立逐式审定。核对了对应原文的问题段落、章节结构、课程基线与跨章去向；对明确算术争议独立重算，对HCP、引用题录、XeF3−、固氮酶等关键争议查了权威/原始来源。尚未进行完整数据表核源、全部习题重算、浏览器渲染、实验或读者盲学。

## 判定原则

| 类别 | 是否修改 | 边界 |
|---|---|---|
| P0 明确错误 | 是，优先修 | 题面自相矛盾、算术、缺括号、错误图示/引用、作者待办混入学生页 |
| P1 必要补全 | 是，范围受控 | 关键图、完成例题、术语与有效链接、可检验的数据；不等于原结论错误 |
| P2 选读/优化 | 可选 | 更多经典例子、提高公式、资料卡；不扩大核心学习负担 |
| 不采纳/已覆盖 | 不按原建议改 | 已有主讲内容则链接；建议过强、定义不相容或超课程边界则保留原文并说明 |
| 待核验 | 暂不改成确定事实 | 缺数据来源、条件或专项证据，实施前再核实 |
| 尚无Claude评审 | 待后续复核 | 不是“未发现问题”，更不是“无需修改” |

## 建议先处理的纠错

| 位置 | 必要修改 |
|---|---|
| 0章章末 | “后续96个单元”与总数冲突，改为“全书96”或“后续94” |
| 0.2 | DOI对应作者并非Vosniadou，修正题录 |
| 1.1 | 硫酸根诊断题独立的“2”不存在，题面和答案同步改 |
| 1.2 | 硫酸铵132.164→132.144，两处一致；按精度显示132.14 |
| 1.3、1.4 | 正确半反应被称错误；“理论产率”与本节术语不一致 |
| 1章章末 | 剩余CaCO3约3.00 g，避免中途舍入 |
| 3.4 | “画线元素”没有下划线，直接指定元素 |
| 4.2 | CO2草图多画孤对；保留正确16电子算法 |
| 5.3、5章章末 | HCP两种胞的计数对象区分；密度7.84与10.6 g/cm³ |
| 6.5、6.6 | 合计四处功符号缺右花括号 |
| 7.3 | Arrhenius例应为44.2 kJ/mol |
| 8.3、8.4 | pH保护位/末位一致；练习5补近似失败后的可用解 |
| 9.2 | R05156是反应速率，不能标为反应商 |
| 8.6、9.4、10.6、14.6、15.4、16.6及首页 | 作者“下一步”待办移出学生正文 |

## 必要补充与不建议扩写的内容

1. **先补图和证据，再加知识点。** 轨道/径向分布、VSEPR/MO、晶胞/堆积、热力学曲线、分布/滴定曲线、电池/Frost、配位异构/分裂图优先。当前书稿无对应教学图片嵌入；图应承担明确读图任务。
2. **每个重点方法至少有一个能完成的实例。** 补H2SO4第二解离、缓冲对照、真实平衡/配位/沉淀耦合实例与完整答案。保留有教学价值的A/B模型，新增实物例不应全部替换抽象训练。
3. **先复用再扩写。** 6.6已有Kirchhoff关系；13.4已有碳酸体系；11.3已有稳定/惰性辨析；12.3已有KO2/CO2反应；14.2已有合成氨；16.5已有AgCl/氨计算。主要缺的是前章的定量例、数据一致性和入口。
4. **不直接拆出新核心课号。** 对5.6、11.6、12.4、13.5、14.6等，先分两次学习、折叠提高内容或削减重复；新编号会改变96单元课程基线。章末复习耗时也不能机械按单个核心课上限判断。
5. **不采用会引入新误解的修法。** 不能把Arrhenius指数当MB分布精确尾面积、用焓循环直接计算电势、以晶格ΔU与ΔH之差证明全部共价性、或把气相XeF3−判为不存在。
6. **状态不自动升级。** 章级cross-reviewed与单元draft可以表达不同事实。后续章节已经存在，不代表约定的接口复核、渲染或盲学已完成。

## 小节裁决索引

每份文件按Claude Action items原顺序逐项列“采纳/部分采纳/不采纳/待核验”，同时写明拟补内容、理由和原文定位。共96份小节报告、383项Action items裁决。

| 小节 | 本轮结论 | 条数 |
|---|---|---:|
| [0.1 无机化学的地图：从电子到材料](00-orientation/00-01-map-electrons-to-materials.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [0.2 自学系统与入门诊断](00-orientation/00-02-self-study-diagnostic.md) | 需要修改：含确定纠错 | 6 |
| [1.1 物质、化学式与无机物命名](01-chemical-language/01-01-substances-formulas-naming.md) | 需要修改：含确定纠错 | 5 |
| [1.2 摩尔：连接粒子与宏观测量](01-chemical-language/01-02-mole-particles-mass.md) | 需要修改：含确定纠错 | 5 |
| [1.3 方程式、反应计量与反应进度](01-chemical-language/01-03-equations-stoichiometry-extent.md) | 需要修改：含确定纠错 | 3 |
| [1.4 限量试剂、纯度与产率](01-chemical-language/01-04-limiting-purity-yield.md) | 需要修改：含确定纠错 | 4 |
| [1.5 理想气体与分压](01-chemical-language/01-05-ideal-gas-partial-pressure.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [1.6 溶液、浓度与水溶液反应](01-chemical-language/01-06-solutions-concentration-aqueous-reactions.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [2.1 光子与原子光谱](02-atomic-structure/02-01-photons-atomic-spectra.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [2.2 氢原子的玻尔模型](02-atomic-structure/02-02-bohr-model-hydrogen.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [2.3 物质波与不确定性](02-atomic-structure/02-03-matter-waves-uncertainty.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [2.4 波函数、轨道与量子数](02-atomic-structure/02-04-wavefunctions-orbitals-quantum-numbers.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [2.5 轨道形状、节点与径向分布](02-atomic-structure/02-05-orbital-shapes-nodes-radial-distribution.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [2.6 多电子原子、电子排布与磁性](02-atomic-structure/02-06-electron-configurations-magnetism.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [3.1 屏蔽、穿透与有效核电荷](03-periodic-law/03-01-shielding-penetration-effective-nuclear-charge.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [3.2 原子半径与离子半径](03-periodic-law/03-02-atomic-ionic-radii.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [3.3 电离能、电子亲和能与电负性](03-periodic-law/03-03-ionization-affinity-electronegativity.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [3.4 周期性预测：金属性与氧化态](03-periodic-law/03-04-periodic-prediction-metallicity-oxidation-states.md) | 需要修改：含确定纠错 | 5 |
| [4.1 化学键、键能与键的极性](04-chemical-bonding/04-01-bonds-energy-polarity.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [4.2 Lewis结构、形式电荷与共振](04-chemical-bonding/04-02-lewis-formal-charge-resonance.md) | 需要修改：含确定纠错 | 3 |
| [4.3 八隅体规则的适用范围](04-chemical-bonding/04-03-octet-rule-scope.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [4.4 VSEPR与分子几何](04-chemical-bonding/04-04-vsepr-molecular-geometry.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [4.5 键偶极、分子极性与结构证据](04-chemical-bonding/04-05-dipoles-molecular-polarity-evidence.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [4.6 价键模型、杂化与多重键](04-chemical-bonding/04-06-valence-bond-hybridization-multiple-bonds.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [4.7 同核双原子分子的分子轨道](04-chemical-bonding/04-07-homonuclear-diatomic-molecular-orbitals.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [4.8 异核成键、离域与模型选择](04-chemical-bonding/04-08-heteronuclear-delocalization-model-choice.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [5.1 分子间作用力](05-intermolecular-solids/05-01-intermolecular-forces.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [5.2 从作用力到宏观性质](05-intermolecular-solids/05-02-forces-to-macroscopic-properties.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [5.3 晶格、晶胞与密堆积](05-intermolecular-solids/05-03-lattice-unit-cell-close-packing.md) | 需要修改：含确定纠错 | 5 |
| [5.4 离子晶体结构](05-intermolecular-solids/05-04-ionic-crystal-structures.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [5.5 离子晶体稳定性与晶格能](05-intermolecular-solids/05-05-lattice-stability-energy.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [5.6 固体类型、缺陷与能带入门](05-intermolecular-solids/05-06-solid-types-defects-bands.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [6.1 系统、状态、热、功与内能](06-thermochemistry-thermodynamics/06-01-system-state-heat-work-internal-energy.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [6.2 焓、热容与量热](06-thermochemistry-thermodynamics/06-02-enthalpy-heat-capacity-calorimetry.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [6.3 Hess定律、生成焓与Born–Haber循环](06-thermochemistry-thermodynamics/06-03-hess-formation-born-haber.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [6.4 熵与变化方向](06-thermochemistry-thermodynamics/06-04-entropy-direction.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [6.5 Gibbs自由能与自发性](06-thermochemistry-thermodynamics/06-05-gibbs-spontaneity.md) | 需要修改：含确定纠错 | 4 |
| [6.6 温度、耦合与热力学边界](06-thermochemistry-thermodynamics/06-06-temperature-coupling-boundaries.md) | 需要修改：含确定纠错 | 4 |
| [7.1 反应速率、速率方程与级数](07-kinetics-equilibrium/07-01-rate-law-order.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [7.2 积分速率方程与半衰期](07-kinetics-equilibrium/07-02-integrated-rate-half-life.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [7.3 温度、机理与催化](07-kinetics-equilibrium/07-03-temperature-mechanism-catalysis.md) | 需要修改：含确定纠错 | 5 |
| [7.4 动态平衡、活度与平衡常数](07-kinetics-equilibrium/07-04-dynamic-equilibrium-activity-constant.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [7.5 反应商、自由能与平衡移动](07-kinetics-equilibrium/07-05-reaction-quotient-gibbs-shift.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [7.6 平衡组成与多重平衡策略](07-kinetics-equilibrium/07-06-equilibrium-composition-multiple.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [8.1 酸碱模型、结构与溶剂](08-acid-base/08-01-models-structure-solvent.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [8.2 水的自偶电离与强酸强碱](08-acid-base/08-02-water-strong-acid-base.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [8.3 弱酸弱碱与近似](08-acid-base/08-03-weak-acid-base-approximations.md) | 需要修改：含确定纠错 | 4 |
| [8.4 多元酸、盐水解与物种分布](08-acid-base/08-04-polyprotic-salt-hydrolysis-speciation.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [8.5 缓冲溶液](08-acid-base/08-05-buffer-solutions.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [8.6 酸碱滴定与综合判断](08-acid-base/08-06-acid-base-titration.md) | 需要修改：含确定纠错 | 5 |
| [9.1 溶解度、溶度积与饱和](09-precipitation-equilibrium/09-01-solubility-ksp-saturation.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [9.2 离子积、同离子与pH效应](09-precipitation-equilibrium/09-02-ion-product-common-ion-ph.md) | 需要修改：含确定纠错 | 4 |
| [9.3 分步沉淀、溶解与转化](09-precipitation-equilibrium/09-03-fractional-precipitation-conversion.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [9.4 沉淀与酸碱、副反应的耦合](09-precipitation-equilibrium/09-04-coupled-equilibria.md) | 需要修改：含确定纠错 | 4 |
| [10.1 氧化数、半反应与配平](10-redox-electrochemistry/10-01-oxidation-state-half-reaction-balancing.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [10.2 原电池、电极与标准电势](10-redox-electrochemistry/10-02-galvanic-cell-electrode-potential.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [10.3 电势、自由能与平衡常数](10-redox-electrochemistry/10-03-potential-gibbs-equilibrium.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [10.4 Nernst方程与实际条件](10-redox-electrochemistry/10-04-nernst-nonstandard.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [10.5 电解、化学电源与腐蚀](10-redox-electrochemistry/10-05-electrolysis-batteries-corrosion.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [10.6 Latimer图、Frost图与歧化](10-redox-electrochemistry/10-06-latimer-frost-disproportionation.md) | 需要修改：含确定纠错 | 4 |
| [11.1 配位实体、配体与命名](11-coordination-chemistry/11-01-entities-ligands-nomenclature.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [11.2 配位几何与异构](11-coordination-chemistry/11-02-geometry-isomerism.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [11.3 配位平衡、形成常数与螯合](11-coordination-chemistry/11-03-formation-constants-chelation.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [11.4 软硬酸碱与选择性](11-coordination-chemistry/11-04-hsab-selectivity.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [11.5 晶体场分裂与配位几何](11-coordination-chemistry/11-05-crystal-field-geometry.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [11.6 自旋、稳定性、颜色与磁性](11-coordination-chemistry/11-06-spin-stability-color-magnetism.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [12.1 氢、同位素与氢化物](12-hydrogen-s-block/12-01-hydrogen-isotopes-hydrides.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [12.2 s区周期趋势、单质与制备](12-hydrogen-s-block/12-02-s-block-trends-elements-preparation.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [12.3 氧化物、过氧化物、超氧化物与氢氧化物](12-hydrogen-s-block/12-03-oxides-peroxides-superoxides-hydroxides.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [12.4 盐类、溶解性与Li、Be的特殊性](12-hydrogen-s-block/12-04-salts-solubility-li-be.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [13.1 第13、14族趋势与惰性电子对](13-boron-carbon-groups/13-01-trends-inert-pair.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [13.2 硼、缺电子成键与硼化合物](13-boron-carbon-groups/13-02-boron-electron-deficient.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [13.3 铝：两性、配位与冶炼原理](13-boron-carbon-groups/13-03-aluminum-amphoterism-electrolysis.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [13.4 碳的同素异形体、氧化物与碳酸盐](13-boron-carbon-groups/13-04-carbon-allotropes-oxides-carbonates.md) | 需要补充或局部澄清；保留原有主线 | 5 |
| [13.5 硅、硅酸盐与Sn、Pb](13-boron-carbon-groups/13-05-silicon-silicates-tin-lead.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [14.1 第15、16族趋势：多重键与多氧化态](14-nitrogen-oxygen-groups/14-01-trends-multiple-bonds-oxidation-states.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [14.2 N₂、氨、铵盐与氮化物](14-nitrogen-oxygen-groups/14-02-nitrogen-ammonia-ammonium-nitrides.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [14.3 氮氧化物、硝酸与氮循环](14-nitrogen-oxygen-groups/14-03-nitrogen-oxides-nitric-acid-cycle.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [14.4 磷及较重氮族元素](14-nitrogen-oxygen-groups/14-04-phosphorus-heavier-pnictogens.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [14.5 氧、臭氧与过氧化物](14-nitrogen-oxygen-groups/14-05-oxygen-ozone-peroxides.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [14.6 硫、硫化物、氧化物与含氧酸](14-nitrogen-oxygen-groups/14-06-sulfur-sulfides-oxides-oxoacids.md) | 需要修改：含确定纠错 | 5 |
| [15.1 卤素单质与氧化性](15-halogens-noble-gases/15-01-halogen-elements-oxidizing-power.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [15.2 卤化氢、氢卤酸与卤化物](15-halogens-noble-gases/15-02-hydrogen-halides-hydrohalic-acids-halides.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [15.3 卤素含氧酸、互卤化物与多卤离子](15-halogens-noble-gases/15-03-oxoacids-interhalogens-polyhalides.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [15.4 稀有气体化学与“超价”模型](15-halogens-noble-gases/15-04-noble-gas-chemistry-hypervalent-models.md) | 需要修改：含确定纠错 | 4 |
| [16.1 d区总论：氧化态、配位、颜色与催化](16-transition-elements/16-01-d-block-overview-oxidation-coordination-color-catalysis.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [16.2 Ti与V：早期过渡金属](16-transition-elements/16-02-titanium-vanadium.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [16.3 Cr与Mn：含氧物种和强氧化剂](16-transition-elements/16-03-chromium-manganese-oxo-oxidants.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [16.4 Fe、Co与Ni：水溶液、配位和催化](16-transition-elements/16-04-iron-cobalt-nickel.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [16.5 Cu与Ag：配位、沉淀与歧化](16-transition-elements/16-05-copper-silver.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [16.6 Zn、Cd、Hg与d区反应网络](16-transition-elements/16-06-zinc-cadmium-mercury-networks.md) | 需要修改：含确定纠错 | 4 |
| [17.1 f区概览与现代无机化学入口](17-f-block-modern-inorganic/17-01-f-block-modern-inorganic-entry.md) | 需要补充或局部澄清；保留原有主线 | 4 |
| [18.1 陌生物种的结构—性质预测](18-integration-learning-paths/18-01-unknown-species-structure-property.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [18.2 热力学、动力学与反应路径](18-integration-learning-paths/18-02-thermodynamics-kinetics-pathways.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [18.3 酸碱、沉淀、氧化还原与配位综合](18-integration-learning-paths/18-03-coupled-aqueous-equilibria.md) | 需要补充或局部澄清；保留原有主线 | 3 |
| [18.4 从实验数据到化学解释](18-integration-learning-paths/18-04-data-to-explanation-learning-paths.md) | 需要补充或局部澄清；保留原有主线 | 4 |

## 章级交叉问题

- [第0章导读与章末复习](00-orientation/chapter-overview.md)：需要修改：含确定纠错。
- [第1章导读与章末复习](01-chemical-language/chapter-overview.md)：需要修改：含确定纠错。
- [第2章导读与章末复习](02-atomic-structure/chapter-overview.md)：需要补充或局部澄清；保留原有主线。
- [第3章导读与章末复习](03-periodic-law/chapter-overview.md)：需要修改：含确定纠错。
- [第4章导读与章末复习](04-chemical-bonding/chapter-overview.md)：需要修改：含确定纠错。
- [第5章导读与章末复习](05-intermolecular-solids/chapter-overview.md)：需要修改：含确定纠错。
- [第6章导读与章末复习](06-thermochemistry-thermodynamics/chapter-overview.md)：需要修改：含确定纠错。
- [第7章导读与章末复习](07-kinetics-equilibrium/chapter-overview.md)：需要修改：含确定纠错。
- [第8章导读与章末复习](08-acid-base/chapter-overview.md)：需要修改：含确定纠错。
- [第9章导读与章末复习](09-precipitation-equilibrium/chapter-overview.md)：需要修改：含确定纠错。
- [第10章导读与章末复习](10-redox-electrochemistry/chapter-overview.md)：需要修改：含确定纠错。
- [第11章导读与章末复习](11-coordination-chemistry/chapter-overview.md)：需要补充或局部澄清；保留原有主线。
- [第12章导读与章末复习](12-hydrogen-s-block/chapter-overview.md)：需要补充或局部澄清；保留原有主线。
- [第13章导读与章末复习](13-boron-carbon-groups/chapter-overview.md)：需要补充或局部澄清；保留原有主线。
- [第14章导读与章末复习](14-nitrogen-oxygen-groups/chapter-overview.md)：需要修改：含确定纠错。
- [第15章导读与章末复习](15-halogens-noble-gases/chapter-overview.md)：需要修改：含确定纠错。
- [第16章导读与章末复习](16-transition-elements/chapter-overview.md)：需要修改：含确定纠错。
- [第17章导读与章末复习](17-f-block-modern-inorganic/chapter-overview.md)：需要修改：含确定纠错。
- [第18章导读与章末复习](18-integration-learning-paths/chapter-overview.md)：需要修改：含确定纠错。

## 覆盖与待核验边界

本轮没有缺失的Claude小节报告。待核验指报告中列出的数据来源、条件、专项化学判断和实施后验证，不代表已有报告被跳过。新增数据表与图示仍为提案，未写入正文。

## 执行顺序与验收

先做P0纠错，再做P1图表/算例/导航与答案，最后选择P2扩展。仍不修改本作，以上是供下一轮确认范围的提案。实施后逐条验收：改动与原问题相符、相关答案/图表同步、公式渲染正常、数据条件一致、跨章链接准确。

- [来源与独立计算核验](verification.md)
- [复核检查脚本](check_review.py)：运行 `python3 gpt-review/check_review.py`，验证快照已覆盖报告、原文未变、若干重算值及内部链接。

更轻的修订路径是先完成P0和直接支持现有学习目标的P1，不增加新核心章节；其余扩展保留为候选。
