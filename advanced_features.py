#!/usr/bin/env python3
"""
高级功能模块
- 定时任务设置
- 自动备份
- 趋势分析
- 智能建议
"""

import json
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
import os


class AdvancedFeatures:
    def __init__(self, tools_dir=None):
        if tools_dir is None:
            tools_dir = Path(__file__).parent
        self.tools_dir = Path(tools_dir)
        self.history_dir = self.tools_dir / "history"
        self.history_dir.mkdir(exist_ok=True)

    def setup_cron_jobs(self):
        """设置定时任务"""
        print("📅 设置定时任务...")
        print()

        cron_jobs = {
            "weekly_download_cleanup": {
                "schedule": "0 2 * * 0",  # 每周日凌晨2点
                "command": f"cd {self.tools_dir} && python3 smart_cleaner.py --downloads --execute",
                "description": "每周清理 Downloads"
            },
            "monthly_analysis": {
                "schedule": "0 3 1 * *",  # 每月1号凌晨3点
                "command": f"cd {self.tools_dir} && python3 disk_analyzer.py",
                "description": "每月硬盘分析"
            },
            "quarterly_deep_clean": {
                "schedule": "0 4 1 */3 *",  # 每季度1号凌晨4点
                "command": f"cd {self.tools_dir} && python3 smart_cleaner.py --all --execute",
                "description": "每季度深度清理"
            }
        }

        print("建议的定时任务：")
        print()
        for name, job in cron_jobs.items():
            print(f"  {job['description']}:")
            print(f"    时间: {job['schedule']}")
            print(f"    命令: {job['command']}")
            print()

        # 生成 crontab 文件
        crontab_content = "# 硬盘管理工具定时任务\n"
        crontab_content += "# 由 advanced_features.py 自动生成\n\n"

        for name, job in cron_jobs.items():
            crontab_content += f"# {job['description']}\n"
            crontab_content += f"{job['schedule']} {job['command']}\n\n"

        crontab_file = self.tools_dir / "suggested_crontab.txt"
        with open(crontab_file, 'w') as f:
            f.write(crontab_content)

        print(f"✅ 已生成 crontab 配置: {crontab_file}")
        print()
        print("安装方法：")
        print(f"  1. 查看当前 crontab: crontab -l")
        print(f"  2. 编辑 crontab: crontab -e")
        print(f"  3. 将 {crontab_file} 的内容添加到 crontab")
        print()

        return crontab_file

    def analyze_trends(self):
        """分析历史数据趋势"""
        print("📈 分析历史趋势...")
        print()

        # 查找所有历史报告
        reports = list(self.tools_dir.glob("disk_report_*.json"))

        if len(reports) < 2:
            print("需要至少2份报告才能分析趋势")
            print(f"当前报告数量: {len(reports)}")
            return None

        # 按时间排序
        reports.sort(key=lambda p: p.stat().st_mtime)

        print(f"找到 {len(reports)} 份历史报告")
        print()

        # 读取最新和最旧的报告
        oldest_report = self._load_report(reports[0])
        latest_report = self._load_report(reports[-1])

        if not oldest_report or not latest_report:
            print("无法读取报告文件")
            return None

        # 计算趋势
        trends = {
            "timestamp": datetime.now().isoformat(),
            "period": {
                "start": oldest_report.get("timestamp", "unknown"),
                "end": latest_report.get("timestamp", "unknown")
            },
            "reports_analyzed": len(reports),
            "changes": {}
        }

        # 比较大文件数量
        if "summary" in oldest_report and "summary" in latest_report:
            old_summary = oldest_report["summary"]
            new_summary = latest_report["summary"]

            for key in old_summary.keys():
                if key in new_summary:
                    trends["changes"][key] = {
                        "old": old_summary[key],
                        "new": new_summary[key]
                    }

        # 打印趋势分析
        print("趋势分析结果:")
        print("-" * 80)
        print(f"分析期间: {trends['period']['start']} 至 {trends['period']['end']}")
        print(f"报告数量: {trends['reports_analyzed']}")
        print()

        if trends["changes"]:
            print("变化情况:")
            for key, change in trends["changes"].items():
                print(f"  {key}:")
                print(f"    之前: {change['old']}")
                print(f"    现在: {change['new']}")
            print()

        # 保存趋势报告
        trend_file = self.tools_dir / f"trend_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(trend_file, 'w', encoding='utf-8') as f:
            json.dump(trends, f, ensure_ascii=False, indent=2)

        print(f"✅ 趋势报告已保存: {trend_file}")
        return trends

    def _load_report(self, report_path):
        """加载报告文件"""
        try:
            with open(report_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"无法加载 {report_path}: {e}")
            return None

    def smart_recommendations(self):
        """基于分析生成智能建议"""
        print("🤖 生成智能建议...")
        print()

        # 查找最新报告
        reports = list(self.tools_dir.glob("disk_report_*.json"))
        if not reports:
            print("未找到分析报告，请先运行 disk_analyzer.py")
            return

        latest_report_path = max(reports, key=lambda p: p.stat().st_mtime)
        report = self._load_report(latest_report_path)

        if not report:
            return

        recommendations = []

        # 分析大文件
        if "large_files" in report and len(report["large_files"]) > 0:
            total_large_size = sum(
                self._parse_size(f.get("size_human", "0 B"))
                for f in report["large_files"]
            )
            if total_large_size > 50 * 1024 * 1024 * 1024:  # >50GB
                recommendations.append({
                    "priority": "high",
                    "category": "large_files",
                    "message": f"发现 {len(report['large_files'])} 个大文件，总计 {self._format_size(total_large_size)}",
                    "action": "检查是否需要这些大文件，考虑移至外部存储"
                })

        # 分析重复文件
        if "duplicates" in report and len(report["duplicates"]) > 0:
            total_waste = sum(
                self._parse_size(d.get("total_waste", "0 B"))
                for d in report["duplicates"]
            )
            if total_waste > 1024 * 1024 * 1024:  # >1GB
                recommendations.append({
                    "priority": "high",
                    "category": "duplicates",
                    "message": f"发现 {len(report['duplicates'])} 组重复文件，浪费 {self._format_size(total_waste)}",
                    "action": "运行: python3 smart_cleaner.py --duplicates disk_report_*.json --execute"
                })

        # 分析旧文件
        if "old_files" in report and len(report["old_files"]) > 10:
            recommendations.append({
                "priority": "medium",
                "category": "old_files",
                "message": f"发现 {len(report['old_files'])} 个旧文件（>1年未修改）",
                "action": "检查这些文件是否还需要，考虑归档或删除"
            })

        # 分析文件类型
        if "file_types" in report:
            for ext, info in list(report["file_types"].items())[:5]:
                size_bytes = info.get("total_size_bytes", 0)
                if size_bytes > 10 * 1024 * 1024 * 1024:  # >10GB
                    recommendations.append({
                        "priority": "medium",
                        "category": "file_types",
                        "message": f"{ext} 文件占用 {info['total_size']} ({info['count']} 个文件)",
                        "action": f"检查是否可以压缩或删除部分 {ext} 文件"
                    })

        # 打印建议
        if recommendations:
            print("智能建议：")
            print("=" * 80)

            # 按优先级分组
            high_priority = [r for r in recommendations if r["priority"] == "high"]
            medium_priority = [r for r in recommendations if r["priority"] == "medium"]

            if high_priority:
                print("\n🔴 高优先级:")
                for i, rec in enumerate(high_priority, 1):
                    print(f"\n  {i}. {rec['message']}")
                    print(f"     建议: {rec['action']}")

            if medium_priority:
                print("\n🟡 中优先级:")
                for i, rec in enumerate(medium_priority, 1):
                    print(f"\n  {i}. {rec['message']}")
                    print(f"     建议: {rec['action']}")

            print("\n" + "=" * 80)

            # 保存建议
            rec_file = self.tools_dir / f"recommendations_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(rec_file, 'w', encoding='utf-8') as f:
                json.dump(recommendations, f, ensure_ascii=False, indent=2)

            print(f"\n✅ 建议已保存: {rec_file}")

        else:
            print("✨ 当前状态良好，暂无特别建议！")

        return recommendations

    def _parse_size(self, size_str):
        """解析大小字符串为字节"""
        try:
            parts = size_str.split()
            if len(parts) != 2:
                return 0

            value = float(parts[0])
            unit = parts[1].upper()

            units = {
                'B': 1,
                'KB': 1024,
                'MB': 1024 ** 2,
                'GB': 1024 ** 3,
                'TB': 1024 ** 4
            }

            return int(value * units.get(unit, 1))
        except Exception:
            return 0

    def _format_size(self, size_bytes):
        """格式化字节为人类可读"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def create_backup_strategy(self):
        """创建备份策略"""
        print("💾 创建备份策略...")
        print()

        backup_plan = """
# 硬盘数据备份策略

## 三层备份原则（3-2-1 法则）

### 第一层：本地备份
- **工具**: Time Machine（macOS 自带）
- **频率**: 每小时自动
- **位置**: 外置硬盘
- **设置**: 系统偏好设置 > Time Machine

### 第二层：云端备份
- **工具**: iCloud / OneDrive / Google Drive
- **频率**: 实时同步
- **内容**: 重要文档、照片
- **当前使用**: Nutstore Files (392MB)

### 第三层：离线备份
- **工具**: 手动拷贝 / rsync
- **频率**: 每季度
- **位置**: 另一个外置硬盘（异地存放）

## 推荐备份配置

### 1. 关键数据（每日备份）
```bash
# 使用 rsync 备份关键目录
rsync -av --delete \\
  ~/Documents \\
  ~/Projects \\
  ~/06个人资料盘 \\
  /Volumes/Backup/
```

### 2. 系统配置（每周备份）
```bash
# 备份系统配置
rsync -av \\
  ~/.ssh \\
  ~/.zshrc \\
  ~/.gitconfig \\
  ~/Library/Application\\ Support/Code/User \\
  /Volumes/Backup/configs/
```

### 3. 创建备份脚本
位置: ~/Projects/disk-management-tools/backup.sh

## 恢复策略

### 文件误删恢复
1. 检查 Time Machine
2. 检查云端同步
3. 检查离线备份

### 系统崩溃恢复
1. 重装 macOS
2. 从 Time Machine 恢复
3. 手动恢复关键配置

## 定期检查清单

- [ ] 每月：验证 Time Machine 备份正常
- [ ] 每月：检查云端存储空间
- [ ] 每季度：测试恢复一个文件
- [ ] 每年：更新备份硬盘

## 重要提醒

⚠️  备份不是设置一次就完事，需要定期检查！
⚠️  至少保持 3 份拷贝，2 种媒介，1 份异地存放
⚠️  定期测试恢复流程，确保备份可用
"""

        strategy_file = self.tools_dir / "BACKUP_STRATEGY.md"
        with open(strategy_file, 'w', encoding='utf-8') as f:
            f.write(backup_plan)

        print(f"✅ 备份策略已创建: {strategy_file}")
        print()
        print("查看完整策略:")
        print(f"  cat {strategy_file}")
        print()

        return strategy_file

    def generate_maintenance_checklist(self):
        """生成维护清单"""
        print("📋 生成维护清单...")
        print()

        checklist = """
# 硬盘维护清单

## 每周任务（10分钟）

- [ ] 清理 Downloads 文件夹
  ```bash
  python3 ~/Projects/disk-management-tools/smart_cleaner.py --downloads --execute
  ```

- [ ] 清空废纸篓
  ```bash
  rm -rf ~/.Trash/*
  ```

- [ ] 检查可用空间
  ```bash
  df -h
  ```

## 每月任务（30分钟）

- [ ] 运行硬盘分析
  ```bash
  cd ~/Projects/disk-management-tools
  python3 disk_analyzer.py
  ```

- [ ] 查看分析报告
  ```bash
  python3 generate_html_report.py disk_report_*.json
  open disk_report_*.html
  ```

- [ ] 清理系统缓存
  ```bash
  python3 smart_cleaner.py --caches --execute
  ```

- [ ] 检查 Library 目录
  ```bash
  python3 library_analyzer.py
  ```

## 每季度任务（1-2小时）

- [ ] 深度清理
  ```bash
  python3 smart_cleaner.py --all --execute
  bash cleanup_script.sh
  ```

- [ ] 删除重复文件
  ```bash
  python3 smart_cleaner.py --duplicates disk_report_*.json --execute
  ```

- [ ] 归档旧文件
  - 检查 >1 年未修改的文件
  - 移至归档目录或删除

- [ ] 更新备份
  - 验证 Time Machine 正常
  - 更新离线备份

- [ ] 清理应用缓存
  - Xcode: `rm -rf ~/Library/Developer/Xcode/DerivedData/*`
  - Docker: `docker image prune` and `docker container prune` (targeted cleanup)
  - Homebrew: `brew cleanup -s`

## 每年任务（半天）

- [ ] 全面审计
  - 审查所有大文件
  - 清理不需要的应用
  - 整理文件结构

- [ ] 性能优化
  - 检查启动项
  - 清理 Login Items
  - 优化存储设置

- [ ] 备份验证
  - 测试恢复流程
  - 更新备份硬盘

## 维护记录

| 日期 | 任务 | 释放空间 | 备注 |
|------|------|---------|------|
| 2026-01-23 | 初始设置 | - | 创建工具集 |
|  |  |  |  |
|  |  |  |  |

## 快速命令参考

```bash
# 进入工具目录
cd ~/Projects/disk-management-tools

# 查看菜单
./run.sh

# 快速分析
python3 disk_analyzer.py

# 查看建议
python3 advanced_features.py --recommendations
```

## 注意事项

⚠️  清理前先备份重要数据
⚠️  使用 --execute 前先用模拟模式测试
⚠️  定期检查工具更新
"""

        checklist_file = self.tools_dir / "MAINTENANCE_CHECKLIST.md"
        with open(checklist_file, 'w', encoding='utf-8') as f:
            f.write(checklist)

        print(f"✅ 维护清单已创建: {checklist_file}")
        print()
        print("使用方法:")
        print(f"  1. 查看清单: cat {checklist_file}")
        print(f"  2. 打印或保存到日历")
        print(f"  3. 定期按清单执行维护")
        print()

        return checklist_file


def main():
    import argparse

    parser = argparse.ArgumentParser(description='高级功能管理')
    parser.add_argument('--setup-cron', action='store_true', help='设置定时任务')
    parser.add_argument('--analyze-trends', action='store_true', help='分析历史趋势')
    parser.add_argument('--recommendations', action='store_true', help='生成智能建议')
    parser.add_argument('--backup-strategy', action='store_true', help='创建备份策略')
    parser.add_argument('--maintenance-checklist', action='store_true', help='生成维护清单')
    parser.add_argument('--all', action='store_true', help='执行所有功能')

    args = parser.parse_args()

    features = AdvancedFeatures()

    if args.all or args.setup_cron:
        features.setup_cron_jobs()
        print()

    if args.all or args.analyze_trends:
        features.analyze_trends()
        print()

    if args.all or args.recommendations:
        features.smart_recommendations()
        print()

    if args.all or args.backup_strategy:
        features.create_backup_strategy()
        print()

    if args.all or args.maintenance_checklist:
        features.generate_maintenance_checklist()
        print()

    if not any(vars(args).values()):
        print("使用 --help 查看可用选项")
        print("\n快速开始:")
        print("  python3 advanced_features.py --all")


if __name__ == "__main__":
    main()
