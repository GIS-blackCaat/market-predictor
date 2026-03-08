#!/bin/bash
# 考研英语长难句学习 - 每日执行脚本
# 执行时间：每天 8:45

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$SCRIPT_DIR/logs/english-sentence-$(date +%Y%m%d).log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "开始执行考研英语长难句任务"

# 调用 OpenClaw 发送消息
# 使用 sessions_send 或直接调用 openclaw 命令
# 这里使用 openclaw 命令行发送消息到 webchat

MESSAGE=$(cat << 'EOF'
# 📚 考研英语长难句学习

## 今日长难句（2010 年考研英语 Text 3）

**原文：**
> The consensus among most economists is that this unprecedented rise in prices, which has come to be known as the Great Inflation, was caused by a combination of factors, including the oil shocks of the 1970s, the breakdown of the Bretton Woods system of fixed exchange rates, and the adoption of loose monetary policies by central banks.

---

## 📖 参考翻译

大多数经济学家的共识是，这场史无前例的价格上涨（后来被称为"大通胀"）是由多种因素共同造成的，包括 20 世纪 70 年代的石油冲击、布雷顿森林固定汇率体系的崩溃，以及各国央行采取的宽松货币政策。

---

## 🔑 高频词汇分析

| 单词 | 词性 | 释义 | 考研频率 |
|------|------|------|----------|
| consensus | n. | 共识，一致意见 | 高频 |
| unprecedented | adj. | 史无前例的 | 超高频 |
| inflation | n. | 通货膨胀 | 高频 |
| combination | n. | 结合，组合 | 中频 |
| factors | n. | 因素 | 超高频 |
| shocks | n. | 冲击，震动 | 中频 |
| breakdown | n. | 崩溃，瓦解 | 中频 |
| adoption | n. | 采用，采纳 | 中频 |
| monetary | adj. | 货币的 | 高频 |

---

## 🏗️ 句式结构分析

**主句**: The consensus among most economists is that...
- 主语：The consensus
- 后置定语：among most economists
- 系动词：is
- 表语：that 引导的从句

**表语从句**: that this unprecedented rise in prices was caused by a combination of factors
- 主语：this unprecedented rise in prices
- 谓语：was caused by (被动)
- 状语：a combination of factors

**定语从句**: which has come to be known as the Great Inflation
- 修饰：this unprecedented rise in prices

**including 引导的平行结构**（三个因素）:
1. the oil shocks of the 1970s
2. the breakdown of the Bretton Woods system of fixed exchange rates
3. the adoption of loose monetary policies by central banks

---

## ⚠️ 难点与易错点

**1. 长主语识别**
- 错误：把 most economists 当作主语
- 正确：主语是 The consensus

**2. 定语从句的先行词**
- 错误：认为 which 修饰 economists
- 正确：which 修饰 this unprecedented rise in prices

**3. including 引导的平行结构**
- 三个并列成分，每个内部还有自己的修饰语

**4. 被动语态的理解**
- was caused by = 由...造成

---

## 💡 费曼学习法讲解

**用简单的话说**：这句话其实在说：为什么会出现大通胀？

**类比理解**：就像问"为什么房间这么乱？"答案是"不是一个人弄的，是好几个原因凑一块儿了"。

---

## ✍️ 练习题目

1. 尝试独立翻译这个句子
2. 找出句中的所有从句并标注功能
3. 用 "The consensus is that..., which..., including..." 造句

---

*domain-mentor skill · 费曼学习法 · 考研英语系列*
EOF
)

# 使用 OpenClaw 发送消息
# 注意：需要根据实际渠道配置调整
openclaw message send --channel webchat --message "$MESSAGE" 2>&1 || {
    log "发送消息失败，尝试备用方法"
    # 备用方法：直接输出到日志
    echo "$MESSAGE" >> "$LOG_FILE"
}

log "任务执行完成"
