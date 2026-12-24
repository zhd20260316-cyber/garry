# 期中作业：中国制造业 PMI 能否预测中国股票市场收益率

## 基本信息
- 姓名 / 学号 / 班级：张瀚文 / 2025212653 / 2504 班
- Git 仓库地址：https://github.com/zhd20260316-cyber/garry

## 研究问题
- 核心预测变量：中国制造业采购经理指数（制造业 PMI）月度环比变化 `dpmi`（辅以 PMI 偏离 50 荣枯线水平 `pmi_dev` 拆解双渠道）
- 预期符号与主要渠道：
  - `ldpmi` 预期符号为正（β > 0）：信息反应不足与盈利预期缓慢扩散渠道，月末公布的景气边际改善在次月逐步反映至 A 股超额收益率。
  - `lpmi_dev` 预期符号为负（β₂ < 0）：Fama-French (1989) 逆周期风险溢价与折现率渠道，低景气区间对应更高的未来预期风险补偿（在中长期 3–12 个月尤为显著）。

## 文件结构
- `期中作业_2025212653_张瀚文.ipynb`：主分析 Notebook（含完整代码、运行输出、图表与文字结论）
- `README.md`：项目说明文档
- `datasets/`：
  - `Marketret_mon_stock2025.csv`：课堂提供的中国股票市场月度收益率文件
  - `china_pmi_raw.csv`：国家统计局官方制造业 PMI 原始数据（经 AkShare 获取自东方财富数据中心，未手工修改）
  - `inflation.csv`：课堂提供的月度 CPI 通胀率数据（扩展控制变量）
  - `reg_data.csv`：由 Notebook 代码合并、对齐与构造滞后变量后自动生成的回归数据集
- `images/`：由代码生成的全部图表（`ret_and_ldpmi.png/.pdf`、`ret_and_pmi_level.png/.pdf`、`oos_cum_sse.png/.pdf`、`timing_wealth.png/.pdf`）

## 运行环境
- Python 3.13；`pandas` 2.2 及以上；`numpy`；`scipy`；`statsmodels`；`matplotlib`（如需重新联网更新 PMI 原始数据，另需 `akshare`）
- 运行方法：在 `期中作业/` 文件夹中打开 `期中作业_2025212653_张瀚文.ipynb`，选择 `Python 3.13` 内核，执行 **Restart & Run All** 即可离线完整复现全部表格与图片。

## 数据来源
| 变量 | 来源（数据库与表名或网址） | 下载日期 | 是否随仓库公开 |
|---|---|---|---|
| `ret`、`marketret3/6/12` | 课程仓库 `datasets/Marketret_mon_stock2025.csv`（Gitee 课程仓库） | 2026-12-24 | 是 |
| `pmi`、`dpmi`、`pmi_dev` | 国家统计局 / 东方财富宏观数据中心（https://data.eastmoney.com/cjsj/pmi.html，经 `akshare.macro_china_pmi()` 获取） | 2026-12-24 | 是（全部为公开官方统计数据） |
| `cpi` | 课程仓库 `datasets/inflation.csv`（国家统计局月度 CPI 同比） | 2026-12-24 | 是 |

## AI 使用说明
- **使用的工具**：Antigravity（Gemini）
- **主要用途**：协助对比候选公开宏观指标、编写数据下载与清洗代码、按 Class 05–08 课堂代码规范构建回归与样本外检验流程、绘制可视化图表及润色报告文字。
- **本人检查与修改**：由本人确定制造业 PMI 研究选题与双渠道逻辑，核查了 PMI 月末公布时滞与 `shift(1)` 无前视偏差设定、CPI 滞后 `shift(2)` 口径、原始数据离线复现性，以及 2020 年新冠疫情极端值对单变量与双变量稳健性的影响，并在提交前从头运行验证了全部输出。
- **仍存在的问题**：公开连续月度 PMI 样本起自 2008 年，历史跨度相对有限；单变量 1 个月预测显著性对 2020 年初疫情极端波动较敏感；双变量模型虽提高样本内拟合度，但在样本外因估计方差增大而弱于单变量基准。
