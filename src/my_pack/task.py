from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.models import TaskFile, Task, TaskStep


@dataclass(kw_only=True)
class MyFile(TaskFile):
    my_info: Any = None  # 你可以拓展 TaskFile 的信息，并作为自己的文件数据类型


@dataclass(kw_only=True, eq=False)
class MyTask(Task):
    packId: str = "MyPack"  # 这里的 ID 要保持和 manifest 的相同
    canEdit = True
    fileType = MyFile  # 在这里使用你刚刚定义的文件信息类型

    # 你也可以在这里添加属于你自己的任务信息
    my_task_info: Any = None

    @property
    def outputPath(self) -> str:  # 通过重写这个属性控制文件的输出路径
        # 这个属性在源码中会被 taskService 获取并提交给 fileWatcher，并在文件被删除时通知任务
        return super().outputPath

    def setSelection(self, selectedIndexes) -> None:
        # 如果你的任务是多文件的，那么它将用于设置这个任务选中的所有文件的索引
        # 列表中的索引指向的是 task.files 中的文件
        # 如果你的任务需要在选中的文件变动时改变自身的状态或其它运行信息，那么放在这个函数中时最好的
        # 使用可参见：BiliPack/task.py
        super().setSelection(selectedIndexes)
        # 基类的 setSelection 会自动重新计算任务的总下载大小，并更新任务的状态信息

    def setName(self, name: str):  # 设置任务名称（名称会同步显示在卡片上）
        super().setName(name)


@dataclass(kw_only=True)
class MyStep(TaskStep):
    fileIndex: int = 0  # 如果你的任务是单文件的（对比 FTP/BT/Bili），那么始终保持 index=0 是正确的

    # 这个 index 指向的是 task.files 中的一个文件对象
    # 由于设计时发现 TaskStep 和 TaskFile 之间的映射关系难以实现，于是使用了 index 这样一个折中的方法

    @property
    def outputPath(self) -> str:  # 阶段的输出文件路径属性
        return super().outputPath

    async def run(self, reportSpeed, waitForSpeedLimit) -> None:  # 阶段的主程序
        # reportSpeed 是一个同步信号绑定，通过调用这个对象报告自己的下载速度
        # waitForSpeedLimit 是一个异步函数，你可以在下载过程中调用并等待它来控制自己的下载速度，最大速度由软件内用户设置的速度限制为准
        # 我们建议在任何时候都不要忽略这两个函数

        # 报告速度
        # report(your_speed)

        # 主动限流
        # for chunk in ...:
        #     write_file(chunk)
        #     await waitForSpeedLimit()

        pass
