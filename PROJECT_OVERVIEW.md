# 🎯 专家级硬盘管理工具集 - 项目总览

## 📦 项目结构

```
disk-management-tools/
├── README.md                    # 完整使用文档（11KB）
├── QUICKSTART.md                # 3分钟快速开始指南
├── PROJECT_OVERVIEW.md          # 本文件 - 项目总览
│
├── run.sh                       # 🎮 交互式启动脚本（推荐）
│
├── disk_analyzer.py             # 🔍 核心工具1：硬盘深度分析
├── smart_cleaner.py             # 🧹 核心工具2：智能清理
├── library_analyzer.py          # 📚 核心工具3：Library专项分析
├── generate_html_report.py      # 📊 可视化报告生成器
│
├── cleanup_script.sh            # 🤖 自动生成的系统清理脚本
│
└── 报告文件（运行后生成）
    ├── disk_report_*.json       # 硬盘分析报告（JSON）
    ├── disk_report_*.html       # 硬盘分析报告（HTML可视化）
    ├── library_report_*.json    # Library分析报告
    └── cleanup_report_*.json    # 清理操作日志
```

---

## 🛠️ 核心工具详解

### 1️⃣ disk_analyzer.py - 硬盘深度分析工具

**核心功能：**
```python
class DiskAnalyzer:
    - 递归扫描目录（可配置深度）
    - 文件类型统计（按扩展名）
    - 大文件检测（>100MB）
    - 旧文件识别（>1年未修改 + >10MB）
    - 重复文件检测（基于大小+哈希）
    - 目录大小排序
```

**技术亮点：**
- ✅ 智能跳过系统目录（.git, node_modules, Cache等）
- ✅ 快速哈希算法（只读取文件头尾）
- ✅ 权限错误自动跳过
- ✅ 生成 JSON 详细报告

**使用场景：**
- 不知道硬盘空间去哪了
- 需要找出占用空间的"大户"
- 定期硬盘健康检查

**输出示例：**
```
📊 总结
  large_files_count: 245
  large_files_size: 85.32 GB
  duplicate_sets: 18
  duplicate_waste: 3.21 GB
  potential_savings: 28.45 GB

📁 文件类型统计 (Top 15)
  1. .mp4          -   156 个文件, 总计    42.15 GB
  2. .pdf          -  1247 个文件, 总计    15.82 GB
  3. .zip          -    89 个文件, 总计     8.94 GB
  ...
```

---

### 2️⃣ smart_cleaner.py - 智能清理工具

**核心功能：**
```python
class SmartCleaner:
    - 智能文件分类（基于扩展名+关键词）
    - 安全移动（自动处理文件名冲突）
    - 缓存清理（多种应用缓存）
    - 重复文件删除（保留最新）
    - 操作日志记录
    - Dry-run 模式（默认）
```

**智能分类规则：**

| 分类 | 规则 | 目标目录 |
|------|------|---------|
| 课程资料 | 关键词：讲、课程、教程、完结 | `~/06个人资料盘/归档/学习资料/课程/` |
| 电子书 | .pdf/.epub/.mobi + book- | `~/06个人资料盘/归档/学习资料/电子书/` |
| 文档 | .docx/.xlsx/.pptx | `~/06个人资料盘/归档/文档资料/` |
| 安装包 | .dmg/.pkg/.app | `~/06个人资料盘/归档/软件安装包/` |
| 媒体 | .mp4/.mov/.mp3 | `~/06个人资料盘/归档/媒体文件/` |
| 压缩包 | .zip/.rar/.7z | `~/06个人资料盘/归档/压缩包/` |
| 旧文件 | >90天未修改 | `~/06个人资料盘/归档/旧文件/YYYY-MM/` |

**技术亮点：**
- ✅ 默认 Dry-run（安全第一）
- ✅ 文件名冲突自动重命名（file_1.txt, file_2.txt）
- ✅ 完整的操作日志（JSON格式）
- ✅ 可撤销（所有操作都是移动，不是删除）

**安全机制：**
```python
if not self.dry_run:
    response = input("确认继续? (yes/no): ")
    if response.lower() != 'yes':
        print("已取消")
        return
```

**使用场景：**
- Downloads 文件夹一团乱
- 需要批量归档旧文件
- 清理系统缓存释放空间

---

### 3️⃣ library_analyzer.py - Library 专项分析

**核心功能：**
```python
class LibraryAnalyzer:
    - Containers 分析（应用容器）
    - Caches 详细统计
    - Logs 大小检测
    - Application Support 分析
    - iOS 备份检测
    - Docker 数据检查
    - 自动生成清理命令
```

**分析项目：**

| 目录 | 说明 | 可否清理 |
|------|------|---------|
| `~/Library/Caches/` | 应用缓存 | ✅ 完全安全 |
| `~/Library/Logs/` | 日志文件 | ✅ 完全安全 |
| `~/Library/Containers/` | 应用容器 | ⚠️ 谨慎清理 |
| `~/Library/Application Support/` | 应用数据 | ⚠️ 查看具体应用 |
| `~/Library/.../MobileSync/Backup/` | iOS备份 | ⚠️ 确认后可删 |

**输出示例：**
```
📦 分析 Containers...
  发现 45 个大型容器 (>100MB):
    1.    15.32 GB - com.docker.docker
    2.     8.47 GB - com.microsoft.VSCode
    ...

🗂️  分析 Caches...
  总缓存大小: 8.73 GB
  可清理的缓存 (>10MB):
    1.     2.15 GB - Google/Chrome
    2.     1.82 GB - com.apple.Safari
    ...

💡 推荐清理命令:
  清理缓存: rm -rf ~/Library/Caches/*
  清理日志: rm -rf ~/Library/Logs/*
  清理 VSCode 缓存
  清理 Chrome 缓存
```

**使用场景：**
- Library 目录占用过大（>100GB）
- 不知道 Library 里都是什么
- 需要深度清理系统文件

---

### 4️⃣ generate_html_report.py - 可视化报告

**功能：**
- 将 JSON 报告转换为交互式 HTML
- 响应式设计（支持移动端）
- 进度条可视化
- 颜色编码（危险/警告/成功）

**特色：**
- 🎨 渐变色设计（现代化UI）
- 📊 动画进度条
- 🎯 一键查看所有分析结果
- 📱 响应式布局

**使用：**
```bash
python3 generate_html_report.py disk_report_20260123_123456.json
open disk_report_20260123_123456.html
```

---

### 5️⃣ run.sh - 交互式启动脚本

**功能：**
- 📋 图形化菜单界面
- 🎨 彩色输出
- ✅ 安全确认机制
- 📊 快速查看报告

**菜单结构：**
```
╔════════════════════════════════════════════╗
║         专家级硬盘管理工具集 v1.0           ║
╚════════════════════════════════════════════╝

[分析工具]
  1) 硬盘深度分析
  2) Library 目录专项分析

[清理工具]
  3-8) 各种清理选项（模拟/实际）

[系统清理]
  9-10) 系统级清理

[工具]
  11-13) 查看报告、修复错误、使用说明
```

**适用人群：**
- 新手用户（图形化界面）
- 不记得命令参数的用户
- 需要快速操作的场景

---

## 📊 工作流程

### 标准工作流（推荐）

```mermaid
graph TD
    A[启动 run.sh] --> B[选项1: 硬盘深度分析]
    B --> C[选项2: Library 分析]
    C --> D[查看报告 JSON/HTML]
    D --> E{需要清理?}
    E -->|是| F[选项7: 全面清理 模拟]
    F --> G{确认操作?}
    G -->|是| H[选项8: 全面清理 实际执行]
    G -->|否| I[手动调整]
    E -->|否| J[定期复查]
```

### 命令行工作流（专家）

```bash
# 1. 分析阶段
python3 disk_analyzer.py          # 5-10 分钟
python3 library_analyzer.py       # 2-5 分钟

# 2. 可视化（可选）
python3 generate_html_report.py disk_report_*.json
open disk_report_*.html

# 3. 清理阶段（先模拟）
python3 smart_cleaner.py --all    # 查看将要做什么

# 4. 实际执行
python3 smart_cleaner.py --all --execute
bash cleanup_script.sh
```

---

## 🎯 适用场景

### 场景 1：硬盘空间不足
```bash
python3 disk_analyzer.py
# 查看报告，找出占用大户
python3 smart_cleaner.py --all --execute
```

### 场景 2：Downloads 文件夹杂乱
```bash
python3 smart_cleaner.py --downloads --execute
# 自动分类到 ~/06个人资料盘/归档/
```

### 场景 3：定期维护
```bash
# 每月运行一次
python3 disk_analyzer.py
python3 library_analyzer.py
bash cleanup_script.sh
```

### 场景 4：迁移前整理
```bash
# 全面分析 + 清理 + 归档
python3 disk_analyzer.py
python3 smart_cleaner.py --all --execute
# 删除重复文件
python3 smart_cleaner.py --duplicates disk_report_*.json --execute
```

---

## 🔒 安全机制

### 1. Dry-run 默认模式
```python
class SmartCleaner:
    def __init__(self, dry_run=True):  # 默认为 True
        self.dry_run = dry_run
```

### 2. 二次确认
```bash
⚠️  警告：将实际移动文件！
确认继续？(yes/no):
```

### 3. 完整日志
```json
{
  "timestamp": "2026-01-23T23:10:00",
  "action": "move",
  "source": "/Users/mac/Downloads/file.pdf",
  "target": "/Users/mac/06个人资料盘/归档/电子书/file.pdf",
  "size": 2457600,
  "reason": "分类: books"
}
```

### 4. 智能跳过
- 跳过系统目录
- 跳过符号链接
- 跳过权限不足的文件
- 自动处理文件名冲突

### 5. 操作可撤销
- 所有操作都是**移动**（不是删除）
- 文件都在归档目录中
- 可以手动恢复

---

## 📈 性能优化

### 1. 快速哈希算法
```python
# 只读取文件头尾 8KB，而不是整个文件
hasher.update(f.read(8192))  # 头部
f.seek(-8192, 2)
hasher.update(f.read(8192))  # 尾部
```

### 2. 智能跳过
```python
skip_dirs = {'.git', 'node_modules', '__pycache__', '.venv'}
```

### 3. 深度限制
```python
analyzer.analyze_directory(target, max_depth=4)
```

### 4. 并发处理（未来计划）
```python
# TODO: 使用多线程加速文件扫描
from concurrent.futures import ThreadPoolExecutor
```

---

## 🔧 自定义配置

### 修改扫描目录
编辑 `disk_analyzer.py:main()`：
```python
target_dirs = [
    "/Users/mac/Downloads",
    "/Users/mac/Documents",
    "/your/custom/path"  # 添加自定义路径
]
```

### 修改分类规则
编辑 `smart_cleaner.py:clean_downloads()`：
```python
categories = {
    "your_category": {
        "extensions": [".ext"],
        "keywords": ["keyword"],
        "target": Path("/your/target/path")
    }
}
```

### 修改大文件阈值
编辑 `disk_analyzer.py:analyze_directory()`：
```python
# 默认 100MB
if size > 100 * 1024 * 1024:
    # 改为 500MB
if size > 500 * 1024 * 1024:
```

---

## 📊 预期效果（基于你的硬盘）

| 项目 | 当前占用 | 可释放 | 方法 |
|------|---------|--------|------|
| Downloads | 25GB | ~20GB | smart_cleaner.py --downloads |
| Library/Caches | 710MB | ~500MB | 清理缓存 |
| Library/Logs | 518MB | ~400MB | 清理日志 |
| 重复文件 | ? | ~2-5GB | 根据分析报告 |
| 旧文件 | ? | ~5-10GB | 归档>1年文件 |
| 系统缓存 | ? | ~2-5GB | cleanup_script.sh |
| **总计** | - | **30-40GB** | 全套工具 |

---

## 🎓 最佳实践

### 1. 定期运行（推荐频率）
```bash
# 每周：Downloads 整理
python3 smart_cleaner.py --downloads --execute

# 每月：全面分析
python3 disk_analyzer.py

# 每季度：深度清理
python3 smart_cleaner.py --all --execute
bash cleanup_script.sh
```

### 2. 保留历史报告
```bash
# 创建报告归档目录
mkdir -p ~/06个人资料盘/系统报告/硬盘分析/

# 移动旧报告
mv disk_report_*.json ~/06个人资料盘/系统报告/硬盘分析/
```

### 3. 自动化（高级）
```bash
# 添加到 crontab
crontab -e

# 每周日凌晨 2 点
0 2 * * 0 cd ~/Projects/disk-management-tools && python3 disk_analyzer.py
```

### 4. 组合使用
```bash
# 分析 -> 可视化 -> 清理 -> 再次分析
python3 disk_analyzer.py
python3 generate_html_report.py disk_report_*.json
python3 smart_cleaner.py --all --execute
python3 disk_analyzer.py  # 对比前后差异
```

---

## 🐛 故障排除

### 问题 1：conda 错误
```
Error: Library not loaded: libarchive.19.dylib
```
**解决：**
```bash
conda install -c conda-forge libarchive
# 或者忽略（不影响使用）
```

### 问题 2：Permission Denied
```bash
chmod +x ~/Projects/disk-management-tools/*.py
chmod +x ~/Projects/disk-management-tools/*.sh
```

### 问题 3：找不到 Python
```bash
# 使用完整路径
/usr/bin/python3 disk_analyzer.py
```

### 问题 4：磁盘空间不足以保存报告
```bash
# 修改报告保存路径
# 编辑各个 .py 文件，搜索 "report_file"
```

---

## 📚 扩展资源

### 相关文档
- [README.md](README.md) - 完整文档
- [QUICKSTART.md](QUICKSTART.md) - 快速开始

### 推荐阅读
- macOS 存储优化官方指南
- Python pathlib 文档
- bash 脚本编写最佳实践

### 未来计划
- [ ] 多线程加速扫描
- [ ] 更多文件分类规则
- [ ] Web UI 界面
- [ ] 实时监控模式
- [ ] 云存储集成（iCloud、OneDrive）

---

## 📞 获取帮助

1. 查看 README.md 详细文档
2. 查看 QUICKSTART.md 快速开始
3. 运行 `./run.sh` 选择"查看使用说明"
4. 检查生成的日志文件

---

**制作：** Claude Code 专家级工具集
**版本：** 1.0
**日期：** 2026-01-23
**许可：** MIT License

🎉 **享受清爽的硬盘空间！**
