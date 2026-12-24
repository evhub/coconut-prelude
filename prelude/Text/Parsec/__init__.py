#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f0cc96f

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Text/Parsec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec: monadic parser combinators with good error messages (the
parsec package).

A Parsec parser commits to an alternative as soon as it consumes input:
p <|> q only tries q if p failed without consuming anything, and try_(p)
makes p backtrack. Errors say where parsing failed, what was found, and
what was expected, as in Haskell:

    from prelude.Text.Parsec import *
    from prelude import operator <|>, operator <*, operator <$>

    number = (int <$> many1(digit)) <?> "number"
    numbers = sepBy(number, char(",")) <* eof
    parse(numbers, "", "1,22,333") == Right([1, 22, 333])
    str(parse(numbers, "input", "1,x").x)
    # 'input' (line 1, column 3):
    # unexpected "x"
    # expecting number

Parsers are data (a small interpreter runs them), so parsing never
overflows the stack however long the input or deep the grammar. A
recursive grammar refers to itself through lazy, which defers building
a parser until it runs:

    expr = lazy(() => number <|> between(char("("), char(")"), expr))

or, with do notation, where expr is then a parser rather than a function,

    @lazy
    @do
    async def expr() -> Parsec[Expr]:
        ...
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #36 (line in Coconut source)

from prelude.base.classes import Monadic  #38 (line in Coconut source)
from prelude.base.classes import asTypeOf  #38 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Ordering  #39 (line in Coconut source)
from prelude.base.types import compare  #39 (line in Coconut source)
from prelude.base.show import show  #50 (line in Coconut source)
from prelude.base.io import IO  #51 (line in Coconut source)
from prelude.base.io import putStrLn  #51 (line in Coconut source)
from prelude.Debug.Trace import trace  #52 (line in Coconut source)
from prelude.Data.Char import isSpace  #53 (line in Coconut source)
from prelude.Data.Char import isUpper  #53 (line in Coconut source)
from prelude.Data.Char import isLower  #53 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #53 (line in Coconut source)
from prelude.Data.Char import isAlpha  #53 (line in Coconut source)
from prelude.Data.Char import isDigit  #53 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #53 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #53 (line in Coconut source)


# Positions:


class SourcePos(_coconut.typing.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #68 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #72 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        sourceName: str  #68 (line in Coconut source)
        sourceLine: int  #68 (line in Coconut source)
        sourceColumn: int  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __str__(self) -> str:  #74 (line in Coconut source)
        return ((f'"{self.sourceName}" ' if self.sourceName else "")  #76 (line in Coconut source)
            + f"(line {self.sourceLine}, column {self.sourceColumn})")  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceName', 'sourceLine', 'sourceColumn'))  #75 (line in Coconut source)

SourceName = str  #81 (line in Coconut source)
Line = int  #82 (line in Coconut source)
Column = int  #83 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #85 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #86 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #87 (line in Coconut source)


def newPos(name: str, line: int, column: int) -> SourcePos:  #90 (line in Coconut source)
    """
    newPos :: SourceName -> Line -> Column -> SourcePos
    """  #93 (line in Coconut source)
    return SourcePos(name, line, column)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPos)  #90 (line in Coconut source)


def initialPos(name: str) -> SourcePos:  #97 (line in Coconut source)
    """
    initialPos :: SourceName -> SourcePos
    """  #100 (line in Coconut source)
    return SourcePos(name, 1, 1)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPos)  #97 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #104 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #104 (line in Coconut source)


def updatePosString(pos: SourcePos, s: str) -> SourcePos:  #108 (line in Coconut source)
    """
    updatePosString :: SourcePos -> String -> SourcePos
    -- the position after s, if s starts at pos (a tab moves to the next
    --  multiple of 8, plus 1)
    """  #113 (line in Coconut source)
    _coconut_where_newlines_0 = s.count("\n")  #115 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #116 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #117 (line in Coconut source)


    return SourcePos(pos.sourceName, pos.sourceLine + _coconut_where_newlines_0, reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #108 (line in Coconut source)


updatePosChar = updatePosString  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #123 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #130 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #137 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #144 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #151 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #151 (line in Coconut source)


class _State(_coconut.typing.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #158 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #164 (line in Coconut source)


    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        inp: T.Any  #158 (line in Coconut source)
        base: int  #158 (line in Coconut source)
        pos: SourcePos  #158 (line in Coconut source)
        start: int  #158 (line in Coconut source)
        user: T.Any  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #158 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #167 (line in Coconut source)
    """The position of the input at idx."""  #168 (line in Coconut source)
    if (isinstance)(st.inp, str):  #171 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #170 (line in Coconut source)
    return st.pos  #171 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #167 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #179 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #183 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #179 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #179 (line in Coconut source)
    else:  #179 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #179 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #179 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('msg',)  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        msg: str  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #184 (line in Coconut source)
class UnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('msg',)  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        msg: str  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #185 (line in Coconut source)
class Expect(_coconut_union_Message, _coconut.typing.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('msg',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        msg: str  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #186 (line in Coconut source)
class Msg(_coconut_union_Message, _coconut.typing.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('msg',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        msg: str  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #187 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    Message = SysUnExpect | UnExpect | Expect | Msg  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #179 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #179 (line in Coconut source)
    Message = _coconut_union_Message  #179 (line in Coconut source)

def messageString(m: Message) -> str:  #190 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #193 (line in Coconut source)
    return m.msg  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #197 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #197 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #205 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #209 (line in Coconut source)
    return type(m1) is type(m2)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #205 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


class _Err(_coconut.typing.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        index: int  #216 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #216 (line in Coconut source)
        state: _State  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #216 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #219 (line in Coconut source)
    return _Err(idx, (), st)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #219 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #222 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages  #223 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #224 (line in Coconut source)
        else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index  #225 (line in Coconut source)
        else e1 if e1.index > e2.index  #226 (line in Coconut source)
        else e2)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #222 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #231 (line in Coconut source)
# setExpectErrors: replace err's Expect messages with labels
    return _Err(  #233 (line in Coconut source)
        err.index,  #234 (line in Coconut source)
        tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (  #235 (line in Coconut source)
            tuple((Expect(l) for l in labels)) or (Expect(""),)),  #236 (line in Coconut source)
        err.state)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #231 (line in Coconut source)


class ParseError(_coconut.typing.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #242 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #247 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        errorPos: SourcePos  #242 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)

    def __str__(self) -> str:  #248 (line in Coconut source)
        return (str(self.errorPos) + ":" + showErrorMessages(self.messages))  #249 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #248 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #253 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #256 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #260 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #256 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #264 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #267 (line in Coconut source)
    return not err.messages  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #264 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #271 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #274 (line in Coconut source)
    return ParseError(pos, (msg,))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #271 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #278 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #281 (line in Coconut source)
    return ParseError(pos, ())  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #285 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #292 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(  #297 (line in Coconut source)
        messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #292 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #302 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #302 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #309 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #314 (line in Coconut source)
    return (  #315 (line in Coconut source)
        e1 if e1.messages and not e2.messages  #316 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #317 (line in Coconut source)
        else ParseError(  #318 (line in Coconut source)
            e1.errorPos, e1.messages + e2.messages  #319 (line in Coconut source)
        ) if e1.errorPos == e2.errorPos  #320 (line in Coconut source)
        else max(e1, e2, key=errorPos))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #309 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #325 (line in Coconut source)
# nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #325 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #330 (line in Coconut source)
    return ("" if not ms  #331 (line in Coconut source)
        else ms[0] if len(ms) == 1  #332 (line in Coconut source)
        else ", ".join(ms[:-1]) + " or " + ms[-1])  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #337 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #339 (line in Coconut source)


    if not _coconut_where_ms_0:  #338 (line in Coconut source)
        return ""  #338 (line in Coconut source)
    if not pre:  #338 (line in Coconut source)
        return _coconut_tail_call_of(_commas_or)(_coconut_where_ms_0)  #338 (line in Coconut source)
    return pre + " " + _commas_or(_coconut_where_ms_0)  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #337 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #342 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #346 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #351 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, SysUnExpect)]  #352 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, UnExpect)]  #353 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Expect)]  #354 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Msg)]  #355 (line in Coconut source)
    _coconut_where_show_sys_0 = (  #356 (line in Coconut source)
        "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input"))  #357 (line in Coconut source)


# Parsers:


    return (  #347 (line in Coconut source)
        (("\n") + (  #349 (line in Coconut source)
        "\n".join(_clean((_coconut_where_show_sys_0, _show_many("unexpected", _coconut_where_unexpect_0), _show_many("expecting", _coconut_where_expect_0), _show_many("", _coconut_where_other_0)))))) if  #348 (line in Coconut source)
        _coconut_where_ordered_0 else "unknown parse error")  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #342 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    if TYPE_CHECKING:  #364 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #364 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #364 (line in Coconut source)
    else:  #364 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #364 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #364 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        value: T.Any  #365 (line in Coconut source)
        index: int  #365 (line in Coconut source)
        state: _State  #365 (line in Coconut source)
        err: _Err  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #365 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.typing.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        err: _Err  #366 (line in Coconut source)
        consumed: bool  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #366 (line in Coconut source)


if TYPE_CHECKING:  #364 (line in Coconut source)
    _Reply = _Ok | _Error  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #364 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #364 (line in Coconut source)
    _Reply = _coconut_union__Reply  #364 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #402 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #405 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parsec: 'Parsec[_coconut.typing.Any]'  #369 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #369 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #374 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #369 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #369 (line in Coconut source)
    else:  #369 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Map', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #369 (line in Coconut source)

    @staticmethod  #387 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #388 (line in Coconut source)
        return _Pure(x)  #388 (line in Coconut source)


    @staticmethod  #390 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #391 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #391 (line in Coconut source)


    @staticmethod  #393 (line in Coconut source)
    def __empty__() -> Parsec:  #394 (line in Coconut source)
        return parserZero  #394 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #396 (line in Coconut source)
        return _Map(self, func)  #397 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #399 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #400 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
        return _Bind(self, func)  #403 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
        return _Alt(self, asParsec(other))  #406 (line in Coconut source)


    @_coconut_tco  #408 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #408 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #408 (line in Coconut source)


    @_coconut_tco  #410 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #410 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #410 (line in Coconut source)


#: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #369 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #369 (line in Coconut source)
if TYPE_CHECKING:  #375 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #375 (line in Coconut source)
        __match_args__ = ('run',)  #375 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #375 (line in Coconut source)
            raise _coconut.NotImplementedError()  #375 (line in Coconut source)
        @_coconut.property  #375 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #375 (line in Coconut source)
            raise _coconut.NotImplementedError()  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #375 (line in Coconut source)
        __slots__ = ()  #375 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #375 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    _coconut_is_data = True  #375 (line in Coconut source)
    __match_args__ = ('run',)  #375 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #375 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #375 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #375 (line in Coconut source)
    def __eq__(self, other):  #375 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #375 (line in Coconut source)
    def __hash__(self):  #375 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #375 (line in Coconut source)
    if not TYPE_CHECKING:  #375 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #375 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #375 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #375 (line in Coconut source)
if TYPE_CHECKING:  #376 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #376 (line in Coconut source)
        __match_args__ = ('x',)  #376 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #376 (line in Coconut source)
            raise _coconut.NotImplementedError()  #376 (line in Coconut source)
        @_coconut.property  #376 (line in Coconut source)
        def x(self) -> 'T.Any':  #376 (line in Coconut source)
            raise _coconut.NotImplementedError()  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #376 (line in Coconut source)
        __slots__ = ()  #376 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #376 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('x',)  #376 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        x: T.Any  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #376 (line in Coconut source)
if TYPE_CHECKING:  #377 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #377 (line in Coconut source)
        __match_args__ = ('thunk',)  #377 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #377 (line in Coconut source)
            raise _coconut.NotImplementedError()  #377 (line in Coconut source)
        @_coconut.property  #377 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #377 (line in Coconut source)
            raise _coconut.NotImplementedError()  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #377 (line in Coconut source)
        __slots__ = ()  #377 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('thunk',)  #377 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #377 (line in Coconut source)
if TYPE_CHECKING:  #378 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #378 (line in Coconut source)
        __match_args__ = ('p', 'func')  #378 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def p(self) -> 'Parsec':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #378 (line in Coconut source)
        __slots__ = ()  #378 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('p', 'func')  #378 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        p: Parsec  #378 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #378 (line in Coconut source)
if TYPE_CHECKING:  #379 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #379 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #379 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #379 (line in Coconut source)
            raise _coconut.NotImplementedError()  #379 (line in Coconut source)
        @_coconut.property  #379 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #379 (line in Coconut source)
            raise _coconut.NotImplementedError()  #379 (line in Coconut source)
        @_coconut.property  #379 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #379 (line in Coconut source)
            raise _coconut.NotImplementedError()  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #379 (line in Coconut source)
        __slots__ = ()  #379 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #379 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #379 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #379 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        mapped: Parsec  #379 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #379 (line in Coconut source)
if TYPE_CHECKING:  #380 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #380 (line in Coconut source)
        __match_args__ = ('left', 'right')  #380 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #380 (line in Coconut source)
            raise _coconut.NotImplementedError()  #380 (line in Coconut source)
        @_coconut.property  #380 (line in Coconut source)
        def left(self) -> 'Parsec':  #380 (line in Coconut source)
            raise _coconut.NotImplementedError()  #380 (line in Coconut source)
        @_coconut.property  #380 (line in Coconut source)
        def right(self) -> 'Parsec':  #380 (line in Coconut source)
            raise _coconut.NotImplementedError()  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #380 (line in Coconut source)
        __slots__ = ()  #380 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ('left', 'right')  #380 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #380 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #380 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        left: Parsec  #380 (line in Coconut source)
        right: Parsec  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #380 (line in Coconut source)
if TYPE_CHECKING:  #381 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #381 (line in Coconut source)
        __match_args__ = ('inner',)  #381 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #381 (line in Coconut source)
            raise _coconut.NotImplementedError()  #381 (line in Coconut source)
        @_coconut.property  #381 (line in Coconut source)
        def inner(self) -> 'Parsec':  #381 (line in Coconut source)
            raise _coconut.NotImplementedError()  #381 (line in Coconut source)
else:  #381 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #381 (line in Coconut source)
        __slots__ = ()  #381 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('inner',)  #381 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #381 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #381 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        inner: Parsec  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #381 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #382 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #382 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #382 (line in Coconut source)
        __slots__ = ()  #382 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #382 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #382 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        labelled: Parsec  #382 (line in Coconut source)
        labels: T.Tuple[str, ...]  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #382 (line in Coconut source)
if TYPE_CHECKING:  #383 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #383 (line in Coconut source)
        __match_args__ = ('ahead',)  #383 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #383 (line in Coconut source)
            raise _coconut.NotImplementedError()  #383 (line in Coconut source)
        @_coconut.property  #383 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #383 (line in Coconut source)
            raise _coconut.NotImplementedError()  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #383 (line in Coconut source)
        __slots__ = ()  #383 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #383 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('ahead',)  #383 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #383 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #383 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        ahead: Parsec  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #383 (line in Coconut source)
if TYPE_CHECKING:  #384 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #384 (line in Coconut source)
        __match_args__ = ('repeated',)  #384 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #384 (line in Coconut source)
            raise _coconut.NotImplementedError()  #384 (line in Coconut source)
        @_coconut.property  #384 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #384 (line in Coconut source)
            raise _coconut.NotImplementedError()  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #384 (line in Coconut source)
        __slots__ = ()  #384 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('repeated',)  #384 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #384 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #384 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        repeated: Parsec  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #384 (line in Coconut source)

if TYPE_CHECKING:  #369 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Map, _Alt, _Try, _Label, _LookAhead, _Many)  #369 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #369 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #369 (line in Coconut source)

Parser = Parsec  #414 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #417 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #425 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, parserZero)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #425 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #433 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #433 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #438 (line in Coconut source)
    return _Lazy(thunk)  #439 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _succeed and _fail
# pop the frames off again, each one turning its child's reply into its
# own. They call each other in tail position, so Coconut's TCO runs them as
# a loop, and the stack is a linked list of (frame, rest) pairs. The most
# common nodes and frames come first, since a match tries them in order.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #433 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #450 (line in Coconut source)
    __slots__ = ()  #450 (line in Coconut source)
    if TYPE_CHECKING:  #450 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #450 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #450 (line in Coconut source)
    else:  #450 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #450 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #450 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #451 (line in Coconut source)
    __slots__ = ()  #451 (line in Coconut source)
    _coconut_is_data = True  #451 (line in Coconut source)
    __match_args__ = ('func', 'start')  #451 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #451 (line in Coconut source)
    def __eq__(self, other):  #451 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #451 (line in Coconut source)
    def __hash__(self):  #451 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #451 (line in Coconut source)
    if not TYPE_CHECKING:  #451 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #451 (line in Coconut source)
        start: int  #451 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #451 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #451 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #451 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #451 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #451 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #451 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #451 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #451 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.typing.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #452 (line in Coconut source)
    __slots__ = ()  #452 (line in Coconut source)
    _coconut_is_data = True  #452 (line in Coconut source)
    __match_args__ = ('func',)  #452 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #452 (line in Coconut source)
    def __eq__(self, other):  #452 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #452 (line in Coconut source)
    def __hash__(self):  #452 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #452 (line in Coconut source)
    if not TYPE_CHECKING:  #452 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #452 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #452 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #452 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #452 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #452 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #452 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #452 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #452 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #452 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #453 (line in Coconut source)
    __slots__ = ()  #453 (line in Coconut source)
    _coconut_is_data = True  #453 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #453 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #453 (line in Coconut source)
    def __eq__(self, other):  #453 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #453 (line in Coconut source)
    def __hash__(self):  #453 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #453 (line in Coconut source)
    if not TYPE_CHECKING:  #453 (line in Coconut source)
        start: int  #453 (line in Coconut source)
        mid: int  #453 (line in Coconut source)
        err: _Err  #453 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #453 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #453 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #453 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #453 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #453 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #453 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #453 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #453 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #454 (line in Coconut source)
    __slots__ = ()  #454 (line in Coconut source)
    _coconut_is_data = True  #454 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #454 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #454 (line in Coconut source)
    def __eq__(self, other):  #454 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #454 (line in Coconut source)
    def __hash__(self):  #454 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        right: Parsec  #454 (line in Coconut source)
        start: int  #454 (line in Coconut source)
        state: _State  #454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #454 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #454 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #454 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #455 (line in Coconut source)
    __slots__ = ()  #455 (line in Coconut source)
    _coconut_is_data = True  #455 (line in Coconut source)
    __match_args__ = ('start', 'err')  #455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #455 (line in Coconut source)
    def __eq__(self, other):  #455 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #455 (line in Coconut source)
    def __hash__(self):  #455 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        start: int  #455 (line in Coconut source)
        err: _Err  #455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #455 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #455 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #456 (line in Coconut source)
    __slots__ = ()  #456 (line in Coconut source)
    _coconut_is_data = True  #456 (line in Coconut source)
    __match_args__ = ()  #456 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #456 (line in Coconut source)
    def __eq__(self, other):  #456 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #456 (line in Coconut source)
    def __hash__(self):  #456 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #456 (line in Coconut source)
    if not TYPE_CHECKING:  #456 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #456 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #456 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #456 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #456 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #456 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #456 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #457 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    _coconut_is_data = True  #457 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #457 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #457 (line in Coconut source)
    def __eq__(self, other):  #457 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #457 (line in Coconut source)
    def __hash__(self):  #457 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #457 (line in Coconut source)
    if not TYPE_CHECKING:  #457 (line in Coconut source)
        labels: T.Tuple[str, ...]  #457 (line in Coconut source)
        start: int  #457 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #457 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #457 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #457 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #457 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #457 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #457 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #457 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #457 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #458 (line in Coconut source)
    __slots__ = ()  #458 (line in Coconut source)
    _coconut_is_data = True  #458 (line in Coconut source)
    __match_args__ = ('start', 'state')  #458 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #458 (line in Coconut source)
    def __eq__(self, other):  #458 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #458 (line in Coconut source)
    def __hash__(self):  #458 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #458 (line in Coconut source)
    if not TYPE_CHECKING:  #458 (line in Coconut source)
        start: int  #458 (line in Coconut source)
        state: _State  #458 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #458 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #458 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #458 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #458 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #458 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #458 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #458 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #458 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #459 (line in Coconut source)
    __slots__ = ()  #459 (line in Coconut source)
    _coconut_is_data = True  #459 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #459 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #459 (line in Coconut source)
    def __eq__(self, other):  #459 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #459 (line in Coconut source)
    def __hash__(self):  #459 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #459 (line in Coconut source)
    if not TYPE_CHECKING:  #459 (line in Coconut source)
        repeated: Parsec  #459 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #459 (line in Coconut source)
        start: int  #459 (line in Coconut source)
        state: _State  #459 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #459 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #459 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #459 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #459 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #459 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #459 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #459 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #459 (line in Coconut source)


if TYPE_CHECKING:  #450 (line in Coconut source)
    _Frame = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #450 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #450 (line in Coconut source)
    _Frame = _coconut_union__Frame  #450 (line in Coconut source)

if TYPE_CHECKING:  #462 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #462 (line in Coconut source)
else:  #462 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #462 (line in Coconut source)



@_coconut_tco  #465 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #465 (line in Coconut source)
    while True:  #465 (line in Coconut source)
        _coconut_case_match_to_0 = node  #466 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #467 (line in Coconut source)
        if TYPE_CHECKING:  #467 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #467 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #467 (line in Coconut source)
            run = _coconut_sentinel  #467 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #467 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #467 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #467 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #467 (line in Coconut source)
                _coconut_case_match_check_0 = True  #467 (line in Coconut source)
        if _coconut_case_match_check_0:  #467 (line in Coconut source)
            run = _coconut_match_set_name_run  #467 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #467 (line in Coconut source)
            reply = run(st, idx)  #468 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #471 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #470 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Error, reply), stack)  #472 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #474 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #474 (line in Coconut source)
                p = _coconut_sentinel  #474 (line in Coconut source)
                func = _coconut_sentinel  #474 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #474 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #474 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #474 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #474 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[1]  #474 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #474 (line in Coconut source)
            if _coconut_case_match_check_0:  #474 (line in Coconut source)
                p = _coconut_match_set_name_p  #474 (line in Coconut source)
                func = _coconut_match_set_name_func  #474 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #474 (line in Coconut source)
                try:  #475 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #475 (line in Coconut source)
                except _coconut.NameError:  #475 (line in Coconut source)
                    _coconut_tre_check_0 = False  #475 (line in Coconut source)
                if _coconut_tre_check_0:  #475 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #475 (line in Coconut source)
                    continue  #475 (line in Coconut source)
                else:  #475 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #475 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #476 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #476 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #476 (line in Coconut source)
                mapped = _coconut_sentinel  #476 (line in Coconut source)
                func = _coconut_sentinel  #476 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Map):  #476 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Map, '_Map', 2)  #476 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #476 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_2[0]  #476 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2[1]  #476 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #476 (line in Coconut source)
            if _coconut_case_match_check_0:  #476 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #476 (line in Coconut source)
                func = _coconut_match_set_name_func  #476 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #476 (line in Coconut source)
                try:  #477 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #477 (line in Coconut source)
                except _coconut.NameError:  #477 (line in Coconut source)
                    _coconut_tre_check_0 = False  #477 (line in Coconut source)
                if _coconut_tre_check_0:  #477 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #477 (line in Coconut source)
                    continue  #477 (line in Coconut source)
                else:  #477 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #477 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #478 (line in Coconut source)
            if TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #478 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #478 (line in Coconut source)
                x = _coconut_sentinel  #478 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #478 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #478 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #478 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #478 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #478 (line in Coconut source)
            if _coconut_case_match_check_0:  #478 (line in Coconut source)
                x = _coconut_match_set_name_x  #478 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #478 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #479 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #480 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #480 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #480 (line in Coconut source)
                left = _coconut_sentinel  #480 (line in Coconut source)
                right = _coconut_sentinel  #480 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #480 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #480 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #480 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #480 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #480 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #480 (line in Coconut source)
            if _coconut_case_match_check_0:  #480 (line in Coconut source)
                left = _coconut_match_set_name_left  #480 (line in Coconut source)
                right = _coconut_match_set_name_right  #480 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #480 (line in Coconut source)
                try:  #481 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #481 (line in Coconut source)
                except _coconut.NameError:  #481 (line in Coconut source)
                    _coconut_tre_check_0 = False  #481 (line in Coconut source)
                if _coconut_tre_check_0:  #481 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #481 (line in Coconut source)
                    continue  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #481 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #482 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #482 (line in Coconut source)
                labelled = _coconut_sentinel  #482 (line in Coconut source)
                labels = _coconut_sentinel  #482 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #482 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #482 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #482 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_5[0]  #482 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #482 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #482 (line in Coconut source)
            if _coconut_case_match_check_0:  #482 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #482 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #482 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #482 (line in Coconut source)
                try:  #483 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #483 (line in Coconut source)
                except _coconut.NameError:  #483 (line in Coconut source)
                    _coconut_tre_check_0 = False  #483 (line in Coconut source)
                if _coconut_tre_check_0:  #483 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #483 (line in Coconut source)
                    continue  #483 (line in Coconut source)
                else:  #483 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #483 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #484 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #484 (line in Coconut source)
                repeated = _coconut_sentinel  #484 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #484 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #484 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #484 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_6[0]  #484 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #484 (line in Coconut source)
            if _coconut_case_match_check_0:  #484 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #484 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #484 (line in Coconut source)
                try:  #485 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #485 (line in Coconut source)
                except _coconut.NameError:  #485 (line in Coconut source)
                    _coconut_tre_check_0 = False  #485 (line in Coconut source)
                if _coconut_tre_check_0:  #485 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #485 (line in Coconut source)
                    continue  #485 (line in Coconut source)
                else:  #485 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #485 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #486 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #486 (line in Coconut source)
                thunk = _coconut_sentinel  #486 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #486 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #486 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #486 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_7[0]  #486 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #486 (line in Coconut source)
            if _coconut_case_match_check_0:  #486 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #486 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #486 (line in Coconut source)
                try:  #487 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #487 (line in Coconut source)
                except _coconut.NameError:  #487 (line in Coconut source)
                    _coconut_tre_check_0 = False  #487 (line in Coconut source)
                if _coconut_tre_check_0:  #487 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #487 (line in Coconut source)
                    continue  #487 (line in Coconut source)
                else:  #487 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #487 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #488 (line in Coconut source)
            if TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #488 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #488 (line in Coconut source)
                inner = _coconut_sentinel  #488 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #488 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #488 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #488 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #488 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #488 (line in Coconut source)
            if _coconut_case_match_check_0:  #488 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #488 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #488 (line in Coconut source)
                try:  #489 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #489 (line in Coconut source)
                except _coconut.NameError:  #489 (line in Coconut source)
                    _coconut_tre_check_0 = False  #489 (line in Coconut source)
                if _coconut_tre_check_0:  #489 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #489 (line in Coconut source)
                    continue  #489 (line in Coconut source)
                else:  #489 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #489 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #490 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #490 (line in Coconut source)
                ahead = _coconut_sentinel  #490 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #490 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #490 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #490 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_9[0]  #490 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #490 (line in Coconut source)
            if _coconut_case_match_check_0:  #490 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #490 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #490 (line in Coconut source)
                try:  #491 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #491 (line in Coconut source)
                except _coconut.NameError:  #491 (line in Coconut source)
                    _coconut_tre_check_0 = False  #491 (line in Coconut source)
                if _coconut_tre_check_0:  #491 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #491 (line in Coconut source)
                    continue  #491 (line in Coconut source)
                else:  #491 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #491 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Map) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #466 (line in Coconut source)
                    _coconut.match_already_handled()  #466 (line in Coconut source)
                else:  #466 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #466 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #466 (line in Coconut source)
                try: assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead))  #466 (line in Coconut source)
                finally: pass  #466 (line in Coconut source)
        return None  #465 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #465 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #465 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #494 (line in Coconut source)
    while True:  #494 (line in Coconut source)
        if not stack:  #495 (line in Coconut source)
            return ok  #496 (line in Coconut source)
        frame: _Frame = stack[0]  #497 (line in Coconut source)
        above = stack[1]  #498 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #499 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #500 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #500 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #500 (line in Coconut source)
            func = _coconut_sentinel  #500 (line in Coconut source)
            start = _coconut_sentinel  #500 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #500 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #500 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #500 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #500 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10[1]  #500 (line in Coconut source)
                _coconut_case_match_check_1 = True  #500 (line in Coconut source)
        if _coconut_case_match_check_1:  #500 (line in Coconut source)
            func = _coconut_match_set_name_func  #500 (line in Coconut source)
            start = _coconut_match_set_name_start  #500 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #500 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #501 (line in Coconut source)
                asParsec(func(ok.value)),  #502 (line in Coconut source)
                ok.index,  #503 (line in Coconut source)
                ok.state,  #504 (line in Coconut source)
                (_ThenK(start, ok.index, ok.err), above))  #505 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #507 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #507 (line in Coconut source)
                func = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _MapK):  #507 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _MapK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _MapK, '_MapK', 1)  #507 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #507 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11[0]  #507 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #507 (line in Coconut source)
            if _coconut_case_match_check_1:  #507 (line in Coconut source)
                func = _coconut_match_set_name_func  #507 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #507 (line in Coconut source)
                try:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #508 (line in Coconut source)
                except _coconut.NameError:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = False  #508 (line in Coconut source)
                if _coconut_tre_check_0:  #508 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.err), above,)  #508 (line in Coconut source)
                    continue  #508 (line in Coconut source)
                else:  #508 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.err), above)  #508 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #509 (line in Coconut source)
            if TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #509 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_sentinel  #509 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_sentinel  #509 (line in Coconut source)
                mid = _coconut_sentinel  #509 (line in Coconut source)
                first_err = _coconut_sentinel  #509 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #509 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #509 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #509 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_12[1]  #509 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_match_temp_12[2]  #509 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #509 (line in Coconut source)
            if _coconut_case_match_check_1:  #509 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #509 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #509 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #509 (line in Coconut source)
                try:  #511 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #511 (line in Coconut source)
                except _coconut.NameError:  #511 (line in Coconut source)
                    _coconut_tre_check_0 = False  #511 (line in Coconut source)
                if _coconut_tre_check_0:  #511 (line in Coconut source)
                    (ok, stack,) = (  #511 (line in Coconut source)
                        _Ok(  #512 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #513 (line in Coconut source)
                        ) if ok.index == mid else ok,  #514 (line in Coconut source)
                        above,)  #515 (line in Coconut source)
                    continue  #511 (line in Coconut source)
                else:  #511 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #511 (line in Coconut source)
                        _Ok(  #512 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #513 (line in Coconut source)
                        ) if ok.index == mid else ok,  #514 (line in Coconut source)
                        above)  #515 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #517 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #517 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 3)  #517 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #517 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #517 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #517 (line in Coconut source)
                try:  #518 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #518 (line in Coconut source)
                except _coconut.NameError:  #518 (line in Coconut source)
                    _coconut_tre_check_0 = False  #518 (line in Coconut source)
                if _coconut_tre_check_0:  #518 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #518 (line in Coconut source)
                    continue  #518 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #518 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #519 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #519 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_sentinel  #519 (line in Coconut source)
                start = _coconut_sentinel  #519 (line in Coconut source)
                left_err = _coconut_sentinel  #519 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #519 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #519 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #519 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_14[0]  #519 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_match_temp_14[1]  #519 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #519 (line in Coconut source)
            if _coconut_case_match_check_1:  #519 (line in Coconut source)
                start = _coconut_match_set_name_start  #519 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #519 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #519 (line in Coconut source)
                try:  #520 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #520 (line in Coconut source)
                except _coconut.NameError:  #520 (line in Coconut source)
                    _coconut_tre_check_0 = False  #520 (line in Coconut source)
                if _coconut_tre_check_0:  #520 (line in Coconut source)
                    (ok, stack,) = (  #520 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #521 (line in Coconut source)
                        above,)  #522 (line in Coconut source)
                    continue  #520 (line in Coconut source)
                else:  #520 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #520 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #521 (line in Coconut source)
                        above)  #522 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #524 (line in Coconut source)
            if TYPE_CHECKING:  #524 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #524 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #524 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #524 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #524 (line in Coconut source)
                repeated = _coconut_sentinel  #524 (line in Coconut source)
                items = _coconut_sentinel  #524 (line in Coconut source)
                start = _coconut_sentinel  #524 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #524 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #524 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #524 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_15[0]  #524 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_15[1]  #524 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_15[2]  #524 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #524 (line in Coconut source)
            if _coconut_case_match_check_1:  #524 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #524 (line in Coconut source)
                items = _coconut_match_set_name_items  #524 (line in Coconut source)
                start = _coconut_match_set_name_start  #524 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #524 (line in Coconut source)
                if ok.index == start:  #525 (line in Coconut source)
                    raise ValueError(  #526 (line in Coconut source)
                        "Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #527 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #529 (line in Coconut source)
                    repeated,  #530 (line in Coconut source)
                    ok.index,  #531 (line in Coconut source)
                    ok.state,  #532 (line in Coconut source)
                    (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #533 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #535 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #535 (line in Coconut source)
                labels = _coconut_sentinel  #535 (line in Coconut source)
                start = _coconut_sentinel  #535 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #535 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #535 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #535 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_16[0]  #535 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_16[1]  #535 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #535 (line in Coconut source)
            if _coconut_case_match_check_1:  #535 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #535 (line in Coconut source)
                start = _coconut_match_set_name_start  #535 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #535 (line in Coconut source)
                try:  #536 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #536 (line in Coconut source)
                except _coconut.NameError:  #536 (line in Coconut source)
                    _coconut_tre_check_0 = False  #536 (line in Coconut source)
                if _coconut_tre_check_0:  #536 (line in Coconut source)
                    (ok, stack,) = (  #536 (line in Coconut source)
                        ok._replace(  #537 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #538 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #539 (line in Coconut source)
                        above,)  #540 (line in Coconut source)
                    continue  #536 (line in Coconut source)
                else:  #536 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #536 (line in Coconut source)
                        ok._replace(  #537 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #538 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #539 (line in Coconut source)
                        above)  #540 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #542 (line in Coconut source)
            if TYPE_CHECKING:  #542 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #542 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TryK):  #542 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TryK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _TryK, '_TryK', 0)  #542 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #542 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #542 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #542 (line in Coconut source)
                try:  #543 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #543 (line in Coconut source)
                except _coconut.NameError:  #543 (line in Coconut source)
                    _coconut_tre_check_0 = False  #543 (line in Coconut source)
                if _coconut_tre_check_0:  #543 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #543 (line in Coconut source)
                    continue  #543 (line in Coconut source)
                else:  #543 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #543 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #544 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #544 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #544 (line in Coconut source)
                start = _coconut_sentinel  #544 (line in Coconut source)
                st = _coconut_sentinel  #544 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #544 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #544 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #544 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18[0]  #544 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_18[1]  #544 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #544 (line in Coconut source)
            if _coconut_case_match_check_1:  #544 (line in Coconut source)
                start = _coconut_match_set_name_start  #544 (line in Coconut source)
                st = _coconut_match_set_name_st  #544 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #544 (line in Coconut source)
                try:  #545 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #545 (line in Coconut source)
                except _coconut.NameError:  #545 (line in Coconut source)
                    _coconut_tre_check_0 = False  #545 (line in Coconut source)
                if _coconut_tre_check_0:  #545 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _unknown(start, st)), above,)  #545 (line in Coconut source)
                    continue  #545 (line in Coconut source)
                else:  #545 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _unknown(start, st)), above)  #545 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _BindK) or _coconut.isinstance(_coconut_case_match_to_1, _MapK) or _coconut.isinstance(_coconut_case_match_to_1, _ThenK) or _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_1, _ManyK) or _coconut.isinstance(_coconut_case_match_to_1, _LabelK) or _coconut.isinstance(_coconut_case_match_to_1, _TryK) or _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #499 (line in Coconut source)
                    _coconut.match_already_handled()  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #499 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #499 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _LabelK, _TryK, _LookAheadK))  #499 (line in Coconut source)
                finally: pass  #499 (line in Coconut source)
        return None  #494 (line in Coconut source)
_coconut_recursive_func_1 = _succeed  #494 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #494 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _fail(error: _Error, stack: _Stack) -> _Reply:  #548 (line in Coconut source)
    while True:  #548 (line in Coconut source)
        if not stack:  #549 (line in Coconut source)
            return error  #550 (line in Coconut source)
        frame: _Frame = stack[0]  #551 (line in Coconut source)
        above = stack[1]  #552 (line in Coconut source)
        if error.consumed:  #553 (line in Coconut source)
# only try_ catches an error after input was consumed
            try:  #555 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #555 (line in Coconut source)
            except _coconut.NameError:  #555 (line in Coconut source)
                _coconut_tre_check_0 = False  #555 (line in Coconut source)
            if _coconut_tre_check_0:  #555 (line in Coconut source)
                (error, stack,) = (  #555 (line in Coconut source)
                    _Error(error.err, False) if (isinstance)(frame, _TryK) else error, above,)  #556 (line in Coconut source)
                continue  #555 (line in Coconut source)
            else:  #555 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(  #555 (line in Coconut source)
                    _Error(error.err, False) if (isinstance)(frame, _TryK) else error, above)  #556 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #558 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #559 (line in Coconut source)
        if TYPE_CHECKING:  #559 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #559 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #559 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_sentinel  #559 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_sentinel  #559 (line in Coconut source)
            start = _coconut_sentinel  #559 (line in Coconut source)
            mid = _coconut_sentinel  #559 (line in Coconut source)
            then_err = _coconut_sentinel  #559 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #559 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ThenK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #559 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #559 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #559 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_19[1]  #559 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_match_temp_19[2]  #559 (line in Coconut source)
                _coconut_case_match_check_2 = True  #559 (line in Coconut source)
        if _coconut_case_match_check_2:  #559 (line in Coconut source)
            start = _coconut_match_set_name_start  #559 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #559 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #559 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #559 (line in Coconut source)
            try:  #560 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #560 (line in Coconut source)
            except _coconut.NameError:  #560 (line in Coconut source)
                _coconut_tre_check_0 = False  #560 (line in Coconut source)
            if _coconut_tre_check_0:  #560 (line in Coconut source)
                (error, stack,) = (_Error(_merge(then_err, error.err), mid > start), above,)  #560 (line in Coconut source)
                continue  #560 (line in Coconut source)
            else:  #560 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(_merge(then_err, error.err), mid > start), above)  #560 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #561 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #561 (line in Coconut source)
                right = _coconut_sentinel  #561 (line in Coconut source)
                start = _coconut_sentinel  #561 (line in Coconut source)
                st = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #561 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #561 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #561 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[0]  #561 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_20[1]  #561 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_20[2]  #561 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #561 (line in Coconut source)
            if _coconut_case_match_check_2:  #561 (line in Coconut source)
                right = _coconut_match_set_name_right  #561 (line in Coconut source)
                start = _coconut_match_set_name_start  #561 (line in Coconut source)
                st = _coconut_match_set_name_st  #561 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #561 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(start, error.err), above))  #562 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #563 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_sentinel  #563 (line in Coconut source)
                else_err = _coconut_sentinel  #563 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #563 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _OrElseK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #563 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #563 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_match_temp_21[1]  #563 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #563 (line in Coconut source)
            if _coconut_case_match_check_2:  #563 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #563 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #563 (line in Coconut source)
                try:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #564 (line in Coconut source)
                except _coconut.NameError:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = False  #564 (line in Coconut source)
                if _coconut_tre_check_0:  #564 (line in Coconut source)
                    (error, stack,) = (_Error(_merge(else_err, error.err), False), above,)  #564 (line in Coconut source)
                    continue  #564 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_merge(else_err, error.err), False), above)  #564 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #565 (line in Coconut source)
            if TYPE_CHECKING:  #565 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #565 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #565 (line in Coconut source)
                labels = _coconut_sentinel  #565 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #565 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LabelK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #565 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #565 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_22[0]  #565 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #565 (line in Coconut source)
            if _coconut_case_match_check_2:  #565 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #565 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #565 (line in Coconut source)
                try:  #566 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #566 (line in Coconut source)
                except _coconut.NameError:  #566 (line in Coconut source)
                    _coconut_tre_check_0 = False  #566 (line in Coconut source)
                if _coconut_tre_check_0:  #566 (line in Coconut source)
                    (error, stack,) = (_Error(_set_expect(error.err, labels), False), above,)  #566 (line in Coconut source)
                    continue  #566 (line in Coconut source)
                else:  #566 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_set_expect(error.err, labels), False), above)  #566 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #567 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #567 (line in Coconut source)
                items = _coconut_sentinel  #567 (line in Coconut source)
                start = _coconut_sentinel  #567 (line in Coconut source)
                st = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #567 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ManyK and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #567 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #567 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_23[1]  #567 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_23[2]  #567 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_23[3]  #567 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #567 (line in Coconut source)
            if _coconut_case_match_check_2:  #567 (line in Coconut source)
                items = _coconut_match_set_name_items  #567 (line in Coconut source)
                start = _coconut_match_set_name_start  #567 (line in Coconut source)
                st = _coconut_match_set_name_st  #567 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #567 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(_unroll(items), start, st, error.err), above)  #568 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #569 (line in Coconut source)
            try:  #570 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #570 (line in Coconut source)
            except _coconut.NameError:  #570 (line in Coconut source)
                _coconut_tre_check_0 = False  #570 (line in Coconut source)
            if _coconut_tre_check_0:  #570 (line in Coconut source)
                (error, stack,) = (error, above,)  #570 (line in Coconut source)
                continue  #570 (line in Coconut source)
            else:  #570 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(error, above)  #570 (line in Coconut source)

        return None  #548 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #548 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #548 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #573 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #574 (line in Coconut source)
    return (  #575 (line in Coconut source)
        (list)(  #581 (line in Coconut source)
        (reversed)(  #580 (line in Coconut source)
        (list)(  #579 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #578 (line in Coconut source)
        (takewhile)(bool,  #577 (line in Coconut source)
        iterate(_coconut.operator.itemgetter((1)), items)))))))  #576 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #573 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #588 (line in Coconut source)
def runParser(  #588 (line in Coconut source)
    p: Parsec[_coconut_typevar_A_3],  #589 (line in Coconut source)
    state: T.Any,  #590 (line in Coconut source)
    name: str,  #591 (line in Coconut source)
    inp: T.Any  #592 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_3]:  #593 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #598 (line in Coconut source)
    source = inp.decode("latin-1") if (isinstance)(inp, bytes) else inp  #599 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #600 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #601 (line in Coconut source)
    if TYPE_CHECKING:  #601 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #601 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #601 (line in Coconut source)
        x = _coconut_sentinel  #601 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #601 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ok and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #601 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #601 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #601 (line in Coconut source)
            _coconut_case_match_check_3 = True  #601 (line in Coconut source)
    if _coconut_case_match_check_3:  #601 (line in Coconut source)
        x = _coconut_match_set_name_x  #601 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #601 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #602 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #603 (line in Coconut source)
        if TYPE_CHECKING:  #603 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #603 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #603 (line in Coconut source)
            err = _coconut_sentinel  #603 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #603 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Error and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #603 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #603 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_25[0]  #603 (line in Coconut source)
                _coconut_case_match_check_3 = True  #603 (line in Coconut source)
        if _coconut_case_match_check_3:  #603 (line in Coconut source)
            err = _coconut_match_set_name_err  #603 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #603 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #604 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #600 (line in Coconut source)
        if TYPE_CHECKING:  #600 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #600 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #600 (line in Coconut source)
                _coconut.match_already_handled()  #600 (line in Coconut source)
            else:  #600 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #600 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #600 (line in Coconut source)

    raise TypeError("not a reply")  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #588 (line in Coconut source)


runP = runParser  #608 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #611 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #611 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #618 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #622 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #623 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #624 (line in Coconut source)
    if TYPE_CHECKING:  #624 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #624 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #624 (line in Coconut source)
        x = _coconut_sentinel  #624 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right):  #624 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #624 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #624 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #624 (line in Coconut source)
            _coconut_case_match_check_4 = True  #624 (line in Coconut source)
    if _coconut_case_match_check_4:  #624 (line in Coconut source)
        x = _coconut_match_set_name_x  #624 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #624 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #625 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #626 (line in Coconut source)
        if TYPE_CHECKING:  #626 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #626 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #626 (line in Coconut source)
            err = _coconut_sentinel  #626 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left):  #626 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #626 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #626 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #626 (line in Coconut source)
                _coconut_case_match_check_4 = True  #626 (line in Coconut source)
        if _coconut_case_match_check_4:  #626 (line in Coconut source)
            err = _coconut_match_set_name_err  #626 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #626 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #627 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #623 (line in Coconut source)
        if TYPE_CHECKING:  #623 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #623 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #623 (line in Coconut source)
                _coconut.match_already_handled()  #623 (line in Coconut source)
            else:  #623 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #623 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #623 (line in Coconut source)

    raise TypeError("not an Either")  #628 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #618 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #634 (line in Coconut source)
# how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #634 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #639 (line in Coconut source)
# how Haskell shows a Char
    if (isinstance)(c, str) and len(c) == 1:  #641 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #641 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #639 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #644 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #647 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #644 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #651 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #657 (line in Coconut source)


    return (  #652 (line in Coconut source)
        _Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st))  #653 (line in Coconut source)
        if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0])  #654 (line in Coconut source)
        else _Error(_Err(idx, (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),), st), False))  #655 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #651 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #660 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #665 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #660 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #669 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #670 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #670 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #670 (line in Coconut source)
        _show_token, const, s, st, idx)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #669 (line in Coconut source)


def _tokens(  #675 (line in Coconut source)
    show_tokens: _coconut.typing.Callable[[T.Any], str],  #676 (line in Coconut source)
    next_pos: T.Any,  #677 (line in Coconut source)
    toks: T.Any,  #678 (line in Coconut source)
    st: _State,  #679 (line in Coconut source)
    idx: int  #680 (line in Coconut source)
    ) -> _Reply:  #681 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #687 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #688 (line in Coconut source)
    _coconut_where_matched_0 = next(  #689 (line in Coconut source)
        (i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #690 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #692 (line in Coconut source)


    return (  #682 (line in Coconut source)
        _Ok(toks, _coconut_where_end_0, st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0), _unknown(_coconut_where_end_0, st))  #683 (line in Coconut source)
        if _coconut_where_matched_0 == len(toks)  #684 (line in Coconut source)
        else _Error(_Err(idx, (SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""), Expect(show_tokens(toks))), st), _coconut_where_matched_0 > 0))  #685 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #675 (line in Coconut source)


def tokens(  #695 (line in Coconut source)
    showTokens: _coconut.typing.Callable[[T.Any], str],  #696 (line in Coconut source)
    nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos],  #697 (line in Coconut source)
    toks: T.Any  #698 (line in Coconut source)
    ) -> Parsec[T.Any]:  #699 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #703 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #695 (line in Coconut source)


def _token(  #707 (line in Coconut source)
    show_tok: _coconut.typing.Callable[[T.Any], str],  #708 (line in Coconut source)
    next_pos: T.Any,  #709 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #710 (line in Coconut source)
    st: _State,  #711 (line in Coconut source)
    idx: int  #712 (line in Coconut source)
    ) -> _Reply:  #713 (line in Coconut source)
    at = idx - st.base  #714 (line in Coconut source)
    if at >= len(st.inp):  #715 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #716 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #717 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #718 (line in Coconut source)
    if TYPE_CHECKING:  #718 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #718 (line in Coconut source)
        x = _coconut_sentinel  #718 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #718 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #718 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #718 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #718 (line in Coconut source)
            _coconut_case_match_check_5 = True  #718 (line in Coconut source)
    if _coconut_case_match_check_5:  #718 (line in Coconut source)
        x = _coconut_match_set_name_x  #718 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #718 (line in Coconut source)
        new_state = st._replace(  #719 (line in Coconut source)
            pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #720 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #722 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #723 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #707 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #727 (line in Coconut source)

def token(  #727 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #728 (line in Coconut source)
    tokPos: _coconut.typing.Callable[[T.Any], SourcePos],  #729 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]  #730 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_5]:  #731 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #739 (line in Coconut source)
    return _Prim(  #740 (line in Coconut source)
        _coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #727 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #745 (line in Coconut source)

def tokenPrim(  #745 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #746 (line in Coconut source)
    nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos],  #747 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]  #748 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_6]:  #749 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #754 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #745 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def string_(s: str) -> Parsec:  #758 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #763 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #758 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (  #768 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #769 (line in Coconut source)
    if idx - st.base >= len(st.inp)  #770 (line in Coconut source)
    else _Error(  #771 (line in Coconut source)
        _Err(  #772 (line in Coconut source)
            idx,  #773 (line in Coconut source)
            (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")),  #774 (line in Coconut source)
            st), False)))  #775 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #768 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #782 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #786 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #782 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #790 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #794 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #790 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #798 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #798 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #802 (line in Coconut source)
    return _Try(asParsec(p))  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #798 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #806 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #806 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #811 (line in Coconut source)
    return _LookAhead(asParsec(p))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #806 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #815 (line in Coconut source)

@_coconut_tco  #815 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #815 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #815 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #824 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #824 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #827 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #828 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #824 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #834 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #837 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #834 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #841 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #841 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #845 (line in Coconut source)
    return _Many(asParsec(p))  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #841 (line in Coconut source)


@_coconut_tco  #849 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #849 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #852 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #849 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #856 (line in Coconut source)

@_coconut_tco  #856 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #856 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #861 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #856 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(  #867 (line in Coconut source)
    lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #868 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #867 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(  #873 (line in Coconut source)
    lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #874 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #873 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #878 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #878 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #881 (line in Coconut source)
    """A parser that only changes the state."""  #882 (line in Coconut source)
    return _Prim(  #883 (line in Coconut source)
        lambda st, idx:  #884 (line in Coconut source)
            ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(  #885 (line in Coconut source)
        func(st, idx)))  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #881 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #890 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #890 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #897 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #901 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #897 (line in Coconut source)


class State(_coconut.typing.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #905 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #909 (line in Coconut source)


#: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #905 (line in Coconut source)
    _coconut_is_data = True  #905 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #905 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #905 (line in Coconut source)
    def __eq__(self, other):  #905 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #905 (line in Coconut source)
    def __hash__(self):  #905 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #905 (line in Coconut source)
    if not TYPE_CHECKING:  #905 (line in Coconut source)
        stateInput: T.Any  #905 (line in Coconut source)
        statePos: SourcePos  #905 (line in Coconut source)
        stateUser: T.Any  #905 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #905 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #905 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #905 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #905 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #905 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #905 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #905 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #905 (line in Coconut source)

getParserState: Parsec[State] = _Prim(  #913 (line in Coconut source)
    lambda st, idx: _Ok(  #914 (line in Coconut source)
        State(st.inp[idx - st.base:], _position(st, idx), st.user),  #915 (line in Coconut source)
        idx,  #916 (line in Coconut source)
        st,  #917 (line in Coconut source)
        _unknown(idx, st)))  #918 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #913 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #923 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #927 (line in Coconut source)
    return _coconut_tail_call_of(_set(  #928 (line in Coconut source)
        lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)  #929 (line in Coconut source)
        ).__fmap__)(const(state))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #923 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #933 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #933 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #940 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #943 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #940 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #947 (line in Coconut source)

@_coconut_tco  #947 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #947 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #947 (line in Coconut source)


setState = putState  #954 (line in Coconut source)
updateState = modifyState  #955 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #961 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #961 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #962 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #961 (line in Coconut source)


@_coconut_tco  #965 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #965 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #965 (line in Coconut source)


@_coconut_tco  #969 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #969 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #969 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #973 (line in Coconut source)
# x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #975 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #973 (line in Coconut source)


@_coconut_tco  #981 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #981 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #984 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #981 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #988 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #991 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #988 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #995 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #999 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #995 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #1003 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1003 (line in Coconut source)
anyToken = anyChar  #1004 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #1006 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1006 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #1007 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1007 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #1008 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1008 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #1009 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1009 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #1010 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1010 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #1011 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1011 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #1012 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1012 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #1013 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1013 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #1014 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1014 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #1015 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1015 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #1016 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1016 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #1017 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1017 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #1018 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1018 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1024 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #1024 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #1027 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #1024 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1031 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1031 (line in Coconut source)

@_coconut_tco  #1031 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_B_3]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_14, _coconut_typevar_B_3]]:  #1031 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #1031 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1038 (line in Coconut source)

@_coconut_tco  #1038 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #1038 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #1041 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #1038 (line in Coconut source)


@_coconut_tco  #1045 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #1045 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #1048 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #1045 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1052 (line in Coconut source)

@_coconut_tco  #1052 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #1052 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #1055 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #1052 (line in Coconut source)


@_coconut_tco  #1059 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #1059 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #1062 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #1059 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1066 (line in Coconut source)

@_coconut_tco  #1066 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1066 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #1069 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #1066 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1073 (line in Coconut source)

@_coconut_tco  #1073 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1073 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1076 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #1077 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #1073 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1080 (line in Coconut source)

@_coconut_tco  #1080 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #1080 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1083 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #1084 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #1080 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1087 (line in Coconut source)

@_coconut_tco  #1087 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #1087 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1090 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #1087 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1094 (line in Coconut source)

@_coconut_tco  #1094 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #1094 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1097 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1098 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #1094 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1101 (line in Coconut source)

@_coconut_tco  #1101 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #1101 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #1105 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1106 (line in Coconut source)
        lambda x: _alt(  #1107 (line in Coconut source)
            _then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #1108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #1101 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1113 (line in Coconut source)

@_coconut_tco  #1113 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #1113 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1116 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #1113 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1120 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1120 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #1124 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #1120 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1128 (line in Coconut source)

@_coconut_tco  #1128 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #1128 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1132 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #1128 (line in Coconut source)


@_coconut_tco  #1136 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1136 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #1137 (line in Coconut source)
        asParsec(op).__bind__(  #1138 (line in Coconut source)
            lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))),  #1139 (line in Coconut source)
        _Pure(x))  #1141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1136 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1145 (line in Coconut source)

@_coconut_tco  #1145 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1145 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1148 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1145 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1152 (line in Coconut source)

@_coconut_tco  #1152 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1152 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1156 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1157 (line in Coconut source)
        lambda x: _alt(  #1158 (line in Coconut source)
            asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))),  #1159 (line in Coconut source)
            _Pure(x)))  #1160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1152 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1165 (line in Coconut source)

@_coconut_tco  #1165 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1165 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1168 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1165 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1172 (line in Coconut source)

@_coconut_tco  #1172 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1172 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1176 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1172 (line in Coconut source)


@_coconut_tco  #1180 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1180 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1184 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1185 (line in Coconut source)
        _alt(  #1186 (line in Coconut source)
            try_(p).__bind__(lambda x: unexpected(_show_char(x))),  #1187 (line in Coconut source)
            _Pure(())))  #1188 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1180 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1196 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1196 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1199 (line in Coconut source)
    return _Pure(x)  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1196 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1203 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1203 (line in Coconut source)

@_coconut_tco  #1203 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_4]]) -> Parsec[_coconut_typevar_B_4]:  #1203 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1206 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1203 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1210 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1210 (line in Coconut source)

@_coconut_tco  #1210 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_5]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_32, _coconut_typevar_B_5]]:  #1210 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1213 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1210 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1217 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1217 (line in Coconut source)

@_coconut_tco  #1217 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_6], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_6]:  #1217 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1220 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1217 (line in Coconut source)


@_coconut_tco  #1224 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1224 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1228 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace(f"{msg}: {show(rest)}", ()) if rest else ())  #1229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1224 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1232 (line in Coconut source)

@_coconut_tco  #1232 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1232 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1237 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #1238 (line in Coconut source)
        parserTrace(msg),  #1239 (line in Coconut source)
        _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1232 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1244 (line in Coconut source)
    with open(path) as f:  #1245 (line in Coconut source)
        return parse(p, path, f.read())  #1246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1244 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1249 (line in Coconut source)

@_coconut_tco  #1249 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1249 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1252 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1249 (line in Coconut source)


__all__ = [  #1256 (line in Coconut source)
    "SourcePos",  #1257 (line in Coconut source)
    "sourceName",  #1258 (line in Coconut source)
    "sourceLine",  #1259 (line in Coconut source)
    "sourceColumn",  #1260 (line in Coconut source)
    "Message",  #1261 (line in Coconut source)
    "SysUnExpect",  #1262 (line in Coconut source)
    "UnExpect",  #1263 (line in Coconut source)
    "Expect",  #1264 (line in Coconut source)
    "Msg",  #1265 (line in Coconut source)
    "messageString",  #1266 (line in Coconut source)
    "ParseError",  #1267 (line in Coconut source)
    "errorPos",  #1268 (line in Coconut source)
    "errorMessages",  #1269 (line in Coconut source)
    "errorIsUnknown",  #1270 (line in Coconut source)
    "showErrorMessages",  #1271 (line in Coconut source)
    "Parsec",  #1272 (line in Coconut source)
    "Parser",  #1273 (line in Coconut source)
    "GenParser",  #1274 (line in Coconut source)
    "parserZero",  #1275 (line in Coconut source)
    "asParsec",  #1276 (line in Coconut source)
    "lazy",  #1277 (line in Coconut source)
    "runParser",  #1278 (line in Coconut source)
    "runP",  #1279 (line in Coconut source)
    "parse",  #1280 (line in Coconut source)
    "parseTest",  #1281 (line in Coconut source)
    "satisfy",  #1282 (line in Coconut source)
    "string",  #1283 (line in Coconut source)
    "string_",  #1284 (line in Coconut source)
    "eof",  #1285 (line in Coconut source)
    "unexpected",  #1286 (line in Coconut source)
    "parserFail",  #1287 (line in Coconut source)
    "try_",  #1288 (line in Coconut source)
    "lookAhead",  #1289 (line in Coconut source)
    "label",  #1290 (line in Coconut source)
    "labels", "_coconut_op_U3c_U3f_U3e",  #1291 (line in Coconut source)
    "many",  #1293 (line in Coconut source)
    "skipMany",  #1294 (line in Coconut source)
    "getPosition",  #1295 (line in Coconut source)
    "getInput",  #1296 (line in Coconut source)
    "getState",  #1297 (line in Coconut source)
    "putState",  #1298 (line in Coconut source)
    "modifyState",  #1299 (line in Coconut source)
    "setState",  #1300 (line in Coconut source)
    "updateState",  #1301 (line in Coconut source)
    "char",  #1302 (line in Coconut source)
    "oneOf",  #1303 (line in Coconut source)
    "noneOf",  #1304 (line in Coconut source)
    "anyChar",  #1305 (line in Coconut source)
    "anyToken",  #1306 (line in Coconut source)
    "space",  #1307 (line in Coconut source)
    "spaces",  #1308 (line in Coconut source)
    "newline",  #1309 (line in Coconut source)
    "crlf",  #1310 (line in Coconut source)
    "endOfLine",  #1311 (line in Coconut source)
    "tab",  #1312 (line in Coconut source)
    "upper",  #1313 (line in Coconut source)
    "lower",  #1314 (line in Coconut source)
    "alphaNum",  #1315 (line in Coconut source)
    "letter",  #1316 (line in Coconut source)
    "digit",  #1317 (line in Coconut source)
    "hexDigit",  #1318 (line in Coconut source)
    "octDigit",  #1319 (line in Coconut source)
    "choice",  #1320 (line in Coconut source)
    "option",  #1321 (line in Coconut source)
    "optionMaybe",  #1322 (line in Coconut source)
    "optional",  #1323 (line in Coconut source)
    "between",  #1324 (line in Coconut source)
    "skipMany1",  #1325 (line in Coconut source)
    "many1",  #1326 (line in Coconut source)
    "sepBy",  #1327 (line in Coconut source)
    "sepBy1",  #1328 (line in Coconut source)
    "endBy",  #1329 (line in Coconut source)
    "endBy1",  #1330 (line in Coconut source)
    "sepEndBy",  #1331 (line in Coconut source)
    "sepEndBy1",  #1332 (line in Coconut source)
    "count",  #1333 (line in Coconut source)
    "chainl",  #1334 (line in Coconut source)
    "chainl1",  #1335 (line in Coconut source)
    "chainr",  #1336 (line in Coconut source)
    "chainr1",  #1337 (line in Coconut source)
    "manyTill",  #1338 (line in Coconut source)
    "notFollowedBy",  #1339 (line in Coconut source)
    "SourceName",  #1340 (line in Coconut source)
    "Line",  #1341 (line in Coconut source)
    "Column",  #1342 (line in Coconut source)
    "newPos",  #1343 (line in Coconut source)
    "initialPos",  #1344 (line in Coconut source)
    "updatePosChar",  #1345 (line in Coconut source)
    "updatePosString",  #1346 (line in Coconut source)
    "incSourceLine",  #1347 (line in Coconut source)
    "incSourceColumn",  #1348 (line in Coconut source)
    "setSourceName",  #1349 (line in Coconut source)
    "setSourceLine",  #1350 (line in Coconut source)
    "setSourceColumn",  #1351 (line in Coconut source)
    "messageCompare",  #1352 (line in Coconut source)
    "messageEq",  #1353 (line in Coconut source)
    "newErrorMessage",  #1354 (line in Coconut source)
    "newErrorUnknown",  #1355 (line in Coconut source)
    "addErrorMessage",  #1356 (line in Coconut source)
    "setErrorMessage",  #1357 (line in Coconut source)
    "setErrorPos",  #1358 (line in Coconut source)
    "mergeError",  #1359 (line in Coconut source)
    "token",  #1360 (line in Coconut source)
    "tokens",  #1361 (line in Coconut source)
    "tokenPrim",  #1362 (line in Coconut source)
    "setPosition",  #1363 (line in Coconut source)
    "setInput",  #1364 (line in Coconut source)
    "State",  #1365 (line in Coconut source)
    "getParserState",  #1366 (line in Coconut source)
    "setParserState",  #1367 (line in Coconut source)
    "updateParserState",  #1368 (line in Coconut source)
    "manyAccum",  #1369 (line in Coconut source)
    "parserReturn",  #1370 (line in Coconut source)
    "parserBind",  #1371 (line in Coconut source)
    "parserPlus",  #1372 (line in Coconut source)
    "parsecMap",  #1373 (line in Coconut source)
    "parserTrace",  #1374 (line in Coconut source)
    "parserTraced",  #1375 (line in Coconut source)
    "parseFromFile"]  #1376 (line in Coconut source)
