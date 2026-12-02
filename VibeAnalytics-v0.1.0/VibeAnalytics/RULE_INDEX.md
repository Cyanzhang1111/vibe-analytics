# 规则索引

`v0.1.0` · 2026-11-24

| 规则编号         | 适用场景                      | 正文                                             |
| ------------ | ------------------------- | ---------------------------------------------- |
| VA-WF-001    | 有交付物的数据分析和阶段验收            | [协作闭环](rules/RULES.md#va-wf-001)               |
| VA-WF-001.1  | 自然语言任务识别、问题拆解、历史任务匹配和对话路由 | [任务识别与路由](rules/workflow/VA-WF-001.1.md)       |
| VA-CTX-001   | 新对话接续、阶段结束、改口径            | [状态与交接](rules/RULES.md#va-ctx-001)             |
| VA-DATA-001  | 数据盘点、质量、清洗和访问范围           | [数据来源与质量](rules/RULES.md#va-data-001)          |
| VA-DATA-002  | 带时间的数据对齐、切段和划分            | [时间与数据分组](rules/RULES.md#va-data-002)          |
| VA-PRE-001   | 用到标准化或归一化                 | [数据标准化透明性](rules/preprocessing/VA-PRE-001.md)  |
| VA-PRE-001.1 | 差分后或缩放后再差分的序列             | [差分和缩放顺序](rules/preprocessing/VA-PRE-001.1.md) |
| VA-MOD-001   | FIR 等模型的多通道动态参数选择         | [差异化与统一参数的比较](rules/RULES.md#va-mod-001)       |
| VA-MOD-002   | 模型比较、独立测试和适用范围            | [评价与结论](rules/RULES.md#va-mod-002)             |
| VA-REP-001   | 正式分析报告和模型审计               | [固定输出与透明度](rules/RULES.md#va-rep-001)          |
| VA-VER-001   | 规则发布、重跑、报告修订              | [版本与结果保留](rules/RULES.md#va-ver-001)           |

上烟的历史处理口径、工程验证边界和审计阶段见 [PROJECT_RULES.md](projects/APC5/PROJECT_RULES.md)。
