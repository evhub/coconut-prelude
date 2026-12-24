#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8ebd3fb

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.show import show  #40 (line in Coconut source)
from prelude.base.io import IO  #41 (line in Coconut source)
from prelude.base.io import putStrLn  #41 (line in Coconut source)
from prelude.Debug.Trace import trace  #42 (line in Coconut source)
from prelude.Data.Char import isSpace  #43 (line in Coconut source)
from prelude.Data.Char import isUpper  #43 (line in Coconut source)
from prelude.Data.Char import isLower  #43 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #43 (line in Coconut source)
from prelude.Data.Char import isAlpha  #43 (line in Coconut source)
from prelude.Data.Char import isDigit  #43 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #43 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #43 (line in Coconut source)


# Positions:


class SourcePos(_coconut.typing.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #49 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        sourceName: str  #49 (line in Coconut source)
        sourceLine: int  #49 (line in Coconut source)
        sourceColumn: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    def __str__(self) -> str:  #55 (line in Coconut source)
        return (f'"{self.sourceName}" ' if self.sourceName else "") + f"(line {self.sourceLine}, column {self.sourceColumn})"  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceName', 'sourceLine', 'sourceColumn'))  #56 (line in Coconut source)

SourceName = str  #59 (line in Coconut source)
Line = int  #60 (line in Coconut source)
Column = int  #61 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #63 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #64 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #65 (line in Coconut source)


def newPos(name: str, line: int, column: int) -> SourcePos:  #68 (line in Coconut source)
    """
    newPos :: SourceName -> Line -> Column -> SourcePos
    """  #71 (line in Coconut source)
    return SourcePos(name, line, column)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPos)  #68 (line in Coconut source)


def initialPos(name: str) -> SourcePos:  #75 (line in Coconut source)
    """
    initialPos :: SourceName -> SourcePos
    """  #78 (line in Coconut source)
    return SourcePos(name, 1, 1)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPos)  #75 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #82 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #82 (line in Coconut source)


def updatePosString(pos: SourcePos, s: str) -> SourcePos:  #86 (line in Coconut source)
    """
    updatePosString :: SourcePos -> String -> SourcePos
    -- the position after s, if s starts at pos (a tab moves to the next
    --  multiple of 8, plus 1)
    """  #91 (line in Coconut source)
    _coconut_where_newlines_0 = s.count("\n")  #93 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #94 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #95 (line in Coconut source)


    return SourcePos(pos.sourceName, pos.sourceLine + _coconut_where_newlines_0, reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #86 (line in Coconut source)


updatePosChar = updatePosString  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #101 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #108 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #115 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #122 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #129 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #129 (line in Coconut source)


class _State(_coconut.typing.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #136 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #142 (line in Coconut source)


    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        inp: T.Any  #136 (line in Coconut source)
        base: int  #136 (line in Coconut source)
        pos: SourcePos  #136 (line in Coconut source)
        start: int  #136 (line in Coconut source)
        user: T.Any  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #136 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #145 (line in Coconut source)
    """The position of the input at idx."""  #146 (line in Coconut source)
    if (isinstance)(st.inp, str):  #147 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #147 (line in Coconut source)
    return st.pos  #147 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #145 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #153 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #157 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #153 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #153 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #153 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('msg',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        msg: str  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #158 (line in Coconut source)
class UnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('msg',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        msg: str  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #159 (line in Coconut source)
class Expect(_coconut_union_Message, _coconut.typing.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('msg',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        msg: str  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #160 (line in Coconut source)
class Msg(_coconut_union_Message, _coconut.typing.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('msg',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        msg: str  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #161 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    Message = SysUnExpect | UnExpect | Expect | Msg  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #153 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #153 (line in Coconut source)
    Message = _coconut_union_Message  #153 (line in Coconut source)

def messageString(m: Message) -> str:  #164 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #167 (line in Coconut source)
    return m.msg  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #171 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #171 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #179 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #183 (line in Coconut source)
    return type(m1) is type(m2)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #179 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)


class _Err(_coconut.typing.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        index: int  #190 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #190 (line in Coconut source)
        state: _State  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #190 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #193 (line in Coconut source)
    return _Err(idx, (), st)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #193 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #196 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages  #197 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #198 (line in Coconut source)
        else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index  #199 (line in Coconut source)
        else e1 if e1.index > e2.index  #200 (line in Coconut source)
        else e2)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #196 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #205 (line in Coconut source)
# setExpectErrors: replace err's Expect messages with labels
    return _Err(  #207 (line in Coconut source)
        err.index,  #208 (line in Coconut source)
        tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (  #209 (line in Coconut source)
            tuple((Expect(l) for l in labels)) or (Expect(""),)),  #210 (line in Coconut source)
        err.state)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #205 (line in Coconut source)


class ParseError(_coconut.typing.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #216 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #221 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        errorPos: SourcePos  #216 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)

    def __str__(self) -> str:  #222 (line in Coconut source)
        return str(self.errorPos) + ":" + showErrorMessages(self.messages)  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #222 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #225 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #228 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #232 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #228 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #236 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #239 (line in Coconut source)
    return not err.messages  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #236 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #243 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #246 (line in Coconut source)
    return ParseError(pos, (msg,))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #243 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #250 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #253 (line in Coconut source)
    return ParseError(pos, ())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #257 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #264 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #264 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #272 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #272 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #279 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #284 (line in Coconut source)
    return (  #285 (line in Coconut source)
        e1 if e1.messages and not e2.messages  #286 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #287 (line in Coconut source)
        else ParseError(e1.errorPos, e1.messages + e2.messages) if e1.errorPos == e2.errorPos  #288 (line in Coconut source)
        else max(e1, e2, key=errorPos))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #279 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #293 (line in Coconut source)
# nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #293 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #298 (line in Coconut source)
    return ("" if not ms  #299 (line in Coconut source)
        else ms[0] if len(ms) == 1  #300 (line in Coconut source)
        else ", ".join(ms[:-1]) + " or " + ms[-1])  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #305 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #307 (line in Coconut source)


    if not _coconut_where_ms_0:  #306 (line in Coconut source)
        return ""  #306 (line in Coconut source)
    if not pre:  #306 (line in Coconut source)
        return _coconut_tail_call_of(_commas_or)(_coconut_where_ms_0)  #306 (line in Coconut source)
    return pre + " " + _commas_or(_coconut_where_ms_0)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #305 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #310 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #314 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #319 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, SysUnExpect)]  #320 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, UnExpect)]  #321 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Expect)]  #322 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Msg)]  #323 (line in Coconut source)
    _coconut_where_show_sys_0 = "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input")  #324 (line in Coconut source)


# Parsers:


    return (  #315 (line in Coconut source)
        (("\n") + (  #317 (line in Coconut source)
        "\n".join(_clean((_coconut_where_show_sys_0, _show_many("unexpected", _coconut_where_unexpect_0), _show_many("expecting", _coconut_where_expect_0), _show_many("", _coconut_where_other_0)))))) if  #316 (line in Coconut source)
        _coconut_where_ordered_0 else "unknown parse error")  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #310 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #330 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    if TYPE_CHECKING:  #330 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #330 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #330 (line in Coconut source)
    else:  #330 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #330 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #330 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #331 (line in Coconut source)
    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #331 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        value: T.Any  #331 (line in Coconut source)
        index: int  #331 (line in Coconut source)
        state: _State  #331 (line in Coconut source)
        err: _Err  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #331 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.typing.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #332 (line in Coconut source)
    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #332 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        err: _Err  #332 (line in Coconut source)
        consumed: bool  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #332 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    _Reply = _Ok | _Error  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #330 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #330 (line in Coconut source)
    _Reply = _coconut_union__Reply  #330 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #362 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #371 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parsec: 'Parsec[_coconut.typing.Any]'  #335 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #335 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #340 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    if TYPE_CHECKING:  #335 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #335 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #335 (line in Coconut source)
    else:  #335 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Map', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #335 (line in Coconut source)

    @staticmethod  #353 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #354 (line in Coconut source)
        return _Pure(x)  #354 (line in Coconut source)


    @staticmethod  #356 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #357 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #357 (line in Coconut source)


    @staticmethod  #359 (line in Coconut source)
    def __empty__() -> Parsec:  #360 (line in Coconut source)
        return parserZero  #360 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
        return _Map(self, func)  #363 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #365 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #366 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #368 (line in Coconut source)
        return _Bind(self, func)  #369 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
        return _Alt(self, asParsec(other))  #372 (line in Coconut source)


    @_coconut_tco  #374 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #374 (line in Coconut source)


    @_coconut_tco  #376 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #376 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #376 (line in Coconut source)


#: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #335 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #335 (line in Coconut source)
if TYPE_CHECKING:  #341 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
        __match_args__ = ('run',)  #341 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #341 (line in Coconut source)
            raise _coconut.NotImplementedError()  #341 (line in Coconut source)
        @_coconut.property  #341 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #341 (line in Coconut source)
            raise _coconut.NotImplementedError()  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
        __slots__ = ()  #341 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ('run',)  #341 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #341 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #341 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #341 (line in Coconut source)
if TYPE_CHECKING:  #342 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
        __match_args__ = ('x',)  #342 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #342 (line in Coconut source)
            raise _coconut.NotImplementedError()  #342 (line in Coconut source)
        @_coconut.property  #342 (line in Coconut source)
        def x(self) -> 'T.Any':  #342 (line in Coconut source)
            raise _coconut.NotImplementedError()  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
        __slots__ = ()  #342 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    _coconut_is_data = True  #342 (line in Coconut source)
    __match_args__ = ('x',)  #342 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #342 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #342 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #342 (line in Coconut source)
    def __eq__(self, other):  #342 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #342 (line in Coconut source)
    def __hash__(self):  #342 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #342 (line in Coconut source)
    if not TYPE_CHECKING:  #342 (line in Coconut source)
        x: T.Any  #342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #342 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #342 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #342 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #342 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #342 (line in Coconut source)
if TYPE_CHECKING:  #343 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #343 (line in Coconut source)
        __match_args__ = ('thunk',)  #343 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #343 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
        @_coconut.property  #343 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #343 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #343 (line in Coconut source)
        __slots__ = ()  #343 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #343 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('thunk',)  #343 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #343 (line in Coconut source)
if TYPE_CHECKING:  #344 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #344 (line in Coconut source)
        __match_args__ = ('p', 'func')  #344 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #344 (line in Coconut source)
            raise _coconut.NotImplementedError()  #344 (line in Coconut source)
        @_coconut.property  #344 (line in Coconut source)
        def p(self) -> 'Parsec':  #344 (line in Coconut source)
            raise _coconut.NotImplementedError()  #344 (line in Coconut source)
        @_coconut.property  #344 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #344 (line in Coconut source)
            raise _coconut.NotImplementedError()  #344 (line in Coconut source)
else:  #344 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #344 (line in Coconut source)
        __slots__ = ()  #344 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('p', 'func')  #344 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        p: Parsec  #344 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #344 (line in Coconut source)
if TYPE_CHECKING:  #345 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #345 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #345 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #345 (line in Coconut source)
            raise _coconut.NotImplementedError()  #345 (line in Coconut source)
        @_coconut.property  #345 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #345 (line in Coconut source)
            raise _coconut.NotImplementedError()  #345 (line in Coconut source)
        @_coconut.property  #345 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #345 (line in Coconut source)
            raise _coconut.NotImplementedError()  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #345 (line in Coconut source)
        __slots__ = ()  #345 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #345 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #345 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #345 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        mapped: Parsec  #345 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #345 (line in Coconut source)
if TYPE_CHECKING:  #346 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #346 (line in Coconut source)
        __match_args__ = ('left', 'right')  #346 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #346 (line in Coconut source)
        @_coconut.property  #346 (line in Coconut source)
        def left(self) -> 'Parsec':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #346 (line in Coconut source)
        @_coconut.property  #346 (line in Coconut source)
        def right(self) -> 'Parsec':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #346 (line in Coconut source)
else:  #346 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #346 (line in Coconut source)
        __slots__ = ()  #346 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #346 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ('left', 'right')  #346 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        left: Parsec  #346 (line in Coconut source)
        right: Parsec  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #346 (line in Coconut source)
if TYPE_CHECKING:  #347 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #347 (line in Coconut source)
        __match_args__ = ('inner',)  #347 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
        @_coconut.property  #347 (line in Coconut source)
        def inner(self) -> 'Parsec':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #347 (line in Coconut source)
        __slots__ = ()  #347 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #347 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('inner',)  #347 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        inner: Parsec  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #347 (line in Coconut source)
if TYPE_CHECKING:  #348 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #348 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #348 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #348 (line in Coconut source)
            raise _coconut.NotImplementedError()  #348 (line in Coconut source)
        @_coconut.property  #348 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #348 (line in Coconut source)
            raise _coconut.NotImplementedError()  #348 (line in Coconut source)
        @_coconut.property  #348 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #348 (line in Coconut source)
            raise _coconut.NotImplementedError()  #348 (line in Coconut source)
else:  #348 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #348 (line in Coconut source)
        __slots__ = ()  #348 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #348 (line in Coconut source)
    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #348 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        labelled: Parsec  #348 (line in Coconut source)
        labels: T.Tuple[str, ...]  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #348 (line in Coconut source)
if TYPE_CHECKING:  #349 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #349 (line in Coconut source)
        __match_args__ = ('ahead',)  #349 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #349 (line in Coconut source)
            raise _coconut.NotImplementedError()  #349 (line in Coconut source)
        @_coconut.property  #349 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #349 (line in Coconut source)
            raise _coconut.NotImplementedError()  #349 (line in Coconut source)
else:  #349 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #349 (line in Coconut source)
        __slots__ = ()  #349 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #349 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    _coconut_is_data = True  #349 (line in Coconut source)
    __match_args__ = ('ahead',)  #349 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #349 (line in Coconut source)
    def __eq__(self, other):  #349 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #349 (line in Coconut source)
    def __hash__(self):  #349 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        ahead: Parsec  #349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #349 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #349 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #349 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #349 (line in Coconut source)
if TYPE_CHECKING:  #350 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #350 (line in Coconut source)
        __match_args__ = ('repeated',)  #350 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #350 (line in Coconut source)
            raise _coconut.NotImplementedError()  #350 (line in Coconut source)
        @_coconut.property  #350 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #350 (line in Coconut source)
            raise _coconut.NotImplementedError()  #350 (line in Coconut source)
else:  #350 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #350 (line in Coconut source)
        __slots__ = ()  #350 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #350 (line in Coconut source)
    __slots__ = ()  #350 (line in Coconut source)
    _coconut_is_data = True  #350 (line in Coconut source)
    __match_args__ = ('repeated',)  #350 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #350 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #350 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #350 (line in Coconut source)
    def __eq__(self, other):  #350 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #350 (line in Coconut source)
    def __hash__(self):  #350 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #350 (line in Coconut source)
        repeated: Parsec  #350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #350 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #350 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #350 (line in Coconut source)

if TYPE_CHECKING:  #335 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Map, _Alt, _Try, _Label, _LookAhead, _Many)  #335 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #335 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #335 (line in Coconut source)

Parser = Parsec  #380 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #383 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #391 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, parserZero)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #391 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #399 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #399 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #404 (line in Coconut source)
    return _Lazy(thunk)  #405 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _succeed and _fail
# pop the frames off again, each one turning its child's reply into its
# own. They call each other in tail position, so Coconut's TCO runs them as
# a loop, and the stack is a linked list of (frame, rest) pairs. The most
# common nodes and frames come first, since a match tries them in order.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #399 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #416 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    if TYPE_CHECKING:  #416 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #416 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #416 (line in Coconut source)
    else:  #416 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #416 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #416 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #417 (line in Coconut source)
    __slots__ = ()  #417 (line in Coconut source)
    _coconut_is_data = True  #417 (line in Coconut source)
    __match_args__ = ('func', 'start')  #417 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #417 (line in Coconut source)
    def __eq__(self, other):  #417 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #417 (line in Coconut source)
    def __hash__(self):  #417 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #417 (line in Coconut source)
        start: int  #417 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #417 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #417 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #417 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #417 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #417 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #417 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #417 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #417 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.typing.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #418 (line in Coconut source)
    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ('func',)  #418 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #418 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #419 (line in Coconut source)
    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        start: int  #419 (line in Coconut source)
        mid: int  #419 (line in Coconut source)
        err: _Err  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #419 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #420 (line in Coconut source)
    __slots__ = ()  #420 (line in Coconut source)
    _coconut_is_data = True  #420 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #420 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #420 (line in Coconut source)
    def __eq__(self, other):  #420 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #420 (line in Coconut source)
    def __hash__(self):  #420 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #420 (line in Coconut source)
    if not TYPE_CHECKING:  #420 (line in Coconut source)
        right: Parsec  #420 (line in Coconut source)
        start: int  #420 (line in Coconut source)
        state: _State  #420 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #420 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #420 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #420 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #420 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #420 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #420 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #420 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #420 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('start', 'err')  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        start: int  #421 (line in Coconut source)
        err: _Err  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #421 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ()  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #423 (line in Coconut source)
    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        labels: T.Tuple[str, ...]  #423 (line in Coconut source)
        start: int  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #423 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #424 (line in Coconut source)
    __slots__ = ()  #424 (line in Coconut source)
    _coconut_is_data = True  #424 (line in Coconut source)
    __match_args__ = ('start', 'state')  #424 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #424 (line in Coconut source)
    def __eq__(self, other):  #424 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #424 (line in Coconut source)
    def __hash__(self):  #424 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #424 (line in Coconut source)
    if not TYPE_CHECKING:  #424 (line in Coconut source)
        start: int  #424 (line in Coconut source)
        state: _State  #424 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #424 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #424 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #424 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #424 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #424 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #424 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #424 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #424 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #425 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        repeated: Parsec  #425 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #425 (line in Coconut source)
        start: int  #425 (line in Coconut source)
        state: _State  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #425 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    _Frame = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #416 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #416 (line in Coconut source)
    _Frame = _coconut_union__Frame  #416 (line in Coconut source)

if TYPE_CHECKING:  #428 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #428 (line in Coconut source)



@_coconut_tco  #431 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #431 (line in Coconut source)
    while True:  #431 (line in Coconut source)
        _coconut_case_match_to_0 = node  #432 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #433 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #433 (line in Coconut source)
            run = _coconut_sentinel  #433 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #433 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #433 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #433 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #433 (line in Coconut source)
                _coconut_case_match_check_0 = True  #433 (line in Coconut source)
        if _coconut_case_match_check_0:  #433 (line in Coconut source)
            run = _coconut_match_set_name_run  #433 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #433 (line in Coconut source)
            reply = run(st, idx)  #434 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #435 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #435 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Error, reply), stack)  #435 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #436 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #436 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #436 (line in Coconut source)
                p = _coconut_sentinel  #436 (line in Coconut source)
                func = _coconut_sentinel  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #436 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #436 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #436 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #436 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[1]  #436 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #436 (line in Coconut source)
            if _coconut_case_match_check_0:  #436 (line in Coconut source)
                p = _coconut_match_set_name_p  #436 (line in Coconut source)
                func = _coconut_match_set_name_func  #436 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #436 (line in Coconut source)
                try:  #437 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #437 (line in Coconut source)
                except _coconut.NameError:  #437 (line in Coconut source)
                    _coconut_tre_check_0 = False  #437 (line in Coconut source)
                if _coconut_tre_check_0:  #437 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #437 (line in Coconut source)
                    continue  #437 (line in Coconut source)
                else:  #437 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #437 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #438 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #438 (line in Coconut source)
                mapped = _coconut_sentinel  #438 (line in Coconut source)
                func = _coconut_sentinel  #438 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Map):  #438 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Map, '_Map', 2)  #438 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #438 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_2[0]  #438 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2[1]  #438 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #438 (line in Coconut source)
            if _coconut_case_match_check_0:  #438 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #438 (line in Coconut source)
                func = _coconut_match_set_name_func  #438 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #438 (line in Coconut source)
                try:  #439 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #439 (line in Coconut source)
                except _coconut.NameError:  #439 (line in Coconut source)
                    _coconut_tre_check_0 = False  #439 (line in Coconut source)
                if _coconut_tre_check_0:  #439 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #439 (line in Coconut source)
                    continue  #439 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #439 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #440 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #440 (line in Coconut source)
                x = _coconut_sentinel  #440 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #440 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #440 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #440 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #440 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #440 (line in Coconut source)
            if _coconut_case_match_check_0:  #440 (line in Coconut source)
                x = _coconut_match_set_name_x  #440 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #440 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #441 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #442 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #442 (line in Coconut source)
                left = _coconut_sentinel  #442 (line in Coconut source)
                right = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #442 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #442 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #442 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #442 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #442 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #442 (line in Coconut source)
            if _coconut_case_match_check_0:  #442 (line in Coconut source)
                left = _coconut_match_set_name_left  #442 (line in Coconut source)
                right = _coconut_match_set_name_right  #442 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #442 (line in Coconut source)
                try:  #443 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #443 (line in Coconut source)
                except _coconut.NameError:  #443 (line in Coconut source)
                    _coconut_tre_check_0 = False  #443 (line in Coconut source)
                if _coconut_tre_check_0:  #443 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #443 (line in Coconut source)
                    continue  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #443 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #444 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #444 (line in Coconut source)
                labelled = _coconut_sentinel  #444 (line in Coconut source)
                labels = _coconut_sentinel  #444 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #444 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #444 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #444 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_5[0]  #444 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #444 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #444 (line in Coconut source)
            if _coconut_case_match_check_0:  #444 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #444 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #444 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #444 (line in Coconut source)
                try:  #445 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #445 (line in Coconut source)
                except _coconut.NameError:  #445 (line in Coconut source)
                    _coconut_tre_check_0 = False  #445 (line in Coconut source)
                if _coconut_tre_check_0:  #445 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #445 (line in Coconut source)
                    continue  #445 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #445 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #446 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #446 (line in Coconut source)
                repeated = _coconut_sentinel  #446 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #446 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #446 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #446 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_6[0]  #446 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #446 (line in Coconut source)
            if _coconut_case_match_check_0:  #446 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #446 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #446 (line in Coconut source)
                try:  #447 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #447 (line in Coconut source)
                except _coconut.NameError:  #447 (line in Coconut source)
                    _coconut_tre_check_0 = False  #447 (line in Coconut source)
                if _coconut_tre_check_0:  #447 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #447 (line in Coconut source)
                    continue  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #447 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #448 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #448 (line in Coconut source)
                thunk = _coconut_sentinel  #448 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #448 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #448 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #448 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_7[0]  #448 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #448 (line in Coconut source)
            if _coconut_case_match_check_0:  #448 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #448 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #448 (line in Coconut source)
                try:  #449 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #449 (line in Coconut source)
                except _coconut.NameError:  #449 (line in Coconut source)
                    _coconut_tre_check_0 = False  #449 (line in Coconut source)
                if _coconut_tre_check_0:  #449 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #449 (line in Coconut source)
                    continue  #449 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #449 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #450 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #450 (line in Coconut source)
                inner = _coconut_sentinel  #450 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #450 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #450 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #450 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #450 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #450 (line in Coconut source)
            if _coconut_case_match_check_0:  #450 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #450 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #450 (line in Coconut source)
                try:  #451 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #451 (line in Coconut source)
                except _coconut.NameError:  #451 (line in Coconut source)
                    _coconut_tre_check_0 = False  #451 (line in Coconut source)
                if _coconut_tre_check_0:  #451 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #451 (line in Coconut source)
                    continue  #451 (line in Coconut source)
                else:  #451 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #451 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #452 (line in Coconut source)
            if TYPE_CHECKING:  #452 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #452 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #452 (line in Coconut source)
                ahead = _coconut_sentinel  #452 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #452 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #452 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #452 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_9[0]  #452 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #452 (line in Coconut source)
            if _coconut_case_match_check_0:  #452 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #452 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #452 (line in Coconut source)
                try:  #453 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #453 (line in Coconut source)
                except _coconut.NameError:  #453 (line in Coconut source)
                    _coconut_tre_check_0 = False  #453 (line in Coconut source)
                if _coconut_tre_check_0:  #453 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #453 (line in Coconut source)
                    continue  #453 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #453 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #432 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Map) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #432 (line in Coconut source)
                    _coconut.match_already_handled()  #432 (line in Coconut source)
                else:  #432 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #432 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #432 (line in Coconut source)
                try: assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead))  #432 (line in Coconut source)
                finally: pass  #432 (line in Coconut source)
        return None  #431 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #431 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #456 (line in Coconut source)
    while True:  #456 (line in Coconut source)
        if not stack:  #457 (line in Coconut source)
            return ok  #458 (line in Coconut source)
        frame: _Frame = stack[0]  #459 (line in Coconut source)
        above = stack[1]  #460 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #461 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #462 (line in Coconut source)
        if TYPE_CHECKING:  #462 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #462 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #462 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #462 (line in Coconut source)
            func = _coconut_sentinel  #462 (line in Coconut source)
            start = _coconut_sentinel  #462 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #462 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #462 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #462 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #462 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10[1]  #462 (line in Coconut source)
                _coconut_case_match_check_1 = True  #462 (line in Coconut source)
        if _coconut_case_match_check_1:  #462 (line in Coconut source)
            func = _coconut_match_set_name_func  #462 (line in Coconut source)
            start = _coconut_match_set_name_start  #462 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #462 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, (_ThenK(start, ok.index, ok.err), above))  #463 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #464 (line in Coconut source)
            if TYPE_CHECKING:  #464 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #464 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #464 (line in Coconut source)
                func = _coconut_sentinel  #464 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _MapK):  #464 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _MapK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _MapK, '_MapK', 1)  #464 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #464 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11[0]  #464 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #464 (line in Coconut source)
            if _coconut_case_match_check_1:  #464 (line in Coconut source)
                func = _coconut_match_set_name_func  #464 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #464 (line in Coconut source)
                try:  #465 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #465 (line in Coconut source)
                except _coconut.NameError:  #465 (line in Coconut source)
                    _coconut_tre_check_0 = False  #465 (line in Coconut source)
                if _coconut_tre_check_0:  #465 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.err), above,)  #465 (line in Coconut source)
                    continue  #465 (line in Coconut source)
                else:  #465 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.err), above)  #465 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #466 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_sentinel  #466 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_sentinel  #466 (line in Coconut source)
                mid = _coconut_sentinel  #466 (line in Coconut source)
                first_err = _coconut_sentinel  #466 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #466 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #466 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #466 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_12[1]  #466 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_match_temp_12[2]  #466 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #466 (line in Coconut source)
            if _coconut_case_match_check_1:  #466 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #466 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #466 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #466 (line in Coconut source)
                try:  #468 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #468 (line in Coconut source)
                except _coconut.NameError:  #468 (line in Coconut source)
                    _coconut_tre_check_0 = False  #468 (line in Coconut source)
                if _coconut_tre_check_0:  #468 (line in Coconut source)
                    (ok, stack,) = (  #468 (line in Coconut source)
                        _Ok(ok.value, ok.index, ok.state, _merge(first_err, ok.err)) if ok.index == mid else ok, above,)  #469 (line in Coconut source)
                    continue  #468 (line in Coconut source)
                else:  #468 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #468 (line in Coconut source)
                        _Ok(ok.value, ok.index, ok.state, _merge(first_err, ok.err)) if ok.index == mid else ok, above)  #469 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #471 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #471 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 3)  #471 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #471 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #471 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #471 (line in Coconut source)
                try:  #472 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #472 (line in Coconut source)
                except _coconut.NameError:  #472 (line in Coconut source)
                    _coconut_tre_check_0 = False  #472 (line in Coconut source)
                if _coconut_tre_check_0:  #472 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #472 (line in Coconut source)
                    continue  #472 (line in Coconut source)
                else:  #472 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #472 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #473 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #473 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_sentinel  #473 (line in Coconut source)
                start = _coconut_sentinel  #473 (line in Coconut source)
                left_err = _coconut_sentinel  #473 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #473 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #473 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #473 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_14[0]  #473 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_match_temp_14[1]  #473 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #473 (line in Coconut source)
            if _coconut_case_match_check_1:  #473 (line in Coconut source)
                start = _coconut_match_set_name_start  #473 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #473 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #473 (line in Coconut source)
                try:  #474 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #474 (line in Coconut source)
                except _coconut.NameError:  #474 (line in Coconut source)
                    _coconut_tre_check_0 = False  #474 (line in Coconut source)
                if _coconut_tre_check_0:  #474 (line in Coconut source)
                    (ok, stack,) = (ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok, above,)  #474 (line in Coconut source)
                    continue  #474 (line in Coconut source)
                else:  #474 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok, above)  #474 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #475 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #475 (line in Coconut source)
                repeated = _coconut_sentinel  #475 (line in Coconut source)
                items = _coconut_sentinel  #475 (line in Coconut source)
                start = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #475 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #475 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #475 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_15[0]  #475 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_15[1]  #475 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_15[2]  #475 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_case_match_check_1:  #475 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #475 (line in Coconut source)
                items = _coconut_match_set_name_items  #475 (line in Coconut source)
                start = _coconut_match_set_name_start  #475 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #475 (line in Coconut source)
                if ok.index == start:  #476 (line in Coconut source)
                    raise ValueError(  #477 (line in Coconut source)
                        "Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #478 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #480 (line in Coconut source)
                    repeated, ok.index, ok.state, (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #481 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #483 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #483 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #483 (line in Coconut source)
                labels = _coconut_sentinel  #483 (line in Coconut source)
                start = _coconut_sentinel  #483 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #483 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #483 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #483 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_16[0]  #483 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_16[1]  #483 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #483 (line in Coconut source)
            if _coconut_case_match_check_1:  #483 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #483 (line in Coconut source)
                start = _coconut_match_set_name_start  #483 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #483 (line in Coconut source)
                try:  #484 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #484 (line in Coconut source)
                except _coconut.NameError:  #484 (line in Coconut source)
                    _coconut_tre_check_0 = False  #484 (line in Coconut source)
                if _coconut_tre_check_0:  #484 (line in Coconut source)
                    (ok, stack,) = (  #484 (line in Coconut source)
                        ok._replace(err=_set_expect(ok.err, labels)) if ok.index == start and ok.err.messages else ok, above,)  #485 (line in Coconut source)
                    continue  #484 (line in Coconut source)
                else:  #484 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #484 (line in Coconut source)
                        ok._replace(err=_set_expect(ok.err, labels)) if ok.index == start and ok.err.messages else ok, above)  #485 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #487 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TryK):  #487 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TryK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _TryK, '_TryK', 0)  #487 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #487 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #487 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #487 (line in Coconut source)
                try:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #488 (line in Coconut source)
                except _coconut.NameError:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = False  #488 (line in Coconut source)
                if _coconut_tre_check_0:  #488 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #488 (line in Coconut source)
                    continue  #488 (line in Coconut source)
                else:  #488 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #488 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #489 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #489 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #489 (line in Coconut source)
                start = _coconut_sentinel  #489 (line in Coconut source)
                st = _coconut_sentinel  #489 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #489 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #489 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #489 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18[0]  #489 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_18[1]  #489 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #489 (line in Coconut source)
            if _coconut_case_match_check_1:  #489 (line in Coconut source)
                start = _coconut_match_set_name_start  #489 (line in Coconut source)
                st = _coconut_match_set_name_st  #489 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #489 (line in Coconut source)
                try:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #490 (line in Coconut source)
                except _coconut.NameError:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = False  #490 (line in Coconut source)
                if _coconut_tre_check_0:  #490 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _unknown(start, st)), above,)  #490 (line in Coconut source)
                    continue  #490 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _unknown(start, st)), above)  #490 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _BindK) or _coconut.isinstance(_coconut_case_match_to_1, _MapK) or _coconut.isinstance(_coconut_case_match_to_1, _ThenK) or _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_1, _ManyK) or _coconut.isinstance(_coconut_case_match_to_1, _LabelK) or _coconut.isinstance(_coconut_case_match_to_1, _TryK) or _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #461 (line in Coconut source)
                    _coconut.match_already_handled()  #461 (line in Coconut source)
                else:  #461 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #461 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #461 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _LabelK, _TryK, _LookAheadK))  #461 (line in Coconut source)
                finally: pass  #461 (line in Coconut source)
        return None  #456 (line in Coconut source)
_coconut_recursive_func_1 = _succeed  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #456 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def _fail(error: _Error, stack: _Stack) -> _Reply:  #493 (line in Coconut source)
    while True:  #493 (line in Coconut source)
        if not stack:  #494 (line in Coconut source)
            return error  #495 (line in Coconut source)
        frame: _Frame = stack[0]  #496 (line in Coconut source)
        above = stack[1]  #497 (line in Coconut source)
        if error.consumed:  #498 (line in Coconut source)
# only try_ catches an error after input was consumed
            try:  #500 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #500 (line in Coconut source)
            except _coconut.NameError:  #500 (line in Coconut source)
                _coconut_tre_check_0 = False  #500 (line in Coconut source)
            if _coconut_tre_check_0:  #500 (line in Coconut source)
                (error, stack,) = (_Error(error.err, False) if (isinstance)(frame, _TryK) else error, above,)  #500 (line in Coconut source)
                continue  #500 (line in Coconut source)
            else:  #500 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(error.err, False) if (isinstance)(frame, _TryK) else error, above)  #500 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #501 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #502 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #502 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_sentinel  #502 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_sentinel  #502 (line in Coconut source)
            start = _coconut_sentinel  #502 (line in Coconut source)
            mid = _coconut_sentinel  #502 (line in Coconut source)
            then_err = _coconut_sentinel  #502 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #502 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ThenK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #502 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #502 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #502 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_19[1]  #502 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_match_temp_19[2]  #502 (line in Coconut source)
                _coconut_case_match_check_2 = True  #502 (line in Coconut source)
        if _coconut_case_match_check_2:  #502 (line in Coconut source)
            start = _coconut_match_set_name_start  #502 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #502 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #502 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #502 (line in Coconut source)
            try:  #503 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #503 (line in Coconut source)
            except _coconut.NameError:  #503 (line in Coconut source)
                _coconut_tre_check_0 = False  #503 (line in Coconut source)
            if _coconut_tre_check_0:  #503 (line in Coconut source)
                (error, stack,) = (_Error(_merge(then_err, error.err), mid > start), above,)  #503 (line in Coconut source)
                continue  #503 (line in Coconut source)
            else:  #503 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(_merge(then_err, error.err), mid > start), above)  #503 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #504 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #504 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #504 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #504 (line in Coconut source)
                right = _coconut_sentinel  #504 (line in Coconut source)
                start = _coconut_sentinel  #504 (line in Coconut source)
                st = _coconut_sentinel  #504 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #504 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #504 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #504 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[0]  #504 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_20[1]  #504 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_20[2]  #504 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #504 (line in Coconut source)
            if _coconut_case_match_check_2:  #504 (line in Coconut source)
                right = _coconut_match_set_name_right  #504 (line in Coconut source)
                start = _coconut_match_set_name_start  #504 (line in Coconut source)
                st = _coconut_match_set_name_st  #504 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #504 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(start, error.err), above))  #505 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #506 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_sentinel  #506 (line in Coconut source)
                else_err = _coconut_sentinel  #506 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #506 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _OrElseK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #506 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #506 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_match_temp_21[1]  #506 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #506 (line in Coconut source)
            if _coconut_case_match_check_2:  #506 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #506 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #506 (line in Coconut source)
                try:  #507 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #507 (line in Coconut source)
                except _coconut.NameError:  #507 (line in Coconut source)
                    _coconut_tre_check_0 = False  #507 (line in Coconut source)
                if _coconut_tre_check_0:  #507 (line in Coconut source)
                    (error, stack,) = (_Error(_merge(else_err, error.err), False), above,)  #507 (line in Coconut source)
                    continue  #507 (line in Coconut source)
                else:  #507 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_merge(else_err, error.err), False), above)  #507 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #508 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #508 (line in Coconut source)
                labels = _coconut_sentinel  #508 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #508 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LabelK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #508 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #508 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_22[0]  #508 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #508 (line in Coconut source)
            if _coconut_case_match_check_2:  #508 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #508 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #508 (line in Coconut source)
                try:  #509 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #509 (line in Coconut source)
                except _coconut.NameError:  #509 (line in Coconut source)
                    _coconut_tre_check_0 = False  #509 (line in Coconut source)
                if _coconut_tre_check_0:  #509 (line in Coconut source)
                    (error, stack,) = (_Error(_set_expect(error.err, labels), False), above,)  #509 (line in Coconut source)
                    continue  #509 (line in Coconut source)
                else:  #509 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_set_expect(error.err, labels), False), above)  #509 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #510 (line in Coconut source)
            if TYPE_CHECKING:  #510 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #510 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #510 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #510 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #510 (line in Coconut source)
                items = _coconut_sentinel  #510 (line in Coconut source)
                start = _coconut_sentinel  #510 (line in Coconut source)
                st = _coconut_sentinel  #510 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #510 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ManyK and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #510 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #510 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_23[1]  #510 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_23[2]  #510 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_23[3]  #510 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #510 (line in Coconut source)
            if _coconut_case_match_check_2:  #510 (line in Coconut source)
                items = _coconut_match_set_name_items  #510 (line in Coconut source)
                start = _coconut_match_set_name_start  #510 (line in Coconut source)
                st = _coconut_match_set_name_st  #510 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #510 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(_unroll(items), start, st, error.err), above)  #511 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #512 (line in Coconut source)
            try:  #513 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #513 (line in Coconut source)
            except _coconut.NameError:  #513 (line in Coconut source)
                _coconut_tre_check_0 = False  #513 (line in Coconut source)
            if _coconut_tre_check_0:  #513 (line in Coconut source)
                (error, stack,) = (error, above,)  #513 (line in Coconut source)
                continue  #513 (line in Coconut source)
            else:  #513 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(error, above)  #513 (line in Coconut source)

        return None  #493 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #493 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #516 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #517 (line in Coconut source)
    return (  #518 (line in Coconut source)
        (list)(  #524 (line in Coconut source)
        (reversed)(  #523 (line in Coconut source)
        (list)(  #522 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #521 (line in Coconut source)
        (takewhile)(bool,  #520 (line in Coconut source)
        iterate(_coconut.operator.itemgetter((1)), items)))))))  #519 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #516 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def runParser(p: Parsec[_coconut_typevar_A_3], state: T.Any, name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_3]:  #531 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #536 (line in Coconut source)
    source = inp.decode("latin-1") if (isinstance)(inp, bytes) else inp  #537 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #538 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #539 (line in Coconut source)
    if TYPE_CHECKING:  #539 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #539 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #539 (line in Coconut source)
        x = _coconut_sentinel  #539 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #539 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ok and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #539 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #539 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #539 (line in Coconut source)
            _coconut_case_match_check_3 = True  #539 (line in Coconut source)
    if _coconut_case_match_check_3:  #539 (line in Coconut source)
        x = _coconut_match_set_name_x  #539 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #539 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #540 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #541 (line in Coconut source)
        if TYPE_CHECKING:  #541 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #541 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #541 (line in Coconut source)
            err = _coconut_sentinel  #541 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #541 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Error and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #541 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #541 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_25[0]  #541 (line in Coconut source)
                _coconut_case_match_check_3 = True  #541 (line in Coconut source)
        if _coconut_case_match_check_3:  #541 (line in Coconut source)
            err = _coconut_match_set_name_err  #541 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #541 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #542 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #538 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #538 (line in Coconut source)
                _coconut.match_already_handled()  #538 (line in Coconut source)
            else:  #538 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #538 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #538 (line in Coconut source)

    raise TypeError("not a reply")  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #531 (line in Coconut source)


runP = runParser  #546 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #549 (line in Coconut source)

@_coconut_tco  #549 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #549 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #549 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #556 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #560 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #561 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #562 (line in Coconut source)
    if TYPE_CHECKING:  #562 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #562 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #562 (line in Coconut source)
        x = _coconut_sentinel  #562 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right):  #562 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #562 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #562 (line in Coconut source)
            _coconut_case_match_check_4 = True  #562 (line in Coconut source)
    if _coconut_case_match_check_4:  #562 (line in Coconut source)
        x = _coconut_match_set_name_x  #562 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #562 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #563 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #564 (line in Coconut source)
        if TYPE_CHECKING:  #564 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #564 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #564 (line in Coconut source)
            err = _coconut_sentinel  #564 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left):  #564 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #564 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #564 (line in Coconut source)
                _coconut_case_match_check_4 = True  #564 (line in Coconut source)
        if _coconut_case_match_check_4:  #564 (line in Coconut source)
            err = _coconut_match_set_name_err  #564 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #564 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #565 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #561 (line in Coconut source)
        if TYPE_CHECKING:  #561 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #561 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #561 (line in Coconut source)
                _coconut.match_already_handled()  #561 (line in Coconut source)
            else:  #561 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #561 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #561 (line in Coconut source)

    raise TypeError("not an Either")  #566 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #556 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #572 (line in Coconut source)
# how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #572 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #577 (line in Coconut source)
# how Haskell shows a Char
    if (isinstance)(c, str) and len(c) == 1:  #579 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #579 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #577 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #582 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #585 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #582 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #589 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #595 (line in Coconut source)


    return (  #590 (line in Coconut source)
        _Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st))  #591 (line in Coconut source)
        if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0])  #592 (line in Coconut source)
        else _Error(_Err(idx, (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),), st), False))  #593 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #589 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #598 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #603 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #598 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #607 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #608 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #608 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #608 (line in Coconut source)
        _show_token, const, s, st, idx)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #607 (line in Coconut source)


def _tokens(show_tokens: _coconut.typing.Callable[[T.Any], str], next_pos: T.Any, toks: T.Any, st: _State, idx: int) -> _Reply:  #613 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #619 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #620 (line in Coconut source)
    _coconut_where_matched_0 = next((i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #621 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #622 (line in Coconut source)


    return (  #614 (line in Coconut source)
        _Ok(toks, _coconut_where_end_0, st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0), _unknown(_coconut_where_end_0, st))  #615 (line in Coconut source)
        if _coconut_where_matched_0 == len(toks)  #616 (line in Coconut source)
        else _Error(_Err(idx, (SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""), Expect(show_tokens(toks))), st), _coconut_where_matched_0 > 0))  #617 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #613 (line in Coconut source)


def tokens(showTokens: _coconut.typing.Callable[[T.Any], str], nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos], toks: T.Any) -> Parsec[T.Any]:  #625 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #629 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #625 (line in Coconut source)


def _token(show_tok: _coconut.typing.Callable[[T.Any], str], next_pos: T.Any, test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], st: _State, idx: int) -> _Reply:  #633 (line in Coconut source)
    at = idx - st.base  #634 (line in Coconut source)
    if at >= len(st.inp):  #635 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #636 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #637 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #638 (line in Coconut source)
    if TYPE_CHECKING:  #638 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #638 (line in Coconut source)
        x = _coconut_sentinel  #638 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #638 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #638 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #638 (line in Coconut source)
            _coconut_case_match_check_5 = True  #638 (line in Coconut source)
    if _coconut_case_match_check_5:  #638 (line in Coconut source)
        x = _coconut_match_set_name_x  #638 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #638 (line in Coconut source)
        new_state = st._replace(pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #639 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #640 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #641 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #633 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #645 (line in Coconut source)

def token(showTok: _coconut.typing.Callable[[T.Any], str], tokPos: _coconut.typing.Callable[[T.Any], SourcePos], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]) -> Parsec[_coconut_typevar_A_5]:  #645 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #653 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #645 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #657 (line in Coconut source)

def tokenPrim(  #657 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str], nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]  #658 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_6]:  #659 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #664 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #657 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def string_(s: str) -> Parsec:  #668 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #672 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #673 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #668 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (  #678 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #679 (line in Coconut source)
    if idx - st.base >= len(st.inp)  #680 (line in Coconut source)
    else _Error(_Err(idx, (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")), st), False)))  #681 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #678 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #685 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #689 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #685 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #693 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #697 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #693 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #701 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #701 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #705 (line in Coconut source)
    return _Try(asParsec(p))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #701 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #709 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #709 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #714 (line in Coconut source)
    return _LookAhead(asParsec(p))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #709 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #718 (line in Coconut source)

@_coconut_tco  #718 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #718 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #723 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #718 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #727 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #727 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #730 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #731 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #727 (line in Coconut source)


@_coconut_tco  #737 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #737 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #737 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #744 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #744 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #748 (line in Coconut source)
    return _Many(asParsec(p))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #744 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #752 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #752 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #759 (line in Coconut source)

@_coconut_tco  #759 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #759 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #764 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #759 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #770 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #770 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #774 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #774 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #777 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #777 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #780 (line in Coconut source)
    """A parser that only changes the state."""  #781 (line in Coconut source)
    return _Prim(lambda st, idx: ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(func(st, idx)))  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #780 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #785 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #785 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #792 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #796 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #792 (line in Coconut source)


class State(_coconut.typing.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #800 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #804 (line in Coconut source)


#: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #800 (line in Coconut source)
    _coconut_is_data = True  #800 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #800 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #800 (line in Coconut source)
    def __eq__(self, other):  #800 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #800 (line in Coconut source)
    def __hash__(self):  #800 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #800 (line in Coconut source)
    if not TYPE_CHECKING:  #800 (line in Coconut source)
        stateInput: T.Any  #800 (line in Coconut source)
        statePos: SourcePos  #800 (line in Coconut source)
        stateUser: T.Any  #800 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #800 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #800 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #800 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #800 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #800 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #800 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #800 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #800 (line in Coconut source)

getParserState: Parsec[State] = _Prim(  #808 (line in Coconut source)
    lambda st, idx: _Ok(State(st.inp[idx - st.base:], _position(st, idx), st.user), idx, st, _unknown(idx, st)))  #809 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #808 (line in Coconut source)


@_coconut_tco  #813 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #813 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(_set(lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)).__fmap__)(const(state))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #813 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #821 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #821 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #828 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #831 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #828 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #835 (line in Coconut source)

@_coconut_tco  #835 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #835 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #835 (line in Coconut source)


setState = putState  #842 (line in Coconut source)
updateState = modifyState  #843 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #849 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #849 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #849 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #853 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #853 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #857 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #857 (line in Coconut source)


@_coconut_tco  #861 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #861 (line in Coconut source)
# x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #863 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #861 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #869 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #869 (line in Coconut source)


@_coconut_tco  #876 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #876 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #879 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #876 (line in Coconut source)


@_coconut_tco  #883 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #883 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #887 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #883 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #891 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #891 (line in Coconut source)
anyToken = anyChar  #892 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #894 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #894 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #895 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #895 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #896 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #896 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #897 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #897 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #898 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #898 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #899 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #899 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #900 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #900 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #901 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #901 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #902 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #902 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #903 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #903 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #904 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #904 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #905 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #905 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #906 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #906 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #912 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #912 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #915 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #912 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #919 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #919 (line in Coconut source)

@_coconut_tco  #919 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_B_3]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_14, _coconut_typevar_B_3]]:  #919 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #919 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #926 (line in Coconut source)

@_coconut_tco  #926 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #926 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #933 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #933 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #940 (line in Coconut source)

@_coconut_tco  #940 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #940 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #943 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #940 (line in Coconut source)


@_coconut_tco  #947 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #947 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #947 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #954 (line in Coconut source)

@_coconut_tco  #954 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #954 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #957 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #954 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #961 (line in Coconut source)

@_coconut_tco  #961 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #961 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #964 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #961 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #968 (line in Coconut source)

@_coconut_tco  #968 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #968 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #968 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #975 (line in Coconut source)

@_coconut_tco  #975 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #975 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #978 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #975 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #982 (line in Coconut source)

@_coconut_tco  #982 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #982 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #985 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #982 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #989 (line in Coconut source)

@_coconut_tco  #989 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #989 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #993 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _alt(_then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #989 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #997 (line in Coconut source)

@_coconut_tco  #997 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #997 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1000 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #997 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1004 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1004 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #1008 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #1004 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1012 (line in Coconut source)

@_coconut_tco  #1012 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #1012 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1016 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1017 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #1012 (line in Coconut source)


@_coconut_tco  #1020 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1020 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(asParsec(op).__bind__(lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))), _Pure(x))  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1020 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1024 (line in Coconut source)

@_coconut_tco  #1024 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1024 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1024 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1031 (line in Coconut source)

@_coconut_tco  #1031 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1031 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1035 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1036 (line in Coconut source)
        lambda x: _alt(asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))), _Pure(x)))  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1031 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1041 (line in Coconut source)

@_coconut_tco  #1041 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1041 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1044 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1041 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1048 (line in Coconut source)

@_coconut_tco  #1048 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1048 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1052 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1048 (line in Coconut source)


@_coconut_tco  #1056 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1056 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1060 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1061 (line in Coconut source)
        _alt(  #1062 (line in Coconut source)
            try_(p).__bind__(lambda x: unexpected(_show_char(x))),  #1063 (line in Coconut source)
            _Pure(())))  #1064 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1056 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1072 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1072 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1075 (line in Coconut source)
    return _Pure(x)  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1072 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1079 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1079 (line in Coconut source)

@_coconut_tco  #1079 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_4]]) -> Parsec[_coconut_typevar_B_4]:  #1079 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1082 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1079 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1086 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1086 (line in Coconut source)

@_coconut_tco  #1086 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_5]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_32, _coconut_typevar_B_5]]:  #1086 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1089 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1090 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1086 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1093 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1093 (line in Coconut source)

@_coconut_tco  #1093 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_6], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_6]:  #1093 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1096 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1097 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1093 (line in Coconut source)


@_coconut_tco  #1100 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1100 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1104 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace(f"{msg}: {show(rest)}", ()) if rest else ())  #1105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1100 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1108 (line in Coconut source)

@_coconut_tco  #1108 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1108 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1113 (line in Coconut source)
    return _coconut_tail_call_of(_then)(parserTrace(msg), _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1108 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1117 (line in Coconut source)
    with open(path) as f:  #1118 (line in Coconut source)
        return parse(p, path, f.read())  #1119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1117 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1122 (line in Coconut source)

@_coconut_tco  #1122 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1122 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1125 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1122 (line in Coconut source)


__all__ = [  #1129 (line in Coconut source)
    "SourcePos",  #1130 (line in Coconut source)
    "sourceName",  #1131 (line in Coconut source)
    "sourceLine",  #1132 (line in Coconut source)
    "sourceColumn",  #1133 (line in Coconut source)
    "Message",  #1134 (line in Coconut source)
    "SysUnExpect",  #1135 (line in Coconut source)
    "UnExpect",  #1136 (line in Coconut source)
    "Expect",  #1137 (line in Coconut source)
    "Msg",  #1138 (line in Coconut source)
    "messageString",  #1139 (line in Coconut source)
    "ParseError",  #1140 (line in Coconut source)
    "errorPos",  #1141 (line in Coconut source)
    "errorMessages",  #1142 (line in Coconut source)
    "errorIsUnknown",  #1143 (line in Coconut source)
    "showErrorMessages",  #1144 (line in Coconut source)
    "Parsec",  #1145 (line in Coconut source)
    "Parser",  #1146 (line in Coconut source)
    "GenParser",  #1147 (line in Coconut source)
    "parserZero",  #1148 (line in Coconut source)
    "asParsec",  #1149 (line in Coconut source)
    "lazy",  #1150 (line in Coconut source)
    "runParser",  #1151 (line in Coconut source)
    "runP",  #1152 (line in Coconut source)
    "parse",  #1153 (line in Coconut source)
    "parseTest",  #1154 (line in Coconut source)
    "satisfy",  #1155 (line in Coconut source)
    "string",  #1156 (line in Coconut source)
    "string_",  #1157 (line in Coconut source)
    "eof",  #1158 (line in Coconut source)
    "unexpected",  #1159 (line in Coconut source)
    "parserFail",  #1160 (line in Coconut source)
    "try_",  #1161 (line in Coconut source)
    "lookAhead",  #1162 (line in Coconut source)
    "label",  #1163 (line in Coconut source)
    "labels", "_coconut_op_U3c_U3f_U3e",  #1164 (line in Coconut source)
    "many",  #1166 (line in Coconut source)
    "skipMany",  #1167 (line in Coconut source)
    "getPosition",  #1168 (line in Coconut source)
    "getInput",  #1169 (line in Coconut source)
    "getState",  #1170 (line in Coconut source)
    "putState",  #1171 (line in Coconut source)
    "modifyState",  #1172 (line in Coconut source)
    "setState",  #1173 (line in Coconut source)
    "updateState",  #1174 (line in Coconut source)
    "char",  #1175 (line in Coconut source)
    "oneOf",  #1176 (line in Coconut source)
    "noneOf",  #1177 (line in Coconut source)
    "anyChar",  #1178 (line in Coconut source)
    "anyToken",  #1179 (line in Coconut source)
    "space",  #1180 (line in Coconut source)
    "spaces",  #1181 (line in Coconut source)
    "newline",  #1182 (line in Coconut source)
    "crlf",  #1183 (line in Coconut source)
    "endOfLine",  #1184 (line in Coconut source)
    "tab",  #1185 (line in Coconut source)
    "upper",  #1186 (line in Coconut source)
    "lower",  #1187 (line in Coconut source)
    "alphaNum",  #1188 (line in Coconut source)
    "letter",  #1189 (line in Coconut source)
    "digit",  #1190 (line in Coconut source)
    "hexDigit",  #1191 (line in Coconut source)
    "octDigit",  #1192 (line in Coconut source)
    "choice",  #1193 (line in Coconut source)
    "option",  #1194 (line in Coconut source)
    "optionMaybe",  #1195 (line in Coconut source)
    "optional",  #1196 (line in Coconut source)
    "between",  #1197 (line in Coconut source)
    "skipMany1",  #1198 (line in Coconut source)
    "many1",  #1199 (line in Coconut source)
    "sepBy",  #1200 (line in Coconut source)
    "sepBy1",  #1201 (line in Coconut source)
    "endBy",  #1202 (line in Coconut source)
    "endBy1",  #1203 (line in Coconut source)
    "sepEndBy",  #1204 (line in Coconut source)
    "sepEndBy1",  #1205 (line in Coconut source)
    "count",  #1206 (line in Coconut source)
    "chainl",  #1207 (line in Coconut source)
    "chainl1",  #1208 (line in Coconut source)
    "chainr",  #1209 (line in Coconut source)
    "chainr1",  #1210 (line in Coconut source)
    "manyTill",  #1211 (line in Coconut source)
    "notFollowedBy",  #1212 (line in Coconut source)
    "SourceName",  #1213 (line in Coconut source)
    "Line",  #1214 (line in Coconut source)
    "Column",  #1215 (line in Coconut source)
    "newPos",  #1216 (line in Coconut source)
    "initialPos",  #1217 (line in Coconut source)
    "updatePosChar",  #1218 (line in Coconut source)
    "updatePosString",  #1219 (line in Coconut source)
    "incSourceLine",  #1220 (line in Coconut source)
    "incSourceColumn",  #1221 (line in Coconut source)
    "setSourceName",  #1222 (line in Coconut source)
    "setSourceLine",  #1223 (line in Coconut source)
    "setSourceColumn",  #1224 (line in Coconut source)
    "messageCompare",  #1225 (line in Coconut source)
    "messageEq",  #1226 (line in Coconut source)
    "newErrorMessage",  #1227 (line in Coconut source)
    "newErrorUnknown",  #1228 (line in Coconut source)
    "addErrorMessage",  #1229 (line in Coconut source)
    "setErrorMessage",  #1230 (line in Coconut source)
    "setErrorPos",  #1231 (line in Coconut source)
    "mergeError",  #1232 (line in Coconut source)
    "token",  #1233 (line in Coconut source)
    "tokens",  #1234 (line in Coconut source)
    "tokenPrim",  #1235 (line in Coconut source)
    "setPosition",  #1236 (line in Coconut source)
    "setInput",  #1237 (line in Coconut source)
    "State",  #1238 (line in Coconut source)
    "getParserState",  #1239 (line in Coconut source)
    "setParserState",  #1240 (line in Coconut source)
    "updateParserState",  #1241 (line in Coconut source)
    "manyAccum",  #1242 (line in Coconut source)
    "parserReturn",  #1243 (line in Coconut source)
    "parserBind",  #1244 (line in Coconut source)
    "parserPlus",  #1245 (line in Coconut source)
    "parsecMap",  #1246 (line in Coconut source)
    "parserTrace",  #1247 (line in Coconut source)
    "parserTraced",  #1248 (line in Coconut source)
    "parseFromFile"]  #1249 (line in Coconut source)
