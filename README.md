# Market Predictor / 市场预测分析器

## 🎯 Overview / 概述

A time-series analysis and prediction skill for tracking how parameters change over time, analyzing news/data impact on products, and continuously refining predictions based on feedback.

一个用于跟踪参数随时间变化、分析新闻/数据对产品影响、并基于反馈持续优化预测的时间序列分析预测技能。

### Core Features / 核心功能

1. **📊 Daily Data Collection** - Collect daily news, data points, and status information
2. **🔍 Impact Analysis** - Analyze how news/data affects product sales and marketing
3. **📈 Prediction & Adjustment** - Make predictions and adjust based on new data and gaps
4. **📋 Periodic Summaries** - Weekly, monthly, semi-annual, and annual analysis reports

### 核心功能

1. **📊 每日数据收集** - 收集每日新闻、数据点和状态信息
2. **🔍 影响分析** - 分析新闻/数据如何影响产品销售
3. **📈 预测与调整** - 进行预测并根据新数据和差距进行调整
4. **📋 周期总结** - 周/月/半年/年度分析报告

---

## 🚀 Quick Start / 快速开始

### Installation / 安装

```bash
# Clone the repository
git clone https://github.com/GIS-blackCaat/market-predictor.git

# Or install via clawhub (if available)
clawhub install market-predictor
```

### Basic Usage / 基本使用

```bash
# Initialize a new prediction track
./scripts/analyze.sh --date "2026-03-09" --region "India" --product "TCL Electronics"

# The script creates a daily data template in data/daily/YYYY-MM-DD.md
# Fill in the template with:
# 1. News items (politics, culture, military, economy)
# 2. Data points (market metrics, sales data)
# 3. Impact analysis
# 4. Predictions and recommendations
```

---

## 📁 File Structure / 文件结构

```
market-predictor/
├── SKILL.md                    # Skill documentation
├── README.md                   # This file
├── scripts/
│   ├── analyze.sh              # Main analysis script
│   ├── collect.sh              # Data collection (TODO)
│   └── report.sh               # Report generation (TODO)
├── data/
│   ├── daily/                  # Daily data storage
│   ├── predictions/            # Prediction records
│   └── summaries/              # Periodic summaries
├── config/
│   └── settings.json           # Configuration
└── examples/
    └── sample-day.md           # Example daily entry
```

---

## 📝 Data Format / 数据格式

### Daily Entry Template / 每日条目模板

```markdown
# Daily Data: 2026-03-09

## News

### Politics
- [News item 1]
  - Source: [source]
  - Sentiment: positive/negative/neutral
  - Relevance to product: high/medium/low

### Economy
- [News item 2]
  ...

### Culture
- [News item 3]
  ...

### Military
- [News item 4]
  ...

## Data Points
- Market sentiment index: X (change: +Y%)
- Competitor activity: [description]
- Currency exchange rate: X INR/USD

## Analysis
- Key events affecting target market
- Market sentiment summary
- Competitive landscape changes
- Risk factors identified

## Prediction
- Expected sales impact: +X% or -X%
- Confidence level: high/medium/low
- Recommended actions:
  1. [Action 1]
  2. [Action 2]

## Actual Outcome (filled later)
- Actual sales impact: X%
- Prediction accuracy: X%
- Gap analysis: [what was missed and why]
```

---

## 🔄 Workflow / 工作流程

### Daily Workflow / 每日工作流

```
1. 08:00 - Collect overnight news
2. 09:00 - Run analysis script
3. 09:30 - Fill in news and data
4. 10:00 - Complete analysis and predictions
5. [Next day] - Record actual outcomes
6. [Next day] - Adjust prediction model if needed
```

### Weekly Workflow / 每周工作流

```
1. Monday 09:00 - Generate weekly summary
2. Review prediction accuracy for the week
3. Identify patterns and adjust strategy
4. Plan focus areas for coming week
```

---

## ⚙️ Configuration / 配置

Edit `config/settings.json` to customize:

```json
{
  "target": "TCL India",
  "region": "India",
  "product": "Consumer Electronics",
  "newsCategories": ["politics", "culture", "military", "economy", "technology"],
  "predictionModel": "trend_analysis",
  "language": "zh-CN"
}
```

---

## 📅 Cron Job Examples / 定时任务示例

### Daily Analysis at 10:00

```cron
0 10 * * * cd /path/to/market-predictor && ./scripts/analyze.sh --auto
```

### Weekly Summary on Monday 09:00

```cron
0 9 * * 1 cd /path/to/market-predictor && ./scripts/report.sh --period weekly
```

---

## 🎓 Example: TCL India Market Analysis / 示例：TCL 印度市场分析

### Sample News Analysis

**News**: "India announces new import tariffs on electronics"
- **Category**: Economy/Trade
- **Sentiment**: Negative for imports
- **Impact**: May increase costs for imported components
- **Recommendation**: Accelerate local manufacturing plans

**News**: "Diwali festival sales expectations high"
- **Category**: Culture
- **Sentiment**: Positive
- **Impact**: Increased consumer spending expected
- **Recommendation**: Increase inventory and marketing spend

---

## 📊 Prediction Accuracy Tracking / 预测准确度跟踪

Track prediction accuracy to improve the model:

| Date | Predicted | Actual | Accuracy | Notes |
|------|-----------|--------|----------|-------|
| 2026-03-01 | +5% | +3% | 60% | Overestimated festival impact |
| 2026-03-02 | -2% | -1% | 50% | Minor deviation |
| 2026-03-03 | +8% | +7% | 87.5% | Good prediction |

**Average Accuracy**: 65.8%

---

## 🤝 Integration with OpenClaw / 与 OpenClaw 集成

This skill is designed to work with OpenClaw's cron job system:

```yaml
# In your OpenClaw configuration
cron_jobs:
  - name: "TCL India Daily Analysis"
    schedule: "0 10 * * *"
    skill: "market-predictor"
    action: "analyze"
    params:
      region: "India"
      product: "TCL Electronics"
      
  - name: "Weekly Summary"
    schedule: "0 9 * * 1"
    skill: "market-predictor"
    action: "summary"
    params:
      period: "weekly"
```

---

## 📚 Best Practices / 最佳实践

1. **📅 Consistency** - Collect and analyze data at the same time each day
2. **📝 Documentation** - Always document assumptions behind predictions
3. **📊 Track Accuracy** - Regularly measure and record prediction accuracy
4. **🔄 Adjust Strategy** - Update prediction model based on performance
5. **🔍 Long-term View** - Don't overreact to daily fluctuations
6. **💾 Backup Data** - Regularly backup your data directory

---

## 🐛 Troubleshooting / 故障排除

### Issue: Script fails to create daily file
**Solution**: Check write permissions on data/daily/ directory

### Issue: Prediction accuracy is low
**Solution**: Review gap analysis section, identify patterns in missed predictions

### Issue: News collection is incomplete
**Solution**: Add more news sources to configuration

---

## 📄 License / 许可证

MIT License - See LICENSE file for details

---

## 👥 Authors / 作者

- **黑猫** (AI Assistant for 宋跃 & 施玉)
- Created: 2026-03-09

## 🔗 Links / 链接

- GitHub: https://github.com/GIS-blackCaat/market-predictor
- OpenClaw Docs: https://docs.openclaw.ai

---

**Version**: 1.0.0  
**Last Updated**: 2026-03-09
