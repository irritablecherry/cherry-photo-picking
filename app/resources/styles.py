"""
应用样式配置文件
配色方案基于 logo：黑色背景 + 红色主色调
"""

# 主色调
PRIMARY_RED = "#E53935"  # 樱桃红
PRIMARY_RED_HOVER = "#FF5252"  # 悬停红色
PRIMARY_RED_DISABLED = "#B71C1C"  # 禁用红色

# 背景色
BG_DARK = "#121212"  # 主背景（深黑）
BG_CARD = "#1E1E1E"  # 卡片背景
BG_INPUT = "#2D2D2D"  # 输入框背景
BG_HOVER = "#383838"  # 悬停背景

# 文字颜色
TEXT_PRIMARY = "#FFFFFF"  # 主文字（白色）
TEXT_SECONDARY = "#B0B0B0"  # 次要文字（灰色）
TEXT_DISABLED = "#666666"  # 禁用文字

# 边框颜色
BORDER_COLOR = "#404040"  # 边框
BORDER_FOCUS = PRIMARY_RED  # 聚焦边框

# 其他
SHADOW_COLOR = "rgba(0, 0, 0, 0.5)"
SUCCESS_GREEN = "#4CAF50"
WARNING_ORANGE = "#FF9800"

# 字体
FONT_FAMILY = "Microsoft YaHei, Segoe UI, sans-serif"
FONT_SIZE_SMALL = "12px"
FONT_SIZE_NORMAL = "14px"
FONT_SIZE_LARGE = "18px"
FONT_SIZE_TITLE = "24px"

# 间距（字符串用于样式表）
PADDING_SMALL = "8px"
PADDING_NORMAL = "16px"
PADDING_LARGE = "24px"
MARGIN_SMALL = "8px"
MARGIN_NORMAL = "16px"
MARGIN_LARGE = "24px"

# 间距（整数用于布局）
PADDING_SMALL_INT = 8
PADDING_NORMAL_INT = 16
PADDING_LARGE_INT = 24
MARGIN_SMALL_INT = 8
MARGIN_NORMAL_INT = 16
MARGIN_LARGE_INT = 24

# 圆角
BORDER_RADIUS_SMALL = "4px"
BORDER_RADIUS_NORMAL = "8px"
BORDER_RADIUS_LARGE = "12px"

# 应用样式表
APP_STYLESHEET = f"""
/* 全局样式 */
QWidget {{
    background-color: {BG_DARK};
    color: {TEXT_PRIMARY};
    font-family: {FONT_FAMILY};
    font-size: {FONT_SIZE_NORMAL};
}}

/* 主窗口 */
QMainWindow {{
    background-color: {BG_DARK};
}}

/* 按钮 */
QPushButton {{
    background-color: {PRIMARY_RED};
    color: {TEXT_PRIMARY};
    border: none;
    border-radius: {BORDER_RADIUS_NORMAL};
    padding: {PADDING_NORMAL} {PADDING_LARGE};
    font-size: {FONT_SIZE_NORMAL};
    font-weight: bold;
}}

QPushButton:hover {{
    background-color: {PRIMARY_RED_HOVER};
}}

QPushButton:pressed {{
    background-color: {PRIMARY_RED_DISABLED};
}}

QPushButton:disabled {{
    background-color: {BORDER_COLOR};
    color: {TEXT_DISABLED};
}}

/* 次要按钮（幽灵按钮） */
QPushButton#ghostButton {{
    background-color: transparent;
    border: 2px solid {PRIMARY_RED};
    color: {PRIMARY_RED};
}}

QPushButton#ghostButton:hover {{
    background-color: {PRIMARY_RED};
    color: {TEXT_PRIMARY};
}}

/* 输入框 */
QLineEdit {{
    background-color: {BG_INPUT};
    border: 2px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_NORMAL};
    padding: {PADDING_NORMAL};
    color: {TEXT_PRIMARY};
    font-size: {FONT_SIZE_NORMAL};
}}

QLineEdit:focus {{
    border: 2px solid {BORDER_FOCUS};
}}

QLineEdit:disabled {{
    background-color: {BG_CARD};
    color: {TEXT_DISABLED};
}}

/* 标签 */
QLabel {{
    background-color: transparent;
    color: {TEXT_PRIMARY};
}}

QLabel#secondaryLabel {{
    color: {TEXT_SECONDARY};
}}

QLabel#titleLabel {{
    font-size: {FONT_SIZE_TITLE};
    font-weight: bold;
}}

QLabel#subtitleLabel {{
    font-size: {FONT_SIZE_LARGE};
    color: {TEXT_SECONDARY};
}}

/* 复选框 */
QCheckBox {{
    color: {TEXT_PRIMARY};
    spacing: 8px;
}}

QCheckBox::indicator {{
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid {BORDER_COLOR};
    background-color: {BG_INPUT};
}}

QCheckBox::indicator:checked {{
    background-color: {PRIMARY_RED};
    border: 2px solid {PRIMARY_RED};
}}

/* 滚动条 */
QScrollBar:vertical {{
    background-color: {BG_CARD};
    width: 10px;
    border-radius: 5px;
}}

QScrollBar::handle:vertical {{
    background-color: {BORDER_COLOR};
    border-radius: 5px;
    min-height: 30px;
}}

QScrollBar::handle:vertical:hover {{
    background-color: {PRIMARY_RED};
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}

QScrollBar:horizontal {{
    background-color: {BG_CARD};
    height: 10px;
    border-radius: 5px;
}}

QScrollBar::handle:horizontal {{
    background-color: {BORDER_COLOR};
    border-radius: 5px;
    min-width: 30px;
}}

QScrollBar::handle:horizontal:hover {{
    background-color: {PRIMARY_RED};
}}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
    width: 0px;
}}

/* 组合框 */
QComboBox {{
    background-color: {BG_INPUT};
    border: 2px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_NORMAL};
    padding: {PADDING_NORMAL};
    color: {TEXT_PRIMARY};
}}

QComboBox:focus {{
    border: 2px solid {BORDER_FOCUS};
}}

QComboBox::drop-down {{
    border: none;
    padding-right: 10px;
}}

QComboBox QAbstractItemView {{
    background-color: {BG_CARD};
    border: 1px solid {BORDER_COLOR};
    selection-background-color: {PRIMARY_RED};
}}

/* 工具提示 */
QToolTip {{
    background-color: {BG_CARD};
    color: {TEXT_PRIMARY};
    border: 1px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_SMALL};
    padding: 4px 8px;
}}

/* 进度条 */
QProgressBar {{
    background-color: {BG_CARD};
    border-radius: {BORDER_RADIUS_NORMAL};
    text-align: center;
}}

QProgressBar::chunk {{
    background-color: {PRIMARY_RED};
    border-radius: {BORDER_RADIUS_NORMAL};
}}

/* 分组框 */
QGroupBox {{
    background-color: {BG_CARD};
    border: 1px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_NORMAL};
    margin-top: 12px;
    padding-top: 16px;
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 8px;
    color: {PRIMARY_RED};
}}

/* 标签页 */
QTabWidget::pane {{
    border: 1px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_NORMAL};
    background-color: {BG_CARD};
}}

QTabBar::tab {{
    background-color: {BG_CARD};
    color: {TEXT_SECONDARY};
    padding: {PADDING_NORMAL} {PADDING_LARGE};
    border-top-left-radius: {BORDER_RADIUS_SMALL};
    border-top-right-radius: {BORDER_RADIUS_SMALL};
}}

QTabBar::tab:selected {{
    background-color: {PRIMARY_RED};
    color: {TEXT_PRIMARY};
}}

QTabBar::tab:hover:!selected {{
    background-color: {BG_HOVER};
}}

/* 列表视图 */
QListView {{
    background-color: {BG_CARD};
    border: 1px solid {BORDER_COLOR};
    border-radius: {BORDER_RADIUS_NORMAL};
    outline: none;
}}

QListView::item {{
    padding: {PADDING_NORMAL};
}}

QListView::item:selected {{
    background-color: {PRIMARY_RED};
}}

QListView::item:hover:!selected {{
    background-color: {BG_HOVER};
}}

/* 分割线 */
QFrame#line {{
    background-color: {BORDER_COLOR};
    max-height: 1px;
}}
"""
