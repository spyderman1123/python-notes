"""面向对象进阶：用 property + __slots__ 写一个极简 ORM 模型，把知识点串起来。"""


class Field:
    """描述符：作为类属性存在时，能拦截实例属性的读写。"""

    def __init__(self, name: str = "") -> None:
        self.name = name

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return instance.__dict__.get(self.name)

    def __set__(self, instance, value):
        self.validate(value)
        instance.__dict__[self.name] = value

    def validate(self, value):
        pass


class StringField(Field):
    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError(f"{self.name} 必须是 str，收到 {type(value).__name__}")


class IntField(Field):
    def validate(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{self.name} 必须是 int，收到 {type(value).__name__}")


class Model:
    """子类只需声明字段，就能自动获得类型校验。"""

    __slots__ = ()          # 基类不给实例开 __dict__，子类自己定义

    def to_dict(self) -> dict:
        return {
            name: getattr(self, name)
            for cls in reversed(type(self).__mro__)
            for name, attr in vars(cls).items()
            if isinstance(attr, Field)
        }

    def __repr__(self) -> str:
        pairs = ", ".join(f"{k}={v!r}" for k, v in self.to_dict().items())
        return f"{type(self).__name__}({pairs})"


class User(Model):
    __slots__ = ("__dict__",)       # 字段值存在实例字典里，所以需要 __dict__

    name = StringField()
    age = IntField()

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


# ---------- property：把一个方法伪装成属性 ----------
class Temperature:
    def __init__(self, celsius: float = 0.0) -> None:
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("低于绝对零度")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:          # 只读派生属性
        return self._celsius * 9 / 5 + 32


# ---------- 魔术方法：让对象支持 ==、len、with ----------
class Inventory:
    def __init__(self, items: dict | None = None) -> None:
        self.items = dict(items or {})

    def __len__(self) -> int:
        return sum(self.items.values())

    def __contains__(self, name: str) -> bool:
        return name in self.items

    def __eq__(self, other) -> bool:
        if not isinstance(other, Inventory):
            return NotImplemented
        return self.items == other.items

    def __enter__(self):
        print("[inventory] 开仓")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("[inventory] 关仓，剩余", len(self))
        return False        # False 表示异常继续抛出


# ---------- MRO：谁的 __init__ 先执行 ----------
class A:
    def __init__(self):
        print("A.__init__")
        super().__init__()


class B(A):
    def __init__(self):
        print("B.__init__")
        super().__init__()


class C(A):
    def __init__(self):
        print("C.__init__")
        super().__init__()


class D(B, C):
    def __init__(self):
        print("D.__init__")
        super().__init__()


if __name__ == "__main__":
    print("=== 类型校验 ===")
    u = User("张三", 28)
    print(u)
    try:
        u.age = "二十八"
    except TypeError as e:
        print("拦截到:", e)

    print("\n=== property ===")
    t = Temperature(25)
    print("摄氏:", t.celsius, "华氏:", t.fahrenheit)
    t.celsius = 100
    print("摄氏:", t.celsius, "华氏:", t.fahrenheit)
    try:
        t.celsius = -300
    except ValueError as e:
        print("拦截到:", e)
    try:
        t.fahrenheit = 50        # 只有 getter 没有 setter
    except AttributeError as e:
        print("只读属性:", e)

    print("\n=== 魔术方法 + 上下文管理 ===")
    with Inventory({"苹果": 3, "梨": 2}) as inv:
        print("len:", len(inv))
        print("有无苹果:", "苹果" in inv)
        print("相等判断:", inv == Inventory({"苹果": 3, "梨": 2}))

    print("\n=== MRO ===")
    print("D.mro() =", [c.__name__ for c in D.mro()])
    D()
