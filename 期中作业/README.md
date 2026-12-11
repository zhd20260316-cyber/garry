# 金铜同跌之后，A 股会反弹吗？

张瀚文 · 2025212653 · 2504 班 · 2026 学年期中个人项目

本项目用商品日收益构造一个条件比例：在铜下跌的有效报价日里，有多少天黄金也下跌？目标月 M 的预测在 M−1 月末形成，只使用 M−2 完整日历月的商品数据。主样本覆盖 2012–2025 年；1998–2011 年作为预先选定的较早时期复核。

## 复现方法

在 Python 3.13 环境安装 pandas 2.2 或更高版本、numpy、statsmodels、matplotlib、matplotlib-inline、openpyxl、nbclient、nbformat 和 ipykernel。使用名为 `python313` 的内核，在仓库根目录或本目录打开 Notebook 并从头运行。程序重新生成 `datasets/reg_data.csv` 和 `images/gold_copper_and_returns.pdf`。图和回归表同时保存在 Notebook 输出中。

| 数据 | 取得方式与复算范围 |
|---|---|
| A 股收益 | 仓库根目录和课程本地交付包的 `datasets/Marketret_mon_stock2025.csv` 均可读取。[课程原文件](https://gitee.com/beta-alpha/python-and-data-analysis/blob/137a520478c1241894a957dce9fdf4759715531d/datasets/Marketret_mon_stock2025.csv) |
| 商品日收益 | 使用作者本地保存的 `GPR_28_commodity_returns.xlsx`，Zotero 登记号 73IPTPBF。持有该版本时，将原文件放入本目录下的 `datasets/`，程序会校验哈希，用 Date、Gold、Copper 三列重算全部月度计数。底层合约及换月方式待核实。 |
| 月度计数 | 公开仓库内的 `datasets/gold_copper_monthly_counts.csv` 保存共同报价日、铜跌日、黄金跌日和同跌日四项计数，可独立复算全部回归和样本外统计量。原始工作簿随本地课程交付包保存。 |

## 实测结果

在 168 个目标月内，同跌比例高 10 个百分点，单变量预测的超额收益低 0.415 个百分点（双侧 p = 0.0716）。给定金、铜各自下跌天数占比后，收益低 0.661 个百分点（HAC 双侧 p = 0.0044）。结果方向与事先固定的反弹假设相反。在 1998–2011 年，同一控制模型的系数同向，p = 0.7601。主样本从 50% 训练比例开始逐月预测，单变量和控制模型相对于历史均值的样本外 R² 分别为 +0.21% 和 −2.94%。

## 研究过程

张瀚文提出借鉴个人理论研究，使用自己的数据，并倾向于反常识的问题。Codex 在讨论的两个方向中选择检验“卖压释放后反弹”，在看到新回归前固定正向预期，随后辅助编写代码、执行、独立算法核算和整理文字。对其他题目的探索已使用过部分相同的 A 股收益数据，Notebook 第 9 节列出了相关候选。学生本人曾复跑旧油价版本；这次金铜版本的个人复跑、修改或解读待学生按实际情况记录。

此前使用的布伦特油价报告及完整运行输出可在历史版本中查看。[布伦特版本](https://github.com/zhd20260316-cyber/garry/tree/80ea2bb23e136eaf2dd62366f51e6daccc841cba/期中作业) · [期中作业要求](https://betalpha.notion.site/72b0e1145a1a4afebdf526a87ce4f209)
