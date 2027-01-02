#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5cf174d

# Compiled with Coconut version 3.4.0-post_dev144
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
    from prelude.Text.Parsec import operator <?>
    from prelude import operator <*, operator <$>, Right

    number = (("".join ..> int) <$> many1(digit)) <?> "number"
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import re as _re  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    import typing as T  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    try:  #38 (line in Coconut source)
        T = _coconut.typing  #38 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #38 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #38 (line in Coconut source)

from prelude.base.classes import Monadic  #40 (line in Coconut source)
from prelude.base.classes import asTypeOf  #40 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.base.types import Unit  #41 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.base.types import Left  #41 (line in Coconut source)
from prelude.base.types import Right  #41 (line in Coconut source)
from prelude.base.types import Either  #41 (line in Coconut source)
from prelude.base.types import Ordering  #41 (line in Coconut source)
from prelude.base.types import compare  #41 (line in Coconut source)
from prelude.base.show import show  #52 (line in Coconut source)
from prelude.base.io import IO  #53 (line in Coconut source)
from prelude.base.io import putStrLn  #53 (line in Coconut source)
from prelude.Debug.Trace import trace  #54 (line in Coconut source)
from prelude.Data.Char import isSpace  #55 (line in Coconut source)
from prelude.Data.Char import isUpper  #55 (line in Coconut source)
from prelude.Data.Char import isLower  #55 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #55 (line in Coconut source)
from prelude.Data.Char import isAlpha  #55 (line in Coconut source)
from prelude.Data.Char import isDigit  #55 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #55 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #55 (line in Coconut source)


# Positions:


class SourcePos(_coconut.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #70 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #74 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        sourceName: str  #70 (line in Coconut source)
        sourceLine: int  #70 (line in Coconut source)
        sourceColumn: int  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __str__(self) -> str:  #76 (line in Coconut source)
        return ((f'"{self.sourceName}" ' if self.sourceName else "")  #77 (line in Coconut source)
            + f"(line {self.sourceLine}, column {self.sourceColumn})")  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceName', 'sourceLine', 'sourceColumn'))  #76 (line in Coconut source)

SourceName = str  #82 (line in Coconut source)
Line = int  #83 (line in Coconut source)
Column = int  #84 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #86 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #87 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #88 (line in Coconut source)


def newPos(name: str, line: int, column: int) -> SourcePos:  #91 (line in Coconut source)
    """
    newPos :: SourceName -> Line -> Column -> SourcePos
    """  #94 (line in Coconut source)
    return SourcePos(name, line, column)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPos)  #91 (line in Coconut source)


def initialPos(name: str) -> SourcePos:  #98 (line in Coconut source)
    """
    initialPos :: SourceName -> SourcePos
    """  #101 (line in Coconut source)
    return SourcePos(name, 1, 1)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPos)  #98 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #105 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #105 (line in Coconut source)


def updatePosString(pos: SourcePos, s: str) -> SourcePos:  #109 (line in Coconut source)
    """
    updatePosString :: SourcePos -> String -> SourcePos
    -- the position after s, if s starts at pos (a tab moves to the next
    --  multiple of 8, plus 1)
    """  #114 (line in Coconut source)
    _coconut_where_newlines_0 = s.count("\n")  #120 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #121 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #122 (line in Coconut source)


    return SourcePos(  #115 (line in Coconut source)
        pos.sourceName,  #116 (line in Coconut source)
        pos.sourceLine + _coconut_where_newlines_0,  #117 (line in Coconut source)
        reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #109 (line in Coconut source)


updatePosChar = updatePosString  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #128 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #135 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #142 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #149 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #156 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #156 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #163 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #169 (line in Coconut source)


    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        inp: T.Any  #163 (line in Coconut source)
        base: int  #163 (line in Coconut source)
        pos: SourcePos  #163 (line in Coconut source)
        start: int  #163 (line in Coconut source)
        user: T.Any  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #163 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #172 (line in Coconut source)
    """The position of the input at idx."""  #173 (line in Coconut source)
    if (_coconut.isinstance)(st.inp, str):  #176 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #175 (line in Coconut source)
    return st.pos  #176 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #172 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #184 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #188 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    if TYPE_CHECKING:  #184 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #184 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #184 (line in Coconut source)
    else:  #184 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #184 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #184 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('msg',)  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        msg: str  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #189 (line in Coconut source)
class UnExpect(_coconut_union_Message, _coconut.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('msg',)  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        msg: str  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #190 (line in Coconut source)
class Expect(_coconut_union_Message, _coconut.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('msg',)  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        msg: str  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #191 (line in Coconut source)
class Msg(_coconut_union_Message, _coconut.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('msg',)  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        msg: str  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #192 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = SysUnExpect | UnExpect | Expect | Msg  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #184 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #184 (line in Coconut source)
    Message = _coconut_union_Message  #184 (line in Coconut source)

def messageString(m: Message) -> str:  #195 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #198 (line in Coconut source)
    return m.msg  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #202 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #202 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #210 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #214 (line in Coconut source)
    return type(m1) is type(m2)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #210 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


class _Err(_coconut.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        index: int  #221 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #221 (line in Coconut source)
        state: _State  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #221 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #224 (line in Coconut source)
    return _Err(idx, (), st)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #224 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #227 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages  #228 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #229 (line in Coconut source)
        else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index  #230 (line in Coconut source)
        else e1 if e1.index > e2.index  #231 (line in Coconut source)
        else e2)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #227 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #236 (line in Coconut source)
    # setExpectErrors: replace err's Expect messages with labels
    return _Err(  #238 (line in Coconut source)
        err.index,  #239 (line in Coconut source)
        tuple((m for m in err.messages if not (_coconut.isinstance)(m, Expect))) + (  #240 (line in Coconut source)
            tuple((Expect(l) for l in labels)) or (Expect(""),)),  #241 (line in Coconut source)
        err.state)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #236 (line in Coconut source)


class ParseError(_coconut.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #247 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #252 (line in Coconut source)

    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        errorPos: SourcePos  #247 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)

    def __str__(self) -> str:  #254 (line in Coconut source)
        return (str(self.errorPos) + ":" + showErrorMessages(self.messages))  #255 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #254 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #259 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #262 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #266 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #262 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #270 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #273 (line in Coconut source)
    return not err.messages  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #270 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #277 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #280 (line in Coconut source)
    return ParseError(pos, (msg,))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #277 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #284 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #287 (line in Coconut source)
    return ParseError(pos, ())  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #291 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #298 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(  #303 (line in Coconut source)
        messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #298 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #308 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #308 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #315 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #320 (line in Coconut source)
    return (  #321 (line in Coconut source)
        e1 if e1.messages and not e2.messages  #322 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #323 (line in Coconut source)
        else ParseError(  #324 (line in Coconut source)
            e1.errorPos, e1.messages + e2.messages  #325 (line in Coconut source)
        ) if e1.errorPos == e2.errorPos  #326 (line in Coconut source)
        else max(e1, e2, key=errorPos))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #315 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #331 (line in Coconut source)
    # nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #331 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #336 (line in Coconut source)
    return ("" if not ms  #337 (line in Coconut source)
        else ms[0] if len(ms) == 1  #338 (line in Coconut source)
        else ", ".join(ms[:-1]) + " or " + ms[-1])  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #343 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #345 (line in Coconut source)


    if not _coconut_where_ms_0:  #344 (line in Coconut source)
        return ""  #344 (line in Coconut source)
    if not pre:  #344 (line in Coconut source)
        return _coconut_tail_call_of(_commas_or)(_coconut_where_ms_0)  #344 (line in Coconut source)
    return pre + " " + _commas_or(_coconut_where_ms_0)  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #343 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #348 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #352 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #366 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, SysUnExpect)]  #367 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, UnExpect)]  #368 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, Expect)]  #369 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, Msg)]  #370 (line in Coconut source)
    _coconut_where_show_sys_0 = (  #371 (line in Coconut source)
        "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input"))  #372 (line in Coconut source)


    # Parsers:


    return (  #353 (line in Coconut source)
        (("\n") + (  #364 (line in Coconut source)
        "\n".join(  #354 (line in Coconut source)
            _clean((  #355 (line in Coconut source)
                    _coconut_where_show_sys_0,  #357 (line in Coconut source)
                    _show_many("unexpected", _coconut_where_unexpect_0),  #358 (line in Coconut source)
                    _show_many("expecting", _coconut_where_expect_0),  #359 (line in Coconut source)
                    _show_many("", _coconut_where_other_0)))))) if  #360 (line in Coconut source)
        _coconut_where_ordered_0 else "unknown parse error")  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #348 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    if TYPE_CHECKING:  #379 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #379 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #379 (line in Coconut source)
    else:  #379 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #379 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Reply = _coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #379 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        value: T.Any  #380 (line in Coconut source)
        index: int  #380 (line in Coconut source)
        state: _State  #380 (line in Coconut source)
        err: _Err  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #380 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        err: _Err  #381 (line in Coconut source)
        consumed: bool  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #381 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    _Reply: _coconut.typing.TypeAlias = _Ok | _Error  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #379 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #379 (line in Coconut source)
    _Reply = _coconut_union__Reply  #379 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #417 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #420 (line in Coconut source)
if TYPE_CHECKING:  #384 (line in Coconut source)
    class _coconut_type_first_Parsec(_coconut.type_first['Parsec']): pass  # pyright: ignore[reportMissingTypeArgument]  #384 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #384 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #389 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #384 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #384 (line in Coconut source)
    else:  #384 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Map', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #384 (line in Coconut source)

    @staticmethod  #402 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #403 (line in Coconut source)
        return _Pure(x)  #403 (line in Coconut source)


    @staticmethod  #405 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #406 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #406 (line in Coconut source)


    @staticmethod  #408 (line in Coconut source)
    def __empty__() -> Parsec:  #409 (line in Coconut source)
        return parserZero  #409 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #411 (line in Coconut source)
        return _Map(self, func)  #412 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #414 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #415 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #417 (line in Coconut source)
        return _Bind(self, func)  #418 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #420 (line in Coconut source)
        return _Alt(self, asParsec(other))  #421 (line in Coconut source)


    @_coconut_tco  #423 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #423 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #423 (line in Coconut source)


    @_coconut_tco  #425 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #425 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #425 (line in Coconut source)


    #: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #384 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parsec = _coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #384 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_tuple__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        pass  #390 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut_type_first_Parsec, _coconut_data_tuple__Prim[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __match_args__ = ('run',)  #390 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('run',)  #390 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #390 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #390 (line in Coconut source)
        __iter_getitem__ = None  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #390 (line in Coconut source)
if TYPE_CHECKING:  #391 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        pass  #391 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Parsec, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __match_args__ = ('x',)  #391 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
        @_coconut.property  #391 (line in Coconut source)
        def x(self) -> 'T.Any':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __slots__ = ()  #391 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('x',)  #391 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        x: T.Any  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #391 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #391 (line in Coconut source)
        __iter_getitem__ = None  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #391 (line in Coconut source)
if TYPE_CHECKING:  #392 (line in Coconut source)
    class _coconut_data_tuple__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        pass  #392 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut_type_first_Parsec, _coconut_data_tuple__Lazy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __match_args__ = ('thunk',)  #392 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __slots__ = ()  #392 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('thunk',)  #392 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #392 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #392 (line in Coconut source)
        __iter_getitem__ = None  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #392 (line in Coconut source)
if TYPE_CHECKING:  #393 (line in Coconut source)
    class _coconut_data_tuple__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        pass  #393 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut_type_first_Parsec, _coconut_data_tuple__Bind[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __match_args__ = ('p', 'func')  #393 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def p(self) -> 'Parsec':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __slots__ = ()  #393 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('p', 'func')  #393 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        p: Parsec  #393 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #393 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #393 (line in Coconut source)
        __iter_getitem__ = None  #393 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #393 (line in Coconut source)
if TYPE_CHECKING:  #394 (line in Coconut source)
    class _coconut_data_tuple__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        pass  #394 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut_type_first_Parsec, _coconut_data_tuple__Map[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #394 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
        @_coconut.property  #394 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
        @_coconut.property  #394 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __slots__ = ()  #394 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #394 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        mapped: Parsec  #394 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #394 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #394 (line in Coconut source)
        __iter_getitem__ = None  #394 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #394 (line in Coconut source)
if TYPE_CHECKING:  #395 (line in Coconut source)
    class _coconut_data_tuple__Alt(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec'], 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        pass  #395 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut_type_first_Parsec, _coconut_data_tuple__Alt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __match_args__ = ('left', 'right')  #395 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def left(self) -> 'Parsec':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def right(self) -> 'Parsec':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __slots__ = ()  #395 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('left', 'right')  #395 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        left: Parsec  #395 (line in Coconut source)
        right: Parsec  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #395 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #395 (line in Coconut source)
        __iter_getitem__ = None  #395 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #395 (line in Coconut source)
if TYPE_CHECKING:  #396 (line in Coconut source)
    class _coconut_data_tuple__Try(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        pass  #396 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut_type_first_Parsec, _coconut_data_tuple__Try[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __match_args__ = ('inner',)  #396 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
        @_coconut.property  #396 (line in Coconut source)
        def inner(self) -> 'Parsec':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
else:  #396 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __slots__ = ()  #396 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ('inner',)  #396 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        inner: Parsec  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #396 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #396 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #396 (line in Coconut source)
        __iter_getitem__ = None  #396 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #396 (line in Coconut source)
if TYPE_CHECKING:  #397 (line in Coconut source)
    class _coconut_data_tuple__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        pass  #397 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut_type_first_Parsec, _coconut_data_tuple__Label[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #397 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
        @_coconut.property  #397 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
        @_coconut.property  #397 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __slots__ = ()  #397 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        labelled: Parsec  #397 (line in Coconut source)
        labels: T.Tuple[str, ...]  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #397 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #397 (line in Coconut source)
        __iter_getitem__ = None  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #397 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_tuple__LookAhead(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        pass  #398 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut_type_first_Parsec, _coconut_data_tuple__LookAhead[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __match_args__ = ('ahead',)  #398 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('ahead',)  #398 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        ahead: Parsec  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #398 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #398 (line in Coconut source)
        __iter_getitem__ = None  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #398 (line in Coconut source)
if TYPE_CHECKING:  #399 (line in Coconut source)
    class _coconut_data_tuple__Many(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        pass  #399 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut_type_first_Parsec, _coconut_data_tuple__Many[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __match_args__ = ('repeated',)  #399 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #399 (line in Coconut source)
            raise _coconut.NotImplementedError()  #399 (line in Coconut source)
        @_coconut.property  #399 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #399 (line in Coconut source)
            raise _coconut.NotImplementedError()  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __slots__ = ()  #399 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('repeated',)  #399 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        repeated: Parsec  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #399 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #399 (line in Coconut source)
        __iter_getitem__ = None  #399 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #399 (line in Coconut source)

if TYPE_CHECKING:  #384 (line in Coconut source)
    _coconut_never_type_Parsec: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Prim[_coconut.typing.Any], _coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Lazy[_coconut.typing.Any], _coconut_data_tuple__Bind[_coconut.typing.Any], _coconut_data_tuple__Map[_coconut.typing.Any], _coconut_data_tuple__Alt[_coconut.typing.Any], _coconut_data_tuple__Try[_coconut.typing.Any], _coconut_data_tuple__Label[_coconut.typing.Any], _coconut_data_tuple__LookAhead[_coconut.typing.Any], _coconut_data_tuple__Many[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #384 (line in Coconut source)
    Parsec: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Parsec, _Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Map, _Alt, _Try, _Label, _LookAhead, _Many)  #384 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #384 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #384 (line in Coconut source)

Parser = Parsec  #429 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #432 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #440 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #440 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #444 (line in Coconut source)
    # (for pyright, a union isn't a class)
    parsers = T.cast(T.Any, Parsec)  #446 (line in Coconut source)
    resolved = p if (isinstance)(p, parsers) else (asTypeOf)(p, parserZero)  #447 (line in Coconut source)
    if not (isinstance)(resolved, parsers):  #448 (line in Coconut source)
        raise TypeError(f"expected a Parsec, but got {resolved!r}")  #449 (line in Coconut source)
    return resolved  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #440 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #453 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #453 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #458 (line in Coconut source)
    return _Lazy(thunk)  #459 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _succeed and _fail
# pop the frames off again, each one turning its child's reply into its
# own. They call each other in tail position, so Coconut's TCO runs them as
# a loop, and the stack is a linked list of (frame, rest) pairs. The most
# common nodes and frames come first, since a match tries them in order.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #453 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #470 (line in Coconut source)
    __slots__ = ()  #470 (line in Coconut source)
    if TYPE_CHECKING:  #470 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #470 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #470 (line in Coconut source)
    else:  #470 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #470 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #470 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #471 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('func', 'start')  #471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
    def __eq__(self, other):  #471 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #471 (line in Coconut source)
    def __hash__(self):  #471 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #471 (line in Coconut source)
        start: int  #471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #471 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('func',)  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #472 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #473 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        start: int  #473 (line in Coconut source)
        mid: int  #473 (line in Coconut source)
        err: _Err  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #473 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #473 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #474 (line in Coconut source)
    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #474 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        right: Parsec  #474 (line in Coconut source)
        start: int  #474 (line in Coconut source)
        state: _State  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #474 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #475 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('start', 'err')  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        start: int  #475 (line in Coconut source)
        err: _Err  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #475 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ()  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #477 (line in Coconut source)
    if not TYPE_CHECKING:  #477 (line in Coconut source)
        labels: T.Tuple[str, ...]  #477 (line in Coconut source)
        start: int  #477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #477 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #477 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #477 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('start', 'state')  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        start: int  #478 (line in Coconut source)
        state: _State  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #478 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #479 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        repeated: Parsec  #479 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #479 (line in Coconut source)
        start: int  #479 (line in Coconut source)
        state: _State  #479 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #479 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #479 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #479 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #479 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #479 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #479 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #479 (line in Coconut source)


if TYPE_CHECKING:  #470 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #470 (line in Coconut source)
else:  #470 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #470 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #470 (line in Coconut source)
    _Frame = _coconut_union__Frame  #470 (line in Coconut source)

if TYPE_CHECKING:  #482 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #482 (line in Coconut source)
else:  #482 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #482 (line in Coconut source)



@_coconut_tco  #485 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #485 (line in Coconut source)
    while True:  #485 (line in Coconut source)
        _coconut_case_match_to_0 = node  #486 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #487 (line in Coconut source)
        if TYPE_CHECKING:  #487 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #487 (line in Coconut source)
            _coconut_match_set_name_run = _coconut.unmatched  #487 (line in Coconut source)
            run = _coconut.unmatched  #487 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #487 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #487 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #487 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #487 (line in Coconut source)
                _coconut_case_match_check_0 = True  #487 (line in Coconut source)
        if _coconut_case_match_check_0:  #487 (line in Coconut source)
            run = _coconut_match_set_name_run  #487 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #487 (line in Coconut source)
            reply = run(st, idx)  #488 (line in Coconut source)
            if (_coconut.isinstance)(reply, _Ok):  #491 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #490 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Error, reply), stack)  #492 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #494 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #494 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #494 (line in Coconut source)
                p = _coconut.unmatched  #494 (line in Coconut source)
                func = _coconut.unmatched  #494 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #494 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #494 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #494 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #494 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[1]  #494 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #494 (line in Coconut source)
            if _coconut_case_match_check_0:  #494 (line in Coconut source)
                p = _coconut_match_set_name_p  #494 (line in Coconut source)
                func = _coconut_match_set_name_func  #494 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #494 (line in Coconut source)
                try:  #495 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #495 (line in Coconut source)
                except _coconut.NameError:  #495 (line in Coconut source)
                    _coconut_tre_check_0 = False  #495 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #495 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #495 (line in Coconut source)
                    continue  #495 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #495 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #496 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut.unmatched  #496 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #496 (line in Coconut source)
                mapped = _coconut.unmatched  #496 (line in Coconut source)
                func = _coconut.unmatched  #496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Map):  #496 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Map, '_Map', 2)  #496 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #496 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_2[0]  #496 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2[1]  #496 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_0:  #496 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #496 (line in Coconut source)
                func = _coconut_match_set_name_func  #496 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #496 (line in Coconut source)
                try:  #497 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #497 (line in Coconut source)
                except _coconut.NameError:  #497 (line in Coconut source)
                    _coconut_tre_check_0 = False  #497 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #497 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #497 (line in Coconut source)
                    continue  #497 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #497 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #498 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #498 (line in Coconut source)
                x = _coconut.unmatched  #498 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #498 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #498 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #498 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #498 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #498 (line in Coconut source)
            if _coconut_case_match_check_0:  #498 (line in Coconut source)
                x = _coconut_match_set_name_x  #498 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #498 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #499 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #500 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #500 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #500 (line in Coconut source)
                left = _coconut.unmatched  #500 (line in Coconut source)
                right = _coconut.unmatched  #500 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #500 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #500 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #500 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #500 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #500 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #500 (line in Coconut source)
            if _coconut_case_match_check_0:  #500 (line in Coconut source)
                left = _coconut_match_set_name_left  #500 (line in Coconut source)
                right = _coconut_match_set_name_right  #500 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #500 (line in Coconut source)
                try:  #501 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #501 (line in Coconut source)
                except _coconut.NameError:  #501 (line in Coconut source)
                    _coconut_tre_check_0 = False  #501 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #501 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #501 (line in Coconut source)
                    continue  #501 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #501 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #502 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut.unmatched  #502 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #502 (line in Coconut source)
                labelled = _coconut.unmatched  #502 (line in Coconut source)
                labels = _coconut.unmatched  #502 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #502 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #502 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #502 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_5[0]  #502 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #502 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #502 (line in Coconut source)
            if _coconut_case_match_check_0:  #502 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #502 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #502 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #502 (line in Coconut source)
                try:  #503 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #503 (line in Coconut source)
                except _coconut.NameError:  #503 (line in Coconut source)
                    _coconut_tre_check_0 = False  #503 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #503 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #503 (line in Coconut source)
                    continue  #503 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #503 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #504 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #504 (line in Coconut source)
                repeated = _coconut.unmatched  #504 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #504 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #504 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #504 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_6[0]  #504 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #504 (line in Coconut source)
            if _coconut_case_match_check_0:  #504 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #504 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #504 (line in Coconut source)
                try:  #505 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #505 (line in Coconut source)
                except _coconut.NameError:  #505 (line in Coconut source)
                    _coconut_tre_check_0 = False  #505 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #505 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #505 (line in Coconut source)
                    continue  #505 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #505 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #506 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut.unmatched  #506 (line in Coconut source)
                thunk = _coconut.unmatched  #506 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #506 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #506 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #506 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_7[0]  #506 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #506 (line in Coconut source)
            if _coconut_case_match_check_0:  #506 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #506 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #506 (line in Coconut source)
                try:  #507 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #507 (line in Coconut source)
                except _coconut.NameError:  #507 (line in Coconut source)
                    _coconut_tre_check_0 = False  #507 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #507 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #507 (line in Coconut source)
                    continue  #507 (line in Coconut source)
                else:  #507 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #507 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #508 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #508 (line in Coconut source)
                inner = _coconut.unmatched  #508 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #508 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #508 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #508 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #508 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #508 (line in Coconut source)
            if _coconut_case_match_check_0:  #508 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #508 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #508 (line in Coconut source)
                try:  #509 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #509 (line in Coconut source)
                except _coconut.NameError:  #509 (line in Coconut source)
                    _coconut_tre_check_0 = False  #509 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #509 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #509 (line in Coconut source)
                    continue  #509 (line in Coconut source)
                else:  #509 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #509 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #510 (line in Coconut source)
            if TYPE_CHECKING:  #510 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #510 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut.unmatched  #510 (line in Coconut source)
                ahead = _coconut.unmatched  #510 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #510 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #510 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #510 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_9[0]  #510 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #510 (line in Coconut source)
            if _coconut_case_match_check_0:  #510 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #510 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #510 (line in Coconut source)
                try:  #511 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #511 (line in Coconut source)
                except _coconut.NameError:  #511 (line in Coconut source)
                    _coconut_tre_check_0 = False  #511 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #511 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #511 (line in Coconut source)
                    continue  #511 (line in Coconut source)
                else:  #511 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #511 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #486 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Map) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #486 (line in Coconut source)
                    _coconut.match_already_handled()  #486 (line in Coconut source)
                else:  #486 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #486 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #486 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead))  #486 (line in Coconut source)
        return None  #485 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #485 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #514 (line in Coconut source)
    while True:  #514 (line in Coconut source)
        if not stack:  #515 (line in Coconut source)
            return ok  #516 (line in Coconut source)
        frame: _Frame = stack[0]  #517 (line in Coconut source)
        above = stack[1]  #518 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #519 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #520 (line in Coconut source)
        if TYPE_CHECKING:  #520 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #520 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #520 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #520 (line in Coconut source)
            func = _coconut.unmatched  #520 (line in Coconut source)
            start = _coconut.unmatched  #520 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #520 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #520 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #520 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #520 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10[1]  #520 (line in Coconut source)
                _coconut_case_match_check_1 = True  #520 (line in Coconut source)
        if _coconut_case_match_check_1:  #520 (line in Coconut source)
            func = _coconut_match_set_name_func  #520 (line in Coconut source)
            start = _coconut_match_set_name_start  #520 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #520 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #521 (line in Coconut source)
                asParsec(func(ok.value)),  #522 (line in Coconut source)
                ok.index,  #523 (line in Coconut source)
                ok.state,  #524 (line in Coconut source)
                (_ThenK(start, ok.index, ok.err), above))  #525 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #527 (line in Coconut source)
            if TYPE_CHECKING:  #527 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #527 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #527 (line in Coconut source)
                func = _coconut.unmatched  #527 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _MapK):  #527 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _MapK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _MapK, '_MapK', 1)  #527 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #527 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11[0]  #527 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #527 (line in Coconut source)
            if _coconut_case_match_check_1:  #527 (line in Coconut source)
                func = _coconut_match_set_name_func  #527 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #527 (line in Coconut source)
                try:  #528 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #528 (line in Coconut source)
                except _coconut.NameError:  #528 (line in Coconut source)
                    _coconut_tre_check_0 = False  #528 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #528 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.err), above,)  #528 (line in Coconut source)
                    continue  #528 (line in Coconut source)
                else:  #528 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.err), above)  #528 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #529 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut.unmatched  #529 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut.unmatched  #529 (line in Coconut source)
                mid = _coconut.unmatched  #529 (line in Coconut source)
                first_err = _coconut.unmatched  #529 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #529 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #529 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #529 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_12[1]  #529 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_match_temp_12[2]  #529 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #529 (line in Coconut source)
            if _coconut_case_match_check_1:  #529 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #529 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #529 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #529 (line in Coconut source)
                # an empty ok after p keeps p's error (for its "expecting"s)
                try:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #531 (line in Coconut source)
                except _coconut.NameError:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = False  #531 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #531 (line in Coconut source)
                    (ok, stack,) = (  #531 (line in Coconut source)
                        _Ok(  #532 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #533 (line in Coconut source)
                        ) if ok.index == mid else ok,  #534 (line in Coconut source)
                        above,)  #535 (line in Coconut source)
                    continue  #531 (line in Coconut source)
                else:  #531 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #531 (line in Coconut source)
                        _Ok(  #532 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #533 (line in Coconut source)
                        ) if ok.index == mid else ok,  #534 (line in Coconut source)
                        above)  #535 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #537 (line in Coconut source)
            if TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #537 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #537 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 3)  #537 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #537 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #537 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #537 (line in Coconut source)
                try:  #538 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #538 (line in Coconut source)
                except _coconut.NameError:  #538 (line in Coconut source)
                    _coconut_tre_check_0 = False  #538 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #538 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #538 (line in Coconut source)
                    continue  #538 (line in Coconut source)
                else:  #538 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #538 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #539 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #539 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut.unmatched  #539 (line in Coconut source)
                start = _coconut.unmatched  #539 (line in Coconut source)
                left_err = _coconut.unmatched  #539 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #539 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #539 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #539 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_14[0]  #539 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_match_temp_14[1]  #539 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #539 (line in Coconut source)
            if _coconut_case_match_check_1:  #539 (line in Coconut source)
                start = _coconut_match_set_name_start  #539 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #539 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #539 (line in Coconut source)
                try:  #540 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #540 (line in Coconut source)
                except _coconut.NameError:  #540 (line in Coconut source)
                    _coconut_tre_check_0 = False  #540 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #540 (line in Coconut source)
                    (ok, stack,) = (  #540 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #541 (line in Coconut source)
                        above,)  #542 (line in Coconut source)
                    continue  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #540 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #541 (line in Coconut source)
                        above)  #542 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #544 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #544 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #544 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #544 (line in Coconut source)
                repeated = _coconut.unmatched  #544 (line in Coconut source)
                items = _coconut.unmatched  #544 (line in Coconut source)
                start = _coconut.unmatched  #544 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #544 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #544 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #544 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_15[0]  #544 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_15[1]  #544 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_15[2]  #544 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #544 (line in Coconut source)
            if _coconut_case_match_check_1:  #544 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #544 (line in Coconut source)
                items = _coconut_match_set_name_items  #544 (line in Coconut source)
                start = _coconut_match_set_name_start  #544 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #544 (line in Coconut source)
                if ok.index == start:  #545 (line in Coconut source)
                    raise ValueError(  #546 (line in Coconut source)
                        "Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #547 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #549 (line in Coconut source)
                    repeated,  #550 (line in Coconut source)
                    ok.index,  #551 (line in Coconut source)
                    ok.state,  #552 (line in Coconut source)
                    (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #553 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #555 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #555 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #555 (line in Coconut source)
                labels = _coconut.unmatched  #555 (line in Coconut source)
                start = _coconut.unmatched  #555 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #555 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #555 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #555 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_16[0]  #555 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_16[1]  #555 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #555 (line in Coconut source)
            if _coconut_case_match_check_1:  #555 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #555 (line in Coconut source)
                start = _coconut_match_set_name_start  #555 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #555 (line in Coconut source)
                try:  #556 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #556 (line in Coconut source)
                except _coconut.NameError:  #556 (line in Coconut source)
                    _coconut_tre_check_0 = False  #556 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #556 (line in Coconut source)
                    (ok, stack,) = (  #556 (line in Coconut source)
                        ok._replace(  #557 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #558 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #559 (line in Coconut source)
                        above,)  #560 (line in Coconut source)
                    continue  #556 (line in Coconut source)
                else:  #556 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #556 (line in Coconut source)
                        ok._replace(  #557 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #558 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #559 (line in Coconut source)
                        above)  #560 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #562 (line in Coconut source)
            if TYPE_CHECKING:  #562 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #562 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TryK):  #562 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TryK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _TryK, '_TryK', 0)  #562 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #562 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #562 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #562 (line in Coconut source)
                try:  #563 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #563 (line in Coconut source)
                except _coconut.NameError:  #563 (line in Coconut source)
                    _coconut_tre_check_0 = False  #563 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #563 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #563 (line in Coconut source)
                    continue  #563 (line in Coconut source)
                else:  #563 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #563 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #564 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #564 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #564 (line in Coconut source)
                start = _coconut.unmatched  #564 (line in Coconut source)
                st = _coconut.unmatched  #564 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #564 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #564 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #564 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18[0]  #564 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_18[1]  #564 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #564 (line in Coconut source)
            if _coconut_case_match_check_1:  #564 (line in Coconut source)
                start = _coconut_match_set_name_start  #564 (line in Coconut source)
                st = _coconut_match_set_name_st  #564 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #564 (line in Coconut source)
                try:  #565 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #565 (line in Coconut source)
                except _coconut.NameError:  #565 (line in Coconut source)
                    _coconut_tre_check_0 = False  #565 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #565 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _unknown(start, st)), above,)  #565 (line in Coconut source)
                    continue  #565 (line in Coconut source)
                else:  #565 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _unknown(start, st)), above)  #565 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #519 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _BindK) or _coconut.isinstance(_coconut_case_match_to_1, _MapK) or _coconut.isinstance(_coconut_case_match_to_1, _ThenK) or _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_1, _ManyK) or _coconut.isinstance(_coconut_case_match_to_1, _LabelK) or _coconut.isinstance(_coconut_case_match_to_1, _TryK) or _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #519 (line in Coconut source)
                    _coconut.match_already_handled()  #519 (line in Coconut source)
                else:  #519 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #519 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #519 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _LabelK, _TryK, _LookAheadK))  #519 (line in Coconut source)
        return None  #514 (line in Coconut source)
_coconut_recursive_func_1 = _succeed  #514 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #514 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def _fail(error: _Error, stack: _Stack) -> _Reply:  #568 (line in Coconut source)
    while True:  #568 (line in Coconut source)
        if not stack:  #569 (line in Coconut source)
            return error  #570 (line in Coconut source)
        frame: _Frame = stack[0]  #571 (line in Coconut source)
        above = stack[1]  #572 (line in Coconut source)
        if error.consumed:  #573 (line in Coconut source)
            # only try_ catches an error after input was consumed
            try:  #575 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #575 (line in Coconut source)
            except _coconut.NameError:  #575 (line in Coconut source)
                _coconut_tre_check_0 = False  #575 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #575 (line in Coconut source)
                (error, stack,) = (  #575 (line in Coconut source)
                    _Error(error.err, False) if (_coconut.isinstance)(frame, _TryK) else error, above,)  #576 (line in Coconut source)
                continue  #575 (line in Coconut source)
            else:  #575 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(  #575 (line in Coconut source)
                    _Error(error.err, False) if (_coconut.isinstance)(frame, _TryK) else error, above)  #576 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #578 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #579 (line in Coconut source)
        if TYPE_CHECKING:  #579 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #579 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #579 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut.unmatched  #579 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut.unmatched  #579 (line in Coconut source)
            start = _coconut.unmatched  #579 (line in Coconut source)
            mid = _coconut.unmatched  #579 (line in Coconut source)
            then_err = _coconut.unmatched  #579 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #579 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ThenK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #579 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #579 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #579 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_19[1]  #579 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_match_temp_19[2]  #579 (line in Coconut source)
                _coconut_case_match_check_2 = True  #579 (line in Coconut source)
        if _coconut_case_match_check_2:  #579 (line in Coconut source)
            start = _coconut_match_set_name_start  #579 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #579 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #579 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #579 (line in Coconut source)
            try:  #580 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #580 (line in Coconut source)
            except _coconut.NameError:  #580 (line in Coconut source)
                _coconut_tre_check_0 = False  #580 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #580 (line in Coconut source)
                (error, stack,) = (_Error(_merge(then_err, error.err), mid > start), above,)  #580 (line in Coconut source)
                continue  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(_merge(then_err, error.err), mid > start), above)  #580 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #581 (line in Coconut source)
            if TYPE_CHECKING:  #581 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #581 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #581 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #581 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #581 (line in Coconut source)
                right = _coconut.unmatched  #581 (line in Coconut source)
                start = _coconut.unmatched  #581 (line in Coconut source)
                st = _coconut.unmatched  #581 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #581 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #581 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #581 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[0]  #581 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_20[1]  #581 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_20[2]  #581 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #581 (line in Coconut source)
            if _coconut_case_match_check_2:  #581 (line in Coconut source)
                right = _coconut_match_set_name_right  #581 (line in Coconut source)
                start = _coconut_match_set_name_start  #581 (line in Coconut source)
                st = _coconut_match_set_name_st  #581 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #581 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(start, error.err), above))  #582 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #583 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut.unmatched  #583 (line in Coconut source)
                else_err = _coconut.unmatched  #583 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #583 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _OrElseK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #583 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #583 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_match_temp_21[1]  #583 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #583 (line in Coconut source)
            if _coconut_case_match_check_2:  #583 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #583 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #583 (line in Coconut source)
                try:  #584 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #584 (line in Coconut source)
                except _coconut.NameError:  #584 (line in Coconut source)
                    _coconut_tre_check_0 = False  #584 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #584 (line in Coconut source)
                    (error, stack,) = (_Error(_merge(else_err, error.err), False), above,)  #584 (line in Coconut source)
                    continue  #584 (line in Coconut source)
                else:  #584 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_merge(else_err, error.err), False), above)  #584 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #585 (line in Coconut source)
            if TYPE_CHECKING:  #585 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #585 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #585 (line in Coconut source)
                labels = _coconut.unmatched  #585 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #585 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LabelK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #585 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #585 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_22[0]  #585 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #585 (line in Coconut source)
            if _coconut_case_match_check_2:  #585 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #585 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #585 (line in Coconut source)
                try:  #586 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #586 (line in Coconut source)
                except _coconut.NameError:  #586 (line in Coconut source)
                    _coconut_tre_check_0 = False  #586 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #586 (line in Coconut source)
                    (error, stack,) = (_Error(_set_expect(error.err, labels), False), above,)  #586 (line in Coconut source)
                    continue  #586 (line in Coconut source)
                else:  #586 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_set_expect(error.err, labels), False), above)  #586 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #587 (line in Coconut source)
            if TYPE_CHECKING:  #587 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #587 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #587 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #587 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #587 (line in Coconut source)
                items = _coconut.unmatched  #587 (line in Coconut source)
                start = _coconut.unmatched  #587 (line in Coconut source)
                st = _coconut.unmatched  #587 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #587 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ManyK and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #587 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #587 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_23[1]  #587 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_23[2]  #587 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_23[3]  #587 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #587 (line in Coconut source)
            if _coconut_case_match_check_2:  #587 (line in Coconut source)
                items = _coconut_match_set_name_items  #587 (line in Coconut source)
                start = _coconut_match_set_name_start  #587 (line in Coconut source)
                st = _coconut_match_set_name_st  #587 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #587 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(_unroll(items), start, st, error.err), above)  #588 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #589 (line in Coconut source)
            try:  #590 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #590 (line in Coconut source)
            except _coconut.NameError:  #590 (line in Coconut source)
                _coconut_tre_check_0 = False  #590 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #590 (line in Coconut source)
                (error, stack,) = (error, above,)  #590 (line in Coconut source)
                continue  #590 (line in Coconut source)
            else:  #590 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(error, above)  #590 (line in Coconut source)

        return None  #568 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #568 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #568 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #593 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #594 (line in Coconut source)
    return ((list)(  #595 (line in Coconut source)
        (reversed)(  #600 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #598 (line in Coconut source)
        (takewhile)(bool,  #597 (line in Coconut source)
        iterate(_coconut.operator.itemgetter((1)), items))])))  #596 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #593 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #608 (line in Coconut source)

@_coconut_tco  #618 (line in Coconut source)
def runParser(  #608 (line in Coconut source)
    p: Parsec[_coconut_typevar_A_3],  #609 (line in Coconut source)
    state: T.Any,  #610 (line in Coconut source)
    name: str,  #611 (line in Coconut source)
    inp: T.Any  #612 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_3]:  #613 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #618 (line in Coconut source)
    source = inp.decode("latin-1") if (_coconut.isinstance)(inp, bytes) else inp  #619 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #620 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #621 (line in Coconut source)
    if TYPE_CHECKING:  #621 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #621 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #621 (line in Coconut source)
        x = _coconut.unmatched  #621 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #621 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ok and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #621 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #621 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #621 (line in Coconut source)
            _coconut_case_match_check_3 = True  #621 (line in Coconut source)
    if _coconut_case_match_check_3:  #621 (line in Coconut source)
        x = _coconut_match_set_name_x  #621 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #621 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #622 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #623 (line in Coconut source)
        if TYPE_CHECKING:  #623 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #623 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #623 (line in Coconut source)
            err = _coconut.unmatched  #623 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #623 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Error and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #623 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #623 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_25[0]  #623 (line in Coconut source)
                _coconut_case_match_check_3 = True  #623 (line in Coconut source)
        if _coconut_case_match_check_3:  #623 (line in Coconut source)
            err = _coconut_match_set_name_err  #623 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #623 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #624 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #620 (line in Coconut source)
        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #620 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #620 (line in Coconut source)
                _coconut.match_already_handled()  #620 (line in Coconut source)
            else:  #620 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #620 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #620 (line in Coconut source)

    raise TypeError("not a reply")  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #608 (line in Coconut source)


runP = runParser  #628 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #631 (line in Coconut source)

@_coconut_tco  #634 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #631 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #631 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #638 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #642 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #643 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #644 (line in Coconut source)
    if TYPE_CHECKING:  #644 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #644 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #644 (line in Coconut source)
        x = _coconut.unmatched  #644 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #644 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #644 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #644 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #644 (line in Coconut source)
            _coconut_case_match_check_4 = True  #644 (line in Coconut source)
    if _coconut_case_match_check_4:  #644 (line in Coconut source)
        x = _coconut_match_set_name_x  #644 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #644 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #645 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #646 (line in Coconut source)
        if TYPE_CHECKING:  #646 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #646 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #646 (line in Coconut source)
            err = _coconut.unmatched  #646 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #646 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #646 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #646 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #646 (line in Coconut source)
                _coconut_case_match_check_4 = True  #646 (line in Coconut source)
        if _coconut_case_match_check_4:  #646 (line in Coconut source)
            err = _coconut_match_set_name_err  #646 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #646 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #647 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #643 (line in Coconut source)
        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #643 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #643 (line in Coconut source)
                _coconut.match_already_handled()  #643 (line in Coconut source)
            else:  #643 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #643 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #643 (line in Coconut source)

    raise TypeError("not an Either")  #648 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #638 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #654 (line in Coconut source)
    # how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #654 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #659 (line in Coconut source)
    # how Haskell shows a Char
    if (_coconut.isinstance)(c, str) and len(c) == 1:  #661 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #661 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #659 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #664 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #667 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #664 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #671 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #683 (line in Coconut source)


    return (_Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st))  #672 (line in Coconut source)
        if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0])  #673 (line in Coconut source)
        else _Error(  #674 (line in Coconut source)
            _Err(  #675 (line in Coconut source)
                idx,  #676 (line in Coconut source)
                (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),),  #677 (line in Coconut source)
                st), False))  #678 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #671 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #686 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #691 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #686 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #695 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #696 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #696 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #696 (line in Coconut source)
        _show_token, const, s, st, idx)  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #695 (line in Coconut source)


def _tokens(  #701 (line in Coconut source)
    show_tokens: _coconut.typing.Callable[[T.Any], str],  #702 (line in Coconut source)
    next_pos: T.Any,  #703 (line in Coconut source)
    toks: T.Any,  #704 (line in Coconut source)
    st: _State,  #705 (line in Coconut source)
    idx: int  #706 (line in Coconut source)
    ) -> _Reply:  #707 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #728 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #729 (line in Coconut source)
    _coconut_where_matched_0 = next(  #730 (line in Coconut source)
        (i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #731 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #733 (line in Coconut source)


    return (  #708 (line in Coconut source)
        _Ok(  #709 (line in Coconut source)
            toks,  #710 (line in Coconut source)
            _coconut_where_end_0,  #711 (line in Coconut source)
            st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0),  #712 (line in Coconut source)
            _unknown(_coconut_where_end_0, st)) if  #713 (line in Coconut source)
        _coconut_where_matched_0 == len(toks)  #715 (line in Coconut source)
        else _Error(  #716 (line in Coconut source)
            _Err(  #717 (line in Coconut source)
                idx, (  #718 (line in Coconut source)
                    SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""),  #720 (line in Coconut source)
                    Expect(show_tokens(toks))),  #721 (line in Coconut source)
                st), _coconut_where_matched_0 > 0))  #723 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #701 (line in Coconut source)


def tokens(  #736 (line in Coconut source)
    showTokens: _coconut.typing.Callable[[T.Any], str],  #737 (line in Coconut source)
    nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos],  #738 (line in Coconut source)
    toks: T.Any  #739 (line in Coconut source)
    ) -> Parsec[T.Any]:  #740 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #744 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #736 (line in Coconut source)


def _token(  #748 (line in Coconut source)
    show_tok: _coconut.typing.Callable[[T.Any], str],  #749 (line in Coconut source)
    next_pos: T.Any,  #750 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #751 (line in Coconut source)
    st: _State,  #752 (line in Coconut source)
    idx: int  #753 (line in Coconut source)
    ) -> _Reply:  #754 (line in Coconut source)
    at = idx - st.base  #755 (line in Coconut source)
    if at >= len(st.inp):  #756 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #757 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #758 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #759 (line in Coconut source)
    if TYPE_CHECKING:  #759 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #759 (line in Coconut source)
        x = _coconut.unmatched  #759 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #759 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #759 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #759 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #759 (line in Coconut source)
            _coconut_case_match_check_5 = True  #759 (line in Coconut source)
    if _coconut_case_match_check_5:  #759 (line in Coconut source)
        x = _coconut_match_set_name_x  #759 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #759 (line in Coconut source)
        new_state = st._replace(  #760 (line in Coconut source)
            pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #761 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #763 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #764 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #748 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #768 (line in Coconut source)

def token(  #768 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #769 (line in Coconut source)
    tokPos: _coconut.typing.Callable[[T.Any], SourcePos],  #770 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]  #771 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_5]:  #772 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #780 (line in Coconut source)
    return _Prim(  #781 (line in Coconut source)
        _coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #768 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #786 (line in Coconut source)

def tokenPrim(  #786 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #787 (line in Coconut source)
    nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos],  #788 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]  #789 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_6]:  #790 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #795 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #786 (line in Coconut source)


def _matching(pattern: str, *expected: str) -> Parsec[str]:  #799 (line in Coconut source)
    """
    Whatever a (Python) regular expression matches here, all at once, which is
    much faster than a character at a time; if it doesn't match, nothing is
    consumed, and what was expected is in the message.
    """  #804 (line in Coconut source)
    return _Prim(_coconut_partial(_matched, _re.compile(pattern, _re.DOTALL), tuple(map(Expect, expected))))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #799 (line in Coconut source)


def _matched(  #808 (line in Coconut source)
    pattern: _re.Pattern[str],  #809 (line in Coconut source)
    expected: T.Tuple[Message, ...],  #810 (line in Coconut source)
    st: _State,  #811 (line in Coconut source)
    idx: int  #812 (line in Coconut source)
    ) -> _Reply:  #813 (line in Coconut source)
    found = pattern.match(st.inp, idx - st.base)  #814 (line in Coconut source)
    if found is not None:  #815 (line in Coconut source)
        end = found.end() + st.base  #816 (line in Coconut source)
        return _Ok(found.group(), end, st, _unknown(end, st))  #817 (line in Coconut source)
    at = idx - st.base  #818 (line in Coconut source)
    here = _show_token(st.inp[at]) if at < len(st.inp) else ""  #819 (line in Coconut source)
    return _Error(_Err(idx, (SysUnExpect(here), *expected), st), False)  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matched)  #808 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def string_(s: str) -> Parsec:  #823 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #827 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #828 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #823 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (  #833 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #834 (line in Coconut source)
    if idx - st.base >= len(st.inp)  #835 (line in Coconut source)
    else _Error(  #836 (line in Coconut source)
        _Err(  #837 (line in Coconut source)
            idx,  #838 (line in Coconut source)
            (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")),  #839 (line in Coconut source)
            st), False)))  #840 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #833 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #847 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #851 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #847 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #855 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #859 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #855 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #863 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #863 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #867 (line in Coconut source)
    return _Try(asParsec(p))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #863 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #871 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #871 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #876 (line in Coconut source)
    return _LookAhead(asParsec(p))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #871 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #880 (line in Coconut source)

@_coconut_tco  #885 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #880 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #885 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #880 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #889 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #889 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #892 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #893 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #889 (line in Coconut source)


@_coconut_tco  #899 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #899 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #899 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #906 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #906 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #910 (line in Coconut source)
    return _Many(asParsec(p))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #906 (line in Coconut source)


@_coconut_tco  #914 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #914 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #914 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #921 (line in Coconut source)

@_coconut_tco  #925 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #921 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #925 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #926 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #921 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(  #932 (line in Coconut source)
    lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #933 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #932 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(  #938 (line in Coconut source)
    lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #939 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #938 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #943 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #943 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #946 (line in Coconut source)
    """A parser that only changes the state."""  #947 (line in Coconut source)
    return _Prim(  #948 (line in Coconut source)
        lambda st, idx:  #949 (line in Coconut source)
            ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(  #950 (line in Coconut source)
        func(st, idx)))  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #946 (line in Coconut source)


@_coconut_tco  #955 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #955 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #958 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #959 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #955 (line in Coconut source)


@_coconut_tco  #962 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #962 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #966 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #962 (line in Coconut source)


class State(_coconut.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #970 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #974 (line in Coconut source)


    #: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #970 (line in Coconut source)
    _coconut_is_data = True  #970 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #970 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #970 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #970 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #970 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #970 (line in Coconut source)
    def __eq__(self, other):  #970 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #970 (line in Coconut source)
    def __hash__(self):  #970 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #970 (line in Coconut source)
    if not TYPE_CHECKING:  #970 (line in Coconut source)
        stateInput: T.Any  #970 (line in Coconut source)
        statePos: SourcePos  #970 (line in Coconut source)
        stateUser: T.Any  #970 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #970 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #970 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #970 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #970 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #970 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #970 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #970 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #970 (line in Coconut source)

getParserState: Parsec[State] = _Prim(  #978 (line in Coconut source)
    lambda st, idx: _Ok(  #979 (line in Coconut source)
        State(st.inp[idx - st.base:], _position(st, idx), st.user),  #980 (line in Coconut source)
        idx,  #981 (line in Coconut source)
        st,  #982 (line in Coconut source)
        _unknown(idx, st)))  #983 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #978 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #988 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #992 (line in Coconut source)
    return _coconut_tail_call_of(_set(  #993 (line in Coconut source)
        lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)  #994 (line in Coconut source)
        ).__fmap__)(const(state))  #995 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #988 (line in Coconut source)


@_coconut_tco  #998 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #998 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #1001 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #998 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #1005 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #1008 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #1005 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #1012 (line in Coconut source)

@_coconut_tco  #1015 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #1012 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #1015 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #1012 (line in Coconut source)


setState = putState  #1019 (line in Coconut source)
updateState = modifyState  #1020 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #1026 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #1026 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #1026 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #1030 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #1030 (line in Coconut source)


@_coconut_tco  #1034 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #1034 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #1034 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #1038 (line in Coconut source)
    # x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #1040 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #1038 (line in Coconut source)


@_coconut_tco  #1046 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #1046 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #1049 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #1050 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #1046 (line in Coconut source)


@_coconut_tco  #1053 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #1053 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #1056 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #1057 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #1053 (line in Coconut source)


@_coconut_tco  #1060 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #1060 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #1063 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #1064 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #1060 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #1068 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1068 (line in Coconut source)
anyToken = anyChar  #1069 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #1071 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1071 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #1072 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1072 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #1073 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1073 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #1074 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1074 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #1075 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1075 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #1076 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1076 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #1077 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1077 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #1078 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1078 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #1079 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1079 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #1080 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1080 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #1081 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1081 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #1082 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1082 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #1083 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1083 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1089 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #1089 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #1092 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #1089 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1096 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1096 (line in Coconut source)

@_coconut_tco  #1099 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_B_3]) -> Parsec[_coconut.Union[_coconut_typevar_A_14, _coconut_typevar_B_3]]:  #1096 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #1099 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #1100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #1096 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1103 (line in Coconut source)

@_coconut_tco  #1106 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #1103 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #1106 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #1107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #1103 (line in Coconut source)


@_coconut_tco  #1110 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #1110 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #1113 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #1110 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1117 (line in Coconut source)

@_coconut_tco  #1120 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #1117 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #1120 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #1121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #1117 (line in Coconut source)


@_coconut_tco  #1124 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #1124 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #1127 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #1124 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1131 (line in Coconut source)

@_coconut_tco  #1134 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1131 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #1134 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #1131 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1138 (line in Coconut source)

@_coconut_tco  #1141 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1138 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1141 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #1138 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1145 (line in Coconut source)

@_coconut_tco  #1148 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #1145 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1148 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #1149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #1145 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1152 (line in Coconut source)

@_coconut_tco  #1155 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #1152 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1155 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #1152 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1159 (line in Coconut source)

@_coconut_tco  #1162 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #1159 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1162 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #1159 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1166 (line in Coconut source)

@_coconut_tco  #1170 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #1166 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #1170 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1171 (line in Coconut source)
        lambda x: _alt(  #1172 (line in Coconut source)
            _then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #1173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #1166 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1178 (line in Coconut source)

@_coconut_tco  #1181 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #1178 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1181 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #1182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #1178 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1185 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1185 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #1189 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #1190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #1185 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1193 (line in Coconut source)

@_coconut_tco  #1197 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #1193 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1197 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #1193 (line in Coconut source)


@_coconut_tco  #1201 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1201 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #1202 (line in Coconut source)
        asParsec(op).__bind__(  #1203 (line in Coconut source)
            lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))),  #1204 (line in Coconut source)
        _Pure(x))  #1206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1201 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1210 (line in Coconut source)

@_coconut_tco  #1213 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1210 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1213 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1210 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1217 (line in Coconut source)

@_coconut_tco  #1221 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1217 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1221 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1222 (line in Coconut source)
        lambda x: _alt(  #1223 (line in Coconut source)
            asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))),  #1224 (line in Coconut source)
            _Pure(x)))  #1225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1217 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1230 (line in Coconut source)

@_coconut_tco  #1233 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1230 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1233 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1230 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1237 (line in Coconut source)

@_coconut_tco  #1241 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1237 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1241 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1237 (line in Coconut source)


@_coconut_tco  #1245 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1245 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1249 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1250 (line in Coconut source)
        _alt(  #1251 (line in Coconut source)
            try_(p).__bind__(lambda x: unexpected(_show_char(x))),  #1252 (line in Coconut source)
            _Pure(())))  #1253 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1245 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1261 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1261 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1264 (line in Coconut source)
    return _Pure(x)  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1261 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1268 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1268 (line in Coconut source)

@_coconut_tco  #1271 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_4]]) -> Parsec[_coconut_typevar_B_4]:  #1268 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1271 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1268 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1275 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1275 (line in Coconut source)

@_coconut_tco  #1278 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_5]) -> Parsec[_coconut.Union[_coconut_typevar_A_32, _coconut_typevar_B_5]]:  #1275 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1278 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1275 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1282 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1282 (line in Coconut source)

@_coconut_tco  #1285 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_6], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_6]:  #1282 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1285 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1282 (line in Coconut source)


@_coconut_tco  #1289 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1289 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1293 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace(f"{msg}: {show(rest)}", ()) if rest else ())  #1294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1289 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1297 (line in Coconut source)

@_coconut_tco  #1302 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1297 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1302 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #1303 (line in Coconut source)
        parserTrace(msg),  #1304 (line in Coconut source)
        _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1297 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1309 (line in Coconut source)
    with open(path) as f:  #1310 (line in Coconut source)
        return parse(p, path, f.read())  #1311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1309 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1314 (line in Coconut source)

@_coconut_tco  #1317 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1314 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1317 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1314 (line in Coconut source)


__all__ = [  #1321 (line in Coconut source)
    "SourcePos",  #1322 (line in Coconut source)
    "sourceName",  #1323 (line in Coconut source)
    "sourceLine",  #1324 (line in Coconut source)
    "sourceColumn",  #1325 (line in Coconut source)
    "Message",  #1326 (line in Coconut source)
    "SysUnExpect",  #1327 (line in Coconut source)
    "UnExpect",  #1328 (line in Coconut source)
    "Expect",  #1329 (line in Coconut source)
    "Msg",  #1330 (line in Coconut source)
    "messageString",  #1331 (line in Coconut source)
    "ParseError",  #1332 (line in Coconut source)
    "errorPos",  #1333 (line in Coconut source)
    "errorMessages",  #1334 (line in Coconut source)
    "errorIsUnknown",  #1335 (line in Coconut source)
    "showErrorMessages",  #1336 (line in Coconut source)
    "Parsec",  #1337 (line in Coconut source)
    "Parser",  #1338 (line in Coconut source)
    "GenParser",  #1339 (line in Coconut source)
    "parserZero",  #1340 (line in Coconut source)
    "asParsec",  #1341 (line in Coconut source)
    "lazy",  #1342 (line in Coconut source)
    "runParser",  #1343 (line in Coconut source)
    "runP",  #1344 (line in Coconut source)
    "parse",  #1345 (line in Coconut source)
    "parseTest",  #1346 (line in Coconut source)
    "satisfy",  #1347 (line in Coconut source)
    "string",  #1348 (line in Coconut source)
    "string_",  #1349 (line in Coconut source)
    "eof",  #1350 (line in Coconut source)
    "unexpected",  #1351 (line in Coconut source)
    "parserFail",  #1352 (line in Coconut source)
    "try_",  #1353 (line in Coconut source)
    "lookAhead",  #1354 (line in Coconut source)
    "label",  #1355 (line in Coconut source)
    "labels", "_coconut_op_U3c_U3f_U3e",  #1356 (line in Coconut source)
    "many",  #1358 (line in Coconut source)
    "skipMany",  #1359 (line in Coconut source)
    "getPosition",  #1360 (line in Coconut source)
    "getInput",  #1361 (line in Coconut source)
    "getState",  #1362 (line in Coconut source)
    "putState",  #1363 (line in Coconut source)
    "modifyState",  #1364 (line in Coconut source)
    "setState",  #1365 (line in Coconut source)
    "updateState",  #1366 (line in Coconut source)
    "char",  #1367 (line in Coconut source)
    "oneOf",  #1368 (line in Coconut source)
    "noneOf",  #1369 (line in Coconut source)
    "anyChar",  #1370 (line in Coconut source)
    "anyToken",  #1371 (line in Coconut source)
    "space",  #1372 (line in Coconut source)
    "spaces",  #1373 (line in Coconut source)
    "newline",  #1374 (line in Coconut source)
    "crlf",  #1375 (line in Coconut source)
    "endOfLine",  #1376 (line in Coconut source)
    "tab",  #1377 (line in Coconut source)
    "upper",  #1378 (line in Coconut source)
    "lower",  #1379 (line in Coconut source)
    "alphaNum",  #1380 (line in Coconut source)
    "letter",  #1381 (line in Coconut source)
    "digit",  #1382 (line in Coconut source)
    "hexDigit",  #1383 (line in Coconut source)
    "octDigit",  #1384 (line in Coconut source)
    "choice",  #1385 (line in Coconut source)
    "option",  #1386 (line in Coconut source)
    "optionMaybe",  #1387 (line in Coconut source)
    "optional",  #1388 (line in Coconut source)
    "between",  #1389 (line in Coconut source)
    "skipMany1",  #1390 (line in Coconut source)
    "many1",  #1391 (line in Coconut source)
    "sepBy",  #1392 (line in Coconut source)
    "sepBy1",  #1393 (line in Coconut source)
    "endBy",  #1394 (line in Coconut source)
    "endBy1",  #1395 (line in Coconut source)
    "sepEndBy",  #1396 (line in Coconut source)
    "sepEndBy1",  #1397 (line in Coconut source)
    "count",  #1398 (line in Coconut source)
    "chainl",  #1399 (line in Coconut source)
    "chainl1",  #1400 (line in Coconut source)
    "chainr",  #1401 (line in Coconut source)
    "chainr1",  #1402 (line in Coconut source)
    "manyTill",  #1403 (line in Coconut source)
    "notFollowedBy",  #1404 (line in Coconut source)
    "SourceName",  #1405 (line in Coconut source)
    "Line",  #1406 (line in Coconut source)
    "Column",  #1407 (line in Coconut source)
    "newPos",  #1408 (line in Coconut source)
    "initialPos",  #1409 (line in Coconut source)
    "updatePosChar",  #1410 (line in Coconut source)
    "updatePosString",  #1411 (line in Coconut source)
    "incSourceLine",  #1412 (line in Coconut source)
    "incSourceColumn",  #1413 (line in Coconut source)
    "setSourceName",  #1414 (line in Coconut source)
    "setSourceLine",  #1415 (line in Coconut source)
    "setSourceColumn",  #1416 (line in Coconut source)
    "messageCompare",  #1417 (line in Coconut source)
    "messageEq",  #1418 (line in Coconut source)
    "newErrorMessage",  #1419 (line in Coconut source)
    "newErrorUnknown",  #1420 (line in Coconut source)
    "addErrorMessage",  #1421 (line in Coconut source)
    "setErrorMessage",  #1422 (line in Coconut source)
    "setErrorPos",  #1423 (line in Coconut source)
    "mergeError",  #1424 (line in Coconut source)
    "token",  #1425 (line in Coconut source)
    "tokens",  #1426 (line in Coconut source)
    "tokenPrim",  #1427 (line in Coconut source)
    "setPosition",  #1428 (line in Coconut source)
    "setInput",  #1429 (line in Coconut source)
    "State",  #1430 (line in Coconut source)
    "getParserState",  #1431 (line in Coconut source)
    "setParserState",  #1432 (line in Coconut source)
    "updateParserState",  #1433 (line in Coconut source)
    "manyAccum",  #1434 (line in Coconut source)
    "parserReturn",  #1435 (line in Coconut source)
    "parserBind",  #1436 (line in Coconut source)
    "parserPlus",  #1437 (line in Coconut source)
    "parsecMap",  #1438 (line in Coconut source)
    "parserTrace",  #1439 (line in Coconut source)
    "parserTraced",  #1440 (line in Coconut source)
    "parseFromFile"]  #1441 (line in Coconut source)
