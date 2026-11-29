# 高油价持续时间与 A 股下月超额收益率

张瀚文 · 学号 2025212653 · 2504 班 · 2026 学年期中个人项目

## 研究设计

2012 年 1 月至 2025 年 12 月为固定预测目标区间。因变量是课程文件中的月度市场超额收益率 `ret = MarketR - rfmonth`。核心变量是布伦特日现货价在一个月内高于此前 12 个完整自然月日价第 75 百分位的有效报价天数占比。以占比的原始比例（0 至 1）入模。需要检验的方向为负：若持续的能源成本压力逐步反映到企业盈利预期，未来市场收益可能较低。全球需求扩张及能源生产企业的收入增长都可能抵消这个关系。

单变量回归为主检验，加入同一油价月份的月末对月末简单收益率以区分持续时间和当月涨跌。替换成第 80 百分位为预先指定的稳健性检验。在观察本项目的 A 股回归系数前固定上述口径。历史均值是样本外预测基准，扩展窗口初始比例分别为 0.3、0.4、0.5、0.6、0.7。初始比例 0.5 为主要比较，其余四档完整报告。

## 数据与预测时点

- 预测目标月为 M。在 M−1 月最后一个上证交易日中国收盘时形成预测。ALFRED 取美国日历中比这个交易日早一天的历史版本，只用至 M−2 月末的油价。美国节假日也按截至该日期的存档取数。预测模型只用当时已完整结束的月份估计，历史 A 股收益采用课程提供的最终版。
- 美国能源信息署的欧洲布伦特现货价以美元/桶计，仅对实际有报价的日子计数。每个预测月的分位数、月末收益率和稳健性变量都从同一历史版本计算。原始下载没有手工补值。[ALFRED 数据页](https://alfred.stlouisfed.org/series?seid=DCOILBRENTEU)
- `datasets/forecast_calendar.csv` 记录目标月、上证月末交易日、ALFRED 版本日和油价观察月。上证交易日取自本仓库 `datasets/000001.csv` 的原始日期。月度市场收益率的下载地址固定到课程仓库的提交版本。[课程数据](https://gitee.com/beta-alpha/python-and-data-analysis/blob/137a520478c1241894a957dce9fdf4759715531d/datasets/Marketret_mon_stock2025.csv)
- `datasets/source_manifest.csv` 逐期提供 ALFRED 查询地址、取得日期和文件 SHA256。公开仓库通过脚本提供取数方式。运行后，完整原档保存在 `datasets/alfred_raw/` 和 `datasets/Marketret_mon_stock2025.csv`，合并结果保存在 `datasets/reg_data.csv`。

## 复现

需要 Python 3.13、pandas 2.2 或更新版本、NumPy、statsmodels、Matplotlib、matplotlib-inline、IPython、nbformat、nbclient 和可用的 Jupyter 内核。首次获取数据需要网络，并优先使用系统的 curl。

1. 在本目录或仓库根目录打开 `期中作业_2025212653_张瀚文.ipynb`，选择 `python313`，从第一个单元格开始顺序运行。也可先在本目录运行 `python fetch_sources.py` 取得原档；重复运行时复用本地文件。
2. 原始文件进入 `datasets/`，生成的 PDF 图进入 `images/`。图在 Notebook 中同步显示，表格和必要输出随 Notebook 一同保存。
3. [期中作业说明](https://betalpha.notion.site/72b0e1145a1a4afebdf526a87ce4f209)列出了项目交付规范及评分项。[Class 08 函数](https://gitee.com/beta-alpha/python-and-data-analysis/blob/137a520478c1241894a957dce9fdf4759715531d/Class%2008%20Out-of-Sample.ipynb)提供样本外统计量的计算口径。

## AI 使用与个人复核

Codex 根据先前研究笔记提出候选方案、草拟指标及代码、核对历史版本、执行 Notebook 并辅助整理统计解释。选题经学生确认。自动执行和数值核对由 Codex 完成。学生本人的代码检查、修改与独立解读，应按实际完成情况在正式提交前补记于此。
