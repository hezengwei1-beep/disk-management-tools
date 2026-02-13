#!/bin/bash
# 硬盘管理工具 - 快速启动脚本

TOOLS_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

show_banner() {
    echo -e "${CYAN}"
    echo "╔════════════════════════════════════════════════════════════════╗"
    echo "║                  专家级硬盘管理工具集 v1.0                    ║"
    echo "║              智能分析 · 安全清理 · 自动归档                   ║"
    echo "╚════════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

show_menu() {
    echo -e "${BLUE}请选择操作：${NC}"
    echo ""
    echo -e "${GREEN}[分析工具]${NC}"
    echo "  1) 硬盘深度分析（推荐首次运行）"
    echo "  2) Library 目录专项分析"
    echo ""
    echo -e "${YELLOW}[清理工具]${NC}"
    echo "  3) Downloads 智能整理（模拟）"
    echo "  4) Downloads 智能整理（实际执行）"
    echo "  5) 清理缓存（模拟）"
    echo "  6) 清理缓存（实际执行）"
    echo "  7) 全面清理（模拟）"
    echo "  8) 全面清理（实际执行）"
    echo ""
    echo -e "${PURPLE}[系统清理]${NC}"
    echo "  9) 生成系统清理脚本"
    echo " 10) 执行系统清理"
    echo ""
    echo -e "${CYAN}[工具]${NC}"
    echo " 11) 查看最新报告"
    echo " 12) 修复 Anaconda/Conda 错误"
    echo " 13) 查看使用说明"
    echo ""
    echo "  0) 退出"
    echo ""
    echo -n "请输入选项 [0-13]: "
}

run_analyzer() {
    echo -e "${GREEN}启动硬盘深度分析...${NC}"
    echo -e "${YELLOW}⚠️  这可能需要 5-10 分钟，请耐心等待...${NC}"
    python3 "$TOOLS_DIR/disk_analyzer.py"
}

run_library_analyzer() {
    echo -e "${GREEN}启动 Library 目录分析...${NC}"
    python3 "$TOOLS_DIR/library_analyzer.py"
}

run_downloads_clean_dry() {
    echo -e "${YELLOW}Downloads 智能整理（模拟运行）${NC}"
    echo -e "${CYAN}不会实际修改文件，仅显示将要执行的操作${NC}"
    python3 "$TOOLS_DIR/smart_cleaner.py" --downloads
}

run_downloads_clean_execute() {
    echo -e "${RED}Downloads 智能整理（实际执行）${NC}"
    echo -e "${YELLOW}⚠️  警告：将实际移动文件！${NC}"
    read -p "确认继续？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
        python3 "$TOOLS_DIR/smart_cleaner.py" --downloads --execute
    else
        echo "已取消"
    fi
}

run_cache_clean_dry() {
    echo -e "${YELLOW}清理缓存（模拟运行）${NC}"
    python3 "$TOOLS_DIR/smart_cleaner.py" --caches
}

run_cache_clean_execute() {
    echo -e "${RED}清理缓存（实际执行）${NC}"
    echo -e "${YELLOW}⚠️  警告：将删除缓存文件！${NC}"
    read -p "确认继续？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
        python3 "$TOOLS_DIR/smart_cleaner.py" --caches --execute
    else
        echo "已取消"
    fi
}

run_full_clean_dry() {
    echo -e "${YELLOW}全面清理（模拟运行）${NC}"
    python3 "$TOOLS_DIR/smart_cleaner.py" --all
}

run_full_clean_execute() {
    echo -e "${RED}全面清理（实际执行）${NC}"
    echo -e "${YELLOW}⚠️  警告：将执行所有清理操作！${NC}"
    read -p "确认继续？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
        python3 "$TOOLS_DIR/smart_cleaner.py" --all --execute
    else
        echo "已取消"
    fi
}

generate_system_script() {
    echo -e "${GREEN}生成系统清理脚本...${NC}"
    python3 "$TOOLS_DIR/smart_cleaner.py" --downloads 2>&1 | grep -q "cleanup_script.sh"
    if [ -f "$TOOLS_DIR/cleanup_script.sh" ]; then
        echo -e "${GREEN}✓ 脚本已生成：${TOOLS_DIR}/cleanup_script.sh${NC}"
        echo ""
        echo "预览脚本内容："
        head -20 "$TOOLS_DIR/cleanup_script.sh"
        echo "..."
    fi
}

run_system_cleanup() {
    if [ ! -f "$TOOLS_DIR/cleanup_script.sh" ]; then
        echo -e "${YELLOW}脚本不存在，先生成...${NC}"
        generate_system_script
    fi

    echo -e "${RED}执行系统清理脚本${NC}"
    echo -e "${YELLOW}⚠️  警告：将执行系统级清理！${NC}"
    echo ""
    echo "将执行以下操作："
    echo "  - 清理 Homebrew 缓存"
    echo "  - 清理 pip/npm 缓存"
    echo "  - 清理 Docker（如果安装）"
    echo "  - 清理 Xcode 缓存（如果安装）"
    echo "  - 清理系统日志"
    echo ""
    read -p "确认继续？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
        bash "$TOOLS_DIR/cleanup_script.sh"
    else
        echo "已取消"
    fi
}

view_reports() {
    echo -e "${CYAN}最新报告文件：${NC}"
    echo ""

    if ls "$TOOLS_DIR"/*_report_*.json 1> /dev/null 2>&1; then
        ls -lht "$TOOLS_DIR"/*_report_*.json | head -5
        echo ""
        echo -n "输入报告编号查看详情 (1-5，或按回车跳过): "
        read report_num

        if [ -n "$report_num" ]; then
            report_file=$(ls -t "$TOOLS_DIR"/*_report_*.json | sed -n "${report_num}p")
            if [ -f "$report_file" ]; then
                echo ""
                echo -e "${GREEN}报告内容：${NC}"
                python3 -m json.tool "$report_file" | less
            fi
        fi
    else
        echo "暂无报告文件"
    fi
}

fix_conda() {
    echo -e "${YELLOW}修复 Anaconda/Conda 错误...${NC}"
    echo ""
    echo "检测到的错误："
    echo "  Library not loaded: @rpath/libarchive.19.dylib"
    echo ""
    echo "解决方案："
    echo ""
    echo "1. 使用 conda-forge 安装 libarchive："
    echo "   conda install -c conda-forge libarchive"
    echo ""
    echo "2. 或者重新安装 conda："
    echo "   conda update --all"
    echo ""
    echo "3. 或者使用 Homebrew 安装 libarchive："
    echo "   brew install libarchive"
    echo ""
    read -p "是否执行修复方案 1？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
        conda install -c conda-forge libarchive
    fi
}

show_readme() {
    if [ -f "$TOOLS_DIR/README.md" ]; then
        less "$TOOLS_DIR/README.md"
    else
        echo "README.md 不存在"
    fi
}

# 主循环
main() {
    while true; do
        clear
        show_banner
        show_menu

        read choice
        echo ""

        case $choice in
            1) run_analyzer ;;
            2) run_library_analyzer ;;
            3) run_downloads_clean_dry ;;
            4) run_downloads_clean_execute ;;
            5) run_cache_clean_dry ;;
            6) run_cache_clean_execute ;;
            7) run_full_clean_dry ;;
            8) run_full_clean_execute ;;
            9) generate_system_script ;;
            10) run_system_cleanup ;;
            11) view_reports ;;
            12) fix_conda ;;
            13) show_readme ;;
            0)
                echo -e "${GREEN}再见！${NC}"
                exit 0
                ;;
            *)
                echo -e "${RED}无效选项，请重新选择${NC}"
                ;;
        esac

        echo ""
        read -p "按回车键继续..."
    done
}

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}错误：未找到 python3${NC}"
    echo "请先安装 Python 3"
    exit 1
fi

# 运行主程序
main
