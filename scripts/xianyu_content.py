#!/usr/bin/env python3
"""
闲鱼内容创作模块 - 生成高点击率商品文案
"""
import argparse
import json
import csv
import random
from datetime import datetime
from pathlib import Path


class XianyuContentGenerator:
    """闲鱼商品文案生成器"""

    # 高转化标题模板
    TITLE_TEMPLATES = {
        "手机": [
            "【{condition}】{brand} {model} {spec} 原装正品 支持验机",
            "个人自用 {brand} {model} {condition} {spec} 电池{battery}%",
            "急出！{brand} {model} {condition} {spec} 全套配件",
            "【国行正品】{brand} {model} {spec} {condition} 无拆修",
        ],
        "平板": [
            "【{condition}】{brand} {model} {spec} 学习办公神器",
            "闲置 {brand} {model} {condition} {spec} 仅拆封",
            "{brand} {model} {spec} {condition} 送保护壳+膜",
        ],
        "电脑": [
            "【{condition}】{brand} {model} {spec} 办公游戏两不误",
            "{brand} {model} {spec} {condition} 原装无拆修",
            "急转！{brand} {model} {spec} {condition} 可小刀",
        ],
        "数码": [
            "【{condition}】{brand} {model} {spec} 正品保证",
            "{brand} {model} {spec} {condition} 功能完好",
            "闲置转让 {brand} {model} {condition} {spec}",
        ],
        "default": [
            "【{condition}】{brand} {model} {spec} 正品保证",
            "{brand} {model} {condition} {spec} 闲置转让",
            "急出 {brand} {model} {condition} {spec}",
        ]
    }

    # 文案模板
    CONTENT_TEMPLATES = {
        "phone": """📱 机型：{brand} {model} {spec}
✅ 成色：{condition}
🔋 电池：健康度{battery}%
📦 配件：{accessories}
💡 出手原因：{reason}
📍 地点：{location}，支持面交/快递

✨ 商品详情：
{details}

⚠️ 交易须知：
1. 如实描述，所见即所得
2. 支持验机，不满意可退
3. 爽快包邮，当天发货
4. 不议价，非诚勿扰

🎁 赠品：{gifts}""",
        "default": """📦 商品：{brand} {model} {spec}
✅ 成色：{condition}
💡 出手原因：{reason}
📍 地点：{location}

✨ 商品详情：
{details}

⚠️ 交易须知：
1. 如实描述，所见即所得
2. 爽快包邮，当天发货
3. 不议价，非诚勿扰"""
    }

    # 热搜标签
    POPULAR_TAGS = {
        "手机": ["手机", "二手手机", "国行", "原装", "无拆修", "支持验机"],
        "iPhone": ["iPhone", "苹果手机", "国行", "原装", "无拆修", "Apple"],
        "iPad": ["iPad", "苹果平板", "学习", "办公", "原装"],
        "电脑": ["笔记本", "电脑", "办公", "游戏", "原装"],
    }

    def __init__(self):
        self.output_dir = Path.home() / ".xianyu" / "generated"
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_title(self, category, brand, model, condition, spec="", battery=""):
        """生成标题"""
        templates = self.TITLE_TEMPLATES.get(category, self.TITLE_TEMPLATES["default"])
        template = random.choice(templates)

        title = template.format(
            brand=brand,
            model=model,
            condition=condition,
            spec=spec,
            battery=battery
        )

        # 确保标题不超过30字（闲鱼限制）
        if len(title) > 30:
            title = title[:27] + "..."

        return title

    def generate_content(self, product_info):
        """生成商品文案"""
        category = product_info.get("category", "default")
        template_key = "phone" if category in ["手机", "phone"] else "default"
        template = self.CONTENT_TEMPLATES[template_key]

        content = template.format(
            brand=product_info.get("brand", ""),
            model=product_info.get("model", ""),
            spec=product_info.get("spec", ""),
            condition=product_info.get("condition", "95新"),
            battery=product_info.get("battery", "95"),
            accessories=product_info.get("accessories", "全套原装配件"),
            reason=product_info.get("reason", "换机升级"),
            location=product_info.get("location", "北京"),
            details=product_info.get("details", "功能完好，无暗病，正常使用痕迹"),
            gifts=product_info.get("gifts", "手机壳+钢化膜")
        )

        return content

    def generate_tags(self, category, brand, model):
        """生成标签"""
        tags = []

        # 根据品牌添加标签
        if "iPhone" in model or brand == "Apple":
            tags.extend(self.POPULAR_TAGS["iPhone"])
        elif "iPad" in model:
            tags.extend(self.POPULAR_TAGS["iPad"])
        elif category in self.POPULAR_TAGS:
            tags.extend(self.POPULAR_TAGS[category])

        # 添加品牌标签
        tags.append(brand)
        tags.append(model.split()[0])  # 型号简称

        # 去重并限制数量
        tags = list(set(tags))[:10]

        return tags

    def suggest_price(self, original_price, condition, category):
        """智能定价建议"""
        price_ratio = {
            "99新": 0.85,
            "95新": 0.75,
            "9成新": 0.65,
            "8成新": 0.55,
            "default": 0.60
        }

        ratio = price_ratio.get(condition, price_ratio["default"])
        suggested_price = int(original_price * ratio)

        # 市场区间
        market_low = int(suggested_price * 0.95)
        market_high = int(suggested_price * 1.05)

        return {
            "suggested_price": suggested_price,
            "market_low": market_low,
            "market_high": market_high,
            "competitiveness": "high" if ratio >= 0.7 else "medium"
        }

    def generate(self, product_info):
        """生成完整商品信息"""
        result = {
            "title": self.generate_title(
                product_info.get("category", "default"),
                product_info.get("brand", ""),
                product_info.get("model", ""),
                product_info.get("condition", "95新"),
                product_info.get("spec", ""),
                product_info.get("battery", "")
            ),
            "content": self.generate_content(product_info),
            "tags": self.generate_tags(
                product_info.get("category", ""),
                product_info.get("brand", ""),
                product_info.get("model", "")
            ),
            "price_suggestion": self.suggest_price(
                product_info.get("original_price", 0),
                product_info.get("condition", "95新"),
                product_info.get("category", "")
            ),
            "generated_at": datetime.now().isoformat()
        }

        return result

    def batch_generate(self, input_file, output_file=None):
        """批量生成"""
        results = []

        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                result = self.generate(row)
                results.append(result)

        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)

        return results


def main():
    parser = argparse.ArgumentParser(description='闲鱼内容创作工具')
    parser.add_argument('--category', help='商品类别')
    parser.add_argument('--brand', help='品牌')
    parser.add_argument('--model', help='型号')
    parser.add_argument('--condition', default='95新', help='成色')
    parser.add_argument('--price', type=int, help='价格')
    parser.add_argument('--original_price', type=int, help='原价')
    parser.add_argument('--features', help='商品特点')
    parser.add_argument('--reason', default='换机升级', help='出手原因')
    parser.add_argument('--input', help='批量输入CSV文件')
    parser.add_argument('--output', help='输出文件')

    args = parser.parse_args()

    generator = XianyuContentGenerator()

    if args.input:
        # 批量模式
        results = generator.batch_generate(args.input, args.output)
        print(f"已生成 {len(results)} 个商品文案")
        if args.output:
            print(f"保存至: {args.output}")
    else:
        # 单商品模式
        product_info = {
            "category": args.category or "手机",
            "brand": args.brand or "Apple",
            "model": args.model or "iPhone 15 Pro",
            "condition": args.condition,
            "original_price": args.original_price or 8999,
            "price": args.price or 6500,
            "reason": args.reason,
            "details": args.features or "功能完好，无暗病",
            "battery": "98",
            "spec": "256G",
            "location": "北京"
        }

        result = generator.generate(product_info)

        print("=" * 50)
        print("生成的商品信息：")
        print("=" * 50)
        print(f"\n【标题】\n{result['title']}")
        print(f"\n【文案】\n{result['content']}")
        print(f"\n【标签】\n{', '.join(result['tags'])}")
        print(f"\n【定价建议】")
        print(f"  建议售价: ¥{result['price_suggestion']['suggested_price']}")
        print(f"  市场区间: ¥{result['price_suggestion']['market_low']} - ¥{result['price_suggestion']['market_high']}")

        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            print(f"\n已保存至: {args.output}")


if __name__ == "__main__":
    main()
