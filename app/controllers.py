"""
应用控制器
管理页面跳转和应用逻辑
"""
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from app.widgets.main_window import MainWindow
from app.pages.login_page import LoginPage
from app.pages.register_page import RegisterPage
from app.pages.home_page import HomePage


class AppController:
    """应用控制器"""

    def __init__(self):
        self.app = QApplication([])
        self.main_window = MainWindow()

        # 创建页面
        self.login_page = LoginPage()
        self.register_page = RegisterPage()
        self.home_page = HomePage()

        # 添加页面到主窗口（指定页面类型）
        self.main_window.add_page(self.login_page, "login", "login")
        self.main_window.add_page(self.register_page, "register", "login")
        self.main_window.add_page(self.home_page, "home", "home")

        # 页面索引
        self.login_index = 0
        self.register_index = 1
        self.home_index = 2

        # 连接信号
        self.connect_signals()

    def connect_signals(self):
        """连接所有页面的信号"""
        # 登录页面信号
        self.login_page.login_success.connect(self.on_login_success)
        self.login_page.switch_to_register.connect(self.show_register_page)

        # 注册页面信号
        self.register_page.register_success.connect(self.on_register_success)
        self.register_page.switch_to_login.connect(self.show_login_page)

        # 主页信号
        self.home_page.logout.connect(self.on_logout)

    def on_login_success(self):
        """登录成功回调"""
        username = self.login_page.get_username()
        # 更新主页用户名
        self.home_page.welcome_label.setText(f"欢迎，{username or '用户'}")
        # 隐藏登录窗口
        self.main_window.hide()
        # 延迟 1 秒后显示主窗口
        QTimer.singleShot(1000, lambda: self._show_home_page())

    def _show_home_page(self):
        """显示主页"""
        # 切换到主页
        self.main_window.switch_to_page(self.home_index)
        # 显示窗口
        self.main_window.show()
        self.main_window.activateWindow()

    def on_register_success(self):
        """注册成功回调"""
        self.show_login_page()

    def on_logout(self):
        """退出登录回调"""
        # 重置主页用户名显示
        self.home_page.welcome_label.setText("欢迎，用户")
        # 清空登录表单
        self.login_page.username_input.clear()
        self.login_page.password_input.clear()
        self.login_page.remember_checkbox.setChecked(False)
        # 切换回登录页
        self.main_window.switch_to_page(self.login_index)

    def show_login_page(self):
        """显示登录页面"""
        self.main_window.switch_to_page(self.login_index)

    def show_register_page(self):
        """显示注册页面"""
        self.main_window.switch_to_page(self.register_index)

    def run(self):
        """运行应用"""
        # 默认显示登录页面
        self.show_login_page()

        self.main_window.show()
        return self.app.exec_()
