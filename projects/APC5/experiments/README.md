# 上烟项目的运行目录

每执行一次正式分析，创建一个新目录，并用 [运行记录模板](../../../templates/RUN_RECORD.md)记录来源、版本和结果。下面是示例目录名。

```text
experiments/20261124-AUD-001-r01/
  run-record.md
  audit-report.md
  evidence.csv
```

Run ID 采用 `YYYYMMDD-任务ID-rNN`。同一日重跑可新建 `r02`，目录名已存在时选择下一个可用编号。先创建新目录再写文件。后续正式模型运行可增加 `config/`、`metrics/`、`figures/`，并登记模型文件。

项目的源代码和可复用配置需要时建立 `src/` 和 `configs/`，保留可定位的版本。原始数据、模型大文件和明细按工程约定使用独立存放位置，路径或指纹写入运行记录。

只调整报告文字时可另建 `reports/AUD-001-report-v2.md`，注明它仍取自原 Run ID。改变结果口径或重算时另建运行并说明与原运行的可比范围。复查旧工作时，从账本或报告找到当时的运行目录和规则标签。
