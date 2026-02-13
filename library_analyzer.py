#!/usr/bin/env python3
"""
Library 目录专项分析工具
深度分析 ~/Library 目录，找出可安全清理的内容
"""

import os
import json
from pathlib import Path
from datetime import datetime
import subprocess


class LibraryAnalyzer:
    def __init__(self):
        self.library_path = Path.home() / "Library"
        self.safe_to_clean = []
        self.analyze_carefully = []
        self.do_not_touch = []

    def get_size_human(self, size_bytes):
        """转换字节为人类可读格式"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0

    def get_directory_size(self, path):
        """计算目录大小"""
        total = 0
        try:
            for entry in os.scandir(path):
                if entry.is_file(follow_symlinks=False):
                    total += entry.stat().st_size
                elif entry.is_dir(follow_symlinks=False):
                    total += self.get_directory_size(entry.path)
        except PermissionError:
            pass
        return total

    def analyze_containers(self):
        """分析 Containers 目录"""
        print("\n📦 分析 Containers...")
        containers = self.library_path / "Containers"

        if not containers.exists():
            return

        container_info = []
        for container in containers.iterdir():
            try:
                size = self.get_directory_size(container)
                if size > 1024 * 1024 * 100:  # >100MB
                    container_info.append({
                        "path": str(container),
                        "name": container.name,
                        "size": size,
                        "size_human": self.get_size_human(size)
                    })
            except Exception:
                continue

        container_info.sort(key=lambda x: x["size"], reverse=True)

        print(f"  发现 {len(container_info)} 个大型容器 (>100MB):")
        for i, c in enumerate(container_info[:20], 1):
            print(f"    {i:2d}. {c['size_human']:>10s} - {c['name']}")

        return container_info

    def analyze_caches(self):
        """分析缓存目录"""
        print("\n🗂️  分析 Caches...")
        caches = self.library_path / "Caches"

        if not caches.exists():
            return

        cache_info = []
        total_cache_size = 0

        for cache in caches.iterdir():
            try:
                if cache.is_dir():
                    size = self.get_directory_size(cache)
                    total_cache_size += size

                    if size > 1024 * 1024 * 10:  # >10MB
                        cache_info.append({
                            "path": str(cache),
                            "name": cache.name,
                            "size": size,
                            "size_human": self.get_size_human(size),
                            "safe_to_clean": True
                        })
            except Exception:
                continue

        cache_info.sort(key=lambda x: x["size"], reverse=True)

        print(f"  总缓存大小: {self.get_size_human(total_cache_size)}")
        print(f"  可清理的缓存 (>10MB):")
        for i, c in enumerate(cache_info[:20], 1):
            print(f"    {i:2d}. {c['size_human']:>10s} - {c['name']}")

        self.safe_to_clean.extend(cache_info)
        return cache_info

    def analyze_logs(self):
        """分析日志目录"""
        print("\n📝 分析 Logs...")
        logs = self.library_path / "Logs"

        if not logs.exists():
            return

        log_info = []
        total_log_size = 0

        for log_dir in logs.iterdir():
            try:
                if log_dir.is_dir():
                    size = self.get_directory_size(log_dir)
                    total_log_size += size

                    if size > 1024 * 1024:  # >1MB
                        log_info.append({
                            "path": str(log_dir),
                            "name": log_dir.name,
                            "size": size,
                            "size_human": self.get_size_human(size),
                            "safe_to_clean": True
                        })
            except Exception:
                continue

        log_info.sort(key=lambda x: x["size"], reverse=True)

        print(f"  总日志大小: {self.get_size_human(total_log_size)}")
        print(f"  可清理的日志 (>1MB):")
        for i, l in enumerate(log_info[:15], 1):
            print(f"    {i:2d}. {l['size_human']:>10s} - {l['name']}")

        self.safe_to_clean.extend(log_info)
        return log_info

    def analyze_application_support(self):
        """分析 Application Support"""
        print("\n🔧 分析 Application Support...")
        app_support = self.library_path / "Application Support"

        if not app_support.exists():
            return

        # 已知可以清理的应用数据
        cleanable_apps = [
            "Code/CachedData",
            "Code/Cache",
            "Google/Chrome/Default/Cache",
            "Firefox/Profiles/*/cache2",
            "Slack/Cache",
            "Slack/Service Worker/CacheStorage",
            "Discord/Cache",
            "Spotify/PersistentCache"
        ]

        app_info = []

        for app_dir in app_support.iterdir():
            try:
                if app_dir.is_dir():
                    size = self.get_directory_size(app_dir)

                    if size > 1024 * 1024 * 100:  # >100MB
                        app_info.append({
                            "path": str(app_dir),
                            "name": app_dir.name,
                            "size": size,
                            "size_human": self.get_size_human(size)
                        })
            except Exception:
                continue

        app_info.sort(key=lambda x: x["size"], reverse=True)

        print(f"  大型应用数据 (>100MB):")
        for i, a in enumerate(app_info[:20], 1):
            print(f"    {i:2d}. {a['size_human']:>10s} - {a['name']}")

        return app_info

    def find_old_ios_backups(self):
        """查找旧的 iOS 备份"""
        print("\n📱 检查 iOS 设备备份...")

        backup_path = self.library_path / "Application Support" / "MobileSync" / "Backup"

        if not backup_path.exists():
            print("  未发现 iOS 备份")
            return

        backups = []
        for backup in backup_path.iterdir():
            try:
                size = self.get_directory_size(backup)
                mtime = backup.stat().st_mtime
                age_days = (datetime.now().timestamp() - mtime) / 86400

                backups.append({
                    "path": str(backup),
                    "size": size,
                    "size_human": self.get_size_human(size),
                    "age_days": int(age_days),
                    "modified": datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
                })
            except Exception:
                continue

        if backups:
            backups.sort(key=lambda x: x["size"], reverse=True)
            print(f"  发现 {len(backups)} 个 iOS 备份:")
            for i, b in enumerate(backups, 1):
                status = "⚠️ 旧备份" if b["age_days"] > 180 else "✓ 较新"
                print(f"    {i}. {b['size_human']:>10s} - {b['modified']} ({b['age_days']}天前) {status}")

            self.analyze_carefully.extend([b for b in backups if b["age_days"] > 180])

        return backups

    def check_docker_data(self):
        """检查 Docker 数据"""
        print("\n🐳 检查 Docker 数据...")

        docker_path = self.library_path / "Containers" / "com.docker.docker"

        if docker_path.exists():
            size = self.get_directory_size(docker_path)
            print(f"  Docker 数据大小: {self.get_size_human(size)}")

            if size > 10 * 1024 * 1024 * 1024:  # >10GB
                print("  ⚠️  Docker 数据较大，建议使用针对性清理命令:")
                print("       docker image prune       (清理悬空镜像)")
                print("       docker container prune   (清理已停止容器)")
                print("       docker builder prune     (清理构建缓存)")
                self.analyze_carefully.append({
                    "path": str(docker_path),
                    "size": size,
                    "size_human": self.get_size_human(size),
                    "recommendation": "使用 docker image prune / container prune / builder prune 针对性清理"
                })
        else:
            print("  未安装 Docker")

    def generate_cleanup_commands(self):
        """生成清理命令"""
        commands = []

        print("\n💡 推荐清理命令:")
        print("-" * 80)

        # 缓存清理
        if any(c.get("safe_to_clean") for c in self.safe_to_clean):
            commands.append("# 清理缓存（安全）")
            commands.append("rm -rf ~/Library/Caches/*")
            print("  清理缓存: rm -rf ~/Library/Caches/*")

        # 日志清理
        commands.append("\n# 清理日志（安全）")
        commands.append("rm -rf ~/Library/Logs/*")
        print("  清理日志: rm -rf ~/Library/Logs/*")

        # 应用特定清理
        commands.append("\n# VSCode 缓存")
        commands.append("rm -rf ~/Library/Application\\ Support/Code/CachedData/*")
        commands.append("rm -rf ~/Library/Application\\ Support/Code/Cache/*")
        print("  清理 VSCode 缓存")

        commands.append("\n# Chrome 缓存")
        commands.append("rm -rf ~/Library/Caches/Google/Chrome/*")
        print("  清理 Chrome 缓存")

        commands.append("\n# Xcode 派生数据（如果安装了 Xcode）")
        commands.append("rm -rf ~/Library/Developer/Xcode/DerivedData/*")
        print("  清理 Xcode 派生数据")

        print("-" * 80)

        return commands

    def generate_report(self):
        """生成完整报告"""
        report = {
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "safe_to_clean": self.safe_to_clean,
            "analyze_carefully": self.analyze_carefully,
            "total_safe_space": sum(item.get("size", 0) for item in self.safe_to_clean)
        }

        report_file = Path(__file__).parent / f"library_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        print(f"\n📄 详细报告已保存: {report_file}")
        print(f"可安全释放空间: {self.get_size_human(report['total_safe_space'])}")

        return report_file


def main():
    print("🔍 Library 目录深度分析")
    print("="*80)

    analyzer = LibraryAnalyzer()

    # 执行各项分析
    analyzer.analyze_caches()
    analyzer.analyze_logs()
    analyzer.analyze_containers()
    analyzer.analyze_application_support()
    analyzer.find_old_ios_backups()
    analyzer.check_docker_data()

    # 生成清理命令
    analyzer.generate_cleanup_commands()

    # 生成报告
    analyzer.generate_report()

    print("\n" + "="*80)


if __name__ == "__main__":
    main()
