# Market Predictor v2.0 / 市场预测分析器

**版本**: 2.0.0  
**更新**: 2026-03-09  
**核心**: 定性分析 + 自动数据抓取

---

## 概述

自动化市场预测分析技能，特点：
- ✅ **强化定性分析** - 新闻情感、政策影响、竞争态势、风险识别
- ✅ **自动数据抓取** - web_search + web_fetch 获取实时新闻和数据
- ✅ **弱化用户输入** - 用户只需触发，数据自动采集，预测自动校准

---

## 核心功能

### 1. 自动数据收集

```bash
# 每日自动执行
./scripts/news_fetch.sh --region "India" --categories "politics,economy,culture,military"
```

**自动抓取内容**:
- 📰 新闻：政治、经济、文化、军事（web_search）
- 💰 数据：汇率、股指、大宗商品价格（web_fetch）
- 📊 竞争：竞品动态、市场份额（web_search）
- 📈 历史：预测记录、实际结果（自动存储）

### 2. 定性分析框架

| 分析维度 | 说明 | 输出 |
|---------|------|------|
| **新闻情感** | 正面/负面/中性 | 情感得分 + 关键事件 |
| **政策影响** | 关税、贸易、产业政策 | 影响程度 + 应对建议 |
| **竞争态势** | 竞品活动、市场份额 | 竞争压力指数 |
| **风险识别** | 汇率、地缘、供应链 | 风险等级 + 预警 |

### 3. 预测与校准

```
每日流程:
1. 自动抓取昨日新闻 → 分析影响
2. 对比昨日预测 vs 实际 → 计算偏差
3. 根据偏差调整模型权重 → 今日预测
4. 输出预测报告 + 推荐措施
```

---

## 使用方法

### 基本使用

```bash
# 每日自动分析（推荐）
./scripts/analyze.sh --auto

# 手动指定日期
./scripts/analyze.sh --date "2026-03-09" --region "India"

# 生成周期报告
./scripts/report.sh --period weekly
```

### 定时任务

```bash
# 系统 crontab (已配置)
0 10 * * * /path/to/market-predictor/scripts/analyze.sh --auto
```

---

## 文件结构

```
market-predictor/
├── SKILL.md (本文件)
├── README.md
├── scripts/
│   ├── analyze.sh (主分析脚本)
│   ├── news_fetch.sh (新闻抓取)
│   ├── qualitative_analysis.py (定性分析)
│   └── report.sh (周期报告)
├── references/
│   ├── news_sources.md (新闻源)
│   ├── analysis_frameworks.md (分析框架)
│   └── historical_cases.md (历史案例)
├── data/
│   ├── daily/ (每日数据)
│   ├── predictions/ (预测记录)
│   └── prediction_history.csv (校准历史)
└── config/
    └── settings.json
```

---

## 数据抓取配置

### 新闻源（自动选择）

| 类别 | 推荐来源 | 抓取频率 |
|------|---------|---------|
| 政治 | Reuters, Economic Times | 每日 3 次 |
| 经济 | Bloomberg, RBI | 每日 6 次 |
| 文化 | Local news, Social media | 每日 1 次 |
| 军事 | Defense news | 每日 1 次 |

### 关键数据指标

| 指标 | 来源 | 更新频率 |
|------|------|---------|
| USD/INR | XE.com, RBI | 实时 |
| 面板价格 | PanelLook | 每日 |
| 消费者信心 | CMIE | 每周 |
| 竞品股价 | Yahoo Finance | 实时 |

---

## 定性分析框架

### 新闻情感分析

```python
# 情感得分计算
sentiment_score = (positive_count - negative_count) / total_count
# 范围：-1 (极负面) 到 +1 (极正面)

# 影响权重
impact_weight = relevance_level * source_credibility
# relevance: high=1.0, medium=0.5, low=0.2
# credibility: 权威=1.0, 一般=0.6
```

### 政策影响评估

| 政策类型 | 影响周期 | 影响程度 | 应对建议 |
|---------|---------|---------|---------|
| 关税调整 | 中期 (1-3 月) | 高 | 本地化生产 |
| 贸易限制 | 长期 (3-12 月) | 高 | 供应链多元化 |
| 产业补贴 | 中期 (1-6 月) | 中 | 申请补贴 |
| 外汇管制 | 短期 (1-4 周) | 中 | 对冲汇率风险 |

### 竞争态势分析

```
竞争压力指数 = (竞品活动频率 × 0.4) + (市场份额变化 × 0.3) + (价格战强度 × 0.3)

压力等级:
- 0.0-0.3: 低压力 ✅
- 0.3-0.6: 中压力 ⚠️
- 0.6-1.0: 高压力 🔴
```

### 风险识别矩阵

| 风险类型 | 概率 | 影响 | 风险等级 | 应对措施 |
|---------|------|------|---------|---------|
| 汇率波动 | 高 | 中 | 🔴 高 | 外汇对冲 |
| 政策变化 | 中 | 高 | 🔴 高 | 政策监测 |
| 供应链中断 | 低 | 高 | 🟡 中 | 安全库存 |
| 竞争加剧 | 高 | 中 | 🟡 中 | 差异化策略 |

---

## 预测校准机制

### 偏差计算

```python
# 预测偏差
bias = (actual_value - predicted_value) / predicted_value

# 累计偏差（过去 7 天平均）
cumulative_bias = sum(bias_last_7_days) / 7

# 调整系数
adjustment_factor = 1 - cumulative_bias
```

### 权重调整

| 预测因子 | 初始权重 | 调整规则 |
|---------|---------|---------|
| 新闻情感 | 0.25 | 根据预测准确度±0.05 |
| 历史趋势 | 0.25 | 根据预测准确度±0.05 |
| 季节因素 | 0.20 | 固定 |
| 竞争态势 | 0.15 | 根据预测准确度±0.03 |
| 宏观经济 | 0.15 | 根据预测准确度±0.03 |

### 预测历史存储

```csv
date,predicted_change,actual_change,bias,confidence,notes
2026-03-08,+8%,+6%,-25%,0.70,Overestimated festival impact
2026-03-07,+5%,+7%,+40%,0.65,Underestimated demand
```

---

## 输出格式

### 每日预测报告

```markdown
# 🇮🇳 印度市场预测 - 2026-03-09

## 📊 关键指标
- USD/INR: 83.2 (-0.5%)
- 新闻情感得分：+0.32 (正面)
- 竞争压力指数：0.45 (中等)
- 风险等级：🟡 中等

## 📈 销售预测
| 产品 | 预测变化 | 置信度 | 关键驱动因素 |
|------|---------|--------|-------------|
| TV | +10% | 75% | 胡里节需求 |
| Mobile | +5% | 65% | 中端机型 |
| AC | +15% | 80% | 天气转热 |

## 💡 推荐措施
1. 立即：检查胡里节库存
2. 短期：增加数字营销投入
3. 中期：评估本地化生产

## 📝 昨日校准
- 预测：+8% | 实际：+6% | 偏差：-25%
- 原因：高估节日影响
- 调整：降低节日权重 0.05
```

---

## 配置示例

### settings.json

```json
{
  "region": "India",
  "product": "TCL Consumer Electronics",
  "autoFetch": {
    "enabled": true,
    "newsSources": ["Reuters", "Economic Times", "Bloomberg"],
    "dataPoints": ["USD/INR", "panel_price", "consumer_confidence"],
    "fetchTime": "09:00"
  },
  "qualitativeAnalysis": {
    "sentimentAnalysis": true,
    "policyImpact": true,
    "competitiveAnalysis": true,
    "riskIdentification": true
  },
  "prediction": {
    "calibrationEnabled": true,
    "calibrationPeriod": 7,
    "adjustmentThreshold": 0.05
  }
}
```

---

## 最佳实践

1. **数据抓取** - 每日 9:00 自动执行，避免高峰期
2. **定性分析** - 重点关注高影响事件（权重>0.7）
3. **预测校准** - 每周回顾，调整因子不超过±0.10
4. **风险控制** - 红色风险立即上报，黄色风险持续监测

---

## 相关文档

- **详细分析框架**: `references/analysis_frameworks.md`
- **新闻源列表**: `references/news_sources.md`
- **历史案例**: `references/historical_cases.md`
- **使用说明**: `README.md`

---

**Version**: 2.0.0  
**Author**: 黑猫 🐈‍⬛  
**GitHub**: https://github.com/GIS-blackCaat/market-predictor
