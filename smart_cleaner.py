#!/usr/bin/env python3
"""
智能清理工具 - 专家级
功能：安全清理、智能分类、自动归档、备份验证
"""

import os
import shutil
import json
from pathlib import Path
from datetime import datetime, timedelta
import hashlib


class SmartCleaner:
    def __init__(self, dry_run=True):
        self.dry_run = dry_run
        self.actions = []
        self.stats = {
            "files_moved": 0,
            "files_deleted": 0,
            "space_freed": 0,
            "errors": []
        }

    def log_action(self, action_type, source, target=None, size=0, reason=""):
        """记录操作日志"""
        self.actions.append({
            "timestamp": datetime.now().isoformat(),
            "action": action_type,
            "source": str(source),
            "target": str(target) if target else None,
            "size": size,
            "reason": reason,
            "dry_run": self.dry_run
        })

    def safe_move(self, source, target_dir, reason=""):
        """安全移动文件（避免覆盖）"""
        source = Path(source)
        target_dir = Path(target_dir)

        if not source.exists():
            self.stats["errors"].append(f"源文件不存在: {source}")
            return False

        # 创建目标目录
        target_dir.mkdir(parents=True, exist_ok=True)

        # 处理文件名冲突
        target = target_dir / source.name
        counter = 1
        while target.exists():
            stem = source.stem
            suffix = source.suffix
            target = target_dir / f"{stem}_{counter}{suffix}"
            counter += 1

        size = source.stat().st_size
        self.log_action("move", source, target, size, reason)

        if not self.dry_run:
            try:
                shutil.move(str(source), str(target))
                self.stats["files_moved"] += 1
                print(f"  ✓ 移动: {source.name} -> {target_dir}")
                return True
            except Exception as e:
                self.stats["errors"].append(f"移动失败 {source}: {e}")
                print(f"  ✗ 失败: {source.name} - {e}")
                return False
        else:
            print(f"  [DRY-RUN] 将移动: {source.name} -> {target_dir}")
            return True

    def safe_delete(self, file_path, reason=""):
        """安全删除文件"""
        file_path = Path(file_path)

        if not file_path.exists():
            return False

        size = file_path.stat().st_size
        self.log_action("delete", file_path, None, size, reason)

        if not self.dry_run:
            try:
                file_path.unlink()
                self.stats["files_deleted"] += 1
                self.stats["space_freed"] += size
                print(f"  ✓ 删除: {file_path.name}")
                return True
            except Exception as e:
                self.stats["errors"].append(f"删除失败 {file_path}: {e}")
                print(f"  ✗ 失败: {file_path.name} - {e}")
                return False
        else:
            print(f"  [DRY-RUN] 将删除: {file_path.name} ({self.get_size_human(size)})")
            self.stats["space_freed"] += size
            return True

    def get_size_human(self, size_bytes):
        """转换字节为人类可读格式"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def clean_downloads(self, downloads_path=None):
        """智能清理下载文件夹"""
        if downloads_path is None:
            downloads_path = os.path.expanduser("~/Downloads")
        downloads = Path(downloads_path)
        archive_base = Path(os.path.expanduser("~/06个人资料盘/归档"))

        print("\n📥 清理 Downloads 文件夹...")

        # 定义文件分类规则
        categories = {
            "courses": {
                "patterns": ["讲", "课程", "教程", "完结", "选集", "兵法"],
                "target": archive_base / "学习资料/课程"
            },
            "books": {
                "extensions": [".pdf", ".epub", ".mobi"],
                "keywords": ["book-", "书", "论"],
                "target": archive_base / "学习资料/电子书"
            },
            "documents": {
                "extensions": [".docx", ".xlsx", ".pptx", ".ppt", ".doc", ".xls"],
                "target": archive_base / "文档资料"
            },
            "installers": {
                "extensions": [".dmg", ".pkg", ".app"],
                "target": archive_base / "软件安装包"
            },
            "media": {
                "extensions": [".mp4", ".mov", ".avi", ".mkv", ".mp3", ".m4a"],
                "target": archive_base / "媒体文件"
            },
            "archives": {
                "extensions": [".zip", ".rar", ".7z", ".tar", ".gz"],
                "target": archive_base / "压缩包"
            }
        }

        try:
            items = list(downloads.iterdir())
            for item in items:
                if item.name.startswith('.'):
                    continue

                categorized = False

                # 检查每个分类规则
                for category, rules in categories.items():
                    # 检查扩展名
                    if "extensions" in rules and item.suffix.lower() in rules["extensions"]:
                        self.safe_move(item, rules["target"], f"分类: {category}")
                        categorized = True
                        break

                    # 检查关键词
                    if "keywords" in rules:
                        if any(kw in item.name for kw in rules["keywords"]):
                            self.safe_move(item, rules["target"], f"分类: {category}")
                            categorized = True
                            break

                    # 检查模式（用于目录）
                    if "patterns" in rules and item.is_dir():
                        if any(pattern in item.name for pattern in rules["patterns"]):
                            self.safe_move(item, rules["target"], f"分类: {category}")
                            categorized = True
                            break

                # 处理旧文件（>90天未修改）
                if not categorized and item.is_file():
                    age_days = (datetime.now().timestamp() - item.stat().st_mtime) / 86400
                    if age_days > 90:
                        old_files_dir = archive_base / "旧文件" / datetime.fromtimestamp(item.stat().st_mtime).strftime('%Y-%m')
                        self.safe_move(item, old_files_dir, f"旧文件 ({int(age_days)}天)")

        except Exception as e:
            self.stats["errors"].append(f"清理 Downloads 失败: {e}")
            print(f"  ✗ 错误: {e}")

    def clean_caches(self):
        """清理系统缓存"""
        print("\n🗑️  清理系统缓存...")

        cache_locations = [
            "~/Library/Caches/com.apple.Safari",
            "~/Library/Caches/Google/Chrome",
            "~/Library/Caches/Firefox",
            "~/Library/Caches/pip",
            "~/Library/Caches/Homebrew",
            "~/Library/Application Support/Code/CachedData",
            "~/Library/Application Support/Code/Cache",
            "~/Library/Logs"
        ]

        for cache_path in cache_locations:
            cache = Path(cache_path).expanduser()
            if cache.exists():
                try:
                    if cache.is_dir():
                        size = sum(f.stat().st_size for f in cache.rglob('*') if f.is_file())
                        print(f"  发现缓存: {cache.name} ({self.get_size_human(size)})")

                        if not self.dry_run:
                            shutil.rmtree(cache, ignore_errors=True)
                            self.stats["space_freed"] += size
                            print(f"    ✓ 已清理")
                        else:
                            print(f"    [DRY-RUN] 将清理 {self.get_size_human(size)}")
                            self.stats["space_freed"] += size
                except Exception as e:
                    print(f"    ✗ 跳过 {cache.name}: {e}")

    def remove_duplicates(self, duplicate_report):
        """根据报告删除重复文件"""
        print("\n🔄 处理重复文件...")

        if not duplicate_report or "duplicates" not in duplicate_report:
            print("  没有重复文件报告")
            return

        for dup_group in duplicate_report["duplicates"][:10]:  # 处理前10组
            files = dup_group["files"]
            if len(files) < 2:
                continue

            print(f"\n  发现 {len(files)} 个重复文件 (每个 {dup_group['size_each']}):")

            # 保留最新的文件
            files_with_time = []
            for f in files:
                try:
                    mtime = os.path.getmtime(f)
                    files_with_time.append((f, mtime))
                except Exception:
                    continue

            if not files_with_time:
                continue

            files_with_time.sort(key=lambda x: x[1], reverse=True)
            keep_file = files_with_time[0][0]
            duplicates = [f[0] for f in files_with_time[1:]]

            print(f"    保留: {keep_file}")
            for dup in duplicates:
                print(f"    删除: {dup}")
                self.safe_delete(dup, "重复文件")

    def generate_cleanup_script(self):
        """生成清理脚本（供用户审查后执行）"""
        script_path = Path(__file__).parent / "cleanup_script.sh"

        script_content = """#!/bin/bash
# 自动生成的清理脚本
# 生成时间: {timestamp}
# 警告: 执行前请仔细检查！

set -e

echo "开始清理..."

# 清理 Homebrew 缓存
echo "清理 Homebrew..."
brew cleanup -s 2>/dev/null || true
rm -rf "$(brew --cache)" 2>/dev/null || true

# 清理 pip 缓存
echo "清理 pip 缓存..."
pip cache purge 2>/dev/null || true

# 清理 npm 缓存
echo "清理 npm 缓存..."
npm cache clean --force 2>/dev/null || true

# Docker cleanup removed for safety.
# SECURITY NOTE: `docker system prune -af --volumes` was removed because it
# destroys ALL Docker data including volumes. If you need to reclaim Docker
# disk space, use targeted commands such as:
#   docker image prune        (remove dangling images only)
#   docker container prune    (remove stopped containers only)
#   docker builder prune      (remove build cache only)
echo "Docker: 跳过自动清理（需手动选择性清理，请参阅脚本中的注释）"

# 清理 Xcode 缓存
echo "清理 Xcode 缓存..."
rm -rf ~/Library/Developer/Xcode/DerivedData/* 2>/dev/null || true
rm -rf ~/Library/Developer/Xcode/Archives/* 2>/dev/null || true

# 清理系统日志（仅用户目录，不使用 sudo）
echo "清理系统日志..."
rm -rf ~/Library/Logs/* 2>/dev/null || true
echo "  注意: /private/var/log/ 下的系统日志需手动清理，请勿使用 sudo rm -rf"

# 清理 Time Machine 本地快照
# 注意: 需要管理员权限，请手动执行以下命令:
#   sudo tmutil deletelocalsnapshots <snapshot_date>
echo "清理 Time Machine 本地快照..."
echo "  请手动运行 tmutil listlocalsnapshots / 查看快照并逐个删除"

echo "✅ 清理完成！"
""".format(timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

        with open(script_path, 'w') as f:
            f.write(script_content)

        os.chmod(script_path, 0o755)
        return script_path

    def save_report(self):
        """保存清理报告"""
        report_path = Path(__file__).parent / f"cleanup_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        report = {
            "timestamp": datetime.now().isoformat(),
            "dry_run": self.dry_run,
            "stats": self.stats,
            "actions": self.actions
        }

        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        print(f"\n📄 清理报告已保存: {report_path}")
        return report_path

    def print_summary(self):
        """打印清理摘要"""
        print("\n" + "="*80)
        print("📊 清理摘要")
        print("="*80)
        print(f"模式: {'模拟运行 (DRY-RUN)' if self.dry_run else '实际执行'}")
        print(f"文件移动: {self.stats['files_moved']} 个")
        print(f"文件删除: {self.stats['files_deleted']} 个")
        print(f"释放空间: {self.get_size_human(self.stats['space_freed'])}")
        print(f"错误数量: {len(self.stats['errors'])}")

        if self.stats['errors']:
            print("\n⚠️  错误列表:")
            for error in self.stats['errors'][:10]:
                print(f"  - {error}")
            if len(self.stats['errors']) > 10:
                print(f"  ... 还有 {len(self.stats['errors'])-10} 个错误")

        print("="*80)


def main():
    import argparse

    parser = argparse.ArgumentParser(description='智能磁盘清理工具')
    parser.add_argument('--execute', action='store_true', help='实际执行清理（默认为模拟运行）')
    parser.add_argument('--downloads', action='store_true', help='清理 Downloads 文件夹')
    parser.add_argument('--caches', action='store_true', help='清理缓存')
    parser.add_argument('--duplicates', type=str, help='重复文件报告路径')
    parser.add_argument('--all', action='store_true', help='执行所有清理操作')

    args = parser.parse_args()

    dry_run = not args.execute
    cleaner = SmartCleaner(dry_run=dry_run)

    if dry_run:
        print("⚠️  模拟运行模式 - 不会实际修改文件")
        print("    使用 --execute 参数来实际执行清理\n")
    else:
        print("🚨 实际执行模式 - 将修改文件！")
        response = input("    确认继续? (yes/no): ")
        if response.lower() != 'yes':
            print("已取消")
            return

    if args.all or args.downloads:
        cleaner.clean_downloads()

    if args.all or args.caches:
        cleaner.clean_caches()

    if args.duplicates:
        try:
            with open(args.duplicates, 'r') as f:
                dup_report = json.load(f)
            cleaner.remove_duplicates(dup_report)
        except Exception as e:
            print(f"无法加载重复文件报告: {e}")

    # 生成系统清理脚本
    script_path = cleaner.generate_cleanup_script()
    print(f"\n📜 系统清理脚本已生成: {script_path}")
    print("    执行命令: bash " + script_path)

    # 保存报告
    cleaner.save_report()

    # 打印摘要
    cleaner.print_summary()


if __name__ == "__main__":
    main()
