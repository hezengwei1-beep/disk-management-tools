#!/usr/bin/env python3
"""
专家级硬盘分析工具
功能：深度扫描、智能分析、可视化报告、重复文件检测
"""

import os
import sys
import json
import hashlib
from pathlib import Path
from collections import defaultdict
from datetime import datetime
import subprocess


class DiskAnalyzer:
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = os.path.expanduser("~")
        self.base_path = Path(base_path)
        self.file_types = defaultdict(lambda: {"count": 0, "size": 0, "files": []})
        self.large_files = []
        self.old_files = []
        self.duplicate_candidates = defaultdict(list)
        self.directory_sizes = {}

    def get_size_human(self, size_bytes):
        """转换字节为人类可读格式"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def get_file_hash(self, file_path, sample_size=8192):
        """获取文件哈希（用于重复文件检测）

        Uses SHA-256 for collision resistance.
        For files under 1MB: reads the FULL file to avoid false positive duplicates.
        For files >= 1MB: reads first 8KB + middle 8KB + last 8KB for performance.
        The file size is also mixed into the hash to further reduce false positives.
        """
        try:
            file_size = os.path.getsize(file_path)
            hasher = hashlib.sha256()

            # Mix file size into hash to reduce false positives
            hasher.update(file_size.to_bytes(8, byteorder='big'))

            with open(file_path, 'rb') as f:
                if file_size < 1024 * 1024:  # < 1MB: read full file
                    while True:
                        data = f.read(sample_size)
                        if not data:
                            break
                        hasher.update(data)
                else:  # >= 1MB: read first 8KB + middle 8KB + last 8KB
                    # First 8KB
                    hasher.update(f.read(sample_size))
                    # Middle 8KB
                    mid_point = file_size // 2
                    f.seek(mid_point)
                    hasher.update(f.read(sample_size))
                    # Last 8KB
                    f.seek(-sample_size, 2)
                    hasher.update(f.read(sample_size))

            return hasher.hexdigest()
        except Exception:
            return None

    def analyze_directory(self, path, max_depth=5, current_depth=0):
        """递归分析目录"""
        if current_depth > max_depth:
            return 0

        total_size = 0
        path_obj = Path(path)

        # 跳过系统和隐藏目录
        skip_dirs = {'.Trash', '.cache', 'node_modules', '.git',
                     'Cache', 'Caches', '__pycache__', '.venv', 'venv'}

        try:
            for item in path_obj.iterdir():
                try:
                    # 跳过符号链接
                    if item.is_symlink():
                        continue

                    # 跳过特定目录
                    if item.name in skip_dirs:
                        continue

                    if item.is_file():
                        size = item.stat().st_size
                        total_size += size

                        # 记录文件类型统计
                        ext = item.suffix.lower() or "no_extension"
                        self.file_types[ext]["count"] += 1
                        self.file_types[ext]["size"] += size

                        # 记录大文件 (>100MB)
                        if size > 100 * 1024 * 1024:
                            self.large_files.append({
                                "path": str(item),
                                "size": size,
                                "size_human": self.get_size_human(size),
                                "modified": datetime.fromtimestamp(item.stat().st_mtime).strftime('%Y-%m-%d')
                            })

                        # 记录旧文件（>1年未修改）
                        age_days = (datetime.now().timestamp() - item.stat().st_mtime) / 86400
                        if age_days > 365 and size > 10 * 1024 * 1024:  # >10MB
                            self.old_files.append({
                                "path": str(item),
                                "size": size,
                                "size_human": self.get_size_human(size),
                                "age_days": int(age_days),
                                "modified": datetime.fromtimestamp(item.stat().st_mtime).strftime('%Y-%m-%d')
                            })

                        # 检测潜在重复文件（>1MB）
                        if size > 1024 * 1024:
                            file_hash = self.get_file_hash(item)
                            if file_hash:
                                self.duplicate_candidates[f"{size}_{file_hash}"].append(str(item))

                    elif item.is_dir():
                        dir_size = self.analyze_directory(item, max_depth, current_depth + 1)
                        total_size += dir_size
                        self.directory_sizes[str(item)] = dir_size

                except PermissionError:
                    continue
                except Exception as e:
                    continue

        except PermissionError:
            pass
        except Exception as e:
            pass

        return total_size

    def generate_report(self):
        """生成分析报告"""
        report = {
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "summary": {},
            "file_types": {},
            "large_files": sorted(self.large_files, key=lambda x: x["size"], reverse=True)[:50],
            "old_files": sorted(self.old_files, key=lambda x: x["size"], reverse=True)[:50],
            "duplicates": [],
            "top_directories": []
        }

        # 文件类型统计
        for ext, data in sorted(self.file_types.items(), key=lambda x: x[1]["size"], reverse=True)[:30]:
            report["file_types"][ext] = {
                "count": data["count"],
                "total_size": self.get_size_human(data["size"]),
                "total_size_bytes": data["size"]
            }

        # 重复文件
        for files in self.duplicate_candidates.values():
            if len(files) > 1:
                total_duplicate_size = os.path.getsize(files[0]) * (len(files) - 1)
                report["duplicates"].append({
                    "files": files,
                    "count": len(files),
                    "size_each": self.get_size_human(os.path.getsize(files[0])),
                    "total_waste": self.get_size_human(total_duplicate_size)
                })

        # 排序重复文件
        report["duplicates"] = sorted(
            report["duplicates"],
            key=lambda x: os.path.getsize(x["files"][0]) * (x["count"] - 1),
            reverse=True
        )[:20]

        # 最大目录
        sorted_dirs = sorted(self.directory_sizes.items(), key=lambda x: x[1], reverse=True)[:30]
        report["top_directories"] = [
            {"path": path, "size": self.get_size_human(size), "size_bytes": size}
            for path, size in sorted_dirs
        ]

        # 总结
        total_large = sum(f["size"] for f in self.large_files)
        total_old = sum(f["size"] for f in self.old_files)
        total_duplicate = sum(
            os.path.getsize(d["files"][0]) * (d["count"] - 1)
            for d in report["duplicates"]
        )

        report["summary"] = {
            "large_files_count": len(self.large_files),
            "large_files_size": self.get_size_human(total_large),
            "old_files_count": len(self.old_files),
            "old_files_size": self.get_size_human(total_old),
            "duplicate_sets": len(report["duplicates"]),
            "duplicate_waste": self.get_size_human(total_duplicate),
            "potential_savings": self.get_size_human(total_old + total_duplicate)
        }

        return report

    def print_report(self, report):
        """打印格式化报告"""
        print("\n" + "="*80)
        print("🔍 硬盘深度分析报告")
        print("="*80)
        print(f"分析时间: {report['timestamp']}")
        print(f"基准路径: {self.base_path}")

        print("\n📊 总结")
        print("-" * 80)
        for key, value in report["summary"].items():
            print(f"  {key}: {value}")

        print("\n📁 文件类型统计 (Top 15)")
        print("-" * 80)
        for i, (ext, data) in enumerate(list(report["file_types"].items())[:15], 1):
            print(f"  {i:2d}. {ext:20s} - {data['count']:6d} 个文件, 总计 {data['total_size']:>12s}")

        print("\n💾 大文件列表 (>100MB, Top 20)")
        print("-" * 80)
        for i, file in enumerate(report["large_files"][:20], 1):
            print(f"  {i:2d}. {file['size_human']:>10s} - {file['path']}")

        print("\n📦 最大目录 (Top 15)")
        print("-" * 80)
        for i, dir_info in enumerate(report["top_directories"][:15], 1):
            print(f"  {i:2d}. {dir_info['size']:>10s} - {dir_info['path']}")

        print("\n🔄 重复文件 (Top 10)")
        print("-" * 80)
        for i, dup in enumerate(report["duplicates"][:10], 1):
            print(f"  {i:2d}. {dup['count']} 个副本, 每个 {dup['size_each']}, 浪费 {dup['total_waste']}")
            for f in dup["files"][:3]:
                print(f"      - {f}")
            if len(dup["files"]) > 3:
                print(f"      ... 还有 {len(dup['files'])-3} 个文件")

        print("\n⏰ 旧文件 (>1年未修改, >10MB, Top 15)")
        print("-" * 80)
        for i, file in enumerate(report["old_files"][:15], 1):
            print(f"  {i:2d}. {file['size_human']:>10s} - {file['age_days']:4d}天 - {file['path']}")

        print("\n" + "="*80)


def main():
    print("🚀 启动专家级硬盘分析工具...")
    print("⚠️  这可能需要几分钟时间，请耐心等待...")

    # 指定要分析的目录
    home = os.path.expanduser("~")
    target_dirs = [
        os.path.join(home, "Downloads"),
        os.path.join(home, "Documents"),
        os.path.join(home, "Desktop"),
        os.path.join(home, "Movies"),
        os.path.join(home, "Pictures"),
        os.path.join(home, "Music"),
        os.path.join(home, "06个人资料盘")
    ]

    analyzer = DiskAnalyzer()

    print("\n开始扫描目录...")
    for target in target_dirs:
        if os.path.exists(target):
            print(f"  📂 扫描: {target}")
            try:
                analyzer.analyze_directory(target, max_depth=4)
            except Exception as e:
                print(f"  ⚠️  跳过 {target}: {e}")

    print("\n生成报告...")
    report = analyzer.generate_report()

    # 保存 JSON 报告
    report_file = Path(__file__).parent / f"disk_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"✅ 详细报告已保存: {report_file}")

    # 打印报告
    analyzer.print_report(report)

    return report_file


if __name__ == "__main__":
    main()
