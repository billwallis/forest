from typing import Iterable

from forest.model import (
    Expression,
    Projection,
    Select,
    Table,
)
from forest.tokeniser import (
    Token,
    TokenType,
)


def _parse_projection(tokens: list[Token]) -> Projection:
    if len(tokens) == 1:
        return Projection(expression=tokens[0].value)
    elif len(tokens) == 3:
        assert tokens[1].type == TokenType.AS
        return Projection(expression=tokens[0].value, alias=str(tokens[2].value))
    else:
        raise ValueError(f"Unhandled projection tokens: {tokens}")  # pragma: no cover


def _parse_projections(tokens: list[Token]) -> list[Projection]:
    projections = []
    while True:
        chunk = []
        while (curr_token := tokens.pop(0)).type != TokenType.COMMA:
            chunk.append(curr_token)
            if len(tokens) == 0:
                break

        projections.append(_parse_projection(chunk))
        if len(tokens) == 0:
            break

    return projections


def _parse_from(tokens: list[Token]) -> Table:
    if len(tokens) == 1:
        return Table(name=str(tokens[0].value))
    elif len(tokens) == 3:
        assert tokens[1].type == TokenType.AS
        return Table(name=str(tokens[0].value), alias=str(tokens[2].value))
    else:
        raise ValueError(f"Unhandled FROM tokens: {tokens}")  # pragma: no cover


def _parse_select(tokens: list[Token]) -> Select:
    projection_tokens = []
    while (curr_token := tokens.pop(0)).type != TokenType.FROM:
        projection_tokens.append(curr_token)
        if len(tokens) == 0:
            break
    if len(tokens) == 0:
        return Select(
            columns=_parse_projections(projection_tokens),
        )

    from_tokens = []
    while (curr_token := tokens.pop(0)).type != TokenType.SEMICOLON:
        from_tokens.append(curr_token)
        if len(tokens) == 0:
            break
    if len(tokens) == 0:
        return Select(
            columns=_parse_projections(projection_tokens),
            from_=_parse_from(from_tokens),
        )
    else:
        raise NotImplementedError(f"Unhandled tokens remaining: {tokens}")



def parse(tokens: Iterable[Token]) -> Expression | None:
    ast_tokens = [
        token
        for token in tokens
        if 1 == 1
        and token.type != TokenType.SPACE
        and token.type != TokenType.NEWLINE
    ]

    if len(ast_tokens) == 0:
        return None

    if (curr_token := ast_tokens.pop(0)).type != TokenType.SELECT:
        raise NotImplementedError(
            f"Only SELECT statements are implemented, found {curr_token}"
        )

    return _parse_select(ast_tokens)
