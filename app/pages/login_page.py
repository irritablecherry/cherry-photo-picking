"""
登录页面
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QCheckBox, QSpacerItem, QSizePolicy, QApplication
)
from PyQt5.QtCore import Qt, pyqtSignal
from app.resources.styles import (
    PRIMARY_RED, TEXT_SECONDARY, TEXT_PRIMARY, BG_DARK,
    FONT_SIZE_TITLE, FONT_SIZE_NORMAL,
    PADDING_LARGE_INT, MARGIN_NORMAL_INT, MARGIN_LARGE_INT
)


class LoginPage(QWidget):
    """登录页面"""

    # 自定义信号：登录成功，切换到主页
    login_success = pyqtSignal()
    # 自定义信号：切换到注册页面
    switch_to_register = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setObjectName("loginPage")
        self.setStyleSheet(f"background-color: {BG_DARK};")
        self.init_ui()

    def init_ui(self):
        """初始化 UI"""
        # 主布局 - 垂直居中
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(60, 50, 60, 40)
        main_layout.setSpacing(MARGIN_NORMAL_INT)

        # 顶部品牌区域
        brand_layout = QVBoxLayout()
        brand_layout.setSpacing(8)
        brand_layout.setAlignment(Qt.AlignCenter)

        # 品牌图标
        brand_icon = QLabel("🍒")
        brand_icon.setStyleSheet("font-size: 48px;")
        brand_icon.setAlignment(Qt.AlignCenter)
        brand_layout.addWidget(brand_icon)

        # 品牌名称
        brand_name = QLabel("樱桃选片")
        brand_name.setStyleSheet(f"font-size: 24px; color: {PRIMARY_RED}; font-weight: bold;")
        brand_name.setAlignment(Qt.AlignCenter)
        brand_layout.addWidget(brand_name)

        # 品牌标语
        brand_slogan = QLabel("记录美好瞬间")
        brand_slogan.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 13px;")
        brand_slogan.setAlignment(Qt.AlignCenter)
        brand_layout.addWidget(brand_slogan)

        main_layout.addLayout(brand_layout)
        main_layout.addSpacing(MARGIN_LARGE_INT)

        # 关闭按钮（绝对定位）
        self.close_btn = QPushButton("×", self)
        self.close_btn.setFixedSize(32, 32)
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {TEXT_SECONDARY};
                border: none;
                font-size: 20px;
                font-weight: bold;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {PRIMARY_RED};
                color: #FFFFFF;
            }}
        """)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.clicked.connect(self._close_window)
        # 将按钮定位到右上角
        self.close_btn.move(self.width(), 8)

        # 表单区域
        form_layout = QVBoxLayout()
        form_layout.setSpacing(MARGIN_NORMAL_INT)

        # 输入框容器
        input_layout = QVBoxLayout()
        input_layout.setSpacing(MARGIN_NORMAL_INT)

        # 用户名输入框
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("请输入用户名/手机号/邮箱")
        self.username_input.setFixedHeight(44)
        self.username_input.setStyleSheet("""
            QLineEdit {
                background-color: #2D2D2D;
                border: 1px solid #404040;
                border-radius: 6px;
                padding: 0 16px;
                color: #FFFFFF;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #E53935;
            }
        """)
        input_layout.addWidget(self.username_input)

        input_layout.setSpacing(MARGIN_NORMAL_INT)

        # 密码输入框
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("请输入密码")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedHeight(44)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background-color: #2D2D2D;
                border: 1px solid #404040;
                border-radius: 6px;
                padding: 0 16px;
                color: #FFFFFF;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #E53935;
            }
        """)
        input_layout.addWidget(self.password_input)

        form_layout.addLayout(input_layout)
        form_layout.addSpacing(MARGIN_NORMAL_INT // 2)

        # 记住密码和忘记密码
        options_layout = QHBoxLayout()
        options_layout.setContentsMargins(4, 0, 4, 0)

        self.remember_checkbox = QCheckBox("记住密码")
        self.remember_checkbox.setStyleSheet(f"""
            QCheckBox {{
                color: {TEXT_SECONDARY};
                font-size: 13px;
                spacing: 6px;
            }}
            QCheckBox::indicator {{
                width: 16px;
                height: 16px;
                border-radius: 3px;
                border: 1px solid #404040;
                background-color: #2D2D2D;
            }}
            QCheckBox::indicator:checked {{
                background-color: {PRIMARY_RED};
                border: 1px solid {PRIMARY_RED};
            }}
        """)
        options_layout.addWidget(self.remember_checkbox)

        options_layout.addSpacerItem(QSpacerItem(0, 0, QSizePolicy.Expanding, QSizePolicy.Minimum))

        self.forgot_password_btn = QPushButton("忘记密码？")
        self.forgot_password_btn.setObjectName("ghostButton")
        self.forgot_password_btn.setStyleSheet(f"""
            QPushButton {{
                color: {TEXT_SECONDARY};
                background: transparent;
                border: none;
                padding: 4px 8px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                color: {PRIMARY_RED};
            }}
        """)
        self.forgot_password_btn.setCursor(Qt.PointingHandCursor)
        options_layout.addWidget(self.forgot_password_btn)

        form_layout.addLayout(options_layout)
        form_layout.addSpacing(MARGIN_NORMAL_INT)

        # 登录按钮
        self.login_btn = QPushButton("登录")
        self.login_btn.setFixedHeight(48)
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {PRIMARY_RED};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                font-size: 15px;
                font-weight: bold;
                padding: 0;
            }}
            QPushButton:hover {{
                background-color: #FF5252;
            }}
            QPushButton:pressed {{
                background-color: #B71C1C;
            }}
        """)
        form_layout.addWidget(self.login_btn)

        form_layout.addSpacing(MARGIN_NORMAL_INT)

        # 注册链接区域
        register_layout = QHBoxLayout()
        register_layout.setContentsMargins(4, 0, 4, 0)
        register_layout.setAlignment(Qt.AlignCenter)

        self.no_account_label = QLabel("还没有账号？")
        self.no_account_label.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 13px;")
        register_layout.addWidget(self.no_account_label)

        self.register_btn = QPushButton("立即注册")
        self.register_btn.setObjectName("ghostButton")
        self.register_btn.setStyleSheet(f"""
            QPushButton {{
                color: {PRIMARY_RED};
                background: transparent;
                border: none;
                padding: 4px 8px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                text-decoration: underline;
            }}
        """)
        self.register_btn.setCursor(Qt.PointingHandCursor)
        register_layout.addWidget(self.register_btn)

        form_layout.addLayout(register_layout)

        main_layout.addLayout(form_layout)
        main_layout.addStretch()

        # 连接信号
        self.connect_signals()

    def connect_signals(self):
        """连接信号和槽"""
        self.login_btn.clicked.connect(self.handle_login)
        self.register_btn.clicked.connect(self.switch_to_register.emit)
        self.password_input.returnPressed.connect(self.handle_login)
        self.username_input.returnPressed.connect(self.password_input.setFocus)

    def _close_window(self):
        """关闭窗口"""
        QApplication.instance().quit()

    def handle_login(self):
        """处理登录逻辑"""
        username = self.username_input.text().strip()
        password = self.password_input.text()

        # TODO: 实现登录逻辑
        print(f"尝试登录 - 用户名：{username}")
        self.login_success.emit()

    def get_username(self):
        """获取用户名"""
        return self.username_input.text().strip()

    def get_password(self):
        """获取密码"""
        return self.password_input.text()

    def is_remember_password(self):
        """是否记住密码"""
        return self.remember_checkbox.isChecked()

    def resizeEvent(self, event):
        """窗口大小变化时更新关闭按钮位置"""
        super().resizeEvent(event)
        # 更新关闭按钮位置到右上角
        self.close_btn.move(self.width() - 45, 8)
