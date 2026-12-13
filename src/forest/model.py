import abc
import dataclasses


class Expression(abc.ABC):
    pass


@dataclasses.dataclass
class Select(Expression):
    columns: list[Projection]
    from_: Table | None = dataclasses.field(default=None)


@dataclasses.dataclass
class Projection(Expression):
    expression: Expression | float | str
    alias: str | None = dataclasses.field(default=None)


@dataclasses.dataclass
class Table(Expression):
    name: str
    schema: str | None = dataclasses.field(default=None)
    database: str | None = dataclasses.field(default=None)
    alias: str | None = dataclasses.field(default=None)
