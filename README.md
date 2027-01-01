# Python程序设计与数据处理 — 课程作业仓库

## Class 1 · 导入数据与 DataFrame 基础

- `Class01_Homework.ipynb` — 课堂练习（10 题 + 选做）作答，含完整运行输出
- `datasets/CRSP_Daily_Market_1926_2025.csv` — 作业原始数据（CRSP 美股市场日度数据，1925–2025，26,301 个交易日）
- `datasets/CRSP_2020.csv` — 第 10 题生成：2020 年筛选结果（253 个交易日）

## Class 2 · 收益率计算（日/周/月/季/年、滚动与累积）

- `Class02_Homework.ipynb` — 9 道课后练习题作答，含完整运行输出与累积收益率对比图
- `datasets/000001.csv` — 课堂数据：上证综指（000001）日度行情，1990-12-19 – 2026-10-08，共 8,737 个交易日

## Class 3 · 收益率分布、累计收益与最大回撤（可视化）

- `Class03_Homework.ipynb` — 5 道习题作答（重建年度收益、累计收益曲线、回撤图、月度分布、月份箱线图），含运行输出
- `images/Cumulative_return.pdf` / `images/Drawdown.pdf` / `images/Monthly_return_hist_kde.pdf` / `images/Monthly_return_boxplot.pdf` — 习题 2–5 的作图结果

## Class 4 · 描述性统计

- `Class04_Homework.ipynb` — 7 道习题作答（日收益重建年度收益、算术/几何收益、标准差口径、十分位数、月度方差与波动率、偏度峰度与肥尾、60 日滚动波动率），含运行输出
- `images/Monthly_volatility.pdf` / `images/Rolling_volatility.pdf` — 习题 5、7 的作图结果

## Class 5 · 用 PPI 预测中国股市超额收益率

- `Class05_Homework.ipynb` — 把课堂 CPI 换成 PPI 复现全部代码（10 项任务），含运行输出
- `datasets/Marketret_mon_stock2025.csv` — 月度市场收益（1991-01 – 2025-12）
- `datasets/ppi.csv` — PPI 月度同比（1996-10 起）
- `datasets/inflation.csv` — CPI 月度同比（仅用于与课堂结果的对照）
- `images/Class05_returns_vs_ppi.pdf` / `Class05_fitted_return.pdf` / `Class05_quarterly_ppi.pdf` — 任务 2/6/7 的作图结果

## Class 6 · 用价格比预测收益率（复现课堂）

- `Class06_Homework.ipynb` — 复现课堂 `Class 06 Predict Return (Price Ratio)`：P/E、P/D、P/B 指标构造与预测回归（26 个代码格全部本地重跑）
- `datasets/Price_bookvalue_mon2025.csv` / `Price_dividend_mon2025.csv` / `Price_earnings_mon2025.csv` — 价格比数据

## Class 7 · 用波动率预测收益率（复现课堂，完整）

- `Class07_Homework.ipynb` — 复现课堂 `Class 07 Predict Return (Volatility)`：已实现波动率、HAC 回归、GARCH(1,1)-in-Mean、换手率小节（全部 58 个 cell）
- `datasets/Marketret_day_stock2025.xlsx` — 日度市场收益（计算 RV 用）
- `datasets/Turnover_mon2025.csv` — 月度市场换手率（课程未单独下发，由 `make_turnover.py` 从 TRD 月度数据重建：Σ月成交股数 ÷ Σ流通股数，421 个月）

## Class 9 · 排序组合与短期反转（复现课堂，完整）

- `Class09_Homework.ipynb` — 复现课堂 `Class 09 Portfolio`：个股月度数据整理、十分位排序组合、多空组合与回测（全部 48 个 cell，含 7 张图）
- 数据说明：使用课程下发的 `TRD_Mnth199012-202512.csv`（个股月度数据，1990-12 至 2025-12，903,519 条），样本与课堂一致；该文件约 140 MB，不入库（`.gitignore`），运行前请将其放入 `datasets/`

## Class 10 · CAPM、滚动 Beta 与 Fama–MacBeth 检验（复现课堂）

- `Class10_Homework.ipynb` — 60 个月滚动 OLS 估计个股 beta、Fama–MacBeth 检验、beta 组合绩效（35 个代码格全部本地重跑）
- 说明：课堂「方法2 多进程（fork）」在 Windows 不可用，已跳过该演示；主结果用课堂一致的方法 1（逐股票滚动 OLS）；Numba 单元因未装 numba 自动跳过

## Class 11 · 规模效应与组合检验（复现课堂）

- `Class11_Homework.ipynb` — 规模分组、规模策略检验、CAPM 调整、Fama–MacBeth、1 月效应、稳健性（42 个代码格，8 张图）

## Class 12 · 价值效应（复现课堂）

- `Class12_Homework.ipynb` — E/P 指标、剔除最小 30% 市值、价值组合构建与稳健性（44 个代码格，2 张图）
- 数据：`datasets/EP_individual_mon2024.csv`（教师仓库 2024 版，覆盖至 2024-09；2025 版未下发，故样本略短于课堂），约 95 MB，不入库

## Class 13 · Fama–French 三因子（复现课堂）

- `Class13_Homework.ipynb` — 规模 × 价值 2×3 分组、SMB/HML 因子构建（34 个代码格，3 张图）
- 数据：`datasets/EP_individual_mon2024.csv` 同上

## Class 14 · 市场异象（复现课堂，部分）

- `Class14_Homework.ipynb` — 数据准备（TRD/EP/MKT 合并、分组）+ 动量效应 MOM(1-12) 十分组（等权/市值加权）与累计净值图（15 个代码格，1 张图）
- 说明：课堂的 MAX（最大日收益）异象小节需要 `ret_day2025.feather`（个股日度收益，课程未下发），因此「二、MAX 异象」「三、MAX 策略检验」「五、MAX 与 STR 对比」小节未包含；已补齐这两个 helper 函数定义，其余与课堂一致

## 期末作业 · 预测美股市场超额收益率

- `期末作业/期末作业_2025212653_张瀚文.ipynb` — CRSP 月度聚合 + Goyal–Welch 2025 预测变量：描述统计、单变量/多变量预测回归（HAC 6）、扩展窗口样本外 OOS R²、稳健性（27 格，12 代码格，2 图）
- 主要结果：样本内 `csp`/`avgcor`/`d/e`/`d/y`/`d/p` 显著（p<0.05，R²≤1.4%）；样本外仅 `csp` 的 OOS R² 为正（+0.0091），其余为负 → 月度可预测性弱且不稳定
- 详见 `期末作业/README.md`

## 数据文件（小文件入库，大文件 .gitignore）

- `datasets/factors_3f.csv` — 月度三因子
- `datasets/FF3_daily2024.RDS` — 日度三因子（2024 版；Class 14 用）
- `datasets/EP_individual_mon2024.csv` / `TRD_Mnth199012-202512.csv` / `cross_section2023.csv` — 大文件不入库
