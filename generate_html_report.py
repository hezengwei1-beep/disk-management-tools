#!/usr/bin/env python3
"""
HTML 可视化报告生成器
将 JSON 报告转换为交互式 HTML 页面
"""

import json
import sys
from pathlib import Path
from datetime import datetime


def generate_html_report(json_file):
    """生成 HTML 报告"""

    # 读取 JSON 报告
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # HTML 模板
    html_template = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>硬盘分析报告 - {timestamp}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            line-height: 1.6;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}

        .header .subtitle {{
            opacity: 0.9;
            font-size: 1.1em;
        }}

        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 40px;
            background: #f8f9fa;
        }}

        .summary-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }}

        .summary-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        }}

        .summary-card h3 {{
            color: #667eea;
            margin-bottom: 10px;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}

        .summary-card .value {{
            font-size: 2em;
            font-weight: bold;
            color: #333;
        }}

        .section {{
            padding: 40px;
        }}

        .section-title {{
            font-size: 1.8em;
            margin-bottom: 20px;
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}

        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }}

        tr:hover {{
            background: #f8f9fa;
        }}

        .chart {{
            margin: 20px 0;
            padding: 20px;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        .progress-bar {{
            height: 30px;
            background: #e0e0e0;
            border-radius: 15px;
            overflow: hidden;
            margin: 10px 0;
        }}

        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            padding: 0 15px;
            color: white;
            font-weight: bold;
            transition: width 1s ease;
        }}

        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.85em;
            font-weight: 600;
        }}

        .badge-danger {{
            background: #ff4757;
            color: white;
        }}

        .badge-warning {{
            background: #ffa502;
            color: white;
        }}

        .badge-success {{
            background: #26de81;
            color: white;
        }}

        .file-path {{
            font-family: 'Monaco', 'Menlo', monospace;
            font-size: 0.9em;
            color: #666;
            word-break: break-all;
        }}

        .footer {{
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
            color: #666;
            font-size: 0.9em;
        }}

        @media (max-width: 768px) {{
            .summary {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 硬盘分析报告</h1>
            <p class="subtitle">生成时间：{timestamp}</p>
        </div>

        <div class="summary">
            {summary_cards}
        </div>

        {file_types_section}

        {large_files_section}

        {top_directories_section}

        {duplicates_section}

        {old_files_section}

        <div class="footer">
            <p>© 2026 专家级硬盘管理工具集 | Powered by Claude Code</p>
        </div>
    </div>

    <script>
        // 动画效果
        document.addEventListener('DOMContentLoaded', function() {{
            const progressBars = document.querySelectorAll('.progress-fill');
            progressBars.forEach(bar => {{
                const width = bar.style.width;
                bar.style.width = '0';
                setTimeout(() => {{
                    bar.style.width = width;
                }}, 100);
            }});
        }});
    </script>
</body>
</html>
"""

    # 生成摘要卡片
    summary_cards = ""
    if "summary" in data:
        for key, value in data["summary"].items():
            summary_cards += f"""
            <div class="summary-card">
                <h3>{key.replace('_', ' ').title()}</h3>
                <div class="value">{value}</div>
            </div>
            """

    # 文件类型统计
    file_types_section = ""
    if "file_types" in data and data["file_types"]:
        rows = ""
        max_size = max((ft["total_size_bytes"] for ft in data["file_types"].values()), default=1)

        for ext, info in list(data["file_types"].items())[:20]:
            percentage = (info["total_size_bytes"] / max_size) * 100 if max_size > 0 else 0
            rows += f"""
            <tr>
                <td><strong>{ext}</strong></td>
                <td>{info['count']:,}</td>
                <td>{info['total_size']}</td>
                <td>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {percentage}%">
                            {percentage:.1f}%
                        </div>
                    </div>
                </td>
            </tr>
            """

        file_types_section = f"""
        <div class="section">
            <h2 class="section-title">📁 文件类型统计</h2>
            <table>
                <thead>
                    <tr>
                        <th>扩展名</th>
                        <th>文件数</th>
                        <th>总大小</th>
                        <th>占比</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
        """

    # 大文件列表
    large_files_section = ""
    if "large_files" in data and data["large_files"]:
        rows = ""
        for i, file in enumerate(data["large_files"][:30], 1):
            badge_class = "badge-danger" if "GB" in file["size_human"] else "badge-warning"
            rows += f"""
            <tr>
                <td>{i}</td>
                <td><span class="badge {badge_class}">{file['size_human']}</span></td>
                <td class="file-path">{file['path']}</td>
                <td>{file.get('modified', 'N/A')}</td>
            </tr>
            """

        large_files_section = f"""
        <div class="section">
            <h2 class="section-title">💾 大文件列表 (&gt;100MB)</h2>
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>大小</th>
                        <th>路径</th>
                        <th>修改日期</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
        """

    # 最大目录
    top_directories_section = ""
    if "top_directories" in data and data["top_directories"]:
        rows = ""
        max_size = max((d["size_bytes"] for d in data["top_directories"]), default=1)

        for i, dir_info in enumerate(data["top_directories"][:20], 1):
            percentage = (dir_info["size_bytes"] / max_size) * 100 if max_size > 0 else 0
            rows += f"""
            <tr>
                <td>{i}</td>
                <td><span class="badge badge-warning">{dir_info['size']}</span></td>
                <td class="file-path">{dir_info['path']}</td>
                <td>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {percentage}%">
                            {percentage:.1f}%
                        </div>
                    </div>
                </td>
            </tr>
            """

        top_directories_section = f"""
        <div class="section">
            <h2 class="section-title">📦 最大目录</h2>
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>大小</th>
                        <th>路径</th>
                        <th>占比</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
        """

    # 重复文件
    duplicates_section = ""
    if "duplicates" in data and data["duplicates"]:
        rows = ""
        for i, dup in enumerate(data["duplicates"][:15], 1):
            files_list = "<br>".join([f"<span class='file-path'>{f}</span>" for f in dup["files"][:3]])
            if len(dup["files"]) > 3:
                files_list += f"<br><em>... 还有 {len(dup['files'])-3} 个文件</em>"

            rows += f"""
            <tr>
                <td>{i}</td>
                <td>{dup['count']}</td>
                <td><span class="badge badge-warning">{dup['size_each']}</span></td>
                <td><span class="badge badge-danger">{dup['total_waste']}</span></td>
                <td>{files_list}</td>
            </tr>
            """

        duplicates_section = f"""
        <div class="section">
            <h2 class="section-title">🔄 重复文件</h2>
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>副本数</th>
                        <th>单个大小</th>
                        <th>浪费空间</th>
                        <th>文件列表</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
        """

    # 旧文件
    old_files_section = ""
    if "old_files" in data and data["old_files"]:
        rows = ""
        for i, file in enumerate(data["old_files"][:20], 1):
            rows += f"""
            <tr>
                <td>{i}</td>
                <td><span class="badge badge-warning">{file['size_human']}</span></td>
                <td>{file.get('age_days', 'N/A')} 天</td>
                <td>{file.get('modified', 'N/A')}</td>
                <td class="file-path">{file['path']}</td>
            </tr>
            """

        old_files_section = f"""
        <div class="section">
            <h2 class="section-title">⏰ 旧文件 (&gt;1年未修改)</h2>
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>大小</th>
                        <th>年龄</th>
                        <th>最后修改</th>
                        <th>路径</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
        """

    # 填充模板
    html_content = html_template.format(
        timestamp=data.get("timestamp", datetime.now().strftime('%Y-%m-%d %H:%M:%S')),
        summary_cards=summary_cards,
        file_types_section=file_types_section,
        large_files_section=large_files_section,
        top_directories_section=top_directories_section,
        duplicates_section=duplicates_section,
        old_files_section=old_files_section
    )

    # 保存 HTML 文件
    json_path = Path(json_file)
    html_file = json_path.parent / f"{json_path.stem}.html"

    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    return html_file


def main():
    if len(sys.argv) < 2:
        print("用法: python3 generate_html_report.py <json_report_file>")
        print("\n示例:")
        print("  python3 generate_html_report.py disk_report_20260123_123456.json")

        # 尝试查找最新的报告文件
        reports_dir = Path(__file__).parent
        reports = list(reports_dir.glob("disk_report_*.json"))

        if reports:
            latest_report = max(reports, key=lambda p: p.stat().st_mtime)
            print(f"\n最新报告: {latest_report}")
            print(f"运行: python3 generate_html_report.py {latest_report}")

        sys.exit(1)

    json_file = sys.argv[1]

    if not Path(json_file).exists():
        print(f"错误: 文件不存在: {json_file}")
        sys.exit(1)

    print(f"正在生成 HTML 报告...")
    html_file = generate_html_report(json_file)
    print(f"✅ HTML 报告已生成: {html_file}")
    print(f"\n在浏览器中打开: open {html_file}")


if __name__ == "__main__":
    main()
