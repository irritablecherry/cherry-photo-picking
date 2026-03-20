"""
主页（登录后的主界面）
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSpacerItem, QSizePolicy
)
from PyQt5.QtCore import Qt, pyqtSignal
from app.resources.styles import (
    PRIMARY_RED, TEXT_SECONDARY, FONT_SIZE_TITLE, FONT_SIZE_NORMAL,
    PADDING_LARGE_INT, MARGIN_LARGE_INT, BG_CARD, BORDER_COLOR
)


class HomePage(QWidget):
    """主页"""

    # 自定义信号：退出登录
    logout = pyqtSignal()

    def __init__(self, username: str = ""):
        super().__init__()
        self.setObjectName("homePage")
        self.username = username
        self.init_ui()

    def init_ui(self):
        """初始化 UI"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 顶部导航栏
        header = QWidget()
        header.setStyleSheet(f"background-color: {BG_CARD}; border-bottom: 1px solid {BORDER_COLOR};")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(PADDING_LARGE_INT * 2, PADDING_LARGE_INT, PADDING_LARGE_INT * 2, PADDING_LARGE_INT)

        # Logo/标题
        logo_layout = QHBoxLayout()
        logo_layout.setSpacing(MARGIN_LARGE_INT // 2)

        logo_icon = QLabel("🍒")
        logo_icon.setStyleSheet("font-size: 32px;")
        logo_layout.addWidget(logo_icon)

        logo_text = QLabel("樱桃选片")
        logo_text.setStyleSheet(f"font-size: {FONT_SIZE_TITLE}; color: {PRIMARY_RED}; font-weight: bold;")
        logo_layout.addWidget(logo_text)

        header_layout.addLayout(logo_layout)

        header_layout.addSpacerItem(QSpacerItem(0, 0, QSizePolicy.Expanding, QSizePolicy.Minimum))

        # 用户信息和退出按钮
        user_layout = QHBoxLayout()
        user_layout.setSpacing(MARGIN_LARGE_INT)

        self.welcome_label = QLabel(f"欢迎，{self.username or '用户'}")
        self.welcome_label.setStyleSheet(f"font-size: {FONT_SIZE_NORMAL}; color: {TEXT_SECONDARY};")
        user_layout.addWidget(self.welcome_label)

        self.logout_btn = QPushButton("退出登录")
        self.logout_btn.setObjectName("ghostButton")
        self.logout_btn.setStyleSheet(f"color: {PRIMARY_RED}; background: transparent; border: 1px solid {PRIMARY_RED}; padding: 8px 24px; border-radius: 4px; font-weight: bold;")
        self.logout_btn.setCursor(Qt.PointingHandCursor)
        user_layout.addWidget(self.logout_btn)

        header_layout.addLayout(user_layout)

        main_layout.addWidget(header)

        # 主内容区域
        content = QWidget()
        content.setStyleSheet(f"background-color: {BG_CARD};")
        content_layout = QVBoxLayout(content)
        content_layout.setAlignment(Qt.AlignCenter)

        # 占位图标
        placeholder_icon = QLabel("📷")
        placeholder_icon.setStyleSheet("font-size: 120px;")
        placeholder_icon.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(placeholder_icon)

        content_layout.addSpacing(MARGIN_LARGE_INT)

        # 标题
        title_label = QLabel("樱桃选片 - 主界面")
        title_label.setStyleSheet(f"font-size: 28px; color: {TEXT_SECONDARY}; font-weight: bold;")
        title_label.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(title_label)

        content_layout.addSpacing(MARGIN_LARGE_INT // 2)

        # 描述
        desc_label = QLabel("功能开发中...")
        desc_label.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 16px;")
        desc_label.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(desc_label)

        main_layout.addWidget(content, 1)

        # 连接信号
        self.logout_btn.clicked.connect(self.logout.emit)
