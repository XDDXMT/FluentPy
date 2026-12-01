# FluentPy for Qt

**Fluent 风格的 Qt for Python 桌面组件库，由性邓的小馒头独立开发，采用 MIT 许可证。**

[项目主页](https://fluentpy.mcxmcl.cn/) · [中文文档](https://fluentpy.mcxmcl.cn/docs/) · [源码与示例](https://github.com/XDDXMT/FluentPy) · [问题反馈](https://github.com/XDDXMT/FluentPy/issues)

## 安装

需要 Python 3.10+。建议在新建的虚拟环境内安装：

```console
python -m venv .venv
# Windows
.venv\Scripts\python -m pip install fluentpy-qt
# macOS / Linux
.venv/bin/python -m pip install fluentpy-qt
```

PyPI 安装名是 **`fluentpy-qt`**，代码导入名仍为 **`fluentpy`**。
PyPI 上的 `fluentpy` 是其他作者的独立项目，请勿用 `pip install fluentpy` 安装本组件库。
两个项目的导入名称冲突，应放在不同的虚拟环境中使用。

PySide6 会作为依赖安装。Qt、PySide6 等依赖遵循各自的许可证。

## 第一个窗口

```python
import sys
from fluentpy import AccentButton, FluentWindow
from fluentpy.qt import QtWidgets

app = QtWidgets.QApplication(sys.argv)
window = FluentWindow("你好，FluentPy")
window.resize(800, 560)
window.set_title_bar_enabled(True)
button = AccentButton("你好，世界")
window.content_layout.addWidget(button)
window.show()
sys.exit(app.exec())
```

## 0.8.2 修复

- Qt 6.12 下，整数和小数输入框能完整显示数值。
- Windows 自定义标题栏在最大化、还原和移动后正确计算客户区。
- 开启云母时，自绘标题栏透出云母材质。关闭云母或切回系统标题栏时恢复系统默认颜色。
- 展开卡片时，标题和上方控件的位置更稳定，标题高亮连续填到分隔线。

## 组件

0.8.1 改进 Linux、macOS 适配：按系统选择字体、窗口边框和用户数据目录，保留 C 扩展自动回退。详见[跨平台使用](https://github.com/XDDXMT/FluentPy-Docs/blob/main/docs/platforms.md)。

0.8.0 新增树形数据列表、多语言代码高亮、图像与头像控件及音视频播放器。控件可独立导入使用，原有公开接口及导入方式保持兼容。

- 按钮、输入、前后缀输入、分格密码、复选框和各类下拉选择。
- 表格、滑块、日期时间滚轮、日历、颜色编辑器和取色。
- 卡片、可展开容器、导航、流畅窗口、启动页面及主题渐变。
- 高级右键菜单、消息条、吐司、进度提示和对话框。
- 拖放、快捷键录制、代码编辑器和音符时间轴。
- 树形数据列表：层级与平铺排序、分组、状态、数值热度与可编辑单元格，支持外部 Qt 模型。
- 17 种语言模式的代码高亮，支持开发者提供自己的分词器。
- 图片 / GIF、圆形头像、头像选择与裁剪、实时图像放大镜。
- 两种音频播放器、视频播放器，以及可复用的音量弹层与播放控制器。
- 2625 个矢量图标，包含 MIT 许可的 Microsoft Fluent System Icons，随包保留来源与声明。

0.7.2 起，`SplitButton` / `AccentSplitButton` 可同时显示动作文字和自定义说明：

```python
from fluentpy import AccentSplitButton, ActionMenu

launch = AccentSplitButton("启动游戏", window, description="1.0 · 正式版")
versions = ActionMenu(window)
versions.add_action("1.1 · 预览版", callback=lambda: launch.set_description("1.1 · 预览版"))
launch.set_menu(versions)
launch.clicked.connect(lambda: print("启动：", launch.description()))
```

主区域执行操作，箭头独立展开菜单；选择选项仅更新说明。两行内容自动增高，支持主题、鼠标和键盘反馈；不传 `description` 时保持原有单行用法。

工作台和独立示例在源码仓库的 `examples/` 中，可从源码运行 `python examples/showcase.py`。
wheel 安装的是组件库，不包含示例工作台。

## 可选 C 加速

Qt 负责界面和动画；C 扩展加速文本、日期、时间、日历、拖放、快捷键、颜色、输入策略和多语言着色扫描。
默认优先使用 C，扩展缺失或不兼容时自动回退 Python，基本运行无需 C 编译器。

当前提供 Windows x64 / CPython 3.13 的原生 wheel，以及不含本机二进制的通用 Python wheel。
其他 Python 版本和平台使用通用 wheel，运行兼容后端；也可从源码编译对应扩展。
`FLUENTPY_BACKEND=python` 可强制回退，`native` 要求对应 C 接口可用。

自动检查涵盖 Windows x64、Linux x64、Intel Mac 与 Apple Silicon Mac。具体版本和结果见 [GitHub Actions](https://github.com/XDDXMT/FluentPy/actions/workflows/platforms.yml)。Windows 11 云母效果在系统不支持时回退实色背景。

项目处于早期开发阶段。组件接口、用法及 C 构建说明见[官方文档](https://fluentpy.mcxmcl.cn/)。

## 来源与许可

FluentPy 独立实现组件，仅参考公开的 Fluent 设计与交互思路，不包含参考组件库的源码、样式或示例素材。
Microsoft Fluent UI System Icons 的 MIT 许可与来源声明随包提供。
详情见[第三方声明](https://github.com/XDDXMT/FluentPy/blob/main/THIRD_PARTY_NOTICES.md)。
