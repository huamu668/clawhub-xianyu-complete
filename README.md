# 闲鱼全能运营助手

一站式闲鱼店铺运营解决方案，整合内容创作、自动发布、日常维护、数据分析四大核心模块。

## 功能特性

- **内容创作** - AI生成高点击率标题、文案、标签
- **自动发布** - 批量上架、定时发布、多账号管理
- **日常维护** - 自动擦亮、回复消息、订单管理
- **数据分析** - 曝光量、点击率、转化率追踪

## 快速安装

```bash
# 安装技能
npx skills add yourusername/xianyu-complete

# 安装依赖
pip install -r requirements.txt
playwright install chromium
```

## 使用示例

```bash
# 生成商品文案
python scripts/xianyu_content.py --product "iPhone 15 Pro" --price 6500

# 批量发布
python scripts/xianyu_publish.py --batch products.csv --account account_1

# 自动擦亮
python scripts/xianyu_manage.py --action refresh --all

# 查看数据报告
python scripts/xianyu_metrics.py --report daily
```

## 完整文档

详见 [SKILL.md](./SKILL.md)

## 许可证

MIT License
