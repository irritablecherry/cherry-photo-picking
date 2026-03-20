"""
主窗口框架
"""
from PyQt5.QtWidgets import (
    QMainWindow, QStackedWidget, QWidget, QVBoxLayout,
    QApplication, QHBoxLayout, QLabel, QPushButton, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt, QTimer, QPoint, QRect, QRectF, QEvent
from PyQt5.QtGui import QPainterPath, QBitmap, QPainter
from app.resources.styles import APP_STYLESHEET, PRIMARY_RED, BG_CARD, BORDER_COLOR, TEXT_SECONDARY


class CustomTitleBar(QWidget):
    """自定义标题栏"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(32)
        self.init_ui()
        
    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 0, 0)
        layout.setSpacing(8)

        # Logo 图标
        logo_label = QLabel("🍒")
        logo_label.setStyleSheet("""
            font-size: 18px;
            border: none;
            background: transparent;
        """)
        layout.addWidget(logo_label)

        # 标题
        self.title_label = QLabel("樱桃选片")
        self.title_label.setStyleSheet(f"""
            color: {TEXT_SECONDARY};
            font-size: 13px;
            font-weight: bold;
            border: none;
            background: transparent;
        """)
        layout.addWidget(self.title_label)
        
        layout.addStretch()
        
        # 最小化按钮
        self.min_btn = QPushButton("─")
        self.min_btn.setFixedSize(32, 32)
        self.min_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {TEXT_SECONDARY};
                border: none;
                font-size: 16px;
                font-weight: bold;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: #3D3D3D;
            }}
        """)
        self.min_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.min_btn)
        
        # 最大化/还原按钮
        self.max_btn = QPushButton("□")
        self.max_btn.setFixedSize(32, 32)
        self.max_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {TEXT_SECONDARY};
                border: none;
                font-size: 13px;
                font-weight: bold;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: #3D3D3D;
            }}
        """)
        self.max_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.max_btn)
        
        # 关闭按钮
        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(32, 32)
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {TEXT_SECONDARY};
                border: none;
                font-size: 18px;
                font-weight: bold;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {PRIMARY_RED};
                color: #FFFFFF;
            }}
        """)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.close_btn)


class MainWindow(QMainWindow):
    """主窗口类"""

    # 窗口尺寸配置
    LOGIN_SIZE = (400, 550)      # 登录/注册页面尺寸（类似 QQ）
    HOME_SIZE = (1200, 800)      # 主页面尺寸（适配大多数屏幕）

    def __init__(self):
        super().__init__()
        self.setWindowTitle("樱桃选片")
        
        # 设置为无边框窗口
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        
        # 设置窗口样式
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: #121212;
            }}
        """)

        # 创建中心部件
        self.central_widget = QWidget()
        self.central_widget.setStyleSheet(f"""
            QWidget {{
                background-color: #121212;
                border-radius: 8px;
            }}
        """)
        self.setCentralWidget(self.central_widget)

        # 创建主布局
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # 创建自定义标题栏
        self.title_bar = CustomTitleBar(self)
        self.title_bar.setStyleSheet(f"""
            QWidget {{
                background-color: {BG_CARD};
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                border-bottom: 1px solid {BORDER_COLOR};
            }}
        """)
        self.title_bar.min_btn.clicked.connect(self.showMinimized)
        self.title_bar.close_btn.clicked.connect(self.close)
        self.title_bar.max_btn.clicked.connect(self.toggle_maximize)
        self.main_layout.addWidget(self.title_bar)

        # 创建页面堆栈
        self.stack = QStackedWidget()
        self.main_layout.addWidget(self.stack)
        
        # 当前页面索引
        self.current_page_index = -1
        
        # 是否正在切换中
        self._is_switching = False
        
        # 用于拖动窗口
        self._drag_pos = None
        
        # 添加阴影效果（仅登录/注册页面）
        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(30)
        self.shadow_effect.setColor(Qt.black)
        self.shadow_effect.setOffset(0, 0)
        self.setGraphicsEffect(self.shadow_effect)
        
    def changeEvent(self, event):
        """窗口状态变化时更新圆角"""
        super().changeEvent(event)
        if event.type() == QEvent.WindowStateChange:
            self.update_rounded_corners()

    def resizeEvent(self, event):
        """窗口大小变化时更新圆角"""
        super().resizeEvent(event)
        # 使用单次定时器延迟更新圆角，确保窗口尺寸已稳定
        QTimer.singleShot(50, self.update_rounded_corners)

    def update_rounded_corners(self):
        """更新圆角遮罩"""
        # 最大化时去掉圆角
        if self.isMaximized():
            self.setMask(QBitmap())
            # 同时移除 central_widget 的圆角样式
            self.central_widget.setStyleSheet("""
                QWidget {
                    background-color: #121212;
                    border-radius: 0px;
                }
            """)
            # 同时移除标题栏的圆角样式
            self.title_bar.setStyleSheet(f"""
                QWidget {{
                    background-color: {BG_CARD};
                    border-top-left-radius: 0px;
                    border-top-right-radius: 0px;
                    border-bottom: 1px solid {BORDER_COLOR};
                }}
            """)
            return

        radius = 8
        path = QPainterPath()
        path.addRoundedRect(QRectF(self.rect()), radius, radius)
        mask = QBitmap(self.size())
        mask.clear()
        painter = QPainter(mask)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillPath(path, Qt.black)
        painter.end()
        self.setMask(mask)
        # 还原 central_widget 的圆角样式
        self.central_widget.setStyleSheet(f"""
            QWidget {{
                background-color: #121212;
                border-radius: {radius}px;
            }}
        """)
        # 还原标题栏的圆角样式
        self.title_bar.setStyleSheet(f"""
            QWidget {{
                background-color: {BG_CARD};
                border-top-left-radius: {radius}px;
                border-top-right-radius: {radius}px;
                border-bottom: 1px solid {BORDER_COLOR};
            }}
        """)

    def toggle_maximize(self):
        """切换最大化/还原"""
        if self.isMaximized():
            self.showNormal()
            self.resize(*self.LOGIN_SIZE)
            self.center_window()
        else:
            self.showMaximized()

    def mousePressEvent(self, event):
        """鼠标按下事件"""
        if event.button() == Qt.LeftButton and event.y() < 40:
            self._drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        """鼠标移动事件"""
        if event.buttons() == Qt.LeftButton and self._drag_pos is not None:
            self.move(event.globalPos() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        """鼠标释放事件"""
        self._drag_pos = None

    def center_window(self):
        """将窗口居中显示"""
        screen = QApplication.desktop().availableGeometry(self)
        size = self.geometry()
        x = (screen.width() - size.width()) // 2
        y = (screen.height() - size.height()) // 2
        self.move(x, y)

    def add_page(self, page: QWidget, name: str = None, page_type: str = "login"):
        """添加页面到堆栈"""
        index = self.stack.addWidget(page)
        if name:
            page.objectName = name
        # 存储页面类型
        page.setProperty("page_type", page_type)
        return index

    def switch_to_page(self, index: int):
        """切换到指定页面"""
        if self._is_switching:
            return
            
        self._is_switching = True
        widget = self.stack.widget(index)
        
        # 获取目标页面类型
        page_type = widget.property("page_type")
        
        # 设置目标尺寸和标题栏显示
        if page_type == "home":
            target_size = self.HOME_SIZE
            self.setMinimumSize(800, 600)
            self.setMaximumSize(16384, 16384)
            self.title_bar.show()
            self.shadow_effect.setEnabled(False)  # 主页不需要阴影
        else:
            target_size = self.LOGIN_SIZE
            self.setMinimumSize(*self.LOGIN_SIZE)
            self.setMaximumSize(*self.LOGIN_SIZE)
            self.title_bar.hide()  # 登录/注册页面隐藏标题栏
            self.shadow_effect.setEnabled(True)
        
        # 先调整窗口大小并居中
        self.resize(*target_size)
        self.center_window()
        
        # 直接切换页面
        self.stack.setCurrentIndex(index)
        
        # 使用单次定时器延迟解除锁定，让 UI 有时间渲染
        QTimer.singleShot(50, self._unlock_switching)

    def _unlock_switching(self):
        """解除切换锁定"""
        self._is_switching = False

    def switch_to_page_by_name(self, name: str):
        """通过页面名称切换页面"""
        for i in range(self.stack.count()):
            widget = self.stack.widget(i)
            if widget.objectName == name:
                self.switch_to_page(i)
                return
