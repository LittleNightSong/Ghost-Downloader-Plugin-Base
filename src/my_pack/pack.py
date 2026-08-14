from app.models import FeaturePack, TaskParser, TaskOptions as TaskOptions, Task as Task


class MyParser(TaskParser):
    # 指定自己解析结果的优先级，数字越小，优先度越高
    # 官方各插件的优先级可参考 https://gd.xychr.com/zh/docs/dev/built-in-packs/
    priority = 40

    async def parse(self, options: TaskOptions) -> Task:
        # 真正的解析，返回一个 Task 对象
        ...

    def match(self, options: TaskOptions) -> bool:
        # 在真正调用 .parse 函数之前，应用先会调用 match 来判断这个 Parser 是否能够处理这个任务
        raise NotImplementedError

    def matchPassive(self, options: TaskOptions) -> bool:
        # 被动匹配，往往被调用与在剪贴板监听时收到的任务
        # 默认会调用. match 方法，但你可以重写让它更严格
        ...


class MyPack(FeaturePack):
    # 全局唯一的插件键名，注意：不可与已有的插件 ID 重复
    packId = "MyPack"

    # 在这里添加你自己的任务解析器（TaskParser）类型对象（注意：是类型对象，而不是实例化的对象）
    parsers = [MyParser]
