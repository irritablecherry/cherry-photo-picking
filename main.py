"""
樱桃选片 - 跨平台桌面应用
入口文件
"""
import sys
from app.controllers import AppController


def main():
    """主函数"""
    controller = AppController()
    sys.exit(controller.run())


if __name__ == "__main__":
    main()
