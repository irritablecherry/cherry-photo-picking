"""
注册页面
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QCheckBox, QSpacerItem, QSizePolicy, QMessageBox, QApplication
)
from PyQt5.QtCore import Qt, pyqtSignal
from app.resources.styles import (
    PRIMARY_RED, TEXT_SECONDARY, TEXT_PRIMARY, BG_DARK,
    FONT_SIZE_TITLE, FONT_SIZE_NORMAL,
    PADDING_LARGE_INT, MARGIN_NORMAL_INT, MARGIN_LARGE_INT
)


class RegisterPage(QWidget):
    """注册页面"""

    # 自定义信号：注册成功
    register_success = pyqtSignal()
    # 自定义信号：切换回登录页面
    switch_to_login = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setObjectName("registerPage")
        self.setStyleSheet(f"background-color: {BG_DARK};")
        self.init_ui()

    def init_ui(self):
        """初始化 UI"""
        # 主布局 - 垂直居中
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(60, 50, 60, 40)
        main_layout.setSpacing(MARGIN_NORMAL_INT)

        # 返回按钮
        back_layout = QHBoxLayout()
        back_layout.setContentsMargins(0, 0, 0, 0)

        self.back_btn = QPushButton("← 返回登录")
        self.back_btn.setObjectName("ghostButton")
        self.back_btn.setStyleSheet(f"""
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
        self.back_btn.setCursor(Qt.PointingHandCursor)
        back_layout.addWidget(self.back_btn)
        back_layout.addSpacerItem(QSpacerItem(0, 0, QSizePolicy.Expanding, QSizePolicy.Minimum))

        main_layout.addLayout(back_layout)
        main_layout.addSpacing(MARGIN_NORMAL_INT)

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
        self.close_btn.move(self.width() - 45, 8)

        # 品牌区域
        brand_layout = QVBoxLayout()
        brand_layout.setSpacing(8)
        brand_layout.setAlignment(Qt.AlignCenter)

        # 品牌名称
        # brand_name = QLabel("樱桃选片")
        # brand_name.setStyleSheet(f"font-size: 24px; color: {PRIMARY_RED}; font-weight: bold;")
        # brand_name.setAlignment(Qt.AlignCenter)
        # brand_layout.addWidget(brand_name)

        main_layout.addLayout(brand_layout)
        main_layout.addSpacing(MARGIN_NORMAL_INT)

        # 表单区域
        form_layout = QVBoxLayout()
        form_layout.setSpacing(MARGIN_NORMAL_INT)

        # 输入框容器
        input_layout = QVBoxLayout()
        input_layout.setSpacing(MARGIN_NORMAL_INT)

        # 用户名输入框
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("用户名（4-16 位字母或数字）")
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

        # 手机号输入框
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("请输入手机号")
        self.phone_input.setFixedHeight(44)
        self.phone_input.setStyleSheet("""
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
        input_layout.addWidget(self.phone_input)

        # 密码输入框
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("密码（6-20 位）")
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

        # 确认密码输入框
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("请再次输入密码")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setFixedHeight(44)
        self.confirm_password_input.setStyleSheet("""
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
        input_layout.addWidget(self.confirm_password_input)

        form_layout.addLayout(input_layout)
        form_layout.addSpacing(MARGIN_NORMAL_INT // 2)

        # 用户协议
        agreement_layout = QHBoxLayout()
        agreement_layout.setContentsMargins(0, 0, 0, 0)
        agreement_layout.setSpacing(6)
        
        self.agreement_checkbox = QCheckBox()
        self.agreement_checkbox.setStyleSheet(f"""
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
        agreement_layout.addWidget(self.agreement_checkbox)
        
        agreement_label = QLabel("我已阅读并同意《服务协议》和《隐私政策》")
        agreement_label.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 12px;")
        # agreement_label.setWordWrap(True)
        agreement_label.mousePressEvent = lambda e: self.agreement_checkbox.toggle()
        agreement_layout.addWidget(agreement_label)
        
        form_layout.addLayout(agreement_layout)

        form_layout.addSpacing(MARGIN_NORMAL_INT)

        # 注册按钮
        self.register_btn = QPushButton("注册")
        self.register_btn.setFixedHeight(48)
        self.register_btn.setCursor(Qt.PointingHandCursor)
        self.register_btn.setStyleSheet(f"""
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
        form_layout.addWidget(self.register_btn)

        form_layout.addSpacing(MARGIN_NORMAL_INT)

        # 登录链接区域
        login_layout = QHBoxLayout()
        login_layout.setContentsMargins(4, 0, 4, 0)
        login_layout.setAlignment(Qt.AlignCenter)

        self.has_account_label = QLabel("已有账号？")
        self.has_account_label.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 13px;")
        login_layout.addWidget(self.has_account_label)

        self.login_btn = QPushButton("立即登录")
        self.login_btn.setObjectName("ghostButton")
        self.login_btn.setStyleSheet(f"""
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
        self.login_btn.setCursor(Qt.PointingHandCursor)
        login_layout.addWidget(self.login_btn)

        form_layout.addLayout(login_layout)

        main_layout.addLayout(form_layout)
        main_layout.addStretch()

        # 连接信号
        self.connect_signals()

    def connect_signals(self):
        """连接信号和槽"""
        self.back_btn.clicked.connect(self.switch_to_login.emit)
        self.register_btn.clicked.connect(self.handle_register)
        self.login_btn.clicked.connect(self.switch_to_login.emit)
        self.confirm_password_input.returnPressed.connect(self.handle_register)

    def _close_window(self):
        """关闭窗口"""
        QApplication.instance().quit()

    def handle_register(self):
        """处理注册逻辑"""
        username = self.username_input.text().strip()
        phone = self.phone_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        agree = self.agreement_checkbox.isChecked()

        # 简单验证
        if not username:
            self.show_message("请输入用户名")
            return

        if len(username) < 4 or len(username) > 16:
            self.show_message("用户名长度应为 4-16 位")
            return

        if not phone:
            self.show_message("请输入手机号")
            return

        if len(phone) != 11 or not phone.isdigit():
            self.show_message("请输入正确的手机号")
            return

        if not password:
            self.show_message("请输入密码")
            return

        if len(password) < 6 or len(password) > 20:
            self.show_message("密码长度应为 6-20 位")
            return

        if password != confirm_password:
            self.show_message("两次输入的密码不一致")
            return

        if not agree:
            self.show_message("请同意用户协议")
            return

        print(f"尝试注册 - 用户名：{username}, 手机号：{phone}")
        self.show_message("注册成功！", success=True)
        self.register_success.emit()

    def show_message(self, message, success=False):
        """显示消息提示"""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("提示" if not success else "成功")
        msg_box.setText(message)
        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background-color: #1E1E1E;
                color: {TEXT_PRIMARY};
            }}
            QPushButton {{
                background-color: {PRIMARY_RED};
                color: white;
                border: none;
                padding: 8px 24px;
                border-radius: 4px;
            }}
        """)
        msg_box.exec_()

    def get_username(self):
        """获取用户名"""
        return self.username_input.text().strip()

    def get_phone(self):
        """获取手机号"""
        return self.phone_input.text().strip()

    def get_password(self):
        """获取密码"""
        return self.password_input.text()

    def resizeEvent(self, event):
        """窗口大小变化时更新关闭按钮位置"""
        super().resizeEvent(event)
        # 更新关闭按钮位置到右上角
        self.close_btn.move(self.width() - 45, 8)
