#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb035e816

# Compiled with Coconut version 3.4.0-post_dev124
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
    _coconut_header_info = ('3.4.0-post_dev124', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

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


class SourcePos(_coconut.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #68 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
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
        return ((f'"{self.sourceName}" ' if self.sourceName else "")  #75 (line in Coconut source)
            + f"(line {self.sourceLine}, column {self.sourceColumn})")  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceName', 'sourceLine', 'sourceColumn'))  #74 (line in Coconut source)

SourceName = str  #80 (line in Coconut source)
Line = int  #81 (line in Coconut source)
Column = int  #82 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #84 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #85 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #86 (line in Coconut source)


def newPos(name: str, line: int, column: int) -> SourcePos:  #89 (line in Coconut source)
    """
    newPos :: SourceName -> Line -> Column -> SourcePos
    """  #92 (line in Coconut source)
    return SourcePos(name, line, column)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPos)  #89 (line in Coconut source)


def initialPos(name: str) -> SourcePos:  #96 (line in Coconut source)
    """
    initialPos :: SourceName -> SourcePos
    """  #99 (line in Coconut source)
    return SourcePos(name, 1, 1)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPos)  #96 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #103 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #103 (line in Coconut source)


def updatePosString(pos: SourcePos, s: str) -> SourcePos:  #107 (line in Coconut source)
    """
    updatePosString :: SourcePos -> String -> SourcePos
    -- the position after s, if s starts at pos (a tab moves to the next
    --  multiple of 8, plus 1)
    """  #112 (line in Coconut source)
    _coconut_where_newlines_0 = s.count("\n")  #118 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #119 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #120 (line in Coconut source)


    return SourcePos(  #113 (line in Coconut source)
        pos.sourceName,  #114 (line in Coconut source)
        pos.sourceLine + _coconut_where_newlines_0,  #115 (line in Coconut source)
        reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #107 (line in Coconut source)


updatePosChar = updatePosString  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #126 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #133 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #140 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #147 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #154 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #154 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #161 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #167 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        inp: T.Any  #161 (line in Coconut source)
        base: int  #161 (line in Coconut source)
        pos: SourcePos  #161 (line in Coconut source)
        start: int  #161 (line in Coconut source)
        user: T.Any  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #161 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #170 (line in Coconut source)
    """The position of the input at idx."""  #171 (line in Coconut source)
    if (isinstance)(st.inp, str):  #174 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #173 (line in Coconut source)
    return st.pos  #174 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #170 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #182 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #186 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #182 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #182 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #182 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('msg',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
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
class UnExpect(_coconut_union_Message, _coconut.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('msg',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        msg: str  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #188 (line in Coconut source)
class Expect(_coconut_union_Message, _coconut.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #189 (line in Coconut source)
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
class Msg(_coconut_union_Message, _coconut.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #190 (line in Coconut source)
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


if TYPE_CHECKING:  #182 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = SysUnExpect | UnExpect | Expect | Msg  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #182 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #182 (line in Coconut source)
    Message = _coconut_union_Message  #182 (line in Coconut source)

def messageString(m: Message) -> str:  #193 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #196 (line in Coconut source)
    return m.msg  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #200 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #200 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #208 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #212 (line in Coconut source)
    return type(m1) is type(m2)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #208 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


class _Err(_coconut.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        index: int  #219 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #219 (line in Coconut source)
        state: _State  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #219 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #222 (line in Coconut source)
    return _Err(idx, (), st)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #222 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #225 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages  #226 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #227 (line in Coconut source)
        else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index  #228 (line in Coconut source)
        else e1 if e1.index > e2.index  #229 (line in Coconut source)
        else e2)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #225 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #234 (line in Coconut source)
    # setExpectErrors: replace err's Expect messages with labels
    return _Err(  #236 (line in Coconut source)
        err.index,  #237 (line in Coconut source)
        tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (  #238 (line in Coconut source)
            tuple((Expect(l) for l in labels)) or (Expect(""),)),  #239 (line in Coconut source)
        err.state)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #234 (line in Coconut source)


class ParseError(_coconut.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #245 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #250 (line in Coconut source)

    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        errorPos: SourcePos  #245 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

    def __str__(self) -> str:  #252 (line in Coconut source)
        return (str(self.errorPos) + ":" + showErrorMessages(self.messages))  #253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #252 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #257 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #260 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #264 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #260 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #268 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #271 (line in Coconut source)
    return not err.messages  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #268 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #275 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #278 (line in Coconut source)
    return ParseError(pos, (msg,))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #275 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #282 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #285 (line in Coconut source)
    return ParseError(pos, ())  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #289 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #296 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(  #301 (line in Coconut source)
        messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #296 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #306 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #306 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #313 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #318 (line in Coconut source)
    return (  #319 (line in Coconut source)
        e1 if e1.messages and not e2.messages  #320 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #321 (line in Coconut source)
        else ParseError(  #322 (line in Coconut source)
            e1.errorPos, e1.messages + e2.messages  #323 (line in Coconut source)
        ) if e1.errorPos == e2.errorPos  #324 (line in Coconut source)
        else max(e1, e2, key=errorPos))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #313 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #329 (line in Coconut source)
    # nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #329 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #334 (line in Coconut source)
    return ("" if not ms  #335 (line in Coconut source)
        else ms[0] if len(ms) == 1  #336 (line in Coconut source)
        else ", ".join(ms[:-1]) + " or " + ms[-1])  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #341 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #343 (line in Coconut source)


    if not _coconut_where_ms_0:  #342 (line in Coconut source)
        return ""  #342 (line in Coconut source)
    if not pre:  #342 (line in Coconut source)
        return _coconut_tail_call_of(_commas_or)(_coconut_where_ms_0)  #342 (line in Coconut source)
    return pre + " " + _commas_or(_coconut_where_ms_0)  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #341 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #346 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #350 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #364 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, SysUnExpect)]  #365 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, UnExpect)]  #366 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Expect)]  #367 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Msg)]  #368 (line in Coconut source)
    _coconut_where_show_sys_0 = (  #369 (line in Coconut source)
        "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input"))  #370 (line in Coconut source)


    # Parsers:


    return (  #351 (line in Coconut source)
        (("\n") + (  #362 (line in Coconut source)
        "\n".join(  #352 (line in Coconut source)
            _clean((  #353 (line in Coconut source)
                    _coconut_where_show_sys_0,  #355 (line in Coconut source)
                    _show_many("unexpected", _coconut_where_unexpect_0),  #356 (line in Coconut source)
                    _show_many("expecting", _coconut_where_expect_0),  #357 (line in Coconut source)
                    _show_many("", _coconut_where_other_0)))))) if  #358 (line in Coconut source)
        _coconut_where_ordered_0 else "unknown parse error")  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #346 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    if TYPE_CHECKING:  #377 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #377 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #377 (line in Coconut source)
    else:  #377 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #377 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Reply = _coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #377 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        value: T.Any  #378 (line in Coconut source)
        index: int  #378 (line in Coconut source)
        state: _State  #378 (line in Coconut source)
        err: _Err  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #378 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        err: _Err  #379 (line in Coconut source)
        consumed: bool  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #379 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    _Reply: _coconut.typing.TypeAlias = _Ok | _Error  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #377 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #377 (line in Coconut source)
    _Reply = _coconut_union__Reply  #377 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #409 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #415 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #418 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parsec: 'Parsec[_coconut.typing.Any]'  #382 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #382 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #387 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    if TYPE_CHECKING:  #382 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #382 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #382 (line in Coconut source)
    else:  #382 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Map', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #382 (line in Coconut source)

    @staticmethod  #400 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #401 (line in Coconut source)
        return _Pure(x)  #401 (line in Coconut source)


    @staticmethod  #403 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #404 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #404 (line in Coconut source)


    @staticmethod  #406 (line in Coconut source)
    def __empty__() -> Parsec:  #407 (line in Coconut source)
        return parserZero  #407 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #409 (line in Coconut source)
        return _Map(self, func)  #410 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #412 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #413 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #415 (line in Coconut source)
        return _Bind(self, func)  #416 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #418 (line in Coconut source)
        return _Alt(self, asParsec(other))  #419 (line in Coconut source)


    @_coconut_tco  #421 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #421 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #421 (line in Coconut source)


    @_coconut_tco  #423 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #423 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #423 (line in Coconut source)


    #: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #382 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parsec = _coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #382 (line in Coconut source)
if TYPE_CHECKING:  #388 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #388 (line in Coconut source)
        __match_args__ = ('run',)  #388 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #388 (line in Coconut source)
            raise _coconut.NotImplementedError()  #388 (line in Coconut source)
        @_coconut.property  #388 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #388 (line in Coconut source)
            raise _coconut.NotImplementedError()  #388 (line in Coconut source)
else:  #388 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #388 (line in Coconut source)
        __slots__ = ()  #388 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #388 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ('run',)  #388 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #388 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #388 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #388 (line in Coconut source)
if TYPE_CHECKING:  #389 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
        __match_args__ = ('x',)  #389 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #389 (line in Coconut source)
            raise _coconut.NotImplementedError()  #389 (line in Coconut source)
        @_coconut.property  #389 (line in Coconut source)
        def x(self) -> 'T.Any':  #389 (line in Coconut source)
            raise _coconut.NotImplementedError()  #389 (line in Coconut source)
else:  #389 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
        __slots__ = ()  #389 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('x',)  #389 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        x: T.Any  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #389 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __match_args__ = ('thunk',)  #390 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('thunk',)  #390 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #390 (line in Coconut source)
if TYPE_CHECKING:  #391 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __match_args__ = ('p', 'func')  #391 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
        @_coconut.property  #391 (line in Coconut source)
        def p(self) -> 'Parsec':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
        @_coconut.property  #391 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __slots__ = ()  #391 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('p', 'func')  #391 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        p: Parsec  #391 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #391 (line in Coconut source)
if TYPE_CHECKING:  #392 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #392 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __slots__ = ()  #392 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #392 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        mapped: Parsec  #392 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #392 (line in Coconut source)
if TYPE_CHECKING:  #393 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __match_args__ = ('left', 'right')  #393 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def left(self) -> 'Parsec':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def right(self) -> 'Parsec':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __slots__ = ()  #393 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('left', 'right')  #393 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        left: Parsec  #393 (line in Coconut source)
        right: Parsec  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #393 (line in Coconut source)
if TYPE_CHECKING:  #394 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __match_args__ = ('inner',)  #394 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
        @_coconut.property  #394 (line in Coconut source)
        def inner(self) -> 'Parsec':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __slots__ = ()  #394 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('inner',)  #394 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        inner: Parsec  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #394 (line in Coconut source)
if TYPE_CHECKING:  #395 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #395 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __slots__ = ()  #395 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #395 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        labelled: Parsec  #395 (line in Coconut source)
        labels: T.Tuple[str, ...]  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #395 (line in Coconut source)
if TYPE_CHECKING:  #396 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __match_args__ = ('ahead',)  #396 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
        @_coconut.property  #396 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
else:  #396 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __slots__ = ()  #396 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ('ahead',)  #396 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        ahead: Parsec  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #396 (line in Coconut source)
if TYPE_CHECKING:  #397 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __match_args__ = ('repeated',)  #397 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
        @_coconut.property  #397 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __slots__ = ()  #397 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('repeated',)  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        repeated: Parsec  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #397 (line in Coconut source)

if TYPE_CHECKING:  #382 (line in Coconut source)
    Parsec: _coconut.typing.TypeAlias = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Map, _Alt, _Try, _Label, _LookAhead, _Many)  #382 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #382 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #382 (line in Coconut source)

Parser = Parsec  #427 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #430 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #435 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #435 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #438 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, parserZero)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #438 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #446 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #446 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #451 (line in Coconut source)
    return _Lazy(thunk)  #452 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _succeed and _fail
# pop the frames off again, each one turning its child's reply into its
# own. They call each other in tail position, so Coconut's TCO runs them as
# a loop, and the stack is a linked list of (frame, rest) pairs. The most
# common nodes and frames come first, since a match tries them in order.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #446 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #463 (line in Coconut source)
    __slots__ = ()  #463 (line in Coconut source)
    if TYPE_CHECKING:  #463 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #463 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #463 (line in Coconut source)
    else:  #463 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #463 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #463 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #464 (line in Coconut source)
    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('func', 'start')  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #464 (line in Coconut source)
        start: int  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #464 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #465 (line in Coconut source)
    __slots__ = ()  #465 (line in Coconut source)
    _coconut_is_data = True  #465 (line in Coconut source)
    __match_args__ = ('func',)  #465 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #465 (line in Coconut source)
    def __eq__(self, other):  #465 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #465 (line in Coconut source)
    def __hash__(self):  #465 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #465 (line in Coconut source)
    if not TYPE_CHECKING:  #465 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #465 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #465 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #465 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #465 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #465 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #465 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #465 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #465 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #465 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #466 (line in Coconut source)
    __slots__ = ()  #466 (line in Coconut source)
    _coconut_is_data = True  #466 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #466 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #466 (line in Coconut source)
    def __eq__(self, other):  #466 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #466 (line in Coconut source)
    def __hash__(self):  #466 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #466 (line in Coconut source)
    if not TYPE_CHECKING:  #466 (line in Coconut source)
        start: int  #466 (line in Coconut source)
        mid: int  #466 (line in Coconut source)
        err: _Err  #466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #466 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #466 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #466 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #467 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    _coconut_is_data = True  #467 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #467 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #467 (line in Coconut source)
    def __eq__(self, other):  #467 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #467 (line in Coconut source)
    def __hash__(self):  #467 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #467 (line in Coconut source)
    if not TYPE_CHECKING:  #467 (line in Coconut source)
        right: Parsec  #467 (line in Coconut source)
        start: int  #467 (line in Coconut source)
        state: _State  #467 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #467 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #467 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #467 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #467 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #467 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #467 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #467 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #467 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #468 (line in Coconut source)
    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('start', 'err')  #468 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        start: int  #468 (line in Coconut source)
        err: _Err  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #468 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #469 (line in Coconut source)
    __slots__ = ()  #469 (line in Coconut source)
    _coconut_is_data = True  #469 (line in Coconut source)
    __match_args__ = ()  #469 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #469 (line in Coconut source)
    def __eq__(self, other):  #469 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #469 (line in Coconut source)
    def __hash__(self):  #469 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #469 (line in Coconut source)
    if not TYPE_CHECKING:  #469 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #469 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #469 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #469 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #469 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #469 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #469 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #470 (line in Coconut source)
    __slots__ = ()  #470 (line in Coconut source)
    _coconut_is_data = True  #470 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #470 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #470 (line in Coconut source)
    def __eq__(self, other):  #470 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #470 (line in Coconut source)
    def __hash__(self):  #470 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #470 (line in Coconut source)
    if not TYPE_CHECKING:  #470 (line in Coconut source)
        labels: T.Tuple[str, ...]  #470 (line in Coconut source)
        start: int  #470 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #470 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #470 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #470 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #470 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #470 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #470 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #470 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #470 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #471 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('start', 'state')  #471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
    def __eq__(self, other):  #471 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #471 (line in Coconut source)
    def __hash__(self):  #471 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        start: int  #471 (line in Coconut source)
        state: _State  #471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #471 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        repeated: Parsec  #472 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #472 (line in Coconut source)
        start: int  #472 (line in Coconut source)
        state: _State  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #472 (line in Coconut source)


if TYPE_CHECKING:  #463 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #463 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #463 (line in Coconut source)
    _Frame = _coconut_union__Frame  #463 (line in Coconut source)

if TYPE_CHECKING:  #475 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #475 (line in Coconut source)
else:  #475 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #475 (line in Coconut source)



@_coconut_tco  #478 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #478 (line in Coconut source)
    while True:  #478 (line in Coconut source)
        _coconut_case_match_to_0 = node  #479 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #480 (line in Coconut source)
        if TYPE_CHECKING:  #480 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #480 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #480 (line in Coconut source)
            run = _coconut_sentinel  #480 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #480 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #480 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #480 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #480 (line in Coconut source)
                _coconut_case_match_check_0 = True  #480 (line in Coconut source)
        if _coconut_case_match_check_0:  #480 (line in Coconut source)
            run = _coconut_match_set_name_run  #480 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #480 (line in Coconut source)
            reply = run(st, idx)  #481 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #484 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #483 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Error, reply), stack)  #485 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #487 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #487 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #487 (line in Coconut source)
                p = _coconut_sentinel  #487 (line in Coconut source)
                func = _coconut_sentinel  #487 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #487 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #487 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #487 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #487 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[1]  #487 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #487 (line in Coconut source)
            if _coconut_case_match_check_0:  #487 (line in Coconut source)
                p = _coconut_match_set_name_p  #487 (line in Coconut source)
                func = _coconut_match_set_name_func  #487 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #487 (line in Coconut source)
                try:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #488 (line in Coconut source)
                except _coconut.NameError:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = False  #488 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #488 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #488 (line in Coconut source)
                    continue  #488 (line in Coconut source)
                else:  #488 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #488 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #489 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #489 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #489 (line in Coconut source)
                mapped = _coconut_sentinel  #489 (line in Coconut source)
                func = _coconut_sentinel  #489 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Map):  #489 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Map, '_Map', 2)  #489 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #489 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_2[0]  #489 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2[1]  #489 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #489 (line in Coconut source)
            if _coconut_case_match_check_0:  #489 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #489 (line in Coconut source)
                func = _coconut_match_set_name_func  #489 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #489 (line in Coconut source)
                try:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #490 (line in Coconut source)
                except _coconut.NameError:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = False  #490 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #490 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #490 (line in Coconut source)
                    continue  #490 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #490 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #491 (line in Coconut source)
            if TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #491 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #491 (line in Coconut source)
                x = _coconut_sentinel  #491 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #491 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #491 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #491 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #491 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #491 (line in Coconut source)
            if _coconut_case_match_check_0:  #491 (line in Coconut source)
                x = _coconut_match_set_name_x  #491 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #491 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #492 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #493 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #493 (line in Coconut source)
                left = _coconut_sentinel  #493 (line in Coconut source)
                right = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #493 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #493 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #493 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #493 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #493 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #493 (line in Coconut source)
            if _coconut_case_match_check_0:  #493 (line in Coconut source)
                left = _coconut_match_set_name_left  #493 (line in Coconut source)
                right = _coconut_match_set_name_right  #493 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #493 (line in Coconut source)
                try:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #494 (line in Coconut source)
                except _coconut.NameError:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = False  #494 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #494 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #494 (line in Coconut source)
                    continue  #494 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #494 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #495 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #495 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #495 (line in Coconut source)
                labelled = _coconut_sentinel  #495 (line in Coconut source)
                labels = _coconut_sentinel  #495 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #495 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #495 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #495 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_5[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #495 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_0:  #495 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #495 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #495 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #495 (line in Coconut source)
                try:  #496 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #496 (line in Coconut source)
                except _coconut.NameError:  #496 (line in Coconut source)
                    _coconut_tre_check_0 = False  #496 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #496 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #496 (line in Coconut source)
                    continue  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #496 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #497 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #497 (line in Coconut source)
                repeated = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #497 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #497 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #497 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_6[0]  #497 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_0:  #497 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #497 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #497 (line in Coconut source)
                try:  #498 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #498 (line in Coconut source)
                except _coconut.NameError:  #498 (line in Coconut source)
                    _coconut_tre_check_0 = False  #498 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #498 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #498 (line in Coconut source)
                    continue  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #498 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #499 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #499 (line in Coconut source)
                thunk = _coconut_sentinel  #499 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #499 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #499 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #499 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_7[0]  #499 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #499 (line in Coconut source)
            if _coconut_case_match_check_0:  #499 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #499 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #499 (line in Coconut source)
                try:  #500 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #500 (line in Coconut source)
                except _coconut.NameError:  #500 (line in Coconut source)
                    _coconut_tre_check_0 = False  #500 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #500 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #500 (line in Coconut source)
                    continue  #500 (line in Coconut source)
                else:  #500 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #500 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #501 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #501 (line in Coconut source)
                inner = _coconut_sentinel  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #501 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #501 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #501 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #501 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_0:  #501 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #501 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #501 (line in Coconut source)
                try:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #502 (line in Coconut source)
                except _coconut.NameError:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = False  #502 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #502 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #502 (line in Coconut source)
                    continue  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #502 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #503 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #503 (line in Coconut source)
                ahead = _coconut_sentinel  #503 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #503 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #503 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #503 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_9[0]  #503 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #503 (line in Coconut source)
            if _coconut_case_match_check_0:  #503 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #503 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #503 (line in Coconut source)
                try:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #504 (line in Coconut source)
                except _coconut.NameError:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = False  #504 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #504 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #504 (line in Coconut source)
                    continue  #504 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #504 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Map) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #479 (line in Coconut source)
                    _coconut.match_already_handled()  #479 (line in Coconut source)
                else:  #479 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #479 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #479 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead))  #479 (line in Coconut source)
        return None  #478 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #478 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #507 (line in Coconut source)
    while True:  #507 (line in Coconut source)
        if not stack:  #508 (line in Coconut source)
            return ok  #509 (line in Coconut source)
        frame: _Frame = stack[0]  #510 (line in Coconut source)
        above = stack[1]  #511 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #512 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #513 (line in Coconut source)
        if TYPE_CHECKING:  #513 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #513 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #513 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #513 (line in Coconut source)
            func = _coconut_sentinel  #513 (line in Coconut source)
            start = _coconut_sentinel  #513 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #513 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #513 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #513 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #513 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10[1]  #513 (line in Coconut source)
                _coconut_case_match_check_1 = True  #513 (line in Coconut source)
        if _coconut_case_match_check_1:  #513 (line in Coconut source)
            func = _coconut_match_set_name_func  #513 (line in Coconut source)
            start = _coconut_match_set_name_start  #513 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #513 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #514 (line in Coconut source)
                asParsec(func(ok.value)),  #515 (line in Coconut source)
                ok.index,  #516 (line in Coconut source)
                ok.state,  #517 (line in Coconut source)
                (_ThenK(start, ok.index, ok.err), above))  #518 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #520 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #520 (line in Coconut source)
                func = _coconut_sentinel  #520 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _MapK):  #520 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _MapK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _MapK, '_MapK', 1)  #520 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #520 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11[0]  #520 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #520 (line in Coconut source)
            if _coconut_case_match_check_1:  #520 (line in Coconut source)
                func = _coconut_match_set_name_func  #520 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #520 (line in Coconut source)
                try:  #521 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #521 (line in Coconut source)
                except _coconut.NameError:  #521 (line in Coconut source)
                    _coconut_tre_check_0 = False  #521 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #521 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.err), above,)  #521 (line in Coconut source)
                    continue  #521 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.err), above)  #521 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #522 (line in Coconut source)
            if TYPE_CHECKING:  #522 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #522 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_sentinel  #522 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_sentinel  #522 (line in Coconut source)
                mid = _coconut_sentinel  #522 (line in Coconut source)
                first_err = _coconut_sentinel  #522 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #522 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #522 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #522 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_12[1]  #522 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_match_temp_12[2]  #522 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #522 (line in Coconut source)
            if _coconut_case_match_check_1:  #522 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #522 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #522 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #522 (line in Coconut source)
                # an empty ok after p keeps p's error (for its "expecting"s)
                try:  #524 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #524 (line in Coconut source)
                except _coconut.NameError:  #524 (line in Coconut source)
                    _coconut_tre_check_0 = False  #524 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #524 (line in Coconut source)
                    (ok, stack,) = (  #524 (line in Coconut source)
                        _Ok(  #525 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #526 (line in Coconut source)
                        ) if ok.index == mid else ok,  #527 (line in Coconut source)
                        above,)  #528 (line in Coconut source)
                    continue  #524 (line in Coconut source)
                else:  #524 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #524 (line in Coconut source)
                        _Ok(  #525 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #526 (line in Coconut source)
                        ) if ok.index == mid else ok,  #527 (line in Coconut source)
                        above)  #528 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #530 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #530 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 3)  #530 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #530 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #530 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #530 (line in Coconut source)
                try:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #531 (line in Coconut source)
                except _coconut.NameError:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = False  #531 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #531 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #531 (line in Coconut source)
                    continue  #531 (line in Coconut source)
                else:  #531 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #531 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #532 (line in Coconut source)
            if TYPE_CHECKING:  #532 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #532 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #532 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_sentinel  #532 (line in Coconut source)
                start = _coconut_sentinel  #532 (line in Coconut source)
                left_err = _coconut_sentinel  #532 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #532 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #532 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #532 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_14[0]  #532 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_match_temp_14[1]  #532 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #532 (line in Coconut source)
            if _coconut_case_match_check_1:  #532 (line in Coconut source)
                start = _coconut_match_set_name_start  #532 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #532 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #532 (line in Coconut source)
                try:  #533 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #533 (line in Coconut source)
                except _coconut.NameError:  #533 (line in Coconut source)
                    _coconut_tre_check_0 = False  #533 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #533 (line in Coconut source)
                    (ok, stack,) = (  #533 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #534 (line in Coconut source)
                        above,)  #535 (line in Coconut source)
                    continue  #533 (line in Coconut source)
                else:  #533 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #533 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #534 (line in Coconut source)
                        above)  #535 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #537 (line in Coconut source)
            if TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #537 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #537 (line in Coconut source)
                repeated = _coconut_sentinel  #537 (line in Coconut source)
                items = _coconut_sentinel  #537 (line in Coconut source)
                start = _coconut_sentinel  #537 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #537 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #537 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #537 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_15[0]  #537 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_15[1]  #537 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_15[2]  #537 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #537 (line in Coconut source)
            if _coconut_case_match_check_1:  #537 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #537 (line in Coconut source)
                items = _coconut_match_set_name_items  #537 (line in Coconut source)
                start = _coconut_match_set_name_start  #537 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #537 (line in Coconut source)
                if ok.index == start:  #538 (line in Coconut source)
                    raise ValueError(  #539 (line in Coconut source)
                        "Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #540 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #542 (line in Coconut source)
                    repeated,  #543 (line in Coconut source)
                    ok.index,  #544 (line in Coconut source)
                    ok.state,  #545 (line in Coconut source)
                    (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #546 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #548 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #548 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #548 (line in Coconut source)
                labels = _coconut_sentinel  #548 (line in Coconut source)
                start = _coconut_sentinel  #548 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #548 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #548 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #548 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_16[0]  #548 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_16[1]  #548 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #548 (line in Coconut source)
            if _coconut_case_match_check_1:  #548 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #548 (line in Coconut source)
                start = _coconut_match_set_name_start  #548 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #548 (line in Coconut source)
                try:  #549 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #549 (line in Coconut source)
                except _coconut.NameError:  #549 (line in Coconut source)
                    _coconut_tre_check_0 = False  #549 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #549 (line in Coconut source)
                    (ok, stack,) = (  #549 (line in Coconut source)
                        ok._replace(  #550 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #551 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #552 (line in Coconut source)
                        above,)  #553 (line in Coconut source)
                    continue  #549 (line in Coconut source)
                else:  #549 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #549 (line in Coconut source)
                        ok._replace(  #550 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #551 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #552 (line in Coconut source)
                        above)  #553 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #555 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TryK):  #555 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TryK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _TryK, '_TryK', 0)  #555 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #555 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #555 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #555 (line in Coconut source)
                try:  #556 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #556 (line in Coconut source)
                except _coconut.NameError:  #556 (line in Coconut source)
                    _coconut_tre_check_0 = False  #556 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #556 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #556 (line in Coconut source)
                    continue  #556 (line in Coconut source)
                else:  #556 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #556 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #557 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #557 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #557 (line in Coconut source)
                start = _coconut_sentinel  #557 (line in Coconut source)
                st = _coconut_sentinel  #557 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #557 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #557 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #557 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18[0]  #557 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_18[1]  #557 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #557 (line in Coconut source)
            if _coconut_case_match_check_1:  #557 (line in Coconut source)
                start = _coconut_match_set_name_start  #557 (line in Coconut source)
                st = _coconut_match_set_name_st  #557 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #557 (line in Coconut source)
                try:  #558 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #558 (line in Coconut source)
                except _coconut.NameError:  #558 (line in Coconut source)
                    _coconut_tre_check_0 = False  #558 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #558 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _unknown(start, st)), above,)  #558 (line in Coconut source)
                    continue  #558 (line in Coconut source)
                else:  #558 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _unknown(start, st)), above)  #558 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _BindK) or _coconut.isinstance(_coconut_case_match_to_1, _MapK) or _coconut.isinstance(_coconut_case_match_to_1, _ThenK) or _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_1, _ManyK) or _coconut.isinstance(_coconut_case_match_to_1, _LabelK) or _coconut.isinstance(_coconut_case_match_to_1, _TryK) or _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #512 (line in Coconut source)
                    _coconut.match_already_handled()  #512 (line in Coconut source)
                else:  #512 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #512 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #512 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _LabelK, _TryK, _LookAheadK))  #512 (line in Coconut source)
        return None  #507 (line in Coconut source)
_coconut_recursive_func_1 = _succeed  #507 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #507 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def _fail(error: _Error, stack: _Stack) -> _Reply:  #561 (line in Coconut source)
    while True:  #561 (line in Coconut source)
        if not stack:  #562 (line in Coconut source)
            return error  #563 (line in Coconut source)
        frame: _Frame = stack[0]  #564 (line in Coconut source)
        above = stack[1]  #565 (line in Coconut source)
        if error.consumed:  #566 (line in Coconut source)
            # only try_ catches an error after input was consumed
            try:  #568 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #568 (line in Coconut source)
            except _coconut.NameError:  #568 (line in Coconut source)
                _coconut_tre_check_0 = False  #568 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #568 (line in Coconut source)
                (error, stack,) = (  #568 (line in Coconut source)
                    _Error(error.err, False) if (isinstance)(frame, _TryK) else error, above,)  #569 (line in Coconut source)
                continue  #568 (line in Coconut source)
            else:  #568 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(  #568 (line in Coconut source)
                    _Error(error.err, False) if (isinstance)(frame, _TryK) else error, above)  #569 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #571 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #572 (line in Coconut source)
        if TYPE_CHECKING:  #572 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #572 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #572 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_sentinel  #572 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_sentinel  #572 (line in Coconut source)
            start = _coconut_sentinel  #572 (line in Coconut source)
            mid = _coconut_sentinel  #572 (line in Coconut source)
            then_err = _coconut_sentinel  #572 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #572 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ThenK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #572 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #572 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #572 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_19[1]  #572 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_match_temp_19[2]  #572 (line in Coconut source)
                _coconut_case_match_check_2 = True  #572 (line in Coconut source)
        if _coconut_case_match_check_2:  #572 (line in Coconut source)
            start = _coconut_match_set_name_start  #572 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #572 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #572 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #572 (line in Coconut source)
            try:  #573 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #573 (line in Coconut source)
            except _coconut.NameError:  #573 (line in Coconut source)
                _coconut_tre_check_0 = False  #573 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #573 (line in Coconut source)
                (error, stack,) = (_Error(_merge(then_err, error.err), mid > start), above,)  #573 (line in Coconut source)
                continue  #573 (line in Coconut source)
            else:  #573 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(_merge(then_err, error.err), mid > start), above)  #573 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #574 (line in Coconut source)
            if TYPE_CHECKING:  #574 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #574 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #574 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #574 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #574 (line in Coconut source)
                right = _coconut_sentinel  #574 (line in Coconut source)
                start = _coconut_sentinel  #574 (line in Coconut source)
                st = _coconut_sentinel  #574 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #574 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #574 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #574 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[0]  #574 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_20[1]  #574 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_20[2]  #574 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #574 (line in Coconut source)
            if _coconut_case_match_check_2:  #574 (line in Coconut source)
                right = _coconut_match_set_name_right  #574 (line in Coconut source)
                start = _coconut_match_set_name_start  #574 (line in Coconut source)
                st = _coconut_match_set_name_st  #574 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #574 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(start, error.err), above))  #575 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #576 (line in Coconut source)
            if TYPE_CHECKING:  #576 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #576 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_sentinel  #576 (line in Coconut source)
                else_err = _coconut_sentinel  #576 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #576 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _OrElseK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #576 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #576 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_match_temp_21[1]  #576 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #576 (line in Coconut source)
            if _coconut_case_match_check_2:  #576 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #576 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #576 (line in Coconut source)
                try:  #577 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #577 (line in Coconut source)
                except _coconut.NameError:  #577 (line in Coconut source)
                    _coconut_tre_check_0 = False  #577 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #577 (line in Coconut source)
                    (error, stack,) = (_Error(_merge(else_err, error.err), False), above,)  #577 (line in Coconut source)
                    continue  #577 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_merge(else_err, error.err), False), above)  #577 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #578 (line in Coconut source)
            if TYPE_CHECKING:  #578 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #578 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #578 (line in Coconut source)
                labels = _coconut_sentinel  #578 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #578 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LabelK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #578 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #578 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_22[0]  #578 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #578 (line in Coconut source)
            if _coconut_case_match_check_2:  #578 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #578 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #578 (line in Coconut source)
                try:  #579 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #579 (line in Coconut source)
                except _coconut.NameError:  #579 (line in Coconut source)
                    _coconut_tre_check_0 = False  #579 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #579 (line in Coconut source)
                    (error, stack,) = (_Error(_set_expect(error.err, labels), False), above,)  #579 (line in Coconut source)
                    continue  #579 (line in Coconut source)
                else:  #579 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_set_expect(error.err, labels), False), above)  #579 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #580 (line in Coconut source)
            if TYPE_CHECKING:  #580 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #580 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #580 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #580 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #580 (line in Coconut source)
                items = _coconut_sentinel  #580 (line in Coconut source)
                start = _coconut_sentinel  #580 (line in Coconut source)
                st = _coconut_sentinel  #580 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #580 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ManyK and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #580 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #580 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_23[1]  #580 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_23[2]  #580 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_23[3]  #580 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #580 (line in Coconut source)
            if _coconut_case_match_check_2:  #580 (line in Coconut source)
                items = _coconut_match_set_name_items  #580 (line in Coconut source)
                start = _coconut_match_set_name_start  #580 (line in Coconut source)
                st = _coconut_match_set_name_st  #580 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #580 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(_unroll(items), start, st, error.err), above)  #581 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #582 (line in Coconut source)
            try:  #583 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #583 (line in Coconut source)
            except _coconut.NameError:  #583 (line in Coconut source)
                _coconut_tre_check_0 = False  #583 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #583 (line in Coconut source)
                (error, stack,) = (error, above,)  #583 (line in Coconut source)
                continue  #583 (line in Coconut source)
            else:  #583 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(error, above)  #583 (line in Coconut source)

        return None  #561 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #561 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #561 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #586 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #587 (line in Coconut source)
    return ((list)(  #588 (line in Coconut source)
        (reversed)(  #593 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #591 (line in Coconut source)
        (takewhile)(bool,  #590 (line in Coconut source)
        iterate(_coconut.operator.itemgetter((1)), items))])))  #589 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #586 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #601 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def runParser(  #601 (line in Coconut source)
    p: Parsec[_coconut_typevar_A_3],  #602 (line in Coconut source)
    state: T.Any,  #603 (line in Coconut source)
    name: str,  #604 (line in Coconut source)
    inp: T.Any  #605 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_3]:  #606 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #611 (line in Coconut source)
    source = inp.decode("latin-1") if (isinstance)(inp, bytes) else inp  #612 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #613 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #614 (line in Coconut source)
    if TYPE_CHECKING:  #614 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #614 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #614 (line in Coconut source)
        x = _coconut_sentinel  #614 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #614 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ok and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #614 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #614 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #614 (line in Coconut source)
            _coconut_case_match_check_3 = True  #614 (line in Coconut source)
    if _coconut_case_match_check_3:  #614 (line in Coconut source)
        x = _coconut_match_set_name_x  #614 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #614 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #615 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #616 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #616 (line in Coconut source)
            err = _coconut_sentinel  #616 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #616 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Error and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #616 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #616 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_25[0]  #616 (line in Coconut source)
                _coconut_case_match_check_3 = True  #616 (line in Coconut source)
        if _coconut_case_match_check_3:  #616 (line in Coconut source)
            err = _coconut_match_set_name_err  #616 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #616 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #617 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #613 (line in Coconut source)
        if TYPE_CHECKING:  #613 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #613 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #613 (line in Coconut source)
                _coconut.match_already_handled()  #613 (line in Coconut source)
            else:  #613 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #613 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #613 (line in Coconut source)

    raise TypeError("not a reply")  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #601 (line in Coconut source)


runP = runParser  #621 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #624 (line in Coconut source)

@_coconut_tco  #627 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #624 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #624 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #631 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #635 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #636 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #637 (line in Coconut source)
    if TYPE_CHECKING:  #637 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #637 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #637 (line in Coconut source)
        x = _coconut_sentinel  #637 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right):  #637 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #637 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #637 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #637 (line in Coconut source)
            _coconut_case_match_check_4 = True  #637 (line in Coconut source)
    if _coconut_case_match_check_4:  #637 (line in Coconut source)
        x = _coconut_match_set_name_x  #637 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #637 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #638 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #639 (line in Coconut source)
        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #639 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #639 (line in Coconut source)
            err = _coconut_sentinel  #639 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left):  #639 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #639 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #639 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #639 (line in Coconut source)
                _coconut_case_match_check_4 = True  #639 (line in Coconut source)
        if _coconut_case_match_check_4:  #639 (line in Coconut source)
            err = _coconut_match_set_name_err  #639 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #639 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #640 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #636 (line in Coconut source)
        if TYPE_CHECKING:  #636 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #636 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #636 (line in Coconut source)
                _coconut.match_already_handled()  #636 (line in Coconut source)
            else:  #636 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #636 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #636 (line in Coconut source)

    raise TypeError("not an Either")  #641 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #631 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #647 (line in Coconut source)
    # how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #647 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #652 (line in Coconut source)
    # how Haskell shows a Char
    if (isinstance)(c, str) and len(c) == 1:  #654 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #654 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #652 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #657 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #660 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #657 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #664 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #676 (line in Coconut source)


    return (_Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st))  #665 (line in Coconut source)
        if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0])  #666 (line in Coconut source)
        else _Error(  #667 (line in Coconut source)
            _Err(  #668 (line in Coconut source)
                idx,  #669 (line in Coconut source)
                (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),),  #670 (line in Coconut source)
                st), False))  #671 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #664 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #679 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #684 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #679 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #688 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #689 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #689 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #689 (line in Coconut source)
        _show_token, const, s, st, idx)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #688 (line in Coconut source)


def _tokens(  #694 (line in Coconut source)
    show_tokens: _coconut.typing.Callable[[T.Any], str],  #695 (line in Coconut source)
    next_pos: T.Any,  #696 (line in Coconut source)
    toks: T.Any,  #697 (line in Coconut source)
    st: _State,  #698 (line in Coconut source)
    idx: int  #699 (line in Coconut source)
    ) -> _Reply:  #700 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #721 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #722 (line in Coconut source)
    _coconut_where_matched_0 = next(  #723 (line in Coconut source)
        (i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #724 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #726 (line in Coconut source)


    return (  #701 (line in Coconut source)
        _Ok(  #702 (line in Coconut source)
            toks,  #703 (line in Coconut source)
            _coconut_where_end_0,  #704 (line in Coconut source)
            st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0),  #705 (line in Coconut source)
            _unknown(_coconut_where_end_0, st)) if  #706 (line in Coconut source)
        _coconut_where_matched_0 == len(toks)  #708 (line in Coconut source)
        else _Error(  #709 (line in Coconut source)
            _Err(  #710 (line in Coconut source)
                idx, (  #711 (line in Coconut source)
                    SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""),  #713 (line in Coconut source)
                    Expect(show_tokens(toks))),  #714 (line in Coconut source)
                st), _coconut_where_matched_0 > 0))  #716 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #694 (line in Coconut source)


def tokens(  #729 (line in Coconut source)
    showTokens: _coconut.typing.Callable[[T.Any], str],  #730 (line in Coconut source)
    nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos],  #731 (line in Coconut source)
    toks: T.Any  #732 (line in Coconut source)
    ) -> Parsec[T.Any]:  #733 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #737 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #729 (line in Coconut source)


def _token(  #741 (line in Coconut source)
    show_tok: _coconut.typing.Callable[[T.Any], str],  #742 (line in Coconut source)
    next_pos: T.Any,  #743 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #744 (line in Coconut source)
    st: _State,  #745 (line in Coconut source)
    idx: int  #746 (line in Coconut source)
    ) -> _Reply:  #747 (line in Coconut source)
    at = idx - st.base  #748 (line in Coconut source)
    if at >= len(st.inp):  #749 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #750 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #751 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #752 (line in Coconut source)
    if TYPE_CHECKING:  #752 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #752 (line in Coconut source)
        x = _coconut_sentinel  #752 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #752 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #752 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #752 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #752 (line in Coconut source)
            _coconut_case_match_check_5 = True  #752 (line in Coconut source)
    if _coconut_case_match_check_5:  #752 (line in Coconut source)
        x = _coconut_match_set_name_x  #752 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #752 (line in Coconut source)
        new_state = st._replace(  #753 (line in Coconut source)
            pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #754 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #756 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #757 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #741 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #761 (line in Coconut source)

def token(  #761 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #762 (line in Coconut source)
    tokPos: _coconut.typing.Callable[[T.Any], SourcePos],  #763 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]  #764 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_5]:  #765 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #773 (line in Coconut source)
    return _Prim(  #774 (line in Coconut source)
        _coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #761 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #779 (line in Coconut source)

def tokenPrim(  #779 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #780 (line in Coconut source)
    nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos],  #781 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]  #782 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_6]:  #783 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #788 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #779 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def string_(s: str) -> Parsec:  #792 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #796 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #797 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #792 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (  #802 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #803 (line in Coconut source)
    if idx - st.base >= len(st.inp)  #804 (line in Coconut source)
    else _Error(  #805 (line in Coconut source)
        _Err(  #806 (line in Coconut source)
            idx,  #807 (line in Coconut source)
            (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")),  #808 (line in Coconut source)
            st), False)))  #809 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #802 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #816 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #820 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #816 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #824 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #828 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #824 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #832 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #832 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #836 (line in Coconut source)
    return _Try(asParsec(p))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #832 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #840 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #840 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #845 (line in Coconut source)
    return _LookAhead(asParsec(p))  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #840 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #849 (line in Coconut source)

@_coconut_tco  #854 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #849 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #854 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #849 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #858 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #858 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #861 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #862 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #858 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #868 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #868 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #875 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #875 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #879 (line in Coconut source)
    return _Many(asParsec(p))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #875 (line in Coconut source)


@_coconut_tco  #883 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #883 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #883 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #890 (line in Coconut source)

@_coconut_tco  #894 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #890 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #894 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #895 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #890 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(  #901 (line in Coconut source)
    lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #902 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #901 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(  #907 (line in Coconut source)
    lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #908 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #907 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #912 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #912 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #915 (line in Coconut source)
    """A parser that only changes the state."""  #916 (line in Coconut source)
    return _Prim(  #917 (line in Coconut source)
        lambda st, idx:  #918 (line in Coconut source)
            ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(  #919 (line in Coconut source)
        func(st, idx)))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #915 (line in Coconut source)


@_coconut_tco  #924 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #924 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #927 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #924 (line in Coconut source)


@_coconut_tco  #931 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #931 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #935 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #931 (line in Coconut source)


class State(_coconut.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #939 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #943 (line in Coconut source)


    #: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #939 (line in Coconut source)
    _coconut_is_data = True  #939 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #939 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #939 (line in Coconut source)
    def __eq__(self, other):  #939 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #939 (line in Coconut source)
    def __hash__(self):  #939 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #939 (line in Coconut source)
    if not TYPE_CHECKING:  #939 (line in Coconut source)
        stateInput: T.Any  #939 (line in Coconut source)
        statePos: SourcePos  #939 (line in Coconut source)
        stateUser: T.Any  #939 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #939 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #939 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #939 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #939 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #939 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #939 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #939 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #939 (line in Coconut source)

getParserState: Parsec[State] = _Prim(  #947 (line in Coconut source)
    lambda st, idx: _Ok(  #948 (line in Coconut source)
        State(st.inp[idx - st.base:], _position(st, idx), st.user),  #949 (line in Coconut source)
        idx,  #950 (line in Coconut source)
        st,  #951 (line in Coconut source)
        _unknown(idx, st)))  #952 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #947 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #957 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #961 (line in Coconut source)
    return _coconut_tail_call_of(_set(  #962 (line in Coconut source)
        lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)  #963 (line in Coconut source)
        ).__fmap__)(const(state))  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #957 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #967 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #970 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #967 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #974 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #977 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #978 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #974 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #981 (line in Coconut source)

@_coconut_tco  #984 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #981 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #984 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #981 (line in Coconut source)


setState = putState  #988 (line in Coconut source)
updateState = modifyState  #989 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #995 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #995 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #995 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #999 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #999 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #1003 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #1003 (line in Coconut source)


@_coconut_tco  #1007 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #1007 (line in Coconut source)
    # x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #1009 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #1007 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #1015 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #1015 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #1022 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #1025 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #1022 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #1029 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #1032 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #1033 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #1029 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #1037 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1037 (line in Coconut source)
anyToken = anyChar  #1038 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #1040 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1040 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #1041 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1041 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #1042 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1042 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #1043 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1043 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #1044 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1044 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #1045 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1045 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #1046 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1046 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #1047 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1047 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #1048 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1048 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #1049 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1049 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #1050 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1050 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #1051 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1051 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #1052 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1052 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1058 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #1058 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #1061 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #1062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #1058 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1065 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1065 (line in Coconut source)

@_coconut_tco  #1068 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_B_3]) -> Parsec[_coconut.Union[_coconut_typevar_A_14, _coconut_typevar_B_3]]:  #1065 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #1068 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #1065 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1072 (line in Coconut source)

@_coconut_tco  #1075 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #1072 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #1075 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #1072 (line in Coconut source)


@_coconut_tco  #1079 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #1079 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #1082 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #1079 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1086 (line in Coconut source)

@_coconut_tco  #1089 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #1086 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #1089 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #1090 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #1086 (line in Coconut source)


@_coconut_tco  #1093 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #1093 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #1096 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #1097 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #1093 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1100 (line in Coconut source)

@_coconut_tco  #1103 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1100 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #1103 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #1100 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1107 (line in Coconut source)

@_coconut_tco  #1110 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1107 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1110 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #1107 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1114 (line in Coconut source)

@_coconut_tco  #1117 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #1114 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #1114 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1121 (line in Coconut source)

@_coconut_tco  #1124 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #1121 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1124 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #1121 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1128 (line in Coconut source)

@_coconut_tco  #1131 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #1128 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1131 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #1128 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1135 (line in Coconut source)

@_coconut_tco  #1139 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #1135 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #1139 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1140 (line in Coconut source)
        lambda x: _alt(  #1141 (line in Coconut source)
            _then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #1135 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1147 (line in Coconut source)

@_coconut_tco  #1150 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #1147 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1150 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #1151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #1147 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1154 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1154 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #1158 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #1154 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1162 (line in Coconut source)

@_coconut_tco  #1166 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #1162 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1166 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #1162 (line in Coconut source)


@_coconut_tco  #1170 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1170 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #1171 (line in Coconut source)
        asParsec(op).__bind__(  #1172 (line in Coconut source)
            lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))),  #1173 (line in Coconut source)
        _Pure(x))  #1175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1170 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1179 (line in Coconut source)

@_coconut_tco  #1182 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1179 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1182 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1179 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1186 (line in Coconut source)

@_coconut_tco  #1190 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1186 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1191 (line in Coconut source)
        lambda x: _alt(  #1192 (line in Coconut source)
            asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))),  #1193 (line in Coconut source)
            _Pure(x)))  #1194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1186 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1199 (line in Coconut source)

@_coconut_tco  #1202 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1199 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1202 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1199 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1206 (line in Coconut source)

@_coconut_tco  #1210 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1206 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1210 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1206 (line in Coconut source)


@_coconut_tco  #1214 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1214 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1218 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1219 (line in Coconut source)
        _alt(  #1220 (line in Coconut source)
            try_(p).__bind__(lambda x: unexpected(_show_char(x))),  #1221 (line in Coconut source)
            _Pure(())))  #1222 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1214 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1230 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1230 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1233 (line in Coconut source)
    return _Pure(x)  #1234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1230 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1237 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1237 (line in Coconut source)

@_coconut_tco  #1240 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_4]]) -> Parsec[_coconut_typevar_B_4]:  #1237 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1240 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1237 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1244 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1244 (line in Coconut source)

@_coconut_tco  #1247 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_5]) -> Parsec[_coconut.Union[_coconut_typevar_A_32, _coconut_typevar_B_5]]:  #1244 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1247 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1244 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1251 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1251 (line in Coconut source)

@_coconut_tco  #1254 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_6], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_6]:  #1251 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1254 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1251 (line in Coconut source)


@_coconut_tco  #1258 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1258 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1262 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace(f"{msg}: {show(rest)}", ()) if rest else ())  #1263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1258 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1266 (line in Coconut source)

@_coconut_tco  #1271 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1266 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1271 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #1272 (line in Coconut source)
        parserTrace(msg),  #1273 (line in Coconut source)
        _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1266 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1278 (line in Coconut source)
    with open(path) as f:  #1279 (line in Coconut source)
        return parse(p, path, f.read())  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1278 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1283 (line in Coconut source)

@_coconut_tco  #1286 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1283 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1286 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1283 (line in Coconut source)


__all__ = [  #1290 (line in Coconut source)
    "SourcePos",  #1291 (line in Coconut source)
    "sourceName",  #1292 (line in Coconut source)
    "sourceLine",  #1293 (line in Coconut source)
    "sourceColumn",  #1294 (line in Coconut source)
    "Message",  #1295 (line in Coconut source)
    "SysUnExpect",  #1296 (line in Coconut source)
    "UnExpect",  #1297 (line in Coconut source)
    "Expect",  #1298 (line in Coconut source)
    "Msg",  #1299 (line in Coconut source)
    "messageString",  #1300 (line in Coconut source)
    "ParseError",  #1301 (line in Coconut source)
    "errorPos",  #1302 (line in Coconut source)
    "errorMessages",  #1303 (line in Coconut source)
    "errorIsUnknown",  #1304 (line in Coconut source)
    "showErrorMessages",  #1305 (line in Coconut source)
    "Parsec",  #1306 (line in Coconut source)
    "Parser",  #1307 (line in Coconut source)
    "GenParser",  #1308 (line in Coconut source)
    "parserZero",  #1309 (line in Coconut source)
    "asParsec",  #1310 (line in Coconut source)
    "lazy",  #1311 (line in Coconut source)
    "runParser",  #1312 (line in Coconut source)
    "runP",  #1313 (line in Coconut source)
    "parse",  #1314 (line in Coconut source)
    "parseTest",  #1315 (line in Coconut source)
    "satisfy",  #1316 (line in Coconut source)
    "string",  #1317 (line in Coconut source)
    "string_",  #1318 (line in Coconut source)
    "eof",  #1319 (line in Coconut source)
    "unexpected",  #1320 (line in Coconut source)
    "parserFail",  #1321 (line in Coconut source)
    "try_",  #1322 (line in Coconut source)
    "lookAhead",  #1323 (line in Coconut source)
    "label",  #1324 (line in Coconut source)
    "labels", "_coconut_op_U3c_U3f_U3e",  #1325 (line in Coconut source)
    "many",  #1327 (line in Coconut source)
    "skipMany",  #1328 (line in Coconut source)
    "getPosition",  #1329 (line in Coconut source)
    "getInput",  #1330 (line in Coconut source)
    "getState",  #1331 (line in Coconut source)
    "putState",  #1332 (line in Coconut source)
    "modifyState",  #1333 (line in Coconut source)
    "setState",  #1334 (line in Coconut source)
    "updateState",  #1335 (line in Coconut source)
    "char",  #1336 (line in Coconut source)
    "oneOf",  #1337 (line in Coconut source)
    "noneOf",  #1338 (line in Coconut source)
    "anyChar",  #1339 (line in Coconut source)
    "anyToken",  #1340 (line in Coconut source)
    "space",  #1341 (line in Coconut source)
    "spaces",  #1342 (line in Coconut source)
    "newline",  #1343 (line in Coconut source)
    "crlf",  #1344 (line in Coconut source)
    "endOfLine",  #1345 (line in Coconut source)
    "tab",  #1346 (line in Coconut source)
    "upper",  #1347 (line in Coconut source)
    "lower",  #1348 (line in Coconut source)
    "alphaNum",  #1349 (line in Coconut source)
    "letter",  #1350 (line in Coconut source)
    "digit",  #1351 (line in Coconut source)
    "hexDigit",  #1352 (line in Coconut source)
    "octDigit",  #1353 (line in Coconut source)
    "choice",  #1354 (line in Coconut source)
    "option",  #1355 (line in Coconut source)
    "optionMaybe",  #1356 (line in Coconut source)
    "optional",  #1357 (line in Coconut source)
    "between",  #1358 (line in Coconut source)
    "skipMany1",  #1359 (line in Coconut source)
    "many1",  #1360 (line in Coconut source)
    "sepBy",  #1361 (line in Coconut source)
    "sepBy1",  #1362 (line in Coconut source)
    "endBy",  #1363 (line in Coconut source)
    "endBy1",  #1364 (line in Coconut source)
    "sepEndBy",  #1365 (line in Coconut source)
    "sepEndBy1",  #1366 (line in Coconut source)
    "count",  #1367 (line in Coconut source)
    "chainl",  #1368 (line in Coconut source)
    "chainl1",  #1369 (line in Coconut source)
    "chainr",  #1370 (line in Coconut source)
    "chainr1",  #1371 (line in Coconut source)
    "manyTill",  #1372 (line in Coconut source)
    "notFollowedBy",  #1373 (line in Coconut source)
    "SourceName",  #1374 (line in Coconut source)
    "Line",  #1375 (line in Coconut source)
    "Column",  #1376 (line in Coconut source)
    "newPos",  #1377 (line in Coconut source)
    "initialPos",  #1378 (line in Coconut source)
    "updatePosChar",  #1379 (line in Coconut source)
    "updatePosString",  #1380 (line in Coconut source)
    "incSourceLine",  #1381 (line in Coconut source)
    "incSourceColumn",  #1382 (line in Coconut source)
    "setSourceName",  #1383 (line in Coconut source)
    "setSourceLine",  #1384 (line in Coconut source)
    "setSourceColumn",  #1385 (line in Coconut source)
    "messageCompare",  #1386 (line in Coconut source)
    "messageEq",  #1387 (line in Coconut source)
    "newErrorMessage",  #1388 (line in Coconut source)
    "newErrorUnknown",  #1389 (line in Coconut source)
    "addErrorMessage",  #1390 (line in Coconut source)
    "setErrorMessage",  #1391 (line in Coconut source)
    "setErrorPos",  #1392 (line in Coconut source)
    "mergeError",  #1393 (line in Coconut source)
    "token",  #1394 (line in Coconut source)
    "tokens",  #1395 (line in Coconut source)
    "tokenPrim",  #1396 (line in Coconut source)
    "setPosition",  #1397 (line in Coconut source)
    "setInput",  #1398 (line in Coconut source)
    "State",  #1399 (line in Coconut source)
    "getParserState",  #1400 (line in Coconut source)
    "setParserState",  #1401 (line in Coconut source)
    "updateParserState",  #1402 (line in Coconut source)
    "manyAccum",  #1403 (line in Coconut source)
    "parserReturn",  #1404 (line in Coconut source)
    "parserBind",  #1405 (line in Coconut source)
    "parserPlus",  #1406 (line in Coconut source)
    "parsecMap",  #1407 (line in Coconut source)
    "parserTrace",  #1408 (line in Coconut source)
    "parserTraced",  #1409 (line in Coconut source)
    "parseFromFile"]  #1410 (line in Coconut source)
