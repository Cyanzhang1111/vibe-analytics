[README.md](https://github.com/user-attachments/files/35740906/README.md)
# 

# VibeAnalytics

当前发布版本 `v0.2.0` · 2026-11-27

这是一套可复用的数据分析规则，以及一份已经建好的上烟四季分析工程。通用规则约定 AI 怎么做和怎么验收。项目文件约定本项目用什么口径，当前做到哪一步，下一次要回答什么问题。

## 现在怎么开始

1. 解压后打开包含 `AGENTS.md` 的 `VibeAnalytics` 文件夹。规则从 [RULES.md](rules/RULES.md) 读起，也可以按编号查 [RULE_INDEX.md](RULE_INDEX.md)。
2. 看 [CURRENT_STATUS.md](projects/APC5/CURRENT_STATUS.md) 就能接上上烟项目。当前任务单是 [AUD-001](projects/APC5/tasks/AUD-001-review-baseline.md)，目标是追溯四季 FIR 基线的实际代码和配置。以往工作与证据入口在 [ANALYSIS_LEDGER.md](projects/APC5/ANALYSIS_LEDGER.md)。
3. Codex 打开整个 `VibeAnalytics` 文件夹。网页版 ChatGPT 在 APC5 的「项目设置」中使用 [CHATGPT_PROJECT_PROMPT.md](CHATGPT_PROJECT_PROMPT.md)，把同一版本的规则和当轮项目文件加为资料。两个入口都可以先发下面这段。

> 请恢复 APC5 上烟四季分析。读取指定版本的通用规则、项目规则、当前状态、账本和当前任务。告诉我采用的规则版本、上一次有证据的结论、当前任务编号和可以验证的下一步。指出读不到的关键文件。此轮只恢复进度。

首次给网页版 ChatGPT 准备资料时，可以依次加入 `RULES.md`、`RULE_INDEX.md`、`VA-WF-001.1.md`、`VA-PRE-001.md`、`VA-PRE-001.1.md`、`PROJECT_RULES.md`、`CURRENT_STATUS.md`、`ANALYSIS_LEDGER.md` 和当前任务单。碰到过去的取舍或要填审计表时，再给 `DECISIONS.md`、`SOURCES.md` 和相应的模板。按名称明确引用所需文件，换规则版本时用新版替换同名项目资料。

在两个入口之间交接时，以同一份工作目录及从其导出的文件为准。进度文件、账本和规则版本需要随着实际采用情况更新。项目设置里的指令是一份入口提示，规则正文维护在 `rules/`。

## 前面讨论的内容落在哪儿

| 对话中的内容               | 本库的落点                                                                                                                                   | 什么时候使用                                 |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| 四、规则应该怎么写，才能真正约束 AI？ | [通用规则](rules/RULES.md)和[规则索引](RULE_INDEX.md)                                                                                            | 写规则时列编号、范围、等级、制定日期、原因、执行要求和可核对的验收条件    |
| 五、如何解决对话越来越长的问题？     | [VA-CTX-001](rules/RULES.md#va-ctx-001)、[当前状态](projects/APC5/CURRENT_STATUS.md)、[决策记录](projects/APC5/DECISIONS.md)、[版本记录](CHANGELOG.md) | 阶段结束、结论改口或换对话时更新当前状态和相关记录              |
| 一、我们可以建立这样的协作闭环      | [VA-WF-001](rules/RULES.md#va-wf-001)里的七步表                                                                                              | 每次分析沿用。用户定业务问题和阶段目标，AI 把可计算的问题做完并拿证据解释 |
| 四、建议以后每次分析都采用固定的输出规范 | [报告模板](templates/ANALYSIS_REPORT.md)里的 14 项表                                                                                            | 完成一项正式分析时套用，领导版、甲方版、日报等按任务受众填写         |
| 六、建立上烟全年数据分析的长期分析账本  | [上烟分析账本](projects/APC5/ANALYSIS_LEDGER.md)里的 DA-001 至 DA-014                                                                            | 按主题维护多年可查的进度、证据、还未回答的问题                |
| 四、之前的数据分析报告还缺少哪些透明度？ | [模型透明度核对表](templates/MODEL_TRANSPARENCY_CHECKLIST.md)和 [AUD-001](projects/APC5/tasks/AUD-001-review-baseline.md)                        | 核对表跨项目复用。上烟任务单指定这次具体核对哪些历史模型           |
| 五、我建议暂时不要急着继续下一阶段建模  | [审计任务表](projects/APC5/tasks/AUDIT_BACKLOG.md)里的 AUD-001 至 AUD-010 和[项目规则](projects/APC5/PROJECT_RULES.md)                               | 核对现有基线，形成审计结论之后，用新的任务单约定下一段建模          |
| 如何判断自然语言问题属于哪种分析任务？  | [VA-WF-001.1](rules/workflow/VA-WF-001.1.md)                                                                                            | AI 自动识别分析类型、拆解问题、匹配已有任务和证据             |
| 如何判断问题属于哪个对话？        | [VA-WF-001.1](rules/workflow/VA-WF-001.1.md)                                                                                            | 用户可以在任意对话提问，AI 负责识别主对话和关联领域，必要时提供交接信息  |

在新项目里可以复制 [任务单模板](templates/ANALYSIS_TASK.md)，再按上烟工程的写法建立项目规则、当前状态和账本。每项结果较难复现时，用[运行记录模板](templates/RUN_RECORD.md)登记命令、文件版本和产物。可以从一个任务和一页状态开始。

## 对话开长了怎么办

把对话留给提问、讨论、检查中间结果。换对话前把四件事写进文件。

| 要接续的信息                    | 保存位置                                  |
| ------------------------- | ------------------------------------- |
| 通用规则怎么执行，有哪些规则编号          | `rules/RULES.md`、`RULE_INDEX.md`      |
| 现在采用哪版规则，进度、未决问题、成果位置和下一步 | `CURRENT_STATUS.md`                   |
| 有哪些分析已经做过、用什么证据，哪些还在排队    | `ANALYSIS_LEDGER.md`                  |
| 为什么采用某个口径，以及规则本身改了什么      | 项目 `DECISIONS.md` 和规则库 `CHANGELOG.md` |

换对话时用开篇的恢复口令。可以按主题开「规则维护」「总控」「质量与工况」「FIR」「DMC」「学习」「汇报」等对话，随任务需要逐步开。当前状态里放短摘要和链接，历史证据留在账本、报告和运行记录。**每版规则保留当时的交接办法。项目当前进度随项目走，旧实验通过当时的运行记录和规则版本接续。**

## 规则、执行记录和结果怎么各自更新

| 变了什么               | 怎样更新                                                                       |
| ------------------ | -------------------------------------------------------------------------- |
| 多个项目都会遇到的执行要求      | 在 [PROPOSALS.md](PROPOSALS.md) 记实际问题与验收例。采纳后修改对应规则、更新索引和版本记录，发布一个新的 Git 标签 |
| 上烟才适用的点位、采样、质量口径   | 更新项目规则或当次配置，在决策里说明依据和受影响的任务                                                |
| 只调整本次要回答的问题或交付物    | 编辑当前任务单并记录版本，适用范围从下次实际执行开始                                                 |
| 同一任务换数据、配置、代码或重新执行 | 保留同一任务 ID，建立新的 Run ID。结果从自己的运行目录读取                                         |
| 已完成的报告有笔误或补了解释     | 建立报告修订版，注明所用 Run ID 与修订理由。指标重算关联新的 Run ID                                  |

例如，项目状态可以写当前采用规则 `v0.2.0`。要解释一次在 `v0.1.0` 下完成的实验，按旧运行记录中固定的规则标签、配置和数据版本复核。更新状态文件和更新规则是两个独立动作。Git 适合保存 Markdown、脚本和配置的修改历史。大型输入和实验输出放在约定的工程存放位置，由运行记录登记身份与位置。

### Git 可以从已有版本开始

直接用解压后的文件就能工作。想连 Git 历史一起使用时，在能同时看到 `VibeAnalytics` 文件夹与 `VibeAnalytics-v0.1.0.bundle` 的目录打开 PowerShell，执行下列命令。

```powershell
git clone --branch main .\VibeAnalytics-v0.1.0.bundle .\VibeAnalytics-git
Set-Location .\VibeAnalytics-git
git tag --list
```

打开克隆后的 `VibeAnalytics-git` 作为工作目录。维护顺序是记录实际问题、确认改法、提交正文、更新 `CHANGELOG.md`、发布标签，项目在采用时同步。可用 `v0.1.1` 标记文字订正，用 `v0.2.0` 标记执行或验收口径增加。单纯进度更新也可以提交 Git，沿用当前规则标签。需要读旧规则正文时，可以用 `git show v0.1.0:rules/RULES.md`。

## 母规则与女规则的维护方式

| 你的目的                      | 做法                                | 已建的例子                                                                                                                           |
| ------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 母规则下面增加长期适用的细则            | 建同主题目录，给女规则独立编号，写适用条件，在母规则和总索引链接它 | `rules/preprocessing/` 下的 [VA-PRE-001](rules/preprocessing/VA-PRE-001.md) 和 [VA-PRE-001.1](rules/preprocessing/VA-PRE-001.1.md) |
| 想试写一种规则，确认后才发布            | 在 Git 从 `main` 开临时分支，验收后合回并打新标签   | `git switch -c rules/pre-standardization`                                                                                       |
| 要让 Codex 在某个工作目录应用额外的项目指令 | 在该目录配置 `AGENTS.md`，声明适用范围和读取顺序    | [projects/APC5/AGENTS.md](projects/APC5/AGENTS.md)                                                                              |

### 新增女规则的示例

以 VA-WF-001.1 为例：

1. 在 PROPOSALS.md 中登记规则建议。
2. 经确认后，在 rules/workflow/ 中建立 VA-WF-001.1.md。
3. 在 RULES.md 的母规则 VA-WF-001 下增加女规则入口。
4. 在 RULE_INDEX.md 中登记规则编号、适用场景和正文位置。
5. 如涉及任务记录字段，同步修改对应模板。
6. 更新 CHANGELOG.md 和规则发布版本。
7. 通过 Git 提交并创建版本标签。
8. 项目正式采用新版时，更新项目状态和相关任务单。

新增女规则不改变已有规则编号及历史分析记录。

普通主题规则由根入口或母规则指向。Codex 的自动发现沿项目根到当前工作目录查找 `AGENTS.md`。如果从根目录启动并指定做上烟任务，根入口会明确要求读取上烟的项目文件。 [Codex 官方说明](https://developers.openai.com/codex/guides/agents-md)

网页版项目可集中保存项目指令和资料，并在下一条项目对话里重新提供指定版本与当前任务。 [ChatGPT 项目官方说明](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## 2026-12-02 云端迁移入口

首次使用 Codex 请打开 [CLOUD_SETUP.md](CLOUD_SETUP.md)，核对 [迁移记录](MIGRATION_20261202.md) 和 [数据清单](projects/APC5/DATA_MANIFEST.md)。上方原有 v0.2.0 版本说明保留；本次可核验的基线规则正文为 v0.1.0，后续修订另存于 [revisions/unreleased](revisions/unreleased/README.md)，未擅自发布规则新版。云端环境和真实数据复现尚未验收。
