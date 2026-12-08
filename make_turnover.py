# -*- coding: utf-8 -*-
"""从 TRD_Mnth199012-202512.csv 重建月度市场换手率（课程未单独下发 Turnover_mon2025.csv）

口径：市场换手率 = Σ(月成交股数) / Σ(流通股数)
流通股数 = 流通市值(Msmvosd, 千元) * 1000 / 月收盘价(Mclsprc, 元)

用法：python make_turnover.py
"""
import os
import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

use_cols = ['Stkcd', 'Trdmnt', 'Mnshrtrd', 'Mclsprc', 'Msmvosd']
df = pd.read_csv('datasets/TRD_Mnth199012-202512.csv', usecols=use_cols)

for c in ['Mnshrtrd', 'Mclsprc', 'Msmvosd']:
    df[c] = pd.to_numeric(df[c], errors='coerce')

df['float_shares'] = df['Msmvosd'] * 1000 / df['Mclsprc']
df.loc[~np.isfinite(df['float_shares']) | (df['float_shares'] <= 0), 'float_shares'] = np.nan

g = df.groupby('Trdmnt').agg(shares_traded=('Mnshrtrd', 'sum'),
                             float_shares=('float_shares', 'sum'))
turnover = (g['shares_traded'] / g['float_shares']).to_frame(name='to_v')
turnover.index.name = 'month'
turnover = turnover.sort_index()

turnover.to_csv('datasets/Turnover_mon2025.csv')
print('saved datasets/Turnover_mon2025.csv | months:', len(turnover),
      '|', turnover.index[0], '->', turnover.index[-1])
