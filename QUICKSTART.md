# ⚡ 快速开始指南

## 🎯 3分钟上手

### 方式一：交互式菜单（推荐新手）

```bash
cd ~/Projects/disk-management-tools
./run.sh
```

然后按照菜单选择操作即可！

---

### 方式二：命令行直接使用（专家推荐）

#### 步骤 1：全面分析（首次运行必做）

```bash
cd ~/Projects/disk-management-tools

# 深度分析硬盘
python3 disk_analyzer.py

# 分析 Library 目录
python3 library_analyzer.py
```

⏱️ **预计时间：** 5-10分钟

📊 **产出：**
- 终端显示格式化报告
- 生成 JSON 详细报告
- 识别大文件、重复文件、旧文件

---

#### 步骤 2：生成可视化报告（可选但推荐）

```bash
# 找到最新的报告文件
ls -t disk_report_*.json | head -1

# 生成 HTML 可视化报告
python3 generate_html_report.py disk_report_*.json

# 在浏览器中打开
open disk_report_*.html
```

📈 **效果：** 漂亮的交互式网页报告！

---

#### 步骤 3：智能清理（先模拟，再执行）

```bash
# 🟡 模拟清理（安全，推荐先运行）
python3 smart_cleaner.py --all

# ✅ 确认无误后，实际执行
python3 smart_cleaner.py --all --execute
```

💡 **建议：** 始终先模拟运行，检查操作日志后再执行！

---

## 📋 常用命令速查

### 分析类

```bash
# 硬盘全面分析
python3 disk_analyzer.py

# Library 专项分析
python3 library_analyzer.py
```

### 清理类（模拟）

```bash
# Downloads 整理
python3 smart_cleaner.py --downloads

# 清理缓存
python3 smart_cleaner.py --caches

# 全面清理
python3 smart_cleaner.py --all
```

### 清理类（实际执行）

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
# 执行系统级清理（Homebrew、npm、Docker等）
bash cleanup_script.sh
```

---

## 🎁 一键全流程

复制粘贴以下命令，完成全套分析和清理：

```bash
#!/bin/bash
cd ~/Projects/disk-management-tools

# 1. 全面分析
echo "=== 开始分析 ==="
python3 disk_analyzer.py
python3 library_analyzer.py

# 2. 生成 HTML 报告
echo "=== 生成可视化报告 ==="
latest_report=$(ls -t disk_report_*.json | head -1)
python3 generate_html_report.py "$latest_report"
open "${latest_report%.json}.html"

# 3. 模拟清理（查看将要做什么）
echo "=== 模拟清理 ==="
python3 smart_cleaner.py --all

# 4. 等待用户确认
read -p "确认执行实际清理？(yes/no): " confirm
if [ "$confirm" = "yes" ]; then
    echo "=== 执行实际清理 ==="
    python3 smart_cleaner.py --all --execute

    echo "=== 执行系统清理 ==="
    bash cleanup_script.sh
fi

echo "✅ 完成！"
```

保存为 `full_cleanup.sh`，然后：

```bash
chmod +x full_cleanup.sh
./full_cleanup.sh
```

---

## 💡 专家技巧

### 1. 定期自动分析

添加到 crontab（每周日凌晨2点）：

```bash
0 2 * * 0 cd ~/Projects/disk-management-tools && python3 disk_analyzer.py > ~/disk_analysis_$(date +\%Y\%m\%d).log
```

### 2. 仅查看报告，不实际清理

```bash
# 所有工具默认都是模拟模式
python3 smart_cleaner.py --all
# 不加 --execute 就不会实际修改文件
```

### 3. 根据分析结果手动清理重复文件

```bash
# 查看重复文件报告
cat disk_report_*.json | python3 -m json.tool | grep -A 20 "duplicates"

# 使用报告清理重复文件
python3 smart_cleaner.py --duplicates disk_report_20260123_*.json --execute
```

### 4. 自定义分类规则

编辑 [smart_cleaner.py](smart_cleaner.py:64) 第64行附近的 `categories` 字典，添加你的自定义规则。

---

## ⚠️ 重要提醒

1. **首次使用请务必先模拟运行**
   - 默认就是模拟模式，很安全
   - 检查日志，确认操作无误后再加 `--execute`

2. **备份重要数据**
   - 虽然工具有安全机制，但建议提前备份重要文件

3. **检查生成的脚本**
   - `cleanup_script.sh` 会执行系统级清理
   - 执行前请先查看内容：`cat cleanup_script.sh`

4. **不要删除正在使用的文件**
   - 关闭应用后再清理其缓存
   - iOS 备份删除前确认有其他备份

---

## 📊 预期效果

根据你的硬盘分析：

| 清理项目 | 预期释放空间 |
|---------|------------|
| Downloads 归档 | ~20GB |
| Library 缓存 | ~5-20GB |
| 重复文件 | ~1-5GB |
| 系统缓存 | ~2-5GB |
| **总计** | **28-50GB** |

---

## 🆘 遇到问题？

### conda 错误（可忽略）
```
Error while loading conda entry point: conda-libmamba-solver
```
这不影响工具使用。如需修复：
```bash
conda install -c conda-forge libarchive
```

### Permission Denied
```bash
chmod +x *.py *.sh
```

### Python 版本
需要 Python 3.6+：
```bash
python3 --version
```

---

## 📚 详细文档

查看完整文档：
```bash
less README.md
# 或者
open README.md
```

---

**快速上手就这么简单！开始清理你的硬盘吧！** 🚀
