# 期末作业：预测美股市场超额收益率

## 基本信息
- 姓名 / 学号 / 班级：张瀚文 / 2025212653 / 2504 班
- Git 仓库地址：https://github.com/zhd20260316-cyber/garry

## 研究问题
能否用公开的预测变量（predictive variables）预测美股市场的**下月超额收益率**？

## 数据
- `datasets/CRSP_Daily_Market_1926_2025.csv` — CRSP 美股市场日度数据（1926–2025），按月复利聚合为月度收益
- `datasets/Goyal_Welch_Equity_Premium_2025.xlsx` — Goyal & Welch 预测变量库（月度，1871–2025，57 列）
  - `Rfree`：无风险利率（替代课堂 `pandas_datareader` 在线下载的 FF 无风险利率，避免网络接口依赖）
  - `d/p`、`d/y`、`e/p`、`d/e`、`b/m`、`tms`、`dfy`、`dfr`、`infl`、`svar`、`ntis`、`avgcor`、`csp`、`vp`、`vrp` 等经典预测变量

## 方法
- **样本**：1950-01 至 2024-12（n = 900 个月；受预测变量覆盖限制，`csp` 到 2002-12，`vp` 到 2021-12，`vrp` 到 2024-12）
- **目标变量**：下月超额收益 $r_{t+1} = \mathrm{vwretd}_{t+1} - \mathrm{Rfree}_{t+1}$（CRSP 价值加权月度收益减无风险利率）
- **样本内**：单变量预测回归 $r_{t+1} = \alpha + \beta X_t + \varepsilon_{t+1}$，Newey–West (HAC, maxlags=6) 标准误；多变量回归做控制
- **样本外**：扩展窗口（初始 50% 训练），相对历史均值基准计算 OOS $R^2$（Campbell–Thompson 口径），并画累计平方误差差图
- **稳健性**：改用 Goyal–Welch 自带的 `retx` 作为目标变量重做样本外检验

## 主要结果
- **样本内显著（p<0.05）**：`csp`（t=3.26, p=0.001, R²=1.36%, N=636）、`avgcor`（t=2.47, p=0.014）、`d/e`（t=2.15, p=0.032）、`d/y`（t=2.11, p=0.035）、`d/p`（t=1.98, p=0.048）；`infl`（p=0.053）与 `vp`（p=0.077）边际显著
- **多变量**：控制 tms、dfy 后 d/p 仍显著（p=0.030）；再加 infl 后 d/p 显著（p=0.006）、infl 显著为负（p=0.033）；csp+avgcor 同时存在时两者都显著（R²=3.26%）
- **样本外**：仅 `csp` 的 OOS R² 为正（+0.0091），`d/p`（-0.0093）、`avgcor`（-0.0031）、`infl`（-0.0016）、`tms`（-0.0198）、`dfy`（-0.0047）全为负；换 GW `retx` 口径结论不变（csp +0.0029）
- **结论**：月度美股超额收益的预测力弱且不稳定——样本内少量变量显著（R² 都很小），但样本外几乎全部不如历史均值（与 Welch & Goyal, 2008 一致）

## 文件
- `期末作业_2025212653_张瀚文.ipynb` — 主 Notebook（27 格，12 个代码格全部执行，0 错误）
- `images/us_market_cumret.pdf` — 1926–2025 美股累积收益（对数刻度）
- `images/oos_cum_sse_diff.pdf` — 样本外累计平方误差差图
