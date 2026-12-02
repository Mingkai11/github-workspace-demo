#!/usr/bin/env python3
"""示例程序：通过 GitHub CLI 创建的项目入口"""

def greet(name: str = "GitHub") -> str:
    return f"Hello, {name}! 这个项目已成功推送到远程仓库。"


def main():
    print(greet())
    print("-" * 40)
    print("项目信息：")
    print("  作者: Mingkai11")
    print("  来源: WorkBuddy + GitHub CLI 工作流")
    print("  状态: 已同步到 GitHub")


if __name__ == "__main__":
    main()
