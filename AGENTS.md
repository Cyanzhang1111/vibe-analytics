# VibeAnalytics 协作入口

- 先读 `rules/RULES.md`，依据 `RULE_INDEX.md` 读取当轮适用的具体规则。报出采用的规则版本与任务编号。历史复核按对应运行记录指定的版本读取正文及其链接。
- 针对 `projects/APC5/` 的工作，读取该目录下 `AGENTS.md`、`PROJECT_RULES.md`、`CURRENT_STATUS.md` 和本轮任务单。恢复进度时补读 `ANALYSIS_LEDGER.md` 和相关 `DECISIONS.md`。
- 受理任务时确认问题、输入范围、可执行动作与验收条件。分析阶段和放行条件以用户当前委托与项目任务单为准。安全可逆的实现细节可以自行处理，并记录影响判断的假设。
- 报告区分实际运行、文件审阅、历史资料记载、假设示例。结论要能指到证据。需要建模、全量处理或更改口径时，依照当前范围执行。
- 按任务单记录运行和产物。完成分析阶段后更新项目状态、账本与必要的决策记录。讨论中的规则变更进入 `PROPOSALS.md`，正式采纳后再改相应规则及版本记录。

## 2026-12-02 云端迁移注意事项

- 新任务先读 `MIGRATION_20261202.md` 和 `CLOUD_SETUP.md`。当前工作树的通用正文为 v0.1.0；README 标称 v0.2.0，修订快照见 `revisions/unreleased/`，核验发布与采用范围前不得默认为正式 v0.2.0。
- APC5 接续时同时读 `projects/APC5/status/` 的后续记录和 `projects/APC5/DATA_MANIFEST.md`；区分历史结论、迁移摘录和新计算。缺数据时只做可验证的工作，不生成假结果。首次环境验证运行 `bash scripts/setup_cloud.sh`，记录真实结果。
