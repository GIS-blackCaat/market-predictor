#!/usr/bin/env python3
# Market Predictor - Qualitative Analysis Script
# 定性分析：新闻情感、政策影响、竞争态势、风险识别

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

# 配置
DATA_DIR = Path(__file__).parent.parent / "data"
CONFIG_FILE = Path(__file__).parent.parent / "config" / "settings.json"

class QualitativeAnalyzer:
    """定性分析器"""
    
    def __init__(self, date=None, region="India"):
        self.date = date or datetime.now().strftime("%Y-%m-%d")
        self.region = region
        self.config = self.load_config()
        
    def load_config(self):
        """加载配置"""
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE) as f:
                return json.load(f)
        return {
            "region": self.region,
            "product": "Consumer Electronics"
        }
    
    def analyze_sentiment(self, news_items):
        """
        新闻情感分析
        
        Args:
            news_items: 新闻列表 [{"title": "", "content": "", "source": ""}]
        
        Returns:
            {
                "score": -1.0 to 1.0,
                "positive_count": int,
                "negative_count": int,
                "neutral_count": int,
                "key_events": []
            }
        """
        # 简化版情感分析（实际应使用 NLP 模型）
        positive_keywords = ["growth", "increase", "positive", "boost", "record", "success"]
        negative_keywords = ["decline", "drop", "crisis", "risk", "warning", "loss"]
        
        positive_count = 0
        negative_count = 0
        key_events = []
        
        for news in news_items:
            text = (news.get("title", "") + " " + news.get("content", "")).lower()
            
            pos_count = sum(1 for kw in positive_keywords if kw in text)
            neg_count = sum(1 for kw in negative_keywords if kw in text)
            
            if pos_count > neg_count:
                positive_count += 1
                if pos_count >= 2:  # 重要正面事件
                    key_events.append({"type": "positive", "title": news.get("title")})
            elif neg_count > pos_count:
                negative_count += 1
                if neg_count >= 2:  # 重要负面事件
                    key_events.append({"type": "negative", "title": news.get("title")})
        
        total = positive_count + negative_count
        score = (positive_count - negative_count) / max(total, 1)
        
        return {
            "score": round(score, 2),
            "positive_count": positive_count,
            "negative_count": negative_count,
            "neutral_count": max(0, len(news_items) - positive_count - negative_count),
            "key_events": key_events
        }
    
    def analyze_policy_impact(self, policy_news):
        """
        政策影响评估
        
        Returns:
            {
                "impact_level": "high"|"medium"|"low",
                "timeframe": "short"|"medium"|"long",
                "recommendations": []
            }
        """
        # 政策类型映射
        policy_types = {
            "tariff": {"impact": "high", "timeframe": "medium", "action": "本地化生产"},
            "trade_restriction": {"impact": "high", "timeframe": "long", "action": "供应链多元化"},
            "subsidy": {"impact": "medium", "timeframe": "medium", "action": "申请补贴"},
            "forex_control": {"impact": "medium", "timeframe": "short", "action": "外汇对冲"}
        }
        
        recommendations = []
        max_impact = "low"
        
        for news in policy_news:
            text = news.get("title", "").lower()
            
            if "tariff" in text or "关税" in text:
                ptype = policy_types["tariff"]
                max_impact = "high"
                recommendations.append(ptype["action"])
            elif "restriction" in text or "限制" in text:
                ptype = policy_types["trade_restriction"]
                max_impact = "high"
                recommendations.append(ptype["action"])
        
        return {
            "impact_level": max_impact,
            "timeframe": policy_types.get(list(policy_types.keys())[0], {}).get("timeframe", "medium"),
            "recommendations": list(set(recommendations))
        }
    
    def analyze_competition(self, competitor_news):
        """
        竞争态势分析
        
        Returns:
            {
                "pressure_index": 0.0-1.0,
                "level": "low"|"medium"|"high",
                "key_activities": []
            }
        """
        pressure_score = 0.0
        key_activities = []
        
        for news in competitor_news:
            text = news.get("title", "").lower()
            
            if "promotion" in text or "促销" in text:
                pressure_score += 0.3
                key_activities.append(news.get("title"))
            elif "price cut" in text or "降价" in text:
                pressure_score += 0.5
                key_activities.append(news.get("title"))
            elif "new product" in text or "新品" in text:
                pressure_score += 0.2
                key_activities.append(news.get("title"))
        
        pressure_index = min(1.0, pressure_score)
        
        if pressure_index < 0.3:
            level = "low"
        elif pressure_index < 0.6:
            level = "medium"
        else:
            level = "high"
        
        return {
            "pressure_index": round(pressure_index, 2),
            "level": level,
            "key_activities": key_activities
        }
    
    def identify_risks(self, all_news, market_data):
        """
        风险识别
        
        Returns:
            {
                "overall_level": "low"|"medium"|"high",
                "risks": [
                    {"type": "", "probability": "", "impact": "", "level": "", "action": ""}
                ]
            }
        """
        risks = []
        
        # 汇率风险
        if market_data.get("usd_inr_change", 0) > 2:
            risks.append({
                "type": "汇率波动",
                "probability": "高",
                "impact": "中",
                "level": "high",
                "action": "外汇对冲"
            })
        
        # 政策风险
        policy_count = sum(1 for n in all_news if "policy" in n.get("title", "").lower())
        if policy_count > 3:
            risks.append({
                "type": "政策变化",
                "probability": "中",
                "impact": "高",
                "level": "high",
                "action": "政策监测"
            })
        
        # 竞争风险
        if len([n for n in all_news if "competitor" in n.get("title", "").lower()]) > 5:
            risks.append({
                "type": "竞争加剧",
                "probability": "高",
                "impact": "中",
                "level": "medium",
                "action": "差异化策略"
            })
        
        # 确定整体风险等级
        high_risks = sum(1 for r in risks if r["level"] == "high")
        if high_risks >= 2:
            overall_level = "high"
        elif high_risks >= 1 or len(risks) >= 3:
            overall_level = "medium"
        else:
            overall_level = "low"
        
        return {
            "overall_level": overall_level,
            "risks": risks
        }
    
    def run_full_analysis(self, news_data, market_data):
        """
        运行完整定性分析
        
        Args:
            news_data: {"politics": [], "economy": [], "culture": [], "military": []}
            market_data: {"usd_inr": 83.2, "usd_inr_change": -0.5, ...}
        
        Returns:
            完整分析报告 dict
        """
        all_news = []
        for category_news in news_data.values():
            all_news.extend(category_news)
        
        # 1. 新闻情感分析
        sentiment = self.analyze_sentiment(all_news)
        
        # 2. 政策影响评估
        policy_news = news_data.get("politics", []) + news_data.get("economy", [])
        policy_impact = self.analyze_policy_impact(policy_news)
        
        # 3. 竞争态势分析
        competitor_news = [n for n in all_news if any(kw in n.get("title", "").lower() 
                        for kw in ["samsung", "lg", "xiaomi", "competitor"])]
        competition = self.analyze_competition(competitor_news)
        
        # 4. 风险识别
        risks = self.identify_risks(all_news, market_data)
        
        return {
            "date": self.date,
            "region": self.region,
            "sentiment": sentiment,
            "policy_impact": policy_impact,
            "competition": competition,
            "risks": risks,
            "summary": self.generate_summary(sentiment, policy_impact, competition, risks)
        }
    
    def generate_summary(self, sentiment, policy_impact, competition, risks):
        """生成分析摘要"""
        summary_parts = []
        
        # 情感摘要
        if sentiment["score"] > 0.3:
            summary_parts.append(f"新闻情感正面 (+{sentiment['score']})")
        elif sentiment["score"] < -0.3:
            summary_parts.append(f"新闻情感负面 ({sentiment['score']})")
        else:
            summary_parts.append("新闻情感中性")
        
        # 政策摘要
        if policy_impact["impact_level"] == "high":
            summary_parts.append(f"政策影响高 - {policy_impact['recommendations'][0] if policy_impact['recommendations'] else '需关注'}")
        
        # 竞争摘要
        summary_parts.append(f"竞争压力{competition['level']} (指数：{competition['pressure_index']})")
        
        # 风险摘要
        summary_parts.append(f"整体风险{risks['overall_level']}")
        
        return " | ".join(summary_parts)


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="定性分析脚本")
    parser.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"))
    parser.add_argument("--region", default="India")
    parser.add_argument("--output", "-o", help="输出文件路径")
    
    args = parser.parse_args()
    
    # 初始化分析器
    analyzer = QualitativeAnalyzer(date=args.date, region=args.region)
    
    # 示例数据（实际应从 news_fetch 获取）
    sample_news = {
        "politics": [
            {"title": "India announces new electronics tariff policy", "content": ""},
            {"title": "中印边境会谈取得进展", "content": ""}
        ],
        "economy": [
            {"title": "India GDP growth forecast raised to 6.8%", "content": ""},
            {"title": "Rupee weakens against dollar", "content": ""}
        ],
        "culture": [
            {"title": "Holi festival drives consumer spending", "content": ""}
        ],
        "military": []
    }
    
    sample_market_data = {
        "usd_inr": 83.2,
        "usd_inr_change": -0.5
    }
    
    # 运行分析
    result = analyzer.run_full_analysis(sample_news, sample_market_data)
    
    # 输出结果
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"分析报告已保存到：{args.output}")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
