# APC5 数据迁移清单（2026-12-02）

此表记录历史资料身份；不存在的数据路径不能假定可读。原始数据已获用户公开授权，但其他内部资料仍需独立核查。

|资料|来源/用途|迁移状态|
|---|---|---|
|S07 四季 25-82#spring/summer/autumn/winter.rar|原始OPC输入|未取得归档字节|
|APC_四季_通用模板轻量数据包.zip|固定训练/验证/测试分区|已找到元数据，原始字节 materialize 被拒绝，未上传|
|S04 APC_四季FIR模型与复现包_20261120.zip|历史训练和模型|已找到元数据，原始字节 materialize 被拒绝，未上传|
|S05 APC_四季FIR独立测试结果与复现包_20261121.zip|冻结测试|历史索引登记，未取得字节|
|S06 APC_四季审计与辨识实操_20261123.zip|预处理、分区、审计|历史索引登记，未取得字节|
|APC5_AUD-002_归一化参数与核对报告_20261202.zip|AUD-002归一化|已找到元数据，原始字节 materialize 被拒绝，未上传|
|APC5_AUD-002_辅助变量Scaler_R02.zip|辅助变量统计|已找到元数据，原始字节 materialize 被拒绝，未上传|
|[scaler_excerpt.csv](experiments/APC5-AUD-002-20261202-R02/scaler_excerpt.csv)|历史参数24行摘录|已迁移，非原始归档|
|[segment_duration_summary.csv](experiments/APC5-ID01-REVIEW-20261202-02/segment_duration_summary.csv)|历史段长汇总|已迁移文本重建，非原始归档|

缺少真实训练数据和复现代码，不能重新计算正式参数、FIR或完整审计。取得数据后登记实际文件路径、SHA-256、单位及分区身份；不把公开仓库外个人资料库链接视作Codex可访问地址。
