# 📑 工具索引 - 快速导航

## 🚀 我该从哪里开始？

### 👶 完全新手
➡️ 打开 [QUICKSTART.md](QUICKSTART.md) - 3分钟快速上手

### 👨‍💼 一般用户
➡️ 运行 `./run.sh` - 交互式菜单操作

### 👨‍💻 专家用户
➡️ 查看 [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) - 深入了解技术细节

---

## 📚 文档导航

| 文档 | 适合人群 | 阅读时间 | 用途 |
|------|---------|---------|------|
| [QUICKSTART.md](QUICKSTART.md) | 新手 | 3分钟 | 快速上手，立即开始使用 |
| [README.md](README.md) | 所有人 | 15分钟 | 完整使用手册，详细功能说明 |
| [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) | 专家 | 20分钟 | 技术细节，架构设计，自定义配置 |
| **本文件（INDEX.md）** | 所有人 | 2分钟 | 快速导航和索引 |

---

## 🛠️ 工具快速参考

### 核心工具

| 工具 | 命令 | 功能 | 运行时间 |
|------|------|------|---------|
| **disk_analyzer.py** | `python3 disk_analyzer.py` | 全面分析硬盘空间占用 | 5-10分钟 |
| **smart_cleaner.py** | `python3 smart_cleaner.py --all` | 智能清理和归档文件 | 即时（模拟）<br>1-5分钟（执行） |
| **library_analyzer.py** | `python3 library_analyzer.py` | 专项分析 Library 目录 | 2-5分钟 |
| **generate_html_report.py** | `python3 generate_html_report.py <json>` | 生成可视化报告 | 即时 |
| **run.sh** | `./run.sh` | 交互式菜单启动器 | 交互式 |

### 辅助工具

| 工具 | 用途 |
|------|------|
| **cleanup_script.sh** | 自动生成的系统清理脚本 |
| **demo.sh** | 功能演示脚本 |

---

## ⚡ 常用命令速查表

### 第一次使用

```bash
# 1. 进入工具目录
cd ~/Projects/disk-management-tools

# 2. 查看快速入门
cat QUICKSTART.md

# 3. 启动交互式菜单（最简单）
./run.sh

# 或者直接运行分析
python3 disk_analyzer.py
```

### 分析硬盘

```bash
# 全面分析
python3 disk_analyzer.py

# Library 专项分析
python3 library_analyzer.py

# 生成 HTML 可视化报告
python3 generate_html_report.py disk_report_*.json
open disk_report_*.html
```

### 清理文件（模拟）

```bash
# Downloads 整理（模拟）
python3 smart_cleaner.py --downloads

# 清理缓存（模拟）
python3 smart_cleaner.py --caches

# 全面清理（模拟）
python3 smart_cleaner.py --all
```

### 清理文件（实际执行）

```bash
# Downloads 整理（实际）
python3 smart_cleaner.py --downloads --execute

# 清理缓存（实际）
python3 smart_cleaner.py --caches --execute

# 全面清理（实际）
python3 smart_cleaner.py --all --execute
```

### 系统清理

```bash
# 执行系统级清理
bash cleanup_script.sh
```

---

## 🎯 按需求查找

### 需求 1：我想知道硬盘空间都去哪了
➡️ 运行 `python3 disk_analyzer.py`
➡️ 查看报告中的"最大目录"和"文件类型统计"

### 需求 2：Downloads 文件夹太乱了
➡️ 运行 `python3 smart_cleaner.py --downloads --execute`
➡️ 文件会自动分类到 `~/06个人资料盘/归档/`

### 需求 3：Library 目录占用太大
➡️ 运行 `python3 library_analyzer.py`
➡️ 查看可安全清理的缓存和日志
➡️ 运行 `python3 smart_cleaner.py --caches --execute`

### 需求 4：找出重复文件
➡️ 运行 `python3 disk_analyzer.py`
➡️ 查看报告中的"重复文件"部分
➡️ 运行 `python3 smart_cleaner.py --duplicates disk_report_*.json --execute`

### 需求 5：清理旧文件
➡️ 运行 `python3 disk_analyzer.py`
➡️ 查看报告中的"旧文件"部分（>1年未修改）
➡️ 手动检查后删除或归档

### 需求 6：系统级深度清理
➡️ 运行 `bash cleanup_script.sh`
➡️ 清理 Homebrew、npm、Docker、Xcode 缓存

### 需求 7：定期维护
➡️ 每周：`python3 smart_cleaner.py --downloads --execute`
➡️ 每月：`python3 disk_analyzer.py`
➡️ 每季度：`bash cleanup_script.sh`

---

## 🔍 按问题查找

### 问题 1：conda 错误提示
➡️ 可以忽略，不影响使用
➡️ 或查看 [README.md](README.md) "故障排除"章节

### 问题 2：权限错误
```bash
chmod +x ~/Projects/disk-management-tools/*.py
chmod +x ~/Projects/disk-management-tools/*.sh
```

### 问题 3：不知道如何使用
➡️ 运行 `./run.sh` 使用交互式菜单
➡️ 或查看 [QUICKSTART.md](QUICKSTART.md)

### 问题 4：想自定义配置
➡️ 查看 [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) "自定义配置"章节

### 问题 5：担心误删文件
➡️ 所有工具默认都是**模拟模式**
➡️ 不加 `--execute` 参数就不会实际修改文件
➡️ 即使执行了，操作的是**移动**（不是删除），可以恢复

---

## 📊 工具对比

| 特性 | disk_analyzer | smart_cleaner | library_analyzer |
|------|--------------|--------------|-----------------|
| 分析功能 | ✅ 全面 | ❌ | ✅ 专项 |
| 清理功能 | ❌ | ✅ 智能 | ⚠️ 建议 |
| 生成报告 | ✅ JSON | ✅ JSON | ✅ JSON |
| 默认安全 | ✅ 只读 | ✅ Dry-run | ✅ 只读 |
| 适用场景 | 初次诊断 | 日常清理 | Library 专项 |

---

## 🎓 学习路径

### Level 1：入门（30分钟）
1. 阅读 [QUICKSTART.md](QUICKSTART.md) - 5分钟
2. 运行 `./run.sh` 熟悉菜单 - 5分钟
3. 运行一次 `disk_analyzer.py` - 10分钟
4. 查看生成的报告 - 10分钟

### Level 2：熟练（1小时）
1. 阅读 [README.md](README.md) - 20分钟
2. 尝试所有清理选项（模拟模式）- 20分钟
3. 实际执行一次清理 - 10分钟
4. 生成 HTML 可视化报告 - 10分钟

### Level 3：精通（2小时）
1. 阅读 [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) - 30分钟
2. 自定义分类规则 - 30分钟
3. 编写自动化脚本 - 30分钟
4. 设置定期任务（crontab）- 30分钟

---

## 🎁 实用技巧

### 技巧 1：快速查看最新报告
```bash
ls -t disk_report_*.json | head -1 | xargs cat | python3 -m json.tool | less
```

### 技巧 2：比较两次分析结果
```bash
# 运行两次分析，比较差异
python3 disk_analyzer.py  # 第一次
python3 smart_cleaner.py --all --execute  # 清理
python3 disk_analyzer.py  # 第二次
# 手动比较两次报告的 summary
```

### 技巧 3：只清理特定类型文件
编辑 `smart_cleaner.py`，注释掉不需要的分类规则

### 技巧 4：生成清理预览
```bash
python3 smart_cleaner.py --all > cleanup_preview.txt
cat cleanup_preview.txt  # 查看将要执行的操作
```

### 技巧 5：一键完整流程
```bash
# 创建 full_workflow.sh
cat > full_workflow.sh << 'EOF'
#!/bin/bash
cd ~/Projects/disk-management-tools
python3 disk_analyzer.py
python3 library_analyzer.py
python3 smart_cleaner.py --all
read -p "确认执行？(yes/no): " confirm
[ "$confirm" = "yes" ] && python3 smart_cleaner.py --all --execute
EOF

chmod +x full_workflow.sh
./full_workflow.sh
```

---

## 📂 文件结构一览

```
disk-management-tools/
│
├── 📖 文档
│   ├── INDEX.md                 ⬅️ 你在这里
│   ├── QUICKSTART.md            ⬅️ 3分钟快速开始
│   ├── README.md                ⬅️ 完整使用手册
│   └── PROJECT_OVERVIEW.md      ⬅️ 技术深度解析
│
├── 🛠️ 核心工具
│   ├── disk_analyzer.py         ⬅️ 硬盘深度分析
│   ├── smart_cleaner.py         ⬅️ 智能清理工具
│   ├── library_analyzer.py      ⬅️ Library 专项分析
│   └── generate_html_report.py  ⬅️ HTML 报告生成器
│
├── 🎮 启动器
│   ├── run.sh                   ⬅️ 交互式菜单
│   └── demo.sh                  ⬅️ 功能演示
│
└── 📊 生成的文件（运行后）
    ├── disk_report_*.json       ⬅️ 分析报告（JSON）
    ├── disk_report_*.html       ⬅️ 分析报告（HTML）
    ├── library_report_*.json    ⬅️ Library 报告
    ├── cleanup_report_*.json    ⬅️ 清理日志
    └── cleanup_script.sh        ⬅️ 系统清理脚本
```

---

## 🎯 下一步做什么？

### 如果你是新手
1. ✅ 阅读 [QUICKSTART.md](QUICKSTART.md)
2. ✅ 运行 `./run.sh`
3. ✅ 选择"硬盘深度分析"
4. ✅ 查看报告
5. ✅ 根据需要选择清理选项

### 如果你想深入了解
1. ✅ 阅读 [README.md](README.md)
2. ✅ 阅读 [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)
3. ✅ 尝试自定义配置
4. ✅ 编写自己的自动化脚本

### 如果你想马上清理硬盘
```bash
cd ~/Projects/disk-management-tools
python3 disk_analyzer.py          # 先分析
python3 smart_cleaner.py --all    # 查看清理计划
python3 smart_cleaner.py --all --execute  # 执行清理
```

---

## 📞 需要帮助？

1. 📖 查看文档：README.md, QUICKSTART.md, PROJECT_OVERVIEW.md
2. 🎮 使用交互式菜单：`./run.sh`
3. 📊 查看报告文件中的详细信息
4. 🔍 搜索错误信息

---

**最后更新：** 2026-01-23
**版本：** 1.0
**作者：** Claude Code 专家级工具集

🚀 **现在就开始整理你的硬盘吧！**
