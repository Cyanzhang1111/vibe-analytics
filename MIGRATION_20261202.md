# Vibe Analytics 云端迁移记录 · 2026-12-02

状态：仓库迁移部分完成，Codex 云端实例尚未创建。目标仅一个环境 VibeAnalytics-Cloud。此轮不是分析任务，不重新训练模型。

## 规则与历史

- 原有 README 标称 v0.2.0（2026-11-27）；可恢复的原始归档 VibeAnalytics-v0.1.0.zip 与通用规则正文、项目状态、CHANGELOG 均指向 v0.1.0。后续 RULES.md 仍标 v0.1.0，但新增女规则入口。保留原 README、原仓库内容及 v0.1.0 正文，未发布新规则标签。
- 后续实际找到的三个规则文件保存在 revisions/unreleased/rules/；其中 VA-WF-001.1 原文的制定日期是“正式采纳日期”。这是已找回的修订快照，不等于正式发布版。相对链接按原项目目录理解。rules/workflow/VA-WF-001.1.md 是导向快照的入口。
- 真实原始 v0.1.0 归档内还包含 Git bundle；本次以不覆盖现有仓库为原则逐文件创建，未导入旧 bundle 的 Git 图或标签。README 与规则版本冲突需核验实际发布版本。
- 公共仓库中移除个人资料库地址；SOURCES.md 为去链接版本。未公开凭据、现场图片、内部完整设计文档或未经确认可公开的其他资料。

## 已恢复项目

projects/APC5/ 保存原项目规则、入口、历史状态、账本、决策、任务单、审计清单及来源索引；status/ 下保存12月2日后续状态。experiments/ 中保存段长汇总文本重建和AUD-002 R02参数摘录。最新后续状态不是AUD-001的完整验收。未重新计算任何生产数据。

## 环境验证

- 新增 requirements.txt、.gitignore、scripts/setup_cloud.sh、scripts/check_environment.py、CLOUD_SETUP.md。
- 在当前 ChatGPT Linux 容器中（Python 3.13.5）核验了与GitHub一致的脚本 Git blob：setup e1895a603707539288c3ed1f863b1e18db18fa83；check caa8cbbb3f42e356da69fabd03ca1360a2571e3f。bash -n 与 py_compile 通过。
- 完整 check_environment.py 停于缺少 pyarrow；仅本地临时跳过该项后，其余包导入、合成StandardScaler、Ridge滞后回归、Excel读写通过。未修改仓库脚本跳过检查。未联网安装，未验证 Python 3.12 / Codex 云端，依赖版本尚未冻结。
- C++20/libarchive 扫描器依赖另行核对。正式环境需运行 bash scripts/setup_cloud.sh，记录实际Python、依赖版本和结果，任何失败都不得标记通过。

## 阻塞与下一步

详见 projects/APC5/DATA_MANIFEST.md。找到的几个项目ZIP被文件服务拒绝原始字节materialize；原始四季RAR、S05/S06等也未取得可用字节，不能将其伪装为已上传。正式数据计算前必须先取回可访问的输入与代码并复核哈希。云端实例实际创建和发布需要用户在Codex界面操作。仓库初始化不需要再次手工整理。
