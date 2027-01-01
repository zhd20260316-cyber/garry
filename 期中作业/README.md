# 期中作业：中国宏观风险百度搜索关注度能否预测中国股票市场收益率？

## 基本信息
- 姓名 / 学号 / 班级：张瀚文 / 2025212653 / 2504 班
- Git 仓库地址：https://github.com/zhd20260316-cyber/garry

## 研究问题与核心设计
- **核心预测变量**：事前冻结的 5 个中国宏观经济风险词（`金融危机`、`经济衰退`、`失业`、`破产`、`通货膨胀`，直接沿用 Wang et al., 2026 *IRFA* 宏观维度与 Da, Engelberg & Gao, 2015 *RFS* 宏观恐慌词）向后 8 周异常百度搜索关注度（`ABSI`）的纯等权月度边际变化 `l_d_absi_m5`（2011-04 至 2025-12，N = 177 月零缺失）。
- **核心经济学逻辑**：A 股个人投资者主导，本土居民对宏观风险关键词的异常搜索骤升代表短期风险偏好收缩与焦虑抛压（预期 $\beta < 0$）；反之恐慌大幅回落对应风险偏好修复反弹。
- **严谨防错红线**：
  1. 严格按 `week_end = week_start + 6 天` 聚月，主动堵死 `week_start` 带来的 1–2 天跨月前视漏缝（文内完整对比）；
  2. 先以 `Market_ret` 左连接，再对实时可得的百度/Google 搜索取 `shift(1)`，对存在发布时滞的 CPI/PMI 统一取 `shift(2)`；
  3. 用无约束 `ADL(2)` 正式检验 $H_0: b_1 = b_2$（$p=0.0107$）与 $H_0: b_1+b_2=0$（$p=0.7780$）确立边际冲击形式；
  4. 同 5 词同公式 Google 全球搜索安慰剂对照 + 10 种零手调默认 ML 算法压力测试 + 诚实 0/1 择时边界汇报。

## 文件结构
- `期中作业_2025212653_张瀚文.ipynb`：主分析 Notebook（18 个代码格，已顺序运行零报错）
- `README.md`：项目说明文档
- `datasets/`：
  - `Marketret_mon_stock2025.csv`：课堂 A 股月度超额收益率数据
  - `baidu_macro_absi_raw.csv`：离线存档的百度指数向后 8 周异常关注度周频原件（5 宏观词 + 4 地缘词）
  - `google_macro_trends_raw.csv`：离线存档的 Google Trends 同 5 英文宏观词周频原件（用于安慰剂对照）
  - `inflation.csv` / `china_pmi_raw.csv`：课堂 CPI 与官方制造业 PMI（基本面正交控制变量）
  - `reg_data.csv`：Notebook 自动合并生成的回归总表
- `images/`：由代码自动生成的图表（`ret_and_absi.png/.pdf`、`absi_regimes.png/.pdf`、`oos_cum_sse.png/.pdf`、`timing_wealth.png/.pdf`）

## 运行方法
在 `期中作业/` 目录下打开 `期中作业_2025212653_张瀚文.ipynb`，选择 `Python 3.13` 内核执行 **Restart & Run All**，即可 100% 离线零报错复现全部表格与图表。
