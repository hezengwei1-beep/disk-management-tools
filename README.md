# 专家级硬盘管理工具集

> 智能分析、安全清理、自动归档 - 一站式硬盘管理解决方案

## 📋 目录

- [工具概览](#工具概览)
- [快速开始](#快速开始)
- [详细使用](#详细使用)
- [安全说明](#安全说明)
- [高级技巧](#高级技巧)

## 🛠️ 工具概览

### 1. disk_analyzer.py - 硬盘深度分析工具
**功能：**
- 🔍 深度扫描指定目录
- 📊 文件类型统计分析
- 💾 大文件检测 (>100MB)
- ⏰ 旧文件识别 (>1年未修改)
- 🔄 重复文件检测
- 📁 目录空间占用排序
- 📈 可视化数据报告（JSON格式）

**适用场景：**
- 了解硬盘空间分布
- 找出占用空间的"大户"
- 发现可以清理的旧文件
- 识别重复文件

### 2. smart_cleaner.py - 智能清理工具
**功能：**
- 🗂️ 智能文件分类和归档
- 📥 Downloads 文件夹自动整理
- 🗑️ 缓存安全清理
- 🔄 重复文件删除
- 📝 操作日志记录
- ✅ 模拟运行模式（Dry-run）
- 🛡️ 文件名冲突自动处理

**适用场景：**
- Downloads 文件夹杂乱无章
- 需要批量归档文件
- 清理系统缓存
- 删除重复文件

### 3. library_analyzer.py - Library 目录专项分析
**功能：**
- 📦 Containers 分析
- 🗂️ Caches 详细统计
- 📝 Logs 大小检测
- 🔧 Application Support 分析
- 📱 iOS 备份检测
- 🐳 Docker 数据检查
- 💡 自动生成清理命令

**适用场景：**
- Library 目录占用过大
- 不知道 Library 里有什么
- 需要安全清理系统文件

## 🚀 快速开始

### 步骤 1: 运行硬盘分析

```bash
# 分析硬盘（推荐首先运行）
python3 ~/Projects/disk-management-tools/disk_analyzer.py
```

**输出：**
- 终端显示格式化报告
- 生成 JSON 详细报告文件

**预计时间：** 3-10分钟（取决于文件数量）

### 步骤 2: 分析 Library 目录

```bash
# 专项分析 Library
python3 ~/Projects/disk-management-tools/library_analyzer.py
```

**输出：**
- 可安全清理的缓存列表
- 建议清理的命令
- 详细的 JSON 报告

**预计时间：** 2-5分钟

### 步骤 3: 智能清理（模拟运行）

```bash
# 模拟清理 Downloads（不实际执行）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --downloads

# 模拟清理缓存
python3 ~/Projects/disk-management-tools/smart_cleaner.py --caches

# 模拟所有清理操作
python3 ~/Projects/disk-management-tools/smart_cleaner.py --all
```

**⚠️ 注意：** 默认是模拟运行，不会实际修改文件

### 步骤 4: 实际执行清理

```bash
# 确认无误后，实际执行清理
python3 ~/Projects/disk-management-tools/smart_cleaner.py --all --execute

# 或者分步执行
python3 ~/Projects/disk-management-tools/smart_cleaner.py --downloads --execute
python3 ~/Projects/disk-management-tools/smart_cleaner.py --caches --execute
```

## 📖 详细使用

### disk_analyzer.py 详细用法

```bash
# 基本用法
python3 ~/Projects/disk-management-tools/disk_analyzer.py

# 修改脚本指定扫描目录（编辑 main() 函数中的 target_dirs）
```

**报告内容：**
```
📊 总结
  - 大文件统计
  - 旧文件统计
  - 重复文件统计
  - 可释放空间估算

📁 文件类型统计
  - 按文件扩展名分类
  - 每种类型的数量和总大小

💾 大文件列表
  - 超过 100MB 的文件
  - 包含路径、大小、修改时间

📦 最大目录
  - 占用空间最大的目录
  - 按大小排序

🔄 重复文件
  - 相同大小和内容的文件
  - 显示可节省的空间

⏰ 旧文件
  - 超过1年未修改的大文件
  - 潜在的清理目标
```

### smart_cleaner.py 详细用法

**命令选项：**
```bash
--downloads           # 清理 Downloads 文件夹
--caches              # 清理系统缓存
--duplicates <path>   # 根据报告删除重复文件
--all                 # 执行所有清理操作
--execute             # 实际执行（默认是模拟运行）
```

**文件分类规则：**

cleaner 会自动将文件分类到以下目录：

1. **课程资料** → `~/06个人资料盘/归档/学习资料/课程/`
   - 包含关键词：讲、课程、教程、完结、选集、兵法

2. **电子书** → `~/06个人资料盘/归档/学习资料/电子书/`
   - 扩展名：.pdf, .epub, .mobi
   - 关键词：book-, 书, 论

3. **文档** → `~/06个人资料盘/归档/文档资料/`
   - 扩展名：.docx, .xlsx, .pptx, .doc, .xls

4. **软件安装包** → `~/06个人资料盘/归档/软件安装包/`
   - 扩展名：.dmg, .pkg, .app

5. **媒体文件** → `~/06个人资料盘/归档/媒体文件/`
   - 扩展名：.mp4, .mov, .avi, .mkv, .mp3, .m4a

6. **压缩包** → `~/06个人资料盘/归档/压缩包/`
   - 扩展名：.zip, .rar, .7z, .tar, .gz

7. **旧文件** → `~/06个人资料盘/归档/旧文件/YYYY-MM/`
   - 超过90天未修改的文件
   - 按年月自动分类

**使用示例：**

```bash
# 1. 先模拟运行，查看会做什么操作
python3 smart_cleaner.py --downloads

# 2. 确认无误后实际执行
python3 smart_cleaner.py --downloads --execute

# 3. 清理重复文件
python3 smart_cleaner.py --duplicates disk_report_20260123_*.json --execute
```

### library_analyzer.py 详细用法

```bash
# 运行分析
python3 ~/Projects/disk-management-tools/library_analyzer.py
```

**分析项目：**
- ✅ Caches（缓存）- 安全清理
- ✅ Logs（日志）- 安全清理
- ⚠️ Containers（容器）- 谨慎处理
- ⚠️ Application Support - 查看具体应用
- ⚠️ iOS 备份 - 确认后可删除旧备份
- ⚠️ Docker 数据 - 使用专门命令清理

**执行清理命令：**

工具会生成 `cleanup_script.sh`，包含以下内容：

```bash
# 查看生成的脚本
cat ~/Projects/disk-management-tools/cleanup_script.sh

# 执行清理（谨慎！）
bash ~/Projects/disk-management-tools/cleanup_script.sh
```

## 🛡️ 安全说明

### ✅ 绝对安全的操作

1. **模拟运行模式**
   - 所有工具默认都是模拟运行
   - 只会显示将要执行的操作，不会实际修改文件

2. **可以安全清理的内容：**
   - `~/Library/Caches/*` - 应用缓存
   - `~/Library/Logs/*` - 日志文件
   - Homebrew 缓存
   - npm/pip 缓存
   - Docker 未使用的镜像和容器

### ⚠️ 需要谨慎的操作

1. **删除重复文件**
   - 工具会保留最新的文件
   - 但建议先手动检查确认

2. **旧文件归档**
   - 超过90天未修改并不代表不需要
   - 建议检查后再删除

3. **iOS 备份**
   - 删除前确保有 iCloud 备份或其他备份
   - 或者确认设备数据已不需要

### 🚫 不要做的事

1. **不要删除以下内容：**
   - `~/Library/Keychains/` - 钥匙串
   - `~/Library/Preferences/` - 应用偏好设置
   - `~/Library/Application Support/` 中的关键应用数据
   - 正在使用的应用的 Container

2. **不要盲目执行：**
   - 先运行模拟模式
   - 检查操作日志
   - 确认无误后再实际执行

## 🎯 高级技巧

### 1. 自定义分析目标

编辑 `disk_analyzer.py` 中的 `target_dirs`：

```python
target_dirs = [
    "/Users/mac/Downloads",
    "/Users/mac/Documents",
    "/Users/mac/your_custom_dir"  # 添加自定义目录
]
```

### 2. 自定义文件分类规则

编辑 `smart_cleaner.py` 中的 `categories` 字典：

```python
categories = {
    "my_category": {
        "extensions": [".ext1", ".ext2"],
        "keywords": ["keyword1", "keyword2"],
        "target": Path("/your/target/path")
    }
}
```

### 3. 定期自动清理

创建 cron 任务或 launchd 服务：

```bash
# 编辑 crontab
crontab -e

# 每周日凌晨2点运行清理
0 2 * * 0 python3 ~/Projects/disk-management-tools/smart_cleaner.py --caches --execute
```

### 4. 组合使用工具

```bash
# 完整的清理流程
#!/bin/bash

# 1. 分析硬盘
python3 disk_analyzer.py > analysis.log

# 2. 分析 Library
python3 library_analyzer.py > library.log

# 3. 清理（模拟）
python3 smart_cleaner.py --all > cleanup_dry.log

# 4. 检查日志后实际执行
# python3 smart_cleaner.py --all --execute
```

### 5. 查看历史报告

```bash
# 查看所有报告
ls -lht ~/Projects/disk-management-tools/*_report_*.json

# 比较两次分析的差异
diff -u disk_report_old.json disk_report_new.json
```

## 📊 预期效果

根据你的当前情况，使用这套工具可以：

1. **Downloads 清理** - 释放 ~20GB
   - 自动归档课程资料
   - 删除安装包
   - 整理文档

2. **Library 清理** - 释放 ~5-20GB
   - 清理缓存
   - 清理日志
   - 清理旧的应用数据

3. **重复文件** - 释放 ~1-5GB（需要实际分析）

4. **总预期释放空间** - **25-45GB**

## 🔧 故障排除

### 问题：Permission Denied
```bash
# 给脚本添加执行权限
chmod +x ~/Projects/disk-management-tools/*.py
```

### 问题：Python 版本
```bash
# 确认 Python 版本 (需要 3.6+)
python3 --version

# 如果需要，使用完整路径
/usr/bin/python3 disk_analyzer.py
```

### 问题：conda 错误
这个错误不影响工具运行，可以忽略。如需修复：
```bash
# 修复 Anaconda
conda install -c conda-forge libarchive
```

## 📝 报告文件说明

所有报告都保存在 `~/Projects/disk-management-tools/` 目录下：

- `disk_report_YYYYMMDD_HHMMSS.json` - 硬盘分析报告
- `library_report_YYYYMMDD_HHMMSS.json` - Library 分析报告
- `cleanup_report_YYYYMMDD_HHMMSS.json` - 清理操作报告
- `cleanup_script.sh` - 系统清理脚本

## ⚡ 快速命令参考

```bash
# === 分析阶段 ===
# 硬盘全面分析
python3 ~/Projects/disk-management-tools/disk_analyzer.py

# Library 专项分析
python3 ~/Projects/disk-management-tools/library_analyzer.py

# === 清理阶段（模拟） ===
# Downloads 整理（模拟）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --downloads

# 缓存清理（模拟）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --caches

# 全部清理（模拟）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --all

# === 实际执行 ===
# Downloads 整理（实际）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --downloads --execute

# 全部清理（实际）
python3 ~/Projects/disk-management-tools/smart_cleaner.py --all --execute

# === 系统清理 ===
# 执行生成的系统清理脚本
bash ~/Projects/disk-management-tools/cleanup_script.sh
```

## 🎓 最佳实践

1. **定期分析**（每月一次）
   ```bash
   python3 disk_analyzer.py
   ```

2. **及时清理 Downloads**（每周一次）
   ```bash
   python3 smart_cleaner.py --downloads --execute
   ```

3. **季度深度清理**（每季度一次）
   ```bash
   python3 smart_cleaner.py --all --execute
   bash cleanup_script.sh
   ```

4. **保留报告**
   - 建议保留最近3个月的分析报告
   - 可以追踪空间使用趋势

## 📞 获取帮助

如果遇到问题：
1. 查看生成的日志文件
2. 使用模拟模式测试
3. 检查错误信息中的具体文件路径
4. 确认有足够的权限

---

**制作：** Claude Code 专家级工具集
**版本：** 1.0
**日期：** 2026-01-23
