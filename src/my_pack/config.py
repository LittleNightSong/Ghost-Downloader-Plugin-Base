from PySide6.QtWidgets import QWidget

from app.models import PackConfig
from qfluentwidgets import ConfigItem, BoolValidator, FluentIcon

from app.view.components.setting_card_group import CollapsibleSettingCardGroup as CollapsibleSettingCardGroup


class MyConfig(PackConfig):
    # 自定义配置信息
    # 你可以添加属于自己插件的配置项
    # 配置项在不同的插件中是隔离的，不会互相影响

    # 配置功能来自 qfluentwidgets，使用时也应从 qfluentwidgets 导入所需的模块和类

    # 第一个参数（group）指定配置项的组，这个组会影响到

    myConfigItem = ConfigItem("GROUP", "NAME", False, BoolValidator())


    def settingGroups(self, parent: QWidget) -> list[CollapsibleSettingCardGroup]:
        # 为了让你的配置能够暴露给用户，你需要实现这个方法，组装 SettingCard 卡片
        # 先从 qfluentwidgets 导入你需要的 SettingCard 类型
        from qfluentwidgets import SwitchSettingCard
        # 随后从 `app.view.components.setting_card_group` 导入 CollapsibleSettingCardGroup
        from app.view.components.setting_card_group import CollapsibleSettingCardGroup

        # 创建一个 Group 对象
        # 第一个参数指定设置组卡片的标题
        # 第二个参数设置唯一的 key
        # 第三个参数传入卡片的父组件（必须）
        myGroup = CollapsibleSettingCardGroup(
            self.tr("MyTitle"), 'MyPack', parent=parent
        )

        # 随后添加你自己的设置卡片
        myGroup.addSettingCards([
            SwitchSettingCard(
                FluentIcon.APPLICATION,  # 设置卡片的图标
                self.tr("MyConfigItem"),  # 设置卡片的标题
                self.tr("This my config"),  # 设置卡片底部显示的信息
                self.myConfigItem,  # 你的 ConfigItem
                parent=myGroup  # 要将组卡片对象设置为父组件（必须）
            ),
            # ...
            # 每一种不同的 ConfigItem 对应不同的 SettingCard，这里不细讲
            # docs: https://pyqt-fluent-widgets.readthedocs.io/zh-cn/latest/autoapi/qfluentwidgets/components/settings/index.html
        ])