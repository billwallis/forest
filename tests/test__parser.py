import pytest

from forest import model, parser, tokeniser


def _parse_sql(sql: str) -> model.Expression | None:
    return parser.parse(tokeniser.tokenise(sql))


@pytest.mark.parametrize(
    "sql, expected",
    [
        ("", None),
        (
            " select * from foo ",
            model.Select(
                columns=[model.Projection(expression="*")],
                from_=model.Table(name="foo"),
            ),
        ),
        (
            " select 123 as id ",
            model.Select(
                columns=[model.Projection(expression=123, alias="id"),],
            ),
        ),
        (
            "select 123 as id, 45.67 as cost, 'thing' as _p\nfrom foo as baz;",
            model.Select(
                columns=[
                    model.Projection(expression=123, alias="id"),
                    model.Projection(expression=45.67, alias="cost"),
                    model.Projection(expression="'thing'", alias="_p"),
                ],
                from_=model.Table(name="foo", alias="baz"),
            ),
        ),
    ],
)
def test__parser__can_parse_statements(
    sql: str,
    expected: model.Expression,
):
    assert _parse_sql(sql) == expected


def test__parser__raises_not_implemented_on_unknown_statements():
    with pytest.raises(NotImplementedError):
        _parse_sql("create table foo (id int)")
