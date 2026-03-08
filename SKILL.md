# Market Predictor / 市场预测分析器

## Overview / 概述

A time-series analysis and prediction skill for tracking parameter changes over time, analyzing news/data impact on products, and continuously refining predictions based on feedback.

一个用于跟踪参数随时间变化、分析新闻/数据对产品影响、并基于反馈持续优化预测的时间序列分析预测技能。

### Core Features / 核心功能

1. **Daily Data Collection** - Collect daily news, data points, and status information
2. **Impact Analysis** - Analyze how news/data affects product sales and marketing
3. **Prediction & Adjustment** - Make predictions and adjust based on new data and gaps
4. **Periodic Summaries** - Weekly, monthly, semi-annual, and annual analysis reports

### 核心功能

1. **每日数据收集** - 收集每日新闻、数据点和状态信息
2. **影响分析** - 分析新闻/数据如何影响产品销售
3. **预测与调整** - 进行预测并根据新数据和差距进行调整
4. **周期总结** - 周/月/半年/年度分析报告

---

## Usage / 使用方法

### Basic Usage / 基本使用

```bash
# Initialize a new prediction track
/market-predictor init --target "TCL India" --region "India" --product "Consumer Electronics"

# Daily analysis (call this each day with new data)
/market-predictor analyze --date "2026-03-09" --news "[news items]" --data "[data points]"

# Adjust predictions based on actual outcomes
/market-predictor adjust --date "2026-03-08" --actual "[actual results]" --predicted "[previous prediction]"

# Generate periodic reports
/market-predictor summary --period "weekly"|--period "monthly"|--period "semiannual"|--period "annual"
```

### 基本使用

```bash
# 初始化新的预测跟踪
/market-predictor init --target "TCL 印度" --region "印度" --product "消费电子产品"

# 每日分析（每天用新数据调用）
/market-predictor analyze --date "2026-03-09" --news "[新闻内容]" --data "[数据点]"

# 根据实际结果调整预测
/market-predictor adjust --date "2026-03-08" --actual "[实际结果]" --predicted "[之前的预测]"

# 生成周期报告
/market-predictor summary --period "weekly"|--period "monthly"|--period "semiannual"|--period "annual"
```

---

## File Structure / 文件结构

```
market-predictor/
├── SKILL.md                    # This file
├── scripts/
│   ├── collect.sh              # Data collection script
│   ├── analyze.py              # Analysis and prediction
│   └── report.sh               # Report generation
├── data/
│   ├── daily/                  # Daily data storage
│   │   └── YYYY-MM-DD.md
│   ├── predictions/            # Prediction records
│   │   └── YYYY-MM-DD.md
│   └── summaries/              # Periodic summaries
│       ├── weekly/
│       ├── monthly/
│       ├── semiannual/
│       └── annual/
└── config/
    └── settings.json           # Configuration
```

---

## Data Format / 数据格式

### Daily Data Entry / 每日数据条目

```markdown
# Daily Data: YYYY-MM-DD

## News
- [Category] News title and summary
  - Source: [news source]
  - Sentiment: positive/negative/neutral
  - Relevance: high/medium/low

## Data Points
- Metric 1: value (change from previous)
- Metric 2: value (change from previous)

## Analysis
- Key events affecting target
- Market sentiment
- Competitive landscape changes

## Prediction
- Expected impact on sales: X%
- Recommended actions: [list]
- Confidence level: high/medium/low

## Actual Outcome (filled later)
- Actual sales impact: X%
- Prediction accuracy: X%
- Gap analysis: [what was missed]
```

---

## Commands / 命令

| Command | Description |
|---------|-------------|
| `init` | Initialize a new prediction track |
| `collect` | Collect daily news and data |
| `analyze` | Analyze data and make predictions |
| `adjust` | Adjust predictions based on actual outcomes |
| `summary` | Generate periodic summary reports |
| `export` | Export data in various formats |

---

## Configuration / 配置

### settings.json

```json
{
  "target": "TCL India",
  "region": "India",
  "product": "Consumer Electronics",
  "dataSources": [
    {"name": "news_api", "enabled": true},
    {"name": "web_search", "enabled": true},
    {"name": "manual_input", "enabled": true}
  ],
  "predictionModel": "trend_analysis",
  "adjustmentStrategy": "weighted_average",
  "reportSchedule": {
    "weekly": "Monday 09:00",
    "monthly": "1st 09:00",
    "annual": "January 1st 09:00"
  }
}
```

---

## Integration / 集成

### With Cron Jobs / 与定时任务集成

```yaml
# Daily analysis at 10:00
- schedule: "0 10 * * *"
  command: "/market-predictor analyze --auto"

# Weekly summary every Monday
- schedule: "0 9 * * 1"
  command: "/market-predictor summary --period weekly"

# Monthly summary on 1st of each month
- schedule: "0 9 1 * *"
  command: "/market-predictor summary --period monthly"
```

---

## Example Workflow / 示例工作流

### Day 1: Initialize
```
/market-predictor init --target "TCL India" --region "India"
```

### Day 2-N: Daily Analysis
```
# Collect news
/market-predictor collect --date "2026-03-09" --region "India"

# Analyze and predict
/market-predictor analyze --date "2026-03-09"

# Output includes:
# - News summary
# - Impact analysis
# - Sales prediction
# - Recommended actions
```

### Day N+1: Adjust Based on Actual
```
/market-predictor adjust --date "2026-03-08" --actual "sales increased 5%"
```

### End of Week: Summary
```
/market-predictor summary --period weekly
```

---

## API Reference / API 参考

### Collect News / 收集新闻

```bash
/market-predictor collect \
  --region "India" \
  --categories "politics,culture,military,economy" \
  --sources "auto" \
  --date "YYYY-MM-DD"
```

### Analyze Impact / 分析影响

```bash
/market-predictor analyze \
  --date "YYYY-MM-DD" \
  --product "TCL electronics" \
  --market "India" \
  --output-format "markdown"
```

### Adjust Prediction / 调整预测

```bash
/market-predictor adjust \
  --date "YYYY-MM-DD" \
  --predicted "sales +10%" \
  --actual "sales +7%" \
  --reason "competitor promotion"
```

---

## Best Practices / 最佳实践

1. **Consistent Data Collection** - Collect data at the same time each day
2. **Document Assumptions** - Always note what assumptions predictions are based on
3. **Track Accuracy** - Regularly measure prediction accuracy
4. **Adjust Strategy** - Update prediction model based on performance
5. **Long-term View** - Don't overreact to daily fluctuations

---

## Version / 版本

- **Version**: 1.0.0
- **Author**: 黑猫 (for 宋跃 & 施玉)
- **Created**: 2026-03-09
- **GitHub**: https://github.com/GIS-blackCaat/market-predictor

---

## License / 许可证

MIT License
