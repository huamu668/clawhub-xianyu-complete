#!/usr/bin/env python3
"""
闲鱼数据分析模块 - 追踪曝光、点击、转化数据
"""
import argparse
import json
import csv
import time
from pathlib import Path
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright


class XianyuMetrics:
    """闲鱼数据追踪器"""

    def __init__(self, account_config):
        self.config = account_config
        self.browser = None
        self.page = None
        self.data_dir = Path.home() / ".xianyu" / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def login(self):
        """登录闲鱼"""
        cookie_file = Path(self.config.get('cookie_file', '~/.xianyu/cookies/default.json')).expanduser()

        with sync_playwright() as p:
            self.browser = p.chromium.launch(headless=False)
            context = self.browser.new_context()

            if cookie_file.exists():
                cookies = json.loads(cookie_file.read_text())
                context.add_cookies(cookies)

            self.page = context.new_page()
            self.page.goto("https://www.xianyu.com")

            try:
                self.page.wait_for_selector("[data-testid='user-avatar']", timeout=5000)
            except:
                print("需要手动登录...")
                input("登录完成后按回车继续...")

    def collect_daily_data(self):
        """收集今日数据"""
        print("收集数据...")

        data = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "timestamp": datetime.now().isoformat(),
            "summary": {},
            "items": []
        }

        try:
            # 进入我的页面
            self.page.click("text=我的")
            time.sleep(2)

            # 获取总体数据
            data["summary"] = self._get_summary()

            # 获取商品列表数据
            self.page.click("text=我发布的")
            time.sleep(3)

            items = self.page.query_selector_all(".item-card")
            for item in items:
                item_data = self._parse_item(item)
                if item_data:
                    data["items"].append(item_data)

        except Exception as e:
            print(f"数据收集失败: {e}")

        return data

    def _get_summary(self):
        """获取总体数据"""
        summary = {
            "total_items": 0,
            "active_items": 0,
            "exposure_today": 0,
            "clicks_today": 0,
            "inquiries_today": 0,
            "orders_today": 0,
            "revenue_today": 0
        }

        try:
            # 尝试获取各统计数据
            selectors = {
                "total_items": ".total-items .number",
                "exposure_today": ".exposure-today .number",
                "clicks_today": ".clicks-today .number"
            }

            for key, selector in selectors.items():
                try:
                    element = self.page.query_selector(selector)
                    if element:
                        summary[key] = int(element.inner_text().replace(",", ""))
                except:
                    pass

        except:
            pass

        return summary

    def _parse_item(self, item_element):
        """解析单个商品数据"""
        try:
            return {
                "item_id": item_element.get_attribute("data-item-id") or "",
                "title": item_element.query_selector(".item-title").inner_text() if item_element.query_selector(".item-title") else "",
                "price": item_element.query_selector(".item-price").inner_text() if item_element.query_selector(".item-price") else "0",
                "exposure": item_element.query_selector(".exposure-count").inner_text() if item_element.query_selector(".exposure-count") else "0",
                "clicks": item_element.query_selector(".click-count").inner_text() if item_element.query_selector(".click-count") else "0",
                "wants": item_element.query_selector(".want-count").inner_text() if item_element.query_selector(".want-count") else "0"
            }
        except:
            return None

    def generate_report(self, data):
        """生成数据报告"""
        report = {
            "report_date": data["date"],
            "summary": data["summary"],
            "top_performing": [],
            "recommendations": []
        }

        # 找出表现最好的商品
        if data["items"]:
            sorted_items = sorted(data["items"],
                                  key=lambda x: int(x.get("exposure", "0").replace(",", "")) if x.get("exposure", "0").replace(",", "").isdigit() else 0,
                                  reverse=True)
            report["top_performing"] = sorted_items[:5]

        # 生成建议
        report["recommendations"] = self._generate_recommendations(data)

        return report

    def _generate_recommendations(self, data):
        """生成运营建议"""
        recommendations = []

        summary = data.get("summary", {})

        # 基于曝光量
        exposure = summary.get("exposure_today", 0)
        if exposure < 1000:
            recommendations.append("曝光量较低，建议增加擦亮频率或优化标题关键词")
        elif exposure > 5000:
            recommendations.append("曝光量良好，继续保持当前运营策略")

        # 基于点击率
        clicks = summary.get("clicks_today", 0)
        if clicks > 0 and exposure > 0:
            ctr = clicks / exposure * 100
            if ctr < 2:
                recommendations.append("点击率偏低，建议优化主图和标题")
            elif ctr > 5:
                recommendations.append("点击率优秀，商品吸引力强")

        # 基于商品数量
        total = summary.get("total_items", 0)
        if total < 10:
            recommendations.append("商品数量较少，建议多发布商品增加曝光机会")
        elif total > 50:
            recommendations.append("商品数量充足，注意定期清理滞销商品")

        # 通用建议
        recommendations.append("建议每天上午9-10点擦亮商品，可获得更高曝光")

        return recommendations

    def save_data(self, data, filename=None):
        """保存数据"""
        if not filename:
            filename = f"metrics_{data['date']}.json"

        filepath = self.data_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"数据已保存: {filepath}")
        return filepath

    def export_csv(self, data, filename=None):
        """导出CSV"""
        if not filename:
            filename = f"metrics_{data['date']}.csv"

        filepath = self.data_dir / filename

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            if data.get("items"):
                writer = csv.DictWriter(f, fieldnames=data["items"][0].keys())
                writer.writeheader()
                writer.writerows(data["items"])

        print(f"CSV已导出: {filepath}")
        return filepath

    def compare_competitors(self, keyword):
        """竞品分析"""
        print(f"搜索竞品: {keyword}")

        try:
            # 搜索商品
            self.page.fill("input[type='search']", keyword)
            self.page.click("button[type='submit']")
            time.sleep(3)

            # 获取竞品数据
            items = self.page.query_selector_all(".search-item")
            competitors = []

            for item in items[:10]:
                try:
                    comp = {
                        "title": item.query_selector(".item-title").inner_text() if item.query_selector(".item-title") else "",
                        "price": item.query_selector(".price").inner_text() if item.query_selector(".price") else "0",
                        "location": item.query_selector(".location").inner_text() if item.query_selector(".location") else "",
                        "seller": item.query_selector(".seller-name").inner_text() if item.query_selector(".seller-name") else ""
                    }
                    competitors.append(comp)
                except:
                    pass

            # 分析价格区间
            prices = [int(c["price"].replace("¥", "").replace(",", ""))
                      for c in competitors if c["price"].replace("¥", "").replace(",", "").isdigit()]

            if prices:
                avg_price = sum(prices) / len(prices)
                min_price = min(prices)
                max_price = max(prices)

                return {
                    "keyword": keyword,
                    "competitors": competitors,
                    "price_analysis": {
                        "average": round(avg_price, 2),
                        "min": min_price,
                        "max": max_price,
                        "count": len(prices)
                    }
                }

        except Exception as e:
            print(f"竞品分析失败: {e}")

        return None

    def close(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()


def main():
    parser = argparse.ArgumentParser(description='闲鱼数据分析工具')
    parser.add_argument('--account', required=True, help='账号配置名')
    parser.add_argument('--report', choices=['daily', 'weekly', 'monthly'], help='报告类型')
    parser.add_argument('--item', help='分析单个商品ID')
    parser.add_argument('--competitor', help='竞品关键词')
    parser.add_argument('--export', action='store_true', help='导出数据')
    parser.add_argument('--format', choices=['json', 'csv'], default='json', help='导出格式')
    parser.add_argument('--monitor', action='store_true', help='持续监控')
    parser.add_argument('--interval', type=int, default=3600, help='监控间隔(秒)')

    args = parser.parse_args()

    # 加载账号配置
    config_file = Path.home() / ".xianyu" / "accounts" / f"{args.account}.json"
    with open(config_file, 'r', encoding='utf-8') as f:
        account_config = json.load(f)

    metrics = XianyuMetrics(account_config)

    try:
        metrics.login()

        if args.competitor:
            # 竞品分析
            result = metrics.compare_competitors(args.competitor)
            if result:
                print("\n" + "=" * 50)
                print("竞品分析报告")
                print("=" * 50)
                print(f"关键词: {result['keyword']}")
                print(f"平均价格: ¥{result['price_analysis']['average']}")
                print(f"价格区间: ¥{result['price_analysis']['min']} - ¥{result['price_analysis']['max']}")
                print(f"\n竞品列表:")
                for i, c in enumerate(result['competitors'][:5], 1):
                    print(f"  {i}. {c['title'][:30]}... - {c['price']}")

        elif args.monitor:
            # 持续监控
            print(f"开始监控，间隔 {args.interval} 秒...")
            while True:
                data = metrics.collect_daily_data()
                metrics.save_data(data)
                time.sleep(args.interval)

        else:
            # 生成报告
            data = metrics.collect_daily_data()
            report = metrics.generate_report(data)

            print("\n" + "=" * 50)
            print("闲鱼运营数据报告")
            print("=" * 50)
            print(f"\n报告日期: {report['report_date']}")
            print(f"\n【数据概览】")
            for key, value in report['summary'].items():
                print(f"  {key}: {value}")

            if report['top_performing']:
                print(f"\n【热门商品】")
                for i, item in enumerate(report['top_performing'][:3], 1):
                    print(f"  {i}. {item.get('title', '未知')[:20]}...")
                    print(f"     曝光: {item.get('exposure', 0)} | 点击: {item.get('clicks', 0)}")

            print(f"\n【运营建议】")
            for rec in report['recommendations']:
                print(f"  • {rec}")

            # 保存数据
            if args.export:
                if args.format == 'json':
                    metrics.save_data(data)
                else:
                    metrics.export_csv(data)

    finally:
        metrics.close()


if __name__ == "__main__":
    main()
