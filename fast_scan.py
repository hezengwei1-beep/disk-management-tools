#!/usr/bin/env python3
"""快速磁盘扫描 - 跳过哈希计算，加速分析"""

import os, sys, json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class FastDiskAnalyzer:
    def __init__(self):
        self.file_types = defaultdict(lambda: {"count": 0, "size": 0})
        self.large_files = []
        self.old_files = []
        self.directory_sizes = {}
        self.scanned = 0

    def get_size_human(self, size_bytes):
        for unit in ["B", "KB", "MB", "GB", "TB"]:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def analyze_directory(self, path, max_depth=4, current_depth=0):
        if current_depth > max_depth:
            return 0
        total_size = 0
        skip_dirs = {".Trash", ".cache", "node_modules", ".git", "Cache", "Caches",
                     "__pycache__", ".venv", "venv", ".npm", ".yarn"}
        try:
            for item in Path(path).iterdir():
                try:
                    if item.is_symlink():
                        continue
                    if item.name in skip_dirs:
                        continue
                    if item.is_file():
                        stat = item.stat()
                        size = stat.st_size
                        total_size += size
                        self.scanned += 1

                        ext = item.suffix.lower() or "no_extension"
                        self.file_types[ext]["count"] += 1
                        self.file_types[ext]["size"] += size

                        if size > 100 * 1024 * 1024:
                            self.large_files.append({
                                "path": str(item),
                                "size": size,
                                "size_human": self.get_size_human(size),
                                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d")
                            })

                        age_days = (datetime.now().timestamp() - stat.st_mtime) / 86400
                        if age_days > 365 and size > 10 * 1024 * 1024:
                            self.old_files.append({
                                "path": str(item),
                                "size": size,
                                "size_human": self.get_size_human(size),
                                "age_days": int(age_days),
                                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d")
                            })

                        if self.scanned % 5000 == 0:
                            print(f"  已扫描 {self.scanned} 个文件...", flush=True)

                    elif item.is_dir():
                        dir_size = self.analyze_directory(item, max_depth, current_depth + 1)
                        total_size += dir_size
                        if current_depth <= 2:
                            self.directory_sizes[str(item)] = dir_size

                except (PermissionError, OSError):
                    continue
        except (PermissionError, OSError):
            pass
        return total_size

    def generate_report(self):
        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "summary": {},
            "file_types": {},
            "large_files": sorted(self.large_files, key=lambda x: x["size"], reverse=True)[:50],
            "old_files": sorted(self.old_files, key=lambda x: x["size"], reverse=True)[:50],
            "duplicates": [],
            "top_directories": []
        }

        for ext, data in sorted(self.file_types.items(), key=lambda x: x[1]["size"], reverse=True)[:30]:
            report["file_types"][ext] = {
                "count": data["count"],
                "total_size": self.get_size_human(data["size"]),
                "total_size_bytes": data["size"]
            }

        sorted_dirs = sorted(self.directory_sizes.items(), key=lambda x: x[1], reverse=True)[:30]
        report["top_directories"] = [
            {"path": p, "size": self.get_size_human(s), "size_bytes": s}
            for p, s in sorted_dirs
        ]

        total_large = sum(f["size"] for f in self.large_files)
        total_old = sum(f["size"] for f in self.old_files)
        report["summary"] = {
            "total_files_scanned": self.scanned,
            "large_files_count": len(self.large_files),
            "large_files_size": self.get_size_human(total_large),
            "old_files_count": len(self.old_files),
            "old_files_size": self.get_size_human(total_old),
            "file_type_count": len(self.file_types),
            "duplicate_sets": 0,
            "duplicate_waste": "0 B",
            "potential_savings": self.get_size_human(total_old)
        }
        return report


if __name__ == "__main__":
    analyzer = FastDiskAnalyzer()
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

    print("🚀 快速硬盘扫描开始...", flush=True)
    for target in target_dirs:
        if os.path.exists(target):
            print(f"📂 扫描: {target}", flush=True)
            analyzer.analyze_directory(target, max_depth=4)
            print(f"   ✅ 完成 ({analyzer.scanned} 文件)", flush=True)

    print("\n生成报告...", flush=True)
    report = analyzer.generate_report()

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = str(Path(__file__).parent / f"disk_report_{ts}.json")
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"✅ JSON 报告已保存: {report_file}", flush=True)

    # Print summary
    s = report["summary"]
    print(f"\n{'='*60}")
    print(f"📊 扫描总结")
    print(f"{'='*60}")
    print(f"  总文件数: {s['total_files_scanned']}")
    print(f"  文件类型: {s['file_type_count']} 种")
    print(f"  大文件(>100MB): {s['large_files_count']} 个, {s['large_files_size']}")
    print(f"  旧文件(>1年>10MB): {s['old_files_count']} 个, {s['old_files_size']}")

    print(f"\n📁 Top 10 文件类型:")
    for i, (ext, data) in enumerate(list(report["file_types"].items())[:10], 1):
        print(f"  {i:2d}. {ext:15s} {data['count']:6d} 个, {data['total_size']:>12s}")

    print(f"\n💾 Top 10 大文件:")
    for i, f in enumerate(report["large_files"][:10], 1):
        print(f"  {i:2d}. {f['size_human']:>10s} - {f['path']}")

    print(f"\n📦 Top 10 大目录:")
    for i, d in enumerate(report["top_directories"][:10], 1):
        print(f"  {i:2d}. {d['size']:>10s} - {d['path']}")

    print(f"\n报告文件: {report_file}", flush=True)
