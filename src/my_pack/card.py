from qfluentwidgets import FluentIcon

from app.models import Task, TaskStatus
from app.services.category_service import CategoryService
from app.services.coroutine_runner import CoroutineRunner
from app.view.cards.draft_cards import DraftCard, MultiFileDraftCard
from app.view.cards.task_cards import TaskCard, FieldSpec
from app.view.dialogs.file_select import FileSelectDialog


class MyDraftCard(DraftCard):
    # 目前草稿卡片还没有类似任务卡片的声明系统
    # 只能通过重写 initWidget 等钩子实现自定义卡片样式

    def __init__(self, task: Task, categoryService: CategoryService, coroutineRunner: CoroutineRunner, parent=None):
        super().__init__(task, categoryService, coroutineRunner, parent)
        ...

    def _initWidget(self) -> None:  # 初始化组件，你可以在这里创建和初始化新的 UI 组件
        ...

    def _initLayout(self) -> None:  # 初始化布局，改把你新建的组件加入进去了
        ...

    def _bind(self) -> None:  # 绑定信号事件
        ...

    def _refreshFileIcon(self) -> None:  # 刷新文件图标
        ...

    def _onNameEditRequested(self) -> None:  # 当被请求更改任务名称时触发
        ...

    def _onNameEdited(self) -> None:  # 当任务名称已被更改时触发
        ...

    def _refreshCategoryButton(self) -> None:  # 刷新分类按钮
        ...

    def _showCategoryMenu(self) -> None:  # 展示分类菜单
        ...

    def _onCategoryPicked(self, categoryId: str) -> None:  # 当一个分类被附加到任务上时
        ...

    @property
    def task(self) -> Task:
        return self._task

    def paintEvent(self, e) -> None:
        ...


class MyMultiFileDraftCard(MultiFileDraftCard):
    fileSelectDialog: type[FileSelectDialog] | None = None

    def _initWidget(self) -> None:
        super()._initWidget()  # 初始化卡片组件
        ...

    def _initLayout(self) -> None:
        super()._initLayout()  # 初始化卡片布局
        ...

    def _bind(self) -> None:
        super()._bind()  # 初始化信号绑定
        ...

    def _onSelectFilesClicked(self) -> None:  # 当选中文件按钮被点击时触发的操作
        ...

    def _refreshSummary(self) -> None:  # 刷新任务简介
        ...


MyInfo = FieldSpec(
    name='MyInfo',
    icon=FluentIcon.APPLICATION,
    formats={  # 针对不同的任务状态，字段可能会输出不同的信息
        # 键是一个状态枚举成员，值是一个可调用对象，接受任务对象，任务下载速度和已接收的字节数，返回 None 或者一个 str 对象
        # 当返回 None 的时候，这个字段将被自动隐藏
        TaskStatus.RUNNING: lambda task, speed, recived_bytes: f"Speed in bytes {speed} bytes/s",
        TaskStatus.PAUSED: lambda task, speed, recived_bytes: None,
        # 你可以添加多个映射关系
    }
)


class MyTaskCard(TaskCard):
    infoFields = []  # 添加你想要在任务卡片上添加的信息
    infoFields = [MyInfo]  # 比如刚刚定义的 MyInfo 字段
