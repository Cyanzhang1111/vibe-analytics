# 单一 Codex 云端环境

环境名称建议 VibeAnalytics-Cloud，仓库为当前仓库 main。优先 Python 3.12；若镜像使用其他 Python，先记录版本并核对兼容性，不声称已切换。安装脚本：`bash scripts/setup_cloud.sh`。若环境使用自动配置，要求执行同一脚本。仅安装阶段允许必要的软件源访问；不添加凭据，不执行真实生产控制。

本仓库 requirements.txt 为初始依赖清单，尚未锁版本。实际环境测试后记录 Python、pip freeze、依赖冲突与测试结果。脚本只用合成样本，不代表 APC5 模型复现成功。原始 RAR 扫描复现另需 C++20、libarchive 开发/运行库，需在有数据并获得授权后验证，不属于本次 Python 冒烟测试。

开始分析前读 AGENTS.md、规则和项目状态、MIGRATION_20261202.md；不要把历史基线当成新运行。不同任务共享一个环境，正式输出以 Git 提交或获准持久存储保存。环境实际创建、安装与发布须在 Codex 界面操作。
