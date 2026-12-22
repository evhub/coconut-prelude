#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4255ccd

# Compiled with Coconut version 3.4.0-post_dev11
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
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)

from prelude.base.classes import Monadic  #31 (line in Coconut source)
from prelude.base.classes import asTypeOf  #31 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Ordering  #32 (line in Coconut source)
from prelude.base.types import compare  #32 (line in Coconut source)
from prelude.base.show import show  #33 (line in Coconut source)
from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.base.io import putStrLn  #34 (line in Coconut source)
from prelude.Debug.Trace import trace  #35 (line in Coconut source)
from prelude.Data.Char import isSpace  #36 (line in Coconut source)
from prelude.Data.Char import isUpper  #36 (line in Coconut source)
from prelude.Data.Char import isLower  #36 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #36 (line in Coconut source)
from prelude.Data.Char import isAlpha  #36 (line in Coconut source)
from prelude.Data.Char import isDigit  #36 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #36 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #36 (line in Coconut source)


# Positions:


class SourcePos(_coconut.typing.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #42 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #46 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        sourceName: str  #42 (line in Coconut source)
        sourceLine: int  #42 (line in Coconut source)
        sourceColumn: int  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    def __str__(self) -> str:  #48 (line in Coconut source)
        return ('"{_coconut_format_0}" '.format(_coconut_format_0=(self.sourceName)) if self.sourceName else "") + "(line {_coconut_format_0}, column {_coconut_format_1})".format(_coconut_format_0=(self.sourceLine), _coconut_format_1=(self.sourceColumn))  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceName', 'sourceLine', 'sourceColumn'))  #49 (line in Coconut source)

SourceName = str  #52 (line in Coconut source)
Line = int  #53 (line in Coconut source)
Column = int  #54 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #56 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #57 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #58 (line in Coconut source)


def newPos(name: str, line: int, column: int) -> SourcePos:  #61 (line in Coconut source)
    """
    newPos :: SourceName -> Line -> Column -> SourcePos
    """  #64 (line in Coconut source)
    return SourcePos(name, line, column)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPos)  #61 (line in Coconut source)


def initialPos(name: str) -> SourcePos:  #68 (line in Coconut source)
    """
    initialPos :: SourceName -> SourcePos
    """  #71 (line in Coconut source)
    return SourcePos(name, 1, 1)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPos)  #68 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #75 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #75 (line in Coconut source)


def updatePosString(pos: SourcePos, s: str) -> SourcePos:  #79 (line in Coconut source)
    """
    updatePosString :: SourcePos -> String -> SourcePos
    -- the position after s, if s starts at pos (a tab moves to the next
    --  multiple of 8, plus 1)
    """  #84 (line in Coconut source)
    _coconut_where_newlines_0 = s.count("\n")  #86 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #87 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #88 (line in Coconut source)


    return SourcePos(pos.sourceName, pos.sourceLine + _coconut_where_newlines_0, reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #79 (line in Coconut source)


updatePosChar = updatePosString  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #94 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #101 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #108 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #115 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #122 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #122 (line in Coconut source)


class _State(_coconut.typing.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #129 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #135 (line in Coconut source)


    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        inp: T.Any  #129 (line in Coconut source)
        base: int  #129 (line in Coconut source)
        pos: SourcePos  #129 (line in Coconut source)
        start: int  #129 (line in Coconut source)
        user: T.Any  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #129 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #138 (line in Coconut source)
    """The position of the input at idx."""  #139 (line in Coconut source)
    if (isinstance)(st.inp, str):  #140 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #140 (line in Coconut source)
    return st.pos  #140 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #138 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #146 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #150 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #146 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #146 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #146 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('msg',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        msg: str  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #151 (line in Coconut source)
class UnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('msg',)  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        msg: str  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #152 (line in Coconut source)
class Expect(_coconut_union_Message, _coconut.typing.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('msg',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        msg: str  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #153 (line in Coconut source)
class Msg(_coconut_union_Message, _coconut.typing.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('msg',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        msg: str  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #154 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    Message = SysUnExpect | UnExpect | Expect | Msg  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #146 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #146 (line in Coconut source)
    Message = _coconut_union_Message  #146 (line in Coconut source)

def messageString(m: Message) -> str:  #157 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #160 (line in Coconut source)
    return m.msg  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #164 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #164 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #172 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #176 (line in Coconut source)
    return type(m1) is type(m2)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #172 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


class _Err(_coconut.typing.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        index: int  #183 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #183 (line in Coconut source)
        state: _State  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #183 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #186 (line in Coconut source)
    return _Err(idx, (), st)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #186 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #189 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages else e2 if e2.messages and not e1.messages else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index else e1 if e1.index > e2.index else e2)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #189 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #198 (line in Coconut source)
# setExpectErrors: replace err's Expect messages with labels
    return _Err(err.index, tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (tuple((Expect(l) for l in labels)) or (Expect(""),)), err.state)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #198 (line in Coconut source)


class ParseError(_coconut.typing.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #209 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #214 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        errorPos: SourcePos  #209 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

    def __str__(self) -> str:  #215 (line in Coconut source)
        return str(self.errorPos) + ":" + showErrorMessages(self.messages)  #215 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #215 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #218 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #221 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #225 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #221 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #229 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #232 (line in Coconut source)
    return not err.messages  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #229 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #236 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #239 (line in Coconut source)
    return ParseError(pos, (msg,))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #236 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #243 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #246 (line in Coconut source)
    return ParseError(pos, ())  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #250 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #257 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #265 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #265 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #272 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #277 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages else e2 if e2.messages and not e1.messages else ParseError(e1.errorPos, e1.messages + e2.messages) if e1.errorPos == e2.errorPos else max(e1, e2, key=errorPos))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #272 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #286 (line in Coconut source)
# nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #286 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #291 (line in Coconut source)
    return ("" if not ms else ms[0] if len(ms) == 1 else ", ".join(ms[:-1]) + " or " + ms[-1])  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #291 (line in Coconut source)


def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #298 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #300 (line in Coconut source)


    return "" if not _coconut_where_ms_0 else _commas_or(_coconut_where_ms_0) if not pre else pre + " " + _commas_or(_coconut_where_ms_0)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #298 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #303 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #307 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #312 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, SysUnExpect)]  #313 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, UnExpect)]  #314 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Expect)]  #315 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Msg)]  #316 (line in Coconut source)
    _coconut_where_show_sys_0 = "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input")  #317 (line in Coconut source)


# Parsers:


    return ((("\n") + ("\n".join(_clean((_coconut_where_show_sys_0, _show_many("unexpected", _coconut_where_unexpect_0), _show_many("expecting", _coconut_where_expect_0), _show_many("", _coconut_where_other_0)))))) if _coconut_where_ordered_0 else "unknown parse error")  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #303 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    if TYPE_CHECKING:  #323 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #323 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #323 (line in Coconut source)
    else:  #323 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #323 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #323 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        value: T.Any  #324 (line in Coconut source)
        index: int  #324 (line in Coconut source)
        state: _State  #324 (line in Coconut source)
        err: _Err  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #324 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.typing.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        err: _Err  #325 (line in Coconut source)
        consumed: bool  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #325 (line in Coconut source)


if TYPE_CHECKING:  #323 (line in Coconut source)
    _Reply = _Ok | _Error  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #323 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #323 (line in Coconut source)
    _Reply = _coconut_union__Reply  #323 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #363 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #328 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #333 (line in Coconut source)
    __slots__ = ()  #328 (line in Coconut source)
    if TYPE_CHECKING:  #328 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #328 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #328 (line in Coconut source)
    else:  #328 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #328 (line in Coconut source)

    @staticmethod  #345 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #346 (line in Coconut source)
        return _Pure(x)  #346 (line in Coconut source)


    @staticmethod  #348 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #349 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #349 (line in Coconut source)


    @staticmethod  #351 (line in Coconut source)
    def __empty__() -> Parsec:  #352 (line in Coconut source)
        return parserZero  #352 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #354 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)))  #355 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #358 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #360 (line in Coconut source)
        return _Bind(self, func)  #361 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #363 (line in Coconut source)
        return _Alt(self, asParsec(other))  #364 (line in Coconut source)


    @_coconut_tco  #366 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #366 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #366 (line in Coconut source)


    @_coconut_tco  #368 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #368 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #368 (line in Coconut source)


#: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #328 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #328 (line in Coconut source)
if TYPE_CHECKING:  #334 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #334 (line in Coconut source)
        __match_args__ = ('run',)  #334 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #334 (line in Coconut source)
        __slots__ = ()  #334 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #334 (line in Coconut source)
    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ('run',)  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #334 (line in Coconut source)
if TYPE_CHECKING:  #335 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #335 (line in Coconut source)
        __match_args__ = ('x',)  #335 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #335 (line in Coconut source)
            raise _coconut.NotImplementedError()  #335 (line in Coconut source)
        @_coconut.property  #335 (line in Coconut source)
        def x(self) -> 'T.Any':  #335 (line in Coconut source)
            raise _coconut.NotImplementedError()  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #335 (line in Coconut source)
        __slots__ = ()  #335 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #335 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ('x',)  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        x: T.Any  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #335 (line in Coconut source)
if TYPE_CHECKING:  #336 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #336 (line in Coconut source)
        __match_args__ = ('thunk',)  #336 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #336 (line in Coconut source)
            raise _coconut.NotImplementedError()  #336 (line in Coconut source)
        @_coconut.property  #336 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #336 (line in Coconut source)
            raise _coconut.NotImplementedError()  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #336 (line in Coconut source)
        __slots__ = ()  #336 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ('thunk',)  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #336 (line in Coconut source)
if TYPE_CHECKING:  #337 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #337 (line in Coconut source)
        __match_args__ = ('p', 'func')  #337 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #337 (line in Coconut source)
            raise _coconut.NotImplementedError()  #337 (line in Coconut source)
        @_coconut.property  #337 (line in Coconut source)
        def p(self) -> 'Parsec':  #337 (line in Coconut source)
            raise _coconut.NotImplementedError()  #337 (line in Coconut source)
        @_coconut.property  #337 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #337 (line in Coconut source)
            raise _coconut.NotImplementedError()  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #337 (line in Coconut source)
        __slots__ = ()  #337 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('p', 'func')  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        p: Parsec  #337 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #337 (line in Coconut source)
if TYPE_CHECKING:  #338 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #338 (line in Coconut source)
        __match_args__ = ('left', 'right')  #338 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
        @_coconut.property  #338 (line in Coconut source)
        def left(self) -> 'Parsec':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
        @_coconut.property  #338 (line in Coconut source)
        def right(self) -> 'Parsec':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #338 (line in Coconut source)
        __slots__ = ()  #338 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ('left', 'right')  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        left: Parsec  #338 (line in Coconut source)
        right: Parsec  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #338 (line in Coconut source)
if TYPE_CHECKING:  #339 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #339 (line in Coconut source)
        __match_args__ = ('inner',)  #339 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #339 (line in Coconut source)
            raise _coconut.NotImplementedError()  #339 (line in Coconut source)
        @_coconut.property  #339 (line in Coconut source)
        def inner(self) -> 'Parsec':  #339 (line in Coconut source)
            raise _coconut.NotImplementedError()  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #339 (line in Coconut source)
        __slots__ = ()  #339 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #339 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ('inner',)  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        inner: Parsec  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #339 (line in Coconut source)
if TYPE_CHECKING:  #340 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #340 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #340 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #340 (line in Coconut source)
            raise _coconut.NotImplementedError()  #340 (line in Coconut source)
        @_coconut.property  #340 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #340 (line in Coconut source)
            raise _coconut.NotImplementedError()  #340 (line in Coconut source)
        @_coconut.property  #340 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #340 (line in Coconut source)
            raise _coconut.NotImplementedError()  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #340 (line in Coconut source)
        __slots__ = ()  #340 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #340 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        labelled: Parsec  #340 (line in Coconut source)
        labels: T.Tuple[str, ...]  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #340 (line in Coconut source)
if TYPE_CHECKING:  #341 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
        __match_args__ = ('ahead',)  #341 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #341 (line in Coconut source)
            raise _coconut.NotImplementedError()  #341 (line in Coconut source)
        @_coconut.property  #341 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #341 (line in Coconut source)
            raise _coconut.NotImplementedError()  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
        __slots__ = ()  #341 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ('ahead',)  #341 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        ahead: Parsec  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #341 (line in Coconut source)
if TYPE_CHECKING:  #342 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
        __match_args__ = ('repeated',)  #342 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #342 (line in Coconut source)
            raise _coconut.NotImplementedError()  #342 (line in Coconut source)
        @_coconut.property  #342 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #342 (line in Coconut source)
            raise _coconut.NotImplementedError()  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
        __slots__ = ()  #342 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #342 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    _coconut_is_data = True  #342 (line in Coconut source)
    __match_args__ = ('repeated',)  #342 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #342 (line in Coconut source)
    def __eq__(self, other):  #342 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #342 (line in Coconut source)
    def __hash__(self):  #342 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #342 (line in Coconut source)
    if not TYPE_CHECKING:  #342 (line in Coconut source)
        repeated: Parsec  #342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #342 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #342 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #342 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #342 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #342 (line in Coconut source)

if TYPE_CHECKING:  #328 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Alt, _Try, _Label, _LookAhead, _Many)  #328 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #328 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #328 (line in Coconut source)

Parser = Parsec  #372 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #375 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #380 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #380 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #383 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, parserZero)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #383 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #391 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #391 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #396 (line in Coconut source)
    return _Lazy(thunk)  #397 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _reply pops the
# frames off again, each one turning its child's reply into its own. They
# call each other in tail position, so Coconut's TCO runs them as a loop,
# and the stack is a linked list of (frame, rest) pairs.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #391 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #407 (line in Coconut source)
    __slots__ = ()  #407 (line in Coconut source)
    if TYPE_CHECKING:  #407 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #407 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #407 (line in Coconut source)
    else:  #407 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #407 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #407 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #408 (line in Coconut source)
    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('func', 'start')  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #408 (line in Coconut source)
        start: int  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #408 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        start: int  #409 (line in Coconut source)
        mid: int  #409 (line in Coconut source)
        err: _Err  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #409 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #410 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        right: Parsec  #410 (line in Coconut source)
        start: int  #410 (line in Coconut source)
        state: _State  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #410 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #411 (line in Coconut source)
    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ('start', 'err')  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        start: int  #411 (line in Coconut source)
        err: _Err  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #411 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #412 (line in Coconut source)
    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ()  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        labels: T.Tuple[str, ...]  #413 (line in Coconut source)
        start: int  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #413 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #414 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ('start', 'state')  #414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        start: int  #414 (line in Coconut source)
        state: _State  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #414 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #415 (line in Coconut source)
    __slots__ = ()  #415 (line in Coconut source)
    _coconut_is_data = True  #415 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #415 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #415 (line in Coconut source)
    def __eq__(self, other):  #415 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #415 (line in Coconut source)
    def __hash__(self):  #415 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #415 (line in Coconut source)
    if not TYPE_CHECKING:  #415 (line in Coconut source)
        repeated: Parsec  #415 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #415 (line in Coconut source)
        start: int  #415 (line in Coconut source)
        state: _State  #415 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #415 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #415 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #415 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #415 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #415 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #415 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #415 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #415 (line in Coconut source)


if TYPE_CHECKING:  #407 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #407 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #407 (line in Coconut source)
    _Frame = _coconut_union__Frame  #407 (line in Coconut source)

if TYPE_CHECKING:  #418 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #418 (line in Coconut source)
else:  #418 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #418 (line in Coconut source)



@_coconut_tco  #421 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #421 (line in Coconut source)
    while True:  #421 (line in Coconut source)
        _coconut_case_match_to_0 = node  #422 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #423 (line in Coconut source)
        _coconut_match_set_name_run = _coconut_sentinel  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #423 (line in Coconut source)
            run = _coconut_sentinel  #423 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #423 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #423 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #423 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #423 (line in Coconut source)
                _coconut_case_match_check_0 = True  #423 (line in Coconut source)
        if _coconut_case_match_check_0:  #423 (line in Coconut source)
            if _coconut_match_set_name_run is not _coconut_sentinel:  #423 (line in Coconut source)
                run = _coconut_match_set_name_run  #423 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #423 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(run(st, idx), stack)  #424 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #425 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #425 (line in Coconut source)
                x = _coconut_sentinel  #425 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #425 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #425 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #425 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #425 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #425 (line in Coconut source)
            if _coconut_case_match_check_0:  #425 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #425 (line in Coconut source)
                    x = _coconut_match_set_name_x  #425 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #425 (line in Coconut source)
                return _coconut_tail_call_of(_reply)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #426 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #427 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #427 (line in Coconut source)
                thunk = _coconut_sentinel  #427 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #427 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #427 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #427 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_2[0]  #427 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #427 (line in Coconut source)
            if _coconut_case_match_check_0:  #427 (line in Coconut source)
                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #427 (line in Coconut source)
                    thunk = _coconut_match_set_name_thunk  #427 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #427 (line in Coconut source)
                try:  #428 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #428 (line in Coconut source)
                except _coconut.NameError:  #428 (line in Coconut source)
                    _coconut_tre_check_0 = False  #428 (line in Coconut source)
                if _coconut_tre_check_0:  #428 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #428 (line in Coconut source)
                    continue  #428 (line in Coconut source)
                else:  #428 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #428 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #429 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #429 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #429 (line in Coconut source)
                p = _coconut_sentinel  #429 (line in Coconut source)
                func = _coconut_sentinel  #429 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #429 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #429 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #429 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_3[0]  #429 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3[1]  #429 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #429 (line in Coconut source)
            if _coconut_case_match_check_0:  #429 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #429 (line in Coconut source)
                    p = _coconut_match_set_name_p  #429 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #429 (line in Coconut source)
                    func = _coconut_match_set_name_func  #429 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #429 (line in Coconut source)
                try:  #430 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #430 (line in Coconut source)
                except _coconut.NameError:  #430 (line in Coconut source)
                    _coconut_tre_check_0 = False  #430 (line in Coconut source)
                if _coconut_tre_check_0:  #430 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #430 (line in Coconut source)
                    continue  #430 (line in Coconut source)
                else:  #430 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #430 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #431 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #431 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #431 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #431 (line in Coconut source)
                left = _coconut_sentinel  #431 (line in Coconut source)
                right = _coconut_sentinel  #431 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #431 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #431 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #431 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #431 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #431 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #431 (line in Coconut source)
            if _coconut_case_match_check_0:  #431 (line in Coconut source)
                if _coconut_match_set_name_left is not _coconut_sentinel:  #431 (line in Coconut source)
                    left = _coconut_match_set_name_left  #431 (line in Coconut source)
                if _coconut_match_set_name_right is not _coconut_sentinel:  #431 (line in Coconut source)
                    right = _coconut_match_set_name_right  #431 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #431 (line in Coconut source)
                try:  #432 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #432 (line in Coconut source)
                except _coconut.NameError:  #432 (line in Coconut source)
                    _coconut_tre_check_0 = False  #432 (line in Coconut source)
                if _coconut_tre_check_0:  #432 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #432 (line in Coconut source)
                    continue  #432 (line in Coconut source)
                else:  #432 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #432 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #433 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #433 (line in Coconut source)
                inner = _coconut_sentinel  #433 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #433 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #433 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #433 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #433 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #433 (line in Coconut source)
            if _coconut_case_match_check_0:  #433 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #433 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #433 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #433 (line in Coconut source)
                try:  #434 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #434 (line in Coconut source)
                except _coconut.NameError:  #434 (line in Coconut source)
                    _coconut_tre_check_0 = False  #434 (line in Coconut source)
                if _coconut_tre_check_0:  #434 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #434 (line in Coconut source)
                    continue  #434 (line in Coconut source)
                else:  #434 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #434 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #435 (line in Coconut source)
            _coconut_match_set_name_labelled = _coconut_sentinel  #435 (line in Coconut source)
            _coconut_match_set_name_labels = _coconut_sentinel  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #435 (line in Coconut source)
                labelled = _coconut_sentinel  #435 (line in Coconut source)
                labels = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #435 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #435 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #435 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_6[0]  #435 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_6[1]  #435 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #435 (line in Coconut source)
            if _coconut_case_match_check_0:  #435 (line in Coconut source)
                if _coconut_match_set_name_labelled is not _coconut_sentinel:  #435 (line in Coconut source)
                    labelled = _coconut_match_set_name_labelled  #435 (line in Coconut source)
                if _coconut_match_set_name_labels is not _coconut_sentinel:  #435 (line in Coconut source)
                    labels = _coconut_match_set_name_labels  #435 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #435 (line in Coconut source)
                try:  #436 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #436 (line in Coconut source)
                except _coconut.NameError:  #436 (line in Coconut source)
                    _coconut_tre_check_0 = False  #436 (line in Coconut source)
                if _coconut_tre_check_0:  #436 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #436 (line in Coconut source)
                    continue  #436 (line in Coconut source)
                else:  #436 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #436 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #437 (line in Coconut source)
            _coconut_match_set_name_ahead = _coconut_sentinel  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #437 (line in Coconut source)
                ahead = _coconut_sentinel  #437 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #437 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #437 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #437 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_7[0]  #437 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #437 (line in Coconut source)
            if _coconut_case_match_check_0:  #437 (line in Coconut source)
                if _coconut_match_set_name_ahead is not _coconut_sentinel:  #437 (line in Coconut source)
                    ahead = _coconut_match_set_name_ahead  #437 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #437 (line in Coconut source)
                try:  #438 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #438 (line in Coconut source)
                except _coconut.NameError:  #438 (line in Coconut source)
                    _coconut_tre_check_0 = False  #438 (line in Coconut source)
                if _coconut_tre_check_0:  #438 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #438 (line in Coconut source)
                    continue  #438 (line in Coconut source)
                else:  #438 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #438 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #439 (line in Coconut source)
            _coconut_match_set_name_repeated = _coconut_sentinel  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #439 (line in Coconut source)
                repeated = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #439 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #439 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #439 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_8[0]  #439 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #439 (line in Coconut source)
            if _coconut_case_match_check_0:  #439 (line in Coconut source)
                if _coconut_match_set_name_repeated is not _coconut_sentinel:  #439 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #439 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #439 (line in Coconut source)
                try:  #440 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #440 (line in Coconut source)
                except _coconut.NameError:  #440 (line in Coconut source)
                    _coconut_tre_check_0 = False  #440 (line in Coconut source)
                if _coconut_tre_check_0:  #440 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #440 (line in Coconut source)
                    continue  #440 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #440 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_0, _Many):  #422 (line in Coconut source)
                    _coconut.match_already_handled()  #422 (line in Coconut source)
                else:  #422 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #422 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #422 (line in Coconut source)

        raise TypeError("not a parser: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #441 (line in Coconut source)
        return None  #421 (line in Coconut source)


_coconut_recursive_func_0 = _parse  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #421 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _reply(reply: _Reply, stack: _Stack) -> _Reply:  #444 (line in Coconut source)
    if not stack:  #445 (line in Coconut source)
        return reply  #446 (line in Coconut source)
    frame, above = stack  #447 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #448 (line in Coconut source)
        return _coconut_tail_call_of(_on_ok)(frame, reply, above)  #449 (line in Coconut source)
    return _coconut_tail_call_of(_on_error)(frame, T.cast(_Error, reply), above)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #444 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, above: _Stack) -> _Reply:  #453 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #454 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #455 (line in Coconut source)
    _coconut_match_set_name_func = _coconut_sentinel  #455 (line in Coconut source)
    _coconut_match_set_name_bind_start = _coconut_sentinel  #455 (line in Coconut source)
    if TYPE_CHECKING:  #455 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #455 (line in Coconut source)
        func = _coconut_sentinel  #455 (line in Coconut source)
        bind_start = _coconut_sentinel  #455 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #455 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #455 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #455 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_9[0]  #455 (line in Coconut source)
            _coconut_match_set_name_bind_start = _coconut_match_temp_9[1]  #455 (line in Coconut source)
            _coconut_case_match_check_1 = True  #455 (line in Coconut source)
    if _coconut_case_match_check_1:  #455 (line in Coconut source)
        if _coconut_match_set_name_func is not _coconut_sentinel:  #455 (line in Coconut source)
            func = _coconut_match_set_name_func  #455 (line in Coconut source)
        if _coconut_match_set_name_bind_start is not _coconut_sentinel:  #455 (line in Coconut source)
            bind_start = _coconut_match_set_name_bind_start  #455 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #455 (line in Coconut source)
        return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, (_ThenK(bind_start, ok.index, ok.err), above))  #456 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #459 (line in Coconut source)
        _coconut_match_set_name_mid = _coconut_sentinel  #459 (line in Coconut source)
        _coconut_match_set_name_first_err = _coconut_sentinel  #459 (line in Coconut source)
        if TYPE_CHECKING:  #459 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #459 (line in Coconut source)
            mid = _coconut_sentinel  #459 (line in Coconut source)
            first_err = _coconut_sentinel  #459 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #459 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #459 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #459 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_10[1]  #459 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_match_temp_10[2]  #459 (line in Coconut source)
                _coconut_case_match_check_1 = True  #459 (line in Coconut source)
        if _coconut_case_match_check_1:  #459 (line in Coconut source)
            if _coconut_match_set_name_mid is not _coconut_sentinel:  #459 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #459 (line in Coconut source)
            if _coconut_match_set_name_first_err is not _coconut_sentinel:  #459 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #459 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.index == mid):  #459 (line in Coconut source)
            _coconut_case_match_check_1 = False  #459 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                assert ok.index == mid  #459 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(err=_merge(first_err, ok.err)), above)  #461 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #462 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_sentinel  #462 (line in Coconut source)
        _coconut_match_set_name_left_err = _coconut_sentinel  #462 (line in Coconut source)
        if TYPE_CHECKING:  #462 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #462 (line in Coconut source)
            start = _coconut_sentinel  #462 (line in Coconut source)
            left_err = _coconut_sentinel  #462 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #462 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #462 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #462 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_11[0]  #462 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_match_temp_11[1]  #462 (line in Coconut source)
                _coconut_case_match_check_1 = True  #462 (line in Coconut source)
        if _coconut_case_match_check_1:  #462 (line in Coconut source)
            if _coconut_match_set_name_start is not _coconut_sentinel:  #462 (line in Coconut source)
                start = _coconut_match_set_name_start  #462 (line in Coconut source)
            if _coconut_match_set_name_left_err is not _coconut_sentinel:  #462 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #462 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.index == start):  #462 (line in Coconut source)
            _coconut_case_match_check_1 = False  #462 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #462 (line in Coconut source)
            if TYPE_CHECKING:  #462 (line in Coconut source)
                assert ok.index == start  #462 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(err=_merge(left_err, ok.err)), above)  #463 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #464 (line in Coconut source)
        _coconut_match_set_name_labels = _coconut_sentinel  #464 (line in Coconut source)
        _coconut_match_set_name_label_start = _coconut_sentinel  #464 (line in Coconut source)
        if TYPE_CHECKING:  #464 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #464 (line in Coconut source)
            labels = _coconut_sentinel  #464 (line in Coconut source)
            label_start = _coconut_sentinel  #464 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #464 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #464 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #464 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_match_temp_12[0]  #464 (line in Coconut source)
                _coconut_match_set_name_label_start = _coconut_match_temp_12[1]  #464 (line in Coconut source)
                _coconut_case_match_check_1 = True  #464 (line in Coconut source)
        if _coconut_case_match_check_1:  #464 (line in Coconut source)
            if _coconut_match_set_name_labels is not _coconut_sentinel:  #464 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #464 (line in Coconut source)
            if _coconut_match_set_name_label_start is not _coconut_sentinel:  #464 (line in Coconut source)
                label_start = _coconut_match_set_name_label_start  #464 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.index == label_start and ok.err.messages):  #464 (line in Coconut source)
            _coconut_case_match_check_1 = False  #464 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #464 (line in Coconut source)
            if TYPE_CHECKING:  #464 (line in Coconut source)
                assert ok.index == label_start and ok.err.messages  #464 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(err=_set_expect(ok.err, labels)), above)  #465 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #466 (line in Coconut source)
        _coconut_match_set_name_ahead_start = _coconut_sentinel  #466 (line in Coconut source)
        _coconut_match_set_name_ahead_state = _coconut_sentinel  #466 (line in Coconut source)
        if TYPE_CHECKING:  #466 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #466 (line in Coconut source)
            ahead_start = _coconut_sentinel  #466 (line in Coconut source)
            ahead_state = _coconut_sentinel  #466 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #466 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #466 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #466 (line in Coconut source)
                _coconut_match_set_name_ahead_start = _coconut_match_temp_13[0]  #466 (line in Coconut source)
                _coconut_match_set_name_ahead_state = _coconut_match_temp_13[1]  #466 (line in Coconut source)
                _coconut_case_match_check_1 = True  #466 (line in Coconut source)
        if _coconut_case_match_check_1:  #466 (line in Coconut source)
            if _coconut_match_set_name_ahead_start is not _coconut_sentinel:  #466 (line in Coconut source)
                ahead_start = _coconut_match_set_name_ahead_start  #466 (line in Coconut source)
            if _coconut_match_set_name_ahead_state is not _coconut_sentinel:  #466 (line in Coconut source)
                ahead_state = _coconut_match_set_name_ahead_state  #466 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #466 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(ok.value, ahead_start, ahead_state, _unknown(ahead_start, ahead_state)), above)  #467 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #468 (line in Coconut source)
        _coconut_match_set_name_repeated = _coconut_sentinel  #468 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #468 (line in Coconut source)
        _coconut_match_set_name_iter_start = _coconut_sentinel  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #468 (line in Coconut source)
            repeated = _coconut_sentinel  #468 (line in Coconut source)
            items = _coconut_sentinel  #468 (line in Coconut source)
            iter_start = _coconut_sentinel  #468 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #468 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #468 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #468 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_match_temp_14[0]  #468 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_14[1]  #468 (line in Coconut source)
                _coconut_match_set_name_iter_start = _coconut_match_temp_14[2]  #468 (line in Coconut source)
                _coconut_case_match_check_1 = True  #468 (line in Coconut source)
        if _coconut_case_match_check_1:  #468 (line in Coconut source)
            if _coconut_match_set_name_repeated is not _coconut_sentinel:  #468 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #468 (line in Coconut source)
            if _coconut_match_set_name_items is not _coconut_sentinel:  #468 (line in Coconut source)
                items = _coconut_match_set_name_items  #468 (line in Coconut source)
            if _coconut_match_set_name_iter_start is not _coconut_sentinel:  #468 (line in Coconut source)
                iter_start = _coconut_match_set_name_iter_start  #468 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #468 (line in Coconut source)
            if ok.index == iter_start:  #469 (line in Coconut source)
                raise ValueError("Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #470 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(repeated, ok.index, ok.state, (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #473 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #476 (line in Coconut source)
        pass  #477 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    return _coconut_tail_call_of(_reply)(ok, above)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #453 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _on_error(frame: _Frame, error: _Error, above: _Stack) -> _Reply:  #482 (line in Coconut source)
    if error.consumed:  #483 (line in Coconut source)
# only try_ catches an error after input was consumed
        return _coconut_tail_call_of(_reply)(_Error(error.err, False) if (isinstance)(frame, _TryK) else error, above)  #485 (line in Coconut source)
    _coconut_case_match_to_2 = frame  #486 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #487 (line in Coconut source)
    _coconut_match_set_name_start = _coconut_sentinel  #487 (line in Coconut source)
    _coconut_match_set_name_mid = _coconut_sentinel  #487 (line in Coconut source)
    _coconut_match_set_name_then_err = _coconut_sentinel  #487 (line in Coconut source)
    if TYPE_CHECKING:  #487 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #487 (line in Coconut source)
        start = _coconut_sentinel  #487 (line in Coconut source)
        mid = _coconut_sentinel  #487 (line in Coconut source)
        then_err = _coconut_sentinel  #487 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #487 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #487 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #487 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_15[0]  #487 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_match_temp_15[1]  #487 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_match_temp_15[2]  #487 (line in Coconut source)
            _coconut_case_match_check_2 = True  #487 (line in Coconut source)
    if _coconut_case_match_check_2:  #487 (line in Coconut source)
        if _coconut_match_set_name_start is not _coconut_sentinel:  #487 (line in Coconut source)
            start = _coconut_match_set_name_start  #487 (line in Coconut source)
        if _coconut_match_set_name_mid is not _coconut_sentinel:  #487 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #487 (line in Coconut source)
        if _coconut_match_set_name_then_err is not _coconut_sentinel:  #487 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #487 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #487 (line in Coconut source)
        return _coconut_tail_call_of(_reply)(_Error(_merge(then_err, error.err), mid > start), above)  #488 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #489 (line in Coconut source)
        _coconut_match_set_name_right = _coconut_sentinel  #489 (line in Coconut source)
        _coconut_match_set_name_alt_start = _coconut_sentinel  #489 (line in Coconut source)
        _coconut_match_set_name_alt_state = _coconut_sentinel  #489 (line in Coconut source)
        if TYPE_CHECKING:  #489 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #489 (line in Coconut source)
            right = _coconut_sentinel  #489 (line in Coconut source)
            alt_start = _coconut_sentinel  #489 (line in Coconut source)
            alt_state = _coconut_sentinel  #489 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #489 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #489 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #489 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_16[0]  #489 (line in Coconut source)
                _coconut_match_set_name_alt_start = _coconut_match_temp_16[1]  #489 (line in Coconut source)
                _coconut_match_set_name_alt_state = _coconut_match_temp_16[2]  #489 (line in Coconut source)
                _coconut_case_match_check_2 = True  #489 (line in Coconut source)
        if _coconut_case_match_check_2:  #489 (line in Coconut source)
            if _coconut_match_set_name_right is not _coconut_sentinel:  #489 (line in Coconut source)
                right = _coconut_match_set_name_right  #489 (line in Coconut source)
            if _coconut_match_set_name_alt_start is not _coconut_sentinel:  #489 (line in Coconut source)
                alt_start = _coconut_match_set_name_alt_start  #489 (line in Coconut source)
            if _coconut_match_set_name_alt_state is not _coconut_sentinel:  #489 (line in Coconut source)
                alt_state = _coconut_match_set_name_alt_state  #489 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #489 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(right, alt_start, alt_state, (_OrElseK(alt_start, error.err), above))  #490 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #491 (line in Coconut source)
        _coconut_match_set_name_else_err = _coconut_sentinel  #491 (line in Coconut source)
        if TYPE_CHECKING:  #491 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #491 (line in Coconut source)
            else_err = _coconut_sentinel  #491 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #491 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #491 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #491 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_match_temp_17[1]  #491 (line in Coconut source)
                _coconut_case_match_check_2 = True  #491 (line in Coconut source)
        if _coconut_case_match_check_2:  #491 (line in Coconut source)
            if _coconut_match_set_name_else_err is not _coconut_sentinel:  #491 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #491 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #491 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Error(_merge(else_err, error.err), False), above)  #492 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #493 (line in Coconut source)
        _coconut_match_set_name_labels = _coconut_sentinel  #493 (line in Coconut source)
        if TYPE_CHECKING:  #493 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #493 (line in Coconut source)
            labels = _coconut_sentinel  #493 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #493 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #493 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #493 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_match_temp_18[0]  #493 (line in Coconut source)
                _coconut_case_match_check_2 = True  #493 (line in Coconut source)
        if _coconut_case_match_check_2:  #493 (line in Coconut source)
            if _coconut_match_set_name_labels is not _coconut_sentinel:  #493 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #493 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #493 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Error(_set_expect(error.err, labels), False), above)  #494 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #495 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #495 (line in Coconut source)
        _coconut_match_set_name_done_start = _coconut_sentinel  #495 (line in Coconut source)
        _coconut_match_set_name_done_state = _coconut_sentinel  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #495 (line in Coconut source)
            items = _coconut_sentinel  #495 (line in Coconut source)
            done_start = _coconut_sentinel  #495 (line in Coconut source)
            done_state = _coconut_sentinel  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #495 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #495 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #495 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_19[1]  #495 (line in Coconut source)
                _coconut_match_set_name_done_start = _coconut_match_temp_19[2]  #495 (line in Coconut source)
                _coconut_match_set_name_done_state = _coconut_match_temp_19[3]  #495 (line in Coconut source)
                _coconut_case_match_check_2 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_2:  #495 (line in Coconut source)
            if _coconut_match_set_name_items is not _coconut_sentinel:  #495 (line in Coconut source)
                items = _coconut_match_set_name_items  #495 (line in Coconut source)
            if _coconut_match_set_name_done_start is not _coconut_sentinel:  #495 (line in Coconut source)
                done_start = _coconut_match_set_name_done_start  #495 (line in Coconut source)
            if _coconut_match_set_name_done_state is not _coconut_sentinel:  #495 (line in Coconut source)
                done_state = _coconut_match_set_name_done_state  #495 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #495 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(_unroll(items), done_start, done_state, error.err), above)  #496 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #497 (line in Coconut source)
        pass  #498 (line in Coconut source)
    return _coconut_tail_call_of(_reply)(error, above)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_error)  #482 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #502 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #503 (line in Coconut source)
    return ((list)((reversed)((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), items)))))))  #504 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #502 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #517 (line in Coconut source)

@_coconut_tco  #517 (line in Coconut source)
def runParser(p: Parsec[_coconut_typevar_A_3], state: T.Any, name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_3]:  #517 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #522 (line in Coconut source)
    source = inp.decode("latin-1") if (isinstance)(inp, bytes) else inp  #523 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #524 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #525 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #525 (line in Coconut source)
    if TYPE_CHECKING:  #525 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #525 (line in Coconut source)
        x = _coconut_sentinel  #525 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #525 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #525 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #525 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #525 (line in Coconut source)
            _coconut_case_match_check_3 = True  #525 (line in Coconut source)
    if _coconut_case_match_check_3:  #525 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #525 (line in Coconut source)
            x = _coconut_match_set_name_x  #525 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #525 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #526 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #527 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #527 (line in Coconut source)
        if TYPE_CHECKING:  #527 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #527 (line in Coconut source)
            err = _coconut_sentinel  #527 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #527 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #527 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #527 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_21[0]  #527 (line in Coconut source)
                _coconut_case_match_check_3 = True  #527 (line in Coconut source)
        if _coconut_case_match_check_3:  #527 (line in Coconut source)
            if _coconut_match_set_name_err is not _coconut_sentinel:  #527 (line in Coconut source)
                err = _coconut_match_set_name_err  #527 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #527 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #528 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #524 (line in Coconut source)
        if TYPE_CHECKING:  #524 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #524 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #524 (line in Coconut source)
                _coconut.match_already_handled()  #524 (line in Coconut source)
            else:  #524 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #524 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #524 (line in Coconut source)

    raise TypeError("not a reply")  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #517 (line in Coconut source)


runP = runParser  #532 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #535 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #535 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #535 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #542 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #546 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #547 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #548 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #548 (line in Coconut source)
    if TYPE_CHECKING:  #548 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #548 (line in Coconut source)
        x = _coconut_sentinel  #548 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right):  #548 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  #548 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #548 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #548 (line in Coconut source)
            _coconut_case_match_check_4 = True  #548 (line in Coconut source)
    if _coconut_case_match_check_4:  #548 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #548 (line in Coconut source)
            x = _coconut_match_set_name_x  #548 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #548 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #549 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #550 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #550 (line in Coconut source)
        if TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #550 (line in Coconut source)
            err = _coconut_sentinel  #550 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left):  #550 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  #550 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #550 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_23[0]  #550 (line in Coconut source)
                _coconut_case_match_check_4 = True  #550 (line in Coconut source)
        if _coconut_case_match_check_4:  #550 (line in Coconut source)
            if _coconut_match_set_name_err is not _coconut_sentinel:  #550 (line in Coconut source)
                err = _coconut_match_set_name_err  #550 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #550 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #551 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #547 (line in Coconut source)
        if TYPE_CHECKING:  #547 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #547 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Right) or _coconut.isinstance(_coconut_case_match_to_4, Left):  #547 (line in Coconut source)
                _coconut.match_already_handled()  #547 (line in Coconut source)
            else:  #547 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #547 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #547 (line in Coconut source)

    raise TypeError("not an Either")  #552 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #542 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #558 (line in Coconut source)
# how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #558 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #563 (line in Coconut source)
# how Haskell shows a Char
    if (isinstance)(c, str) and len(c) == 1:  #565 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #565 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #563 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #568 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #571 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #568 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #575 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #581 (line in Coconut source)


    return (_Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st)) if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0]) else _Error(_Err(idx, (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),), st), False))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #575 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #584 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #589 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #584 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #593 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #594 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #594 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(_show_token, const, s, st, idx)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #593 (line in Coconut source)


def _tokens(show_tokens: _coconut.typing.Callable[[T.Any], str], next_pos: T.Any, toks: T.Any, st: _State, idx: int) -> _Reply:  #599 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #605 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #606 (line in Coconut source)
    _coconut_where_matched_0 = next((i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #607 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #608 (line in Coconut source)


    return (_Ok(toks, _coconut_where_end_0, st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0), _unknown(_coconut_where_end_0, st)) if _coconut_where_matched_0 == len(toks) else _Error(_Err(idx, (SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""), Expect(show_tokens(toks))), st), _coconut_where_matched_0 > 0))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #599 (line in Coconut source)


def tokens(showTokens: _coconut.typing.Callable[[T.Any], str], nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos], toks: T.Any) -> Parsec[T.Any]:  #611 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #615 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #611 (line in Coconut source)


def _token(show_tok: _coconut.typing.Callable[[T.Any], str], next_pos: T.Any, test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], st: _State, idx: int) -> _Reply:  #619 (line in Coconut source)
    at = idx - st.base  #620 (line in Coconut source)
    if at >= len(st.inp):  #621 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #622 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #623 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #624 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #624 (line in Coconut source)
    if TYPE_CHECKING:  #624 (line in Coconut source)
        x = _coconut_sentinel  #624 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #624 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  #624 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #624 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #624 (line in Coconut source)
            _coconut_case_match_check_5 = True  #624 (line in Coconut source)
    if _coconut_case_match_check_5:  #624 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #624 (line in Coconut source)
            x = _coconut_match_set_name_x  #624 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #624 (line in Coconut source)
        new_state = st._replace(pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #625 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #626 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #627 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #619 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #631 (line in Coconut source)

def token(showTok: _coconut.typing.Callable[[T.Any], str], tokPos: _coconut.typing.Callable[[T.Any], SourcePos], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]) -> Parsec[_coconut_typevar_A_5]:  #631 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #639 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #631 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #643 (line in Coconut source)

def tokenPrim(showTok: _coconut.typing.Callable[[T.Any], str], nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]) -> Parsec[_coconut_typevar_A_6]:  #643 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #650 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #643 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def string_(s: str) -> Parsec:  #654 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #659 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #654 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (_Ok((), idx, st, _unknown(idx, st)) if idx - st.base >= len(st.inp) else _Error(_Err(idx, (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")), st), False)))  #664 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #664 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #671 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #675 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #671 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #679 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #683 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #679 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #687 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #687 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #691 (line in Coconut source)
    return _Try(asParsec(p))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #687 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #695 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #695 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #700 (line in Coconut source)
    return _LookAhead(asParsec(p))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #695 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #704 (line in Coconut source)

@_coconut_tco  #704 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #704 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #704 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #713 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #713 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #716 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #717 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #713 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #723 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #726 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #723 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #730 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #730 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #734 (line in Coconut source)
    return _Many(asParsec(p))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #730 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #738 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #738 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #745 (line in Coconut source)

@_coconut_tco  #745 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #745 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #750 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #745 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #756 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #756 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #760 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #760 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #763 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #763 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #766 (line in Coconut source)
    """A parser that only changes the state."""  #767 (line in Coconut source)
    return _Prim(lambda st, idx: ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(func(st, idx)))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #766 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #771 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #771 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #778 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #782 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #778 (line in Coconut source)


class State(_coconut.typing.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #786 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #790 (line in Coconut source)


#: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #786 (line in Coconut source)
    _coconut_is_data = True  #786 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #786 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #786 (line in Coconut source)
    def __eq__(self, other):  #786 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #786 (line in Coconut source)
    def __hash__(self):  #786 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #786 (line in Coconut source)
    if not TYPE_CHECKING:  #786 (line in Coconut source)
        stateInput: T.Any  #786 (line in Coconut source)
        statePos: SourcePos  #786 (line in Coconut source)
        stateUser: T.Any  #786 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #786 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #786 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #786 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #786 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #786 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #786 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #786 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #786 (line in Coconut source)

getParserState: Parsec[State] = _Prim(lambda st, idx: _Ok(State(st.inp[idx - st.base:], _position(st, idx), st.user), idx, st, _unknown(idx, st)))  #794 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #794 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #799 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #803 (line in Coconut source)
    return _coconut_tail_call_of(_set(lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)).__fmap__)(const(state))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #799 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #807 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #807 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #814 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #814 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #821 (line in Coconut source)

@_coconut_tco  #821 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #821 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #821 (line in Coconut source)


setState = putState  #828 (line in Coconut source)
updateState = modifyState  #829 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #835 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #835 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #835 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #839 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #839 (line in Coconut source)


@_coconut_tco  #843 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #843 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #843 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #847 (line in Coconut source)
# x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #849 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #847 (line in Coconut source)


@_coconut_tco  #855 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #855 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #855 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #862 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #865 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #862 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #869 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #873 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #869 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #877 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #877 (line in Coconut source)
anyToken = anyChar  #878 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #880 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #880 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #881 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #881 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #882 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #882 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #883 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #883 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #884 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #884 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #885 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #885 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #886 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #886 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #887 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #887 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #888 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #888 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #889 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #889 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #890 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #890 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #891 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #891 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #892 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #892 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #898 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #898 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #901 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #898 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #905 (line in Coconut source)

@_coconut_tco  #905 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_A_14]) -> Parsec[_coconut_typevar_A_14]:  #905 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #905 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #912 (line in Coconut source)

@_coconut_tco  #912 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #912 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #912 (line in Coconut source)


@_coconut_tco  #919 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #919 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #919 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #926 (line in Coconut source)

@_coconut_tco  #926 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #926 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #933 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #933 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #940 (line in Coconut source)

@_coconut_tco  #940 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #940 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #943 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #940 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #947 (line in Coconut source)

@_coconut_tco  #947 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #947 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #947 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #954 (line in Coconut source)

@_coconut_tco  #954 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #954 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #957 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #954 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #961 (line in Coconut source)

@_coconut_tco  #961 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #961 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #964 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #961 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #968 (line in Coconut source)

@_coconut_tco  #968 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #968 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #968 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #975 (line in Coconut source)

@_coconut_tco  #975 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #975 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _alt(_then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #975 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #983 (line in Coconut source)

@_coconut_tco  #983 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #983 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #986 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #983 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #990 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #990 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #994 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #995 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #990 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #998 (line in Coconut source)

@_coconut_tco  #998 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #998 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1002 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1003 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #998 (line in Coconut source)


@_coconut_tco  #1006 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1006 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(asParsec(op).__bind__(lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))), _Pure(x))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1006 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1010 (line in Coconut source)

@_coconut_tco  #1010 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1010 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1013 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1014 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1010 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1017 (line in Coconut source)

@_coconut_tco  #1017 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1017 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1021 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _alt(asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))), _Pure(x)))  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1017 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1027 (line in Coconut source)

@_coconut_tco  #1027 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1027 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1030 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1027 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1034 (line in Coconut source)

@_coconut_tco  #1034 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1034 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1038 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1039 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1034 (line in Coconut source)


@_coconut_tco  #1042 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1042 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(try_)(_alt(try_(p).__bind__(lambda x: unexpected(_show_char(x))), _Pure(())))  #1047 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1042 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1058 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1058 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1061 (line in Coconut source)
    return _Pure(x)  #1062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1058 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1065 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1065 (line in Coconut source)

@_coconut_tco  #1065 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_3]]) -> Parsec[_coconut_typevar_B_3]:  #1065 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1068 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1065 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1072 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1072 (line in Coconut source)

@_coconut_tco  #1072 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_32, _coconut_typevar_B_4]]:  #1072 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1075 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1072 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1079 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1079 (line in Coconut source)

@_coconut_tco  #1079 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_5], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_5]:  #1079 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1082 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1079 (line in Coconut source)


@_coconut_tco  #1086 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1086 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1090 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace("{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(msg), _coconut_format_1=(show(rest))), ()) if rest else ())  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1086 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1094 (line in Coconut source)

@_coconut_tco  #1094 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1094 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1099 (line in Coconut source)
    return _coconut_tail_call_of(_then)(parserTrace(msg), _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1094 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1103 (line in Coconut source)
    with open(path) as f:  #1104 (line in Coconut source)
        return parse(p, path, f.read())  #1105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1103 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1108 (line in Coconut source)

@_coconut_tco  #1108 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1108 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1111 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1108 (line in Coconut source)


__all__ = ["SourcePos", "sourceName", "sourceLine", "sourceColumn", "Message", "SysUnExpect", "UnExpect", "Expect", "Msg", "messageString", "ParseError", "errorPos", "errorMessages", "errorIsUnknown", "showErrorMessages", "Parsec", "Parser", "GenParser", "parserZero", "asParsec", "lazy", "runParser", "runP", "parse", "parseTest", "satisfy", "string", "string_", "eof", "unexpected", "parserFail", "try_", "lookAhead", "label", "labels", "_coconut_op_U3c_U3f_U3e", "many", "skipMany", "getPosition", "getInput", "getState", "putState", "modifyState", "setState", "updateState", "char", "oneOf", "noneOf", "anyChar", "anyToken", "space", "spaces", "newline", "crlf", "endOfLine", "tab", "upper", "lower", "alphaNum", "letter", "digit", "hexDigit", "octDigit", "choice", "option", "optionMaybe", "optional", "between", "skipMany1", "many1", "sepBy", "sepBy1", "endBy", "endBy1", "sepEndBy", "sepEndBy1", "count", "chainl", "chainl1", "chainr", "chainr1", "manyTill", "notFollowedBy", "SourceName", "Line", "Column", "newPos", "initialPos", "updatePosChar", "updatePosString", "incSourceLine", "incSourceColumn", "setSourceName", "setSourceLine", "setSourceColumn", "messageCompare", "messageEq", "newErrorMessage", "newErrorUnknown", "addErrorMessage", "setErrorMessage", "setErrorPos", "mergeError", "token", "tokens", "tokenPrim", "setPosition", "setInput", "State", "getParserState", "setParserState", "updateParserState", "manyAccum", "parserReturn", "parserBind", "parserPlus", "parsecMap", "parserTrace", "parserTraced", "parseFromFile"]  #1115 (line in Coconut source)
