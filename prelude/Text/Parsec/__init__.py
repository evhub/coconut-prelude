#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24d48db7

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

from prelude.base.classes import Monadic  #39 (line in Coconut source)
from prelude.base.classes import asTypeOf  #39 (line in Coconut source)
from prelude.base.types import Maybe  #40 (line in Coconut source)
from prelude.base.types import Unit  #40 (line in Coconut source)
from prelude.base.types import Just  #40 (line in Coconut source)
from prelude.base.types import nothing  #40 (line in Coconut source)
from prelude.base.types import Left  #40 (line in Coconut source)
from prelude.base.types import Right  #40 (line in Coconut source)
from prelude.base.types import Either  #40 (line in Coconut source)
from prelude.base.types import Ordering  #40 (line in Coconut source)
from prelude.base.types import compare  #40 (line in Coconut source)
from prelude.base.show import show  #51 (line in Coconut source)
from prelude.base.io import IO  #52 (line in Coconut source)
from prelude.base.io import putStrLn  #52 (line in Coconut source)
from prelude.Debug.Trace import trace  #53 (line in Coconut source)
from prelude.Data.Char import isSpace  #54 (line in Coconut source)
from prelude.Data.Char import isUpper  #54 (line in Coconut source)
from prelude.Data.Char import isLower  #54 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #54 (line in Coconut source)
from prelude.Data.Char import isAlpha  #54 (line in Coconut source)
from prelude.Data.Char import isDigit  #54 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #54 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #54 (line in Coconut source)


# Positions:


class SourcePos(_coconut.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #69 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #73 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        sourceName: str  #69 (line in Coconut source)
        sourceLine: int  #69 (line in Coconut source)
        sourceColumn: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __str__(self) -> str:  #75 (line in Coconut source)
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
    _coconut_where_newlines_0 = s.count("\n")  #119 (line in Coconut source)
    _coconut_where_line_start_0 = s.rfind("\n") + 1  #120 (line in Coconut source)
    _coconut_where_column_0 = 1 if _coconut_where_newlines_0 else pos.sourceColumn  #121 (line in Coconut source)


    return SourcePos(  #114 (line in Coconut source)
        pos.sourceName,  #115 (line in Coconut source)
        pos.sourceLine + _coconut_where_newlines_0,  #116 (line in Coconut source)
        reduce(_advance_column, s[_coconut_where_line_start_0:], _coconut_where_column_0))  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePosString)  #108 (line in Coconut source)


updatePosChar = updatePosString  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def incSourceLine(pos: SourcePos, n: int) -> SourcePos:  #127 (line in Coconut source)
    """
    incSourceLine :: SourcePos -> Line -> SourcePos
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=pos.sourceLine + n)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceLine)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def incSourceColumn(pos: SourcePos, n: int) -> SourcePos:  #134 (line in Coconut source)
    """
    incSourceColumn :: SourcePos -> Column -> SourcePos
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=pos.sourceColumn + n)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incSourceColumn)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def setSourceName(pos: SourcePos, name: str) -> SourcePos:  #141 (line in Coconut source)
    """
    setSourceName :: SourcePos -> SourceName -> SourcePos
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceName=name)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceName)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def setSourceLine(pos: SourcePos, line: int) -> SourcePos:  #148 (line in Coconut source)
    """
    setSourceLine :: SourcePos -> Line -> SourcePos
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceLine=line)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceLine)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def setSourceColumn(pos: SourcePos, column: int) -> SourcePos:  #155 (line in Coconut source)
    """
    setSourceColumn :: SourcePos -> Column -> SourcePos
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(pos._replace)(sourceColumn=column)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSourceColumn)  #155 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("inp", 'T.Any'), ("base", 'int'), ("pos", 'SourcePos'), ("start", 'int'), ("user", 'T.Any')])):  #162 (line in Coconut source)
    """
    The state of a parser, except for the index that it's at. Indices only
    ever increase as input is consumed: inp[0] is at the index base (which is
    0 until setInput replaces the input), and pos is the position of the
    index start.
    """  #168 (line in Coconut source)


    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'pos', 'start', 'user')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        inp: T.Any  #162 (line in Coconut source)
        base: int  #162 (line in Coconut source)
        pos: SourcePos  #162 (line in Coconut source)
        start: int  #162 (line in Coconut source)
        user: T.Any  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, pos, start, user,) = _coconut.data_field_getters(5)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'pos', 'start', 'user'))  #162 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def _position(st: _State, idx: int) -> SourcePos:  #171 (line in Coconut source)
    """The position of the input at idx."""  #172 (line in Coconut source)
    if (_coconut.isinstance)(st.inp, str):  #175 (line in Coconut source)
        return _coconut_tail_call_of(updatePosString)(st.pos, st.inp[st.start - st.base:idx - st.base])  #174 (line in Coconut source)
    return st.pos  #175 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #171 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #183 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #187 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SysUnExpect], _coconut.typing.Type[UnExpect], _coconut.typing.Type[Expect], _coconut.typing.Type[Msg]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #183 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #183 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #188 (line in Coconut source)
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
class UnExpect(_coconut_union_Message, _coconut.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #189 (line in Coconut source)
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
class Expect(_coconut_union_Message, _coconut.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #190 (line in Coconut source)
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
class Msg(_coconut_union_Message, _coconut.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #191 (line in Coconut source)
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


if TYPE_CHECKING:  #183 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = SysUnExpect | UnExpect | Expect | Msg  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (SysUnExpect, UnExpect, Expect, Msg)  #183 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #183 (line in Coconut source)
    Message = _coconut_union_Message  #183 (line in Coconut source)

def messageString(m: Message) -> str:  #194 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #197 (line in Coconut source)
    return m.msg  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def messageCompare(m1: Message, m2: Message) -> Ordering:  #201 (line in Coconut source)
    """
    messageCompare :: Message -> Message -> Ordering
    -- compares two messages' constructors, but not their strings
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_message_order[type(m1)], _message_order[type(m2)])  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageCompare)  #201 (line in Coconut source)


def messageEq(m1: Message, m2: Message) -> bool:  #209 (line in Coconut source)
    """
    messageEq :: Message -> Message -> Bool
    -- whether two messages have the same constructor
    """  #213 (line in Coconut source)
    return type(m1) is type(m2)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageEq)  #209 (line in Coconut source)


_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


class _Err(_coconut.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]'), ("state", '_State')])):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('index', 'messages', 'state')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        index: int  #220 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #220 (line in Coconut source)
        state: _State  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages, state,) = _coconut.data_field_getters(3)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'messages', 'state'))  #220 (line in Coconut source)


def _unknown(idx: int, st: _State) -> _Err:  #223 (line in Coconut source)
    return _Err(idx, (), st)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #223 (line in Coconut source)


def _merge(e1: _Err, e2: _Err) -> _Err:  #226 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages  #227 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #228 (line in Coconut source)
        else _Err(e1.index, e1.messages + e2.messages, e1.state) if e1.index == e2.index  #229 (line in Coconut source)
        else e1 if e1.index > e2.index  #230 (line in Coconut source)
        else e2)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #226 (line in Coconut source)


def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #235 (line in Coconut source)
    # setExpectErrors: replace err's Expect messages with labels
    return _Err(  #237 (line in Coconut source)
        err.index,  #238 (line in Coconut source)
        tuple((m for m in err.messages if not (_coconut.isinstance)(m, Expect))) + (  #239 (line in Coconut source)
            tuple((Expect(l) for l in labels)) or (Expect(""),)),  #240 (line in Coconut source)
        err.state)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #235 (line in Coconut source)


class ParseError(_coconut.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #246 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #251 (line in Coconut source)

    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        errorPos: SourcePos  #246 (line in Coconut source)
        messages: T.Tuple[Message, ...]  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

    def __str__(self) -> str:  #253 (line in Coconut source)
        return (str(self.errorPos) + ":" + showErrorMessages(self.messages))  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errorPos', 'messages'))  #253 (line in Coconut source)

errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #258 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #261 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #265 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #261 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #269 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #272 (line in Coconut source)
    return not err.messages  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #269 (line in Coconut source)


def newErrorMessage(msg: Message, pos: SourcePos) -> ParseError:  #276 (line in Coconut source)
    """
    newErrorMessage :: Message -> SourcePos -> ParseError
    """  #279 (line in Coconut source)
    return ParseError(pos, (msg,))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorMessage)  #276 (line in Coconut source)


def newErrorUnknown(pos: SourcePos) -> ParseError:  #283 (line in Coconut source)
    """
    newErrorUnknown :: SourcePos -> ParseError
    """  #286 (line in Coconut source)
    return ParseError(pos, ())  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newErrorUnknown)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def addErrorMessage(msg: Message, err: ParseError) -> ParseError:  #290 (line in Coconut source)
    """
    addErrorMessage :: Message -> ParseError -> ParseError
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(messages=(msg,) + err.messages)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addErrorMessage)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def setErrorMessage(msg: Message, err: ParseError) -> ParseError:  #297 (line in Coconut source)
    """
    setErrorMessage :: Message -> ParseError -> ParseError
    -- replaces the messages with the same constructor
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(  #302 (line in Coconut source)
        messages=(msg,) + tuple((m for m in err.messages if not messageEq(m, msg))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorMessage)  #297 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def setErrorPos(pos: SourcePos, err: ParseError) -> ParseError:  #307 (line in Coconut source)
    """
    setErrorPos :: SourcePos -> ParseError -> ParseError
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(errorPos=pos)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorPos)  #307 (line in Coconut source)


def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #314 (line in Coconut source)
    """
    mergeError :: ParseError -> ParseError -> ParseError
    -- the error that got further, or both together if they're at the same
    --  position (an error without messages never wins over one with some)
    """  #319 (line in Coconut source)
    return (  #320 (line in Coconut source)
        e1 if e1.messages and not e2.messages  #321 (line in Coconut source)
        else e2 if e2.messages and not e1.messages  #322 (line in Coconut source)
        else ParseError(  #323 (line in Coconut source)
            e1.errorPos, e1.messages + e2.messages  #324 (line in Coconut source)
        ) if e1.errorPos == e2.errorPos  #325 (line in Coconut source)
        else max(e1, e2, key=errorPos))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeError)  #314 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #330 (line in Coconut source)
    # nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #330 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #335 (line in Coconut source)
    return ("" if not ms  #336 (line in Coconut source)
        else ms[0] if len(ms) == 1  #337 (line in Coconut source)
        else ", ".join(ms[:-1]) + " or " + ms[-1])  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #342 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #344 (line in Coconut source)


    if not _coconut_where_ms_0:  #343 (line in Coconut source)
        return ""  #343 (line in Coconut source)
    if not pre:  #343 (line in Coconut source)
        return _coconut_tail_call_of(_commas_or)(_coconut_where_ms_0)  #343 (line in Coconut source)
    return pre + " " + _commas_or(_coconut_where_ms_0)  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #342 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #347 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #351 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #365 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, SysUnExpect)]  #366 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, UnExpect)]  #367 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, Expect)]  #368 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (_coconut.isinstance)(m, Msg)]  #369 (line in Coconut source)
    _coconut_where_show_sys_0 = (  #370 (line in Coconut source)
        "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input"))  #371 (line in Coconut source)


    # Parsers:


    return (  #352 (line in Coconut source)
        (("\n") + (  #363 (line in Coconut source)
        "\n".join(  #353 (line in Coconut source)
            _clean((  #354 (line in Coconut source)
                    _coconut_where_show_sys_0,  #356 (line in Coconut source)
                    _show_many("unexpected", _coconut_where_unexpect_0),  #357 (line in Coconut source)
                    _show_many("expecting", _coconut_where_expect_0),  #358 (line in Coconut source)
                    _show_many("", _coconut_where_other_0)))))) if  #359 (line in Coconut source)
        _coconut_where_ordered_0 else "unknown parse error")  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #347 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Error]], ...]]'  #378 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #378 (line in Coconut source)
    else:  #378 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #378 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Reply = _coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #378 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_State'), ("err", '_Err')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'err')  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        value: T.Any  #379 (line in Coconut source)
        index: int  #379 (line in Coconut source)
        state: _State  #379 (line in Coconut source)
        err: _Err  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, err,) = _coconut.data_field_getters(4)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'err'))  #379 (line in Coconut source)
class _Error(_coconut_union__Reply, _coconut.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        err: _Err  #380 (line in Coconut source)
        consumed: bool  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'consumed'))  #380 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    _Reply: _coconut.typing.TypeAlias = _Ok | _Error  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Error)  #378 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #378 (line in Coconut source)
    _Reply = _coconut_union__Reply  #378 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #410 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #416 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #419 (line in Coconut source)
if TYPE_CHECKING:  #383 (line in Coconut source)
    class _coconut_type_first_Parsec(_coconut.type_first['Parsec']): pass  # pyright: ignore[reportMissingTypeArgument]  #383 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #383 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs (or of any sequence of tokens: see token) with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #388 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    if TYPE_CHECKING:  #383 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #383 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #383 (line in Coconut source)
    else:  #383 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Map', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #383 (line in Coconut source)

    @staticmethod  #401 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #402 (line in Coconut source)
        return _Pure(x)  #402 (line in Coconut source)


    @staticmethod  #404 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #405 (line in Coconut source)
        return _coconut_tail_call_of(parserFail)(msg)  #405 (line in Coconut source)


    @staticmethod  #407 (line in Coconut source)
    def __empty__() -> Parsec:  #408 (line in Coconut source)
        return parserZero  #408 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #410 (line in Coconut source)
        return _Map(self, func)  #411 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #413 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #414 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #416 (line in Coconut source)
        return _Bind(self, func)  #417 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #419 (line in Coconut source)
        return _Alt(self, asParsec(other))  #420 (line in Coconut source)


    @_coconut_tco  #422 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #422 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #422 (line in Coconut source)


    @_coconut_tco  #424 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #424 (line in Coconut source)


    #: Parser a = Parsec String () a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #383 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parsec = _coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #383 (line in Coconut source)
if TYPE_CHECKING:  #389 (line in Coconut source)
    class _coconut_data_tuple__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_State, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
        pass  #389 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut_type_first_Parsec, _coconut_data_tuple__Prim[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
        __match_args__ = ('run',)  #389 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_State, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #389 (line in Coconut source)
            raise _coconut.NotImplementedError()  #389 (line in Coconut source)
        @_coconut.property  #389 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_State, int], _Reply]':  #389 (line in Coconut source)
            raise _coconut.NotImplementedError()  #389 (line in Coconut source)
else:  #389 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_State, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
        __slots__ = ()  #389 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #389 (line in Coconut source)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('run',)  #389 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        run: _coconut.typing.Callable[[_State, int], _Reply]  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #389 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #389 (line in Coconut source)
        __iter_getitem__ = None  #389 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #389 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        pass  #390 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Parsec, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __match_args__ = ('x',)  #390 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def x(self) -> 'T.Any':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #390 (line in Coconut source)
    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('x',)  #390 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        x: T.Any  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #390 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #390 (line in Coconut source)
        __iter_getitem__ = None  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #390 (line in Coconut source)
if TYPE_CHECKING:  #391 (line in Coconut source)
    class _coconut_data_tuple__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        pass  #391 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut_type_first_Parsec, _coconut_data_tuple__Lazy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __match_args__ = ('thunk',)  #391 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
        @_coconut.property  #391 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
        __slots__ = ()  #391 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #391 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('thunk',)  #391 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #391 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #391 (line in Coconut source)
        __iter_getitem__ = None  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #391 (line in Coconut source)
if TYPE_CHECKING:  #392 (line in Coconut source)
    class _coconut_data_tuple__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        pass  #392 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut_type_first_Parsec, _coconut_data_tuple__Bind[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __match_args__ = ('p', 'func')  #392 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def p(self) -> 'Parsec':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __slots__ = ()  #392 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('p', 'func')  #392 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        p: Parsec  #392 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #392 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #392 (line in Coconut source)
        __iter_getitem__ = None  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #392 (line in Coconut source)
if TYPE_CHECKING:  #393 (line in Coconut source)
    class _coconut_data_tuple__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        pass  #393 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut_type_first_Parsec, _coconut_data_tuple__Map[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #393 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
        __slots__ = ()  #393 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #393 (line in Coconut source)
    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #393 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        mapped: Parsec  #393 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #393 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #393 (line in Coconut source)
        __iter_getitem__ = None  #393 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #393 (line in Coconut source)
if TYPE_CHECKING:  #394 (line in Coconut source)
    class _coconut_data_tuple__Alt(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec'], 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        pass  #394 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut_type_first_Parsec, _coconut_data_tuple__Alt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __match_args__ = ('left', 'right')  #394 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
        @_coconut.property  #394 (line in Coconut source)
        def left(self) -> 'Parsec':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
        @_coconut.property  #394 (line in Coconut source)
        def right(self) -> 'Parsec':  #394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
        __slots__ = ()  #394 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #394 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('left', 'right')  #394 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        left: Parsec  #394 (line in Coconut source)
        right: Parsec  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #394 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #394 (line in Coconut source)
        __iter_getitem__ = None  #394 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #394 (line in Coconut source)
if TYPE_CHECKING:  #395 (line in Coconut source)
    class _coconut_data_tuple__Try(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        pass  #395 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut_type_first_Parsec, _coconut_data_tuple__Try[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __match_args__ = ('inner',)  #395 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def inner(self) -> 'Parsec':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __slots__ = ()  #395 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('inner',)  #395 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        inner: Parsec  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #395 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #395 (line in Coconut source)
        __iter_getitem__ = None  #395 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #395 (line in Coconut source)
if TYPE_CHECKING:  #396 (line in Coconut source)
    class _coconut_data_tuple__Label(_coconut.typing.Tuple['Parsec', 'T.Tuple[str, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        pass  #396 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut_type_first_Parsec, _coconut_data_tuple__Label[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __match_args__ = ('labelled', 'labels')  #396 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', labels: 'T.Tuple[str, ...]') -> '_Label[_coconut.typing.Any]':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
        @_coconut.property  #396 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
        @_coconut.property  #396 (line in Coconut source)
        def labels(self) -> 'T.Tuple[str, ...]':  #396 (line in Coconut source)
            raise _coconut.NotImplementedError()  #396 (line in Coconut source)
else:  #396 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
        __slots__ = ()  #396 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #396 (line in Coconut source)
    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #396 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        labelled: Parsec  #396 (line in Coconut source)
        labels: T.Tuple[str, ...]  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #396 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #396 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #396 (line in Coconut source)
        __iter_getitem__ = None  #396 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'labels'))  #396 (line in Coconut source)
if TYPE_CHECKING:  #397 (line in Coconut source)
    class _coconut_data_tuple__LookAhead(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        pass  #397 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut_type_first_Parsec, _coconut_data_tuple__LookAhead[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __match_args__ = ('ahead',)  #397 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
        @_coconut.property  #397 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
        __slots__ = ()  #397 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #397 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('ahead',)  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        ahead: Parsec  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #397 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #397 (line in Coconut source)
        __iter_getitem__ = None  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #397 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_tuple__Many(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        pass  #398 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut_type_first_Parsec, _coconut_data_tuple__Many[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __match_args__ = ('repeated',)  #398 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('repeated',)  #398 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        repeated: Parsec  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #398 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #398 (line in Coconut source)
        __iter_getitem__ = None  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #398 (line in Coconut source)

if TYPE_CHECKING:  #383 (line in Coconut source)
    _coconut_never_type_Parsec: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Prim[_coconut.typing.Any], _coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Lazy[_coconut.typing.Any], _coconut_data_tuple__Bind[_coconut.typing.Any], _coconut_data_tuple__Map[_coconut.typing.Any], _coconut_data_tuple__Alt[_coconut.typing.Any], _coconut_data_tuple__Try[_coconut.typing.Any], _coconut_data_tuple__Label[_coconut.typing.Any], _coconut_data_tuple__LookAhead[_coconut.typing.Any], _coconut_data_tuple__Many[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #383 (line in Coconut source)
    Parsec: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Parsec, _Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0]]  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Map, _Alt, _Try, _Label, _LookAhead, _Many)  #383 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #383 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #383 (line in Coconut source)

Parser = Parsec  #428 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #431 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec[T.Any] = _Prim(lambda st, idx: _Error(_unknown(idx, st), False))  #436 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #436 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #439 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #439 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #443 (line in Coconut source)
    # (for pyright, a union isn't a class)
    parsers = T.cast(T.Any, Parsec)  #445 (line in Coconut source)
    resolved = p if (isinstance)(p, parsers) else (asTypeOf)(p, parserZero)  #446 (line in Coconut source)
    if not (isinstance)(resolved, parsers):  #447 (line in Coconut source)
        raise TypeError(f"expected a Parsec, but got {resolved!r}")  #448 (line in Coconut source)
    return resolved  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #439 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #452 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #452 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #457 (line in Coconut source)
    return _Lazy(thunk)  #458 (line in Coconut source)


# The interpreter: _parse(node, idx, st, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _succeed and _fail
# pop the frames off again, each one turning its child's reply into its
# own. They call each other in tail position, so Coconut's TCO runs them as
# a loop, and the stack is a linked list of (frame, rest) pairs. The most
# common nodes and frames come first, since a match tries them in order.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #452 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #469 (line in Coconut source)
    __slots__ = ()  #469 (line in Coconut source)
    if TYPE_CHECKING:  #469 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_ManyK]], ...]]'  #469 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #469 (line in Coconut source)
    else:  #469 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #469 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #469 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #470 (line in Coconut source)
    __slots__ = ()  #470 (line in Coconut source)
    _coconut_is_data = True  #470 (line in Coconut source)
    __match_args__ = ('func', 'start')  #470 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #470 (line in Coconut source)
    def __eq__(self, other):  #470 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #470 (line in Coconut source)
    def __hash__(self):  #470 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #470 (line in Coconut source)
    if not TYPE_CHECKING:  #470 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #470 (line in Coconut source)
        start: int  #470 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #470 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #470 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #470 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #470 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #470 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #470 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #470 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'start'))  #470 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #471 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('func',)  #471 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #471 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        start: int  #472 (line in Coconut source)
        mid: int  #472 (line in Coconut source)
        err: _Err  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'mid', 'err'))  #472 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #473 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        right: Parsec  #473 (line in Coconut source)
        start: int  #473 (line in Coconut source)
        state: _State  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #473 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #473 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #474 (line in Coconut source)
    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ('start', 'err')  #474 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        start: int  #474 (line in Coconut source)
        err: _Err  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'err'))  #474 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #475 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ()  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        labels: T.Tuple[str, ...]  #476 (line in Coconut source)
        start: int  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labels', 'start'))  #476 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('start', 'state')  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #477 (line in Coconut source)
    if not TYPE_CHECKING:  #477 (line in Coconut source)
        start: int  #477 (line in Coconut source)
        state: _State  #477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #477 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #477 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #477 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("state", '_State')]), _coconut.union_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state')  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        repeated: Parsec  #478 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #478 (line in Coconut source)
        start: int  #478 (line in Coconut source)
        state: _State  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state,) = _coconut.data_field_getters(4)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state'))  #478 (line in Coconut source)


if TYPE_CHECKING:  #469 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #469 (line in Coconut source)
else:  #469 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _TryK, _LabelK, _LookAheadK, _ManyK)  #469 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #469 (line in Coconut source)
    _Frame = _coconut_union__Frame  #469 (line in Coconut source)

if TYPE_CHECKING:  #481 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #481 (line in Coconut source)



@_coconut_tco  #484 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _State, stack: _Stack) -> _Reply:  #484 (line in Coconut source)
    while True:  #484 (line in Coconut source)
        _coconut_case_match_to_0 = node  #485 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #486 (line in Coconut source)
        if TYPE_CHECKING:  #486 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #486 (line in Coconut source)
            _coconut_match_set_name_run = _coconut.unmatched  #486 (line in Coconut source)
            run = _coconut.unmatched  #486 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #486 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #486 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #486 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #486 (line in Coconut source)
                _coconut_case_match_check_0 = True  #486 (line in Coconut source)
        if _coconut_case_match_check_0:  #486 (line in Coconut source)
            run = _coconut_match_set_name_run  #486 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #486 (line in Coconut source)
            reply = run(st, idx)  #487 (line in Coconut source)
            if (_coconut.isinstance)(reply, _Ok):  #490 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #489 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Error, reply), stack)  #491 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #493 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #493 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #493 (line in Coconut source)
                p = _coconut.unmatched  #493 (line in Coconut source)
                func = _coconut.unmatched  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #493 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #493 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #493 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #493 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[1]  #493 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #493 (line in Coconut source)
            if _coconut_case_match_check_0:  #493 (line in Coconut source)
                p = _coconut_match_set_name_p  #493 (line in Coconut source)
                func = _coconut_match_set_name_func  #493 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #493 (line in Coconut source)
                try:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #494 (line in Coconut source)
                except _coconut.NameError:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = False  #494 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #494 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func, idx), stack),)  #494 (line in Coconut source)
                    continue  #494 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func, idx), stack))  #494 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #495 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut.unmatched  #495 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #495 (line in Coconut source)
                mapped = _coconut.unmatched  #495 (line in Coconut source)
                func = _coconut.unmatched  #495 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Map):  #495 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Map, '_Map', 2)  #495 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #495 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_2[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2[1]  #495 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_0:  #495 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #495 (line in Coconut source)
                func = _coconut_match_set_name_func  #495 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #495 (line in Coconut source)
                try:  #496 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #496 (line in Coconut source)
                except _coconut.NameError:  #496 (line in Coconut source)
                    _coconut_tre_check_0 = False  #496 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #496 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #496 (line in Coconut source)
                    continue  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #496 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #497 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #497 (line in Coconut source)
                x = _coconut.unmatched  #497 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #497 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #497 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #497 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #497 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_0:  #497 (line in Coconut source)
                x = _coconut_match_set_name_x  #497 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #497 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _unknown(idx, st)), stack)  #498 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #499 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #499 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #499 (line in Coconut source)
                left = _coconut.unmatched  #499 (line in Coconut source)
                right = _coconut.unmatched  #499 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #499 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #499 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #499 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #499 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #499 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #499 (line in Coconut source)
            if _coconut_case_match_check_0:  #499 (line in Coconut source)
                left = _coconut_match_set_name_left  #499 (line in Coconut source)
                right = _coconut_match_set_name_right  #499 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #499 (line in Coconut source)
                try:  #500 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #500 (line in Coconut source)
                except _coconut.NameError:  #500 (line in Coconut source)
                    _coconut_tre_check_0 = False  #500 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #500 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #500 (line in Coconut source)
                    continue  #500 (line in Coconut source)
                else:  #500 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #500 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #501 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut.unmatched  #501 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #501 (line in Coconut source)
                labelled = _coconut.unmatched  #501 (line in Coconut source)
                labels = _coconut.unmatched  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #501 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #501 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #501 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_5[0]  #501 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #501 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_0:  #501 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #501 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #501 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #501 (line in Coconut source)
                try:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #502 (line in Coconut source)
                except _coconut.NameError:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = False  #502 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #502 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(labels, idx), stack),)  #502 (line in Coconut source)
                    continue  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(labels, idx), stack))  #502 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #503 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #503 (line in Coconut source)
                repeated = _coconut.unmatched  #503 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #503 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #503 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #503 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_6[0]  #503 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #503 (line in Coconut source)
            if _coconut_case_match_check_0:  #503 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #503 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #503 (line in Coconut source)
                try:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #504 (line in Coconut source)
                except _coconut.NameError:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = False  #504 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #504 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st), stack),)  #504 (line in Coconut source)
                    continue  #504 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st), stack))  #504 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #505 (line in Coconut source)
            if TYPE_CHECKING:  #505 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #505 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut.unmatched  #505 (line in Coconut source)
                thunk = _coconut.unmatched  #505 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #505 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #505 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #505 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_7[0]  #505 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #505 (line in Coconut source)
            if _coconut_case_match_check_0:  #505 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #505 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #505 (line in Coconut source)
                try:  #506 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #506 (line in Coconut source)
                except _coconut.NameError:  #506 (line in Coconut source)
                    _coconut_tre_check_0 = False  #506 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #506 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #506 (line in Coconut source)
                    continue  #506 (line in Coconut source)
                else:  #506 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #506 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #507 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #507 (line in Coconut source)
                inner = _coconut.unmatched  #507 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #507 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #507 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #507 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #507 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #507 (line in Coconut source)
            if _coconut_case_match_check_0:  #507 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #507 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #507 (line in Coconut source)
                try:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #508 (line in Coconut source)
                except _coconut.NameError:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = False  #508 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #508 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(), stack),)  #508 (line in Coconut source)
                    continue  #508 (line in Coconut source)
                else:  #508 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(), stack))  #508 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #509 (line in Coconut source)
            if TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #509 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut.unmatched  #509 (line in Coconut source)
                ahead = _coconut.unmatched  #509 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #509 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #509 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #509 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_9[0]  #509 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #509 (line in Coconut source)
            if _coconut_case_match_check_0:  #509 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #509 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #509 (line in Coconut source)
                try:  #510 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #510 (line in Coconut source)
                except _coconut.NameError:  #510 (line in Coconut source)
                    _coconut_tre_check_0 = False  #510 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #510 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #510 (line in Coconut source)
                    continue  #510 (line in Coconut source)
                else:  #510 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #510 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #485 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Map) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #485 (line in Coconut source)
                    _coconut.match_already_handled()  #485 (line in Coconut source)
                else:  #485 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #485 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #485 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead))  #485 (line in Coconut source)
        return None  #484 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #484 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #513 (line in Coconut source)
    while True:  #513 (line in Coconut source)
        if not stack:  #514 (line in Coconut source)
            return ok  #515 (line in Coconut source)
        frame: _Frame = stack[0]  #516 (line in Coconut source)
        above = stack[1]  #517 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #518 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #519 (line in Coconut source)
        if TYPE_CHECKING:  #519 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #519 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #519 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #519 (line in Coconut source)
            func = _coconut.unmatched  #519 (line in Coconut source)
            start = _coconut.unmatched  #519 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #519 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 2)  #519 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #519 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #519 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10[1]  #519 (line in Coconut source)
                _coconut_case_match_check_1 = True  #519 (line in Coconut source)
        if _coconut_case_match_check_1:  #519 (line in Coconut source)
            func = _coconut_match_set_name_func  #519 (line in Coconut source)
            start = _coconut_match_set_name_start  #519 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #519 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #520 (line in Coconut source)
                asParsec(func(ok.value)),  #521 (line in Coconut source)
                ok.index,  #522 (line in Coconut source)
                ok.state,  #523 (line in Coconut source)
                (_ThenK(start, ok.index, ok.err), above))  #524 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #526 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #526 (line in Coconut source)
                func = _coconut.unmatched  #526 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _MapK):  #526 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _MapK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _MapK, '_MapK', 1)  #526 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #526 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11[0]  #526 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #526 (line in Coconut source)
            if _coconut_case_match_check_1:  #526 (line in Coconut source)
                func = _coconut_match_set_name_func  #526 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #526 (line in Coconut source)
                try:  #527 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #527 (line in Coconut source)
                except _coconut.NameError:  #527 (line in Coconut source)
                    _coconut_tre_check_0 = False  #527 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #527 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.err), above,)  #527 (line in Coconut source)
                    continue  #527 (line in Coconut source)
                else:  #527 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.err), above)  #527 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #528 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut.unmatched  #528 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut.unmatched  #528 (line in Coconut source)
                mid = _coconut.unmatched  #528 (line in Coconut source)
                first_err = _coconut.unmatched  #528 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #528 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 3)  #528 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #528 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_12[1]  #528 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_match_temp_12[2]  #528 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #528 (line in Coconut source)
            if _coconut_case_match_check_1:  #528 (line in Coconut source)
                mid = _coconut_match_set_name_mid  #528 (line in Coconut source)
                first_err = _coconut_match_set_name_first_err  #528 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #528 (line in Coconut source)
                # an empty ok after p keeps p's error (for its "expecting"s)
                try:  #530 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #530 (line in Coconut source)
                except _coconut.NameError:  #530 (line in Coconut source)
                    _coconut_tre_check_0 = False  #530 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #530 (line in Coconut source)
                    (ok, stack,) = (  #530 (line in Coconut source)
                        _Ok(  #531 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #532 (line in Coconut source)
                        ) if ok.index == mid else ok,  #533 (line in Coconut source)
                        above,)  #534 (line in Coconut source)
                    continue  #530 (line in Coconut source)
                else:  #530 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #530 (line in Coconut source)
                        _Ok(  #531 (line in Coconut source)
                            ok.value, ok.index, ok.state, _merge(first_err, ok.err)  #532 (line in Coconut source)
                        ) if ok.index == mid else ok,  #533 (line in Coconut source)
                        above)  #534 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #536 (line in Coconut source)
            if TYPE_CHECKING:  #536 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #536 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #536 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 3)  #536 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #536 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #536 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #536 (line in Coconut source)
                try:  #537 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #537 (line in Coconut source)
                except _coconut.NameError:  #537 (line in Coconut source)
                    _coconut_tre_check_0 = False  #537 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #537 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #537 (line in Coconut source)
                    continue  #537 (line in Coconut source)
                else:  #537 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #537 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #538 (line in Coconut source)
            if TYPE_CHECKING:  #538 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #538 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #538 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut.unmatched  #538 (line in Coconut source)
                start = _coconut.unmatched  #538 (line in Coconut source)
                left_err = _coconut.unmatched  #538 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #538 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 2)  #538 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #538 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_14[0]  #538 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_match_temp_14[1]  #538 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #538 (line in Coconut source)
            if _coconut_case_match_check_1:  #538 (line in Coconut source)
                start = _coconut_match_set_name_start  #538 (line in Coconut source)
                left_err = _coconut_match_set_name_left_err  #538 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #538 (line in Coconut source)
                try:  #539 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #539 (line in Coconut source)
                except _coconut.NameError:  #539 (line in Coconut source)
                    _coconut_tre_check_0 = False  #539 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #539 (line in Coconut source)
                    (ok, stack,) = (  #539 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #540 (line in Coconut source)
                        above,)  #541 (line in Coconut source)
                    continue  #539 (line in Coconut source)
                else:  #539 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #539 (line in Coconut source)
                        ok._replace(err=_merge(left_err, ok.err)) if ok.index == start else ok,  #540 (line in Coconut source)
                        above)  #541 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #543 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #543 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #543 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #543 (line in Coconut source)
                repeated = _coconut.unmatched  #543 (line in Coconut source)
                items = _coconut.unmatched  #543 (line in Coconut source)
                start = _coconut.unmatched  #543 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #543 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 4)  #543 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #543 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_15[0]  #543 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_15[1]  #543 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_15[2]  #543 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #543 (line in Coconut source)
            if _coconut_case_match_check_1:  #543 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #543 (line in Coconut source)
                items = _coconut_match_set_name_items  #543 (line in Coconut source)
                start = _coconut_match_set_name_start  #543 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #543 (line in Coconut source)
                if ok.index == start:  #544 (line in Coconut source)
                    raise ValueError(  #545 (line in Coconut source)
                        "Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #546 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #548 (line in Coconut source)
                    repeated,  #549 (line in Coconut source)
                    ok.index,  #550 (line in Coconut source)
                    ok.state,  #551 (line in Coconut source)
                    (_ManyK(repeated, (ok.value, items), ok.index, ok.state), above))  #552 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #554 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #554 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #554 (line in Coconut source)
                labels = _coconut.unmatched  #554 (line in Coconut source)
                start = _coconut.unmatched  #554 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #554 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 2)  #554 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #554 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_16[0]  #554 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_16[1]  #554 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #554 (line in Coconut source)
            if _coconut_case_match_check_1:  #554 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #554 (line in Coconut source)
                start = _coconut_match_set_name_start  #554 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #554 (line in Coconut source)
                try:  #555 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #555 (line in Coconut source)
                except _coconut.NameError:  #555 (line in Coconut source)
                    _coconut_tre_check_0 = False  #555 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #555 (line in Coconut source)
                    (ok, stack,) = (  #555 (line in Coconut source)
                        ok._replace(  #556 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #557 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #558 (line in Coconut source)
                        above,)  #559 (line in Coconut source)
                    continue  #555 (line in Coconut source)
                else:  #555 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #555 (line in Coconut source)
                        ok._replace(  #556 (line in Coconut source)
                            err=_set_expect(ok.err, labels)  #557 (line in Coconut source)
                        ) if ok.index == start and ok.err.messages else ok,  #558 (line in Coconut source)
                        above)  #559 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #561 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TryK):  #561 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TryK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _TryK, '_TryK', 0)  #561 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #561 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #561 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #561 (line in Coconut source)
                try:  #562 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #562 (line in Coconut source)
                except _coconut.NameError:  #562 (line in Coconut source)
                    _coconut_tre_check_0 = False  #562 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #562 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #562 (line in Coconut source)
                    continue  #562 (line in Coconut source)
                else:  #562 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #562 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #563 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #563 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #563 (line in Coconut source)
                start = _coconut.unmatched  #563 (line in Coconut source)
                st = _coconut.unmatched  #563 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #563 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #563 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #563 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18[0]  #563 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_18[1]  #563 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #563 (line in Coconut source)
            if _coconut_case_match_check_1:  #563 (line in Coconut source)
                start = _coconut_match_set_name_start  #563 (line in Coconut source)
                st = _coconut_match_set_name_st  #563 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #563 (line in Coconut source)
                try:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #564 (line in Coconut source)
                except _coconut.NameError:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = False  #564 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #564 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _unknown(start, st)), above,)  #564 (line in Coconut source)
                    continue  #564 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _unknown(start, st)), above)  #564 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #518 (line in Coconut source)
            if TYPE_CHECKING:  #518 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #518 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _BindK) or _coconut.isinstance(_coconut_case_match_to_1, _MapK) or _coconut.isinstance(_coconut_case_match_to_1, _ThenK) or _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_1, _ManyK) or _coconut.isinstance(_coconut_case_match_to_1, _LabelK) or _coconut.isinstance(_coconut_case_match_to_1, _TryK) or _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #518 (line in Coconut source)
                    _coconut.match_already_handled()  #518 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #518 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #518 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _LabelK, _TryK, _LookAheadK))  #518 (line in Coconut source)
        return None  #513 (line in Coconut source)
_coconut_recursive_func_1 = _succeed  #513 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #513 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _fail(error: _Error, stack: _Stack) -> _Reply:  #567 (line in Coconut source)
    while True:  #567 (line in Coconut source)
        if not stack:  #568 (line in Coconut source)
            return error  #569 (line in Coconut source)
        frame: _Frame = stack[0]  #570 (line in Coconut source)
        above = stack[1]  #571 (line in Coconut source)
        if error.consumed:  #572 (line in Coconut source)
            # only try_ catches an error after input was consumed
            try:  #574 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #574 (line in Coconut source)
            except _coconut.NameError:  #574 (line in Coconut source)
                _coconut_tre_check_0 = False  #574 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #574 (line in Coconut source)
                (error, stack,) = (  #574 (line in Coconut source)
                    _Error(error.err, False) if (_coconut.isinstance)(frame, _TryK) else error, above,)  #575 (line in Coconut source)
                continue  #574 (line in Coconut source)
            else:  #574 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(  #574 (line in Coconut source)
                    _Error(error.err, False) if (_coconut.isinstance)(frame, _TryK) else error, above)  #575 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #577 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #578 (line in Coconut source)
        if TYPE_CHECKING:  #578 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #578 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #578 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut.unmatched  #578 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut.unmatched  #578 (line in Coconut source)
            start = _coconut.unmatched  #578 (line in Coconut source)
            mid = _coconut.unmatched  #578 (line in Coconut source)
            then_err = _coconut.unmatched  #578 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _ThenK):  #578 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ThenK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _ThenK, '_ThenK', 3)  #578 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #578 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #578 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_match_temp_19[1]  #578 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_match_temp_19[2]  #578 (line in Coconut source)
                _coconut_case_match_check_2 = True  #578 (line in Coconut source)
        if _coconut_case_match_check_2:  #578 (line in Coconut source)
            start = _coconut_match_set_name_start  #578 (line in Coconut source)
            mid = _coconut_match_set_name_mid  #578 (line in Coconut source)
            then_err = _coconut_match_set_name_then_err  #578 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #578 (line in Coconut source)
            try:  #579 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #579 (line in Coconut source)
            except _coconut.NameError:  #579 (line in Coconut source)
                _coconut_tre_check_0 = False  #579 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #579 (line in Coconut source)
                (error, stack,) = (_Error(_merge(then_err, error.err), mid > start), above,)  #579 (line in Coconut source)
                continue  #579 (line in Coconut source)
            else:  #579 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_Error(_merge(then_err, error.err), mid > start), above)  #579 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #580 (line in Coconut source)
            if TYPE_CHECKING:  #580 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #580 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #580 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #580 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #580 (line in Coconut source)
                right = _coconut.unmatched  #580 (line in Coconut source)
                start = _coconut.unmatched  #580 (line in Coconut source)
                st = _coconut.unmatched  #580 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #580 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 3)  #580 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #580 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[0]  #580 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_20[1]  #580 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_20[2]  #580 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #580 (line in Coconut source)
            if _coconut_case_match_check_2:  #580 (line in Coconut source)
                right = _coconut_match_set_name_right  #580 (line in Coconut source)
                start = _coconut_match_set_name_start  #580 (line in Coconut source)
                st = _coconut_match_set_name_st  #580 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #580 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(start, error.err), above))  #581 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #582 (line in Coconut source)
            if TYPE_CHECKING:  #582 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #582 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut.unmatched  #582 (line in Coconut source)
                else_err = _coconut.unmatched  #582 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _OrElseK):  #582 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _OrElseK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _OrElseK, '_OrElseK', 2)  #582 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #582 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_match_temp_21[1]  #582 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #582 (line in Coconut source)
            if _coconut_case_match_check_2:  #582 (line in Coconut source)
                else_err = _coconut_match_set_name_else_err  #582 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #582 (line in Coconut source)
                try:  #583 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #583 (line in Coconut source)
                except _coconut.NameError:  #583 (line in Coconut source)
                    _coconut_tre_check_0 = False  #583 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #583 (line in Coconut source)
                    (error, stack,) = (_Error(_merge(else_err, error.err), False), above,)  #583 (line in Coconut source)
                    continue  #583 (line in Coconut source)
                else:  #583 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_merge(else_err, error.err), False), above)  #583 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #584 (line in Coconut source)
            if TYPE_CHECKING:  #584 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #584 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #584 (line in Coconut source)
                labels = _coconut.unmatched  #584 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LabelK):  #584 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LabelK and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _LabelK, '_LabelK', 2)  #584 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #584 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_22[0]  #584 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #584 (line in Coconut source)
            if _coconut_case_match_check_2:  #584 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #584 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #584 (line in Coconut source)
                try:  #585 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #585 (line in Coconut source)
                except _coconut.NameError:  #585 (line in Coconut source)
                    _coconut_tre_check_0 = False  #585 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #585 (line in Coconut source)
                    (error, stack,) = (_Error(_set_expect(error.err, labels), False), above,)  #585 (line in Coconut source)
                    continue  #585 (line in Coconut source)
                else:  #585 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Error(_set_expect(error.err, labels), False), above)  #585 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #586 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #586 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #586 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #586 (line in Coconut source)
                items = _coconut.unmatched  #586 (line in Coconut source)
                start = _coconut.unmatched  #586 (line in Coconut source)
                st = _coconut.unmatched  #586 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _ManyK):  #586 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _ManyK and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _ManyK, '_ManyK', 4)  #586 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #586 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_23[1]  #586 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_23[2]  #586 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_23[3]  #586 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #586 (line in Coconut source)
            if _coconut_case_match_check_2:  #586 (line in Coconut source)
                items = _coconut_match_set_name_items  #586 (line in Coconut source)
                start = _coconut_match_set_name_start  #586 (line in Coconut source)
                st = _coconut_match_set_name_st  #586 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #586 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(_unroll(items), start, st, error.err), above)  #587 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #588 (line in Coconut source)
            try:  #589 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #589 (line in Coconut source)
            except _coconut.NameError:  #589 (line in Coconut source)
                _coconut_tre_check_0 = False  #589 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #589 (line in Coconut source)
                (error, stack,) = (error, above,)  #589 (line in Coconut source)
                continue  #589 (line in Coconut source)
            else:  #589 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(error, above)  #589 (line in Coconut source)

        return None  #567 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #567 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #567 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #592 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #593 (line in Coconut source)
    return ((list)(  #594 (line in Coconut source)
        (reversed)(  #599 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #597 (line in Coconut source)
        (takewhile)(bool,  #596 (line in Coconut source)
        iterate(_coconut.operator.itemgetter((1)), items))])))  #595 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #592 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #607 (line in Coconut source)

@_coconut_tco  #617 (line in Coconut source)
def runParser(  #607 (line in Coconut source)
    p: Parsec[_coconut_typevar_A_3],  #608 (line in Coconut source)
    state: T.Any,  #609 (line in Coconut source)
    name: str,  #610 (line in Coconut source)
    inp: T.Any  #611 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_3]:  #612 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    -- inp is a str, bytes (each one a character, as in Data.ByteString.Char8),
    --  or a sequence of whatever tokens p accepts
    """  #617 (line in Coconut source)
    source = inp.decode("latin-1") if (_coconut.isinstance)(inp, bytes) else inp  #618 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), 0, _State(source, 0, initialPos(name), 0, state), ())  #619 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #620 (line in Coconut source)
    if TYPE_CHECKING:  #620 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #620 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #620 (line in Coconut source)
        x = _coconut.unmatched  #620 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #620 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ok and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ok, '_Ok', 4)  #620 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #620 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #620 (line in Coconut source)
            _coconut_case_match_check_3 = True  #620 (line in Coconut source)
    if _coconut_case_match_check_3:  #620 (line in Coconut source)
        x = _coconut_match_set_name_x  #620 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #620 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #621 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #622 (line in Coconut source)
        if TYPE_CHECKING:  #622 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #622 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #622 (line in Coconut source)
            err = _coconut.unmatched  #622 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Error):  #622 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Error and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Error, '_Error', 2)  #622 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #622 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_25[0]  #622 (line in Coconut source)
                _coconut_case_match_check_3 = True  #622 (line in Coconut source)
        if _coconut_case_match_check_3:  #622 (line in Coconut source)
            err = _coconut_match_set_name_err  #622 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #622 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ParseError(_position(err.state, err.index), err.messages))  #623 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #619 (line in Coconut source)
        if TYPE_CHECKING:  #619 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #619 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok) or _coconut.isinstance(_coconut_case_match_to_3, _Error):  #619 (line in Coconut source)
                _coconut.match_already_handled()  #619 (line in Coconut source)
            else:  #619 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #619 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #619 (line in Coconut source)

    raise TypeError("not a reply")  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #607 (line in Coconut source)


runP = runParser  #627 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #630 (line in Coconut source)

@_coconut_tco  #633 (line in Coconut source)
def parse(p: Parsec[_coconut_typevar_A_4], name: str, inp: T.Any) -> Either[ParseError, _coconut_typevar_A_4]:  #630 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(p, (), name, inp)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #630 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: str) -> IO[Unit]:  #637 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #641 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #642 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #643 (line in Coconut source)
    if TYPE_CHECKING:  #643 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #643 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #643 (line in Coconut source)
        x = _coconut.unmatched  #643 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #643 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #643 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #643 (line in Coconut source)
            _coconut_case_match_check_4 = True  #643 (line in Coconut source)
    if _coconut_case_match_check_4:  #643 (line in Coconut source)
        x = _coconut_match_set_name_x  #643 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #643 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #644 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #645 (line in Coconut source)
        if TYPE_CHECKING:  #645 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #645 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #645 (line in Coconut source)
            err = _coconut.unmatched  #645 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #645 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #645 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #645 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #645 (line in Coconut source)
                _coconut_case_match_check_4 = True  #645 (line in Coconut source)
        if _coconut_case_match_check_4:  #645 (line in Coconut source)
            err = _coconut_match_set_name_err  #645 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #645 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)("parse error at " + str(err))  #646 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #642 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #642 (line in Coconut source)
                _coconut.match_already_handled()  #642 (line in Coconut source)
            else:  #642 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #642 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #642 (line in Coconut source)

    raise TypeError("not an Either")  #647 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #637 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def _show_token(c: T.Any) -> str:  #653 (line in Coconut source)
    # how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call_of(show)(c)  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #653 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def _show_char(c: T.Any) -> str:  #658 (line in Coconut source)
    # how Haskell shows a Char
    if (_coconut.isinstance)(c, str) and len(c) == 1:  #660 (line in Coconut source)
        return "'" + show(c)[1:-1] + "'"  #660 (line in Coconut source)
    return _coconut_tail_call_of(show)(c)  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #658 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #663 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #666 (line in Coconut source)
    return _Prim(_coconut_partial(_satisfy, pred))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #663 (line in Coconut source)


def _satisfy(pred: _coconut.typing.Callable[[str], bool], st: _State, idx: int) -> _Reply:  #670 (line in Coconut source)
    _coconut_where_at_0 = idx - st.base  #682 (line in Coconut source)


    return (_Ok(st.inp[_coconut_where_at_0], idx + 1, st, _unknown(idx + 1, st))  #671 (line in Coconut source)
        if _coconut_where_at_0 < len(st.inp) and pred(st.inp[_coconut_where_at_0])  #672 (line in Coconut source)
        else _Error(  #673 (line in Coconut source)
            _Err(  #674 (line in Coconut source)
                idx,  #675 (line in Coconut source)
                (SysUnExpect(_show_token(st.inp[_coconut_where_at_0]) if _coconut_where_at_0 < len(st.inp) else ""),),  #676 (line in Coconut source)
                st), False))  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #670 (line in Coconut source)


def string(s: str) -> Parsec[str]:  #685 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #690 (line in Coconut source)
    return _Prim(_coconut_partial(_string, s))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #685 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def _string(s: str, st: _State, idx: int) -> _Reply:  #694 (line in Coconut source)
    if st.inp.startswith(s, idx - st.base):  #695 (line in Coconut source)
        return _Ok(s, idx + len(s), st, _unknown(idx + len(s), st))  #695 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #695 (line in Coconut source)
        _show_token, const, s, st, idx)  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #694 (line in Coconut source)


def _tokens(  #700 (line in Coconut source)
    show_tokens: _coconut.typing.Callable[[T.Any], str],  #701 (line in Coconut source)
    next_pos: T.Any,  #702 (line in Coconut source)
    toks: T.Any,  #703 (line in Coconut source)
    st: _State,  #704 (line in Coconut source)
    idx: int  #705 (line in Coconut source)
    ) -> _Reply:  #706 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #727 (line in Coconut source)
    _coconut_where_ahead_0 = st.inp[idx - st.base:_coconut_where_end_0 - st.base]  #728 (line in Coconut source)
    _coconut_where_matched_0 = next(  #729 (line in Coconut source)
        (i for i, (a, b) in enumerate(zip(toks, _coconut_where_ahead_0)) if a != b), len(_coconut_where_ahead_0))  #730 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_ahead_0[_coconut_where_matched_0:_coconut_where_matched_0 + 1]  #732 (line in Coconut source)


    return (  #707 (line in Coconut source)
        _Ok(  #708 (line in Coconut source)
            toks,  #709 (line in Coconut source)
            _coconut_where_end_0,  #710 (line in Coconut source)
            st._replace(pos=next_pos(_position(st, idx), toks), start=_coconut_where_end_0),  #711 (line in Coconut source)
            _unknown(_coconut_where_end_0, st)) if  #712 (line in Coconut source)
        _coconut_where_matched_0 == len(toks)  #714 (line in Coconut source)
        else _Error(  #715 (line in Coconut source)
            _Err(  #716 (line in Coconut source)
                idx, (  #717 (line in Coconut source)
                    SysUnExpect(show_tokens(_coconut_where_found_0) if _coconut_where_found_0 else ""),  #719 (line in Coconut source)
                    Expect(show_tokens(toks))),  #720 (line in Coconut source)
                st), _coconut_where_matched_0 > 0))  #722 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #700 (line in Coconut source)


def tokens(  #735 (line in Coconut source)
    showTokens: _coconut.typing.Callable[[T.Any], str],  #736 (line in Coconut source)
    nextposs: _coconut.typing.Callable[[SourcePos, T.Any], SourcePos],  #737 (line in Coconut source)
    toks: T.Any  #738 (line in Coconut source)
    ) -> Parsec[T.Any]:  #739 (line in Coconut source)
    """
    tokens :: Eq t => ([t] -> String) -> (SourcePos -> [t] -> SourcePos) -> [t] -> Parsec [t] u [t]
    -- parses exactly toks; nextposs gives the position after them
    """  #743 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, showTokens, nextposs, toks))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #735 (line in Coconut source)


def _token(  #747 (line in Coconut source)
    show_tok: _coconut.typing.Callable[[T.Any], str],  #748 (line in Coconut source)
    next_pos: T.Any,  #749 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #750 (line in Coconut source)
    st: _State,  #751 (line in Coconut source)
    idx: int  #752 (line in Coconut source)
    ) -> _Reply:  #753 (line in Coconut source)
    at = idx - st.base  #754 (line in Coconut source)
    if at >= len(st.inp):  #755 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(""),), st), False)  #756 (line in Coconut source)
    _coconut_case_match_to_5 = test(st.inp[at])  #757 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #758 (line in Coconut source)
    if TYPE_CHECKING:  #758 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #758 (line in Coconut source)
        x = _coconut.unmatched  #758 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #758 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #758 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #758 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #758 (line in Coconut source)
            _coconut_case_match_check_5 = True  #758 (line in Coconut source)
    if _coconut_case_match_check_5:  #758 (line in Coconut source)
        x = _coconut_match_set_name_x  #758 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #758 (line in Coconut source)
        new_state = st._replace(  #759 (line in Coconut source)
            pos=next_pos(_position(st, idx), st.inp, at), start=idx + 1)  #760 (line in Coconut source)
        return _Ok(x, idx + 1, new_state, _unknown(idx + 1, new_state))  #762 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #763 (line in Coconut source)
        return _Error(_Err(idx, (SysUnExpect(show_tok(st.inp[at])),), st), False)  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #747 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #767 (line in Coconut source)

def token(  #767 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #768 (line in Coconut source)
    tokPos: _coconut.typing.Callable[[T.Any], SourcePos],  #769 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_5]]  #770 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_5]:  #771 (line in Coconut source)
    """
    token :: (t -> String) -> (t -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- accepts one token, if test returns a Just for it. A parser made from
    --  this can run on a list of whatever tokens a lexer makes:
    --
    --      number = token(t => show(t.value), .pos, t => Just(t.value) if t.kind == "number" else nothing)
    --      parse(many(number), "", list_of_tokens)
    """  #779 (line in Coconut source)
    return _Prim(  #780 (line in Coconut source)
        _coconut_lambda_partial(_token, showTok, lambda _, toks, i: tokPos(toks[min(i + 1, len(toks) - 1)]), test))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #767 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #785 (line in Coconut source)

def tokenPrim(  #785 (line in Coconut source)
    showTok: _coconut.typing.Callable[[T.Any], str],  #786 (line in Coconut source)
    nextPos: _coconut.typing.Callable[[SourcePos, T.Any, T.Any], SourcePos],  #787 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_6]]  #788 (line in Coconut source)
    ) -> Parsec[_coconut_typevar_A_6]:  #789 (line in Coconut source)
    """
    tokenPrim :: (t -> String) -> (SourcePos -> t -> [t] -> SourcePos) -> (t -> Maybe a) -> Parsec [t] u a
    -- like token, but nextPos computes the next token's position from this
    --  one's position, this token, and the ones after it
    """  #794 (line in Coconut source)
    return _Prim(_coconut_lambda_partial(_token, showTok, lambda pos, toks, i: nextPos(pos, toks[i], toks[i + 1:]), test))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenPrim)  #785 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def string_(s: str) -> Parsec:  #798 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #802 (line in Coconut source)
    return _coconut_tail_call_of(try_)(string(s))  #803 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #798 (line in Coconut source)


eof: Parsec[Unit] = _Prim(lambda st, idx: (  #808 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #809 (line in Coconut source)
    if idx - st.base >= len(st.inp)  #810 (line in Coconut source)
    else _Error(  #811 (line in Coconut source)
        _Err(  #812 (line in Coconut source)
            idx,  #813 (line in Coconut source)
            (UnExpect(_show_char(st.inp[idx - st.base])), Expect("end of input")),  #814 (line in Coconut source)
            st), False)))  #815 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #808 (line in Coconut source)


def unexpected(msg: str) -> Parsec[T.Any]:  #822 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #826 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (UnExpect(msg),), st), False))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #822 (line in Coconut source)


def parserFail(msg: str) -> Parsec[T.Any]:  #830 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #834 (line in Coconut source)
    return _Prim(lambda st, idx: _Error(_Err(idx, (Msg(msg),), st), False))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #830 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #838 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #838 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #842 (line in Coconut source)
    return _Try(asParsec(p))  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #838 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #846 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #846 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #851 (line in Coconut source)
    return _LookAhead(asParsec(p))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #846 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #855 (line in Coconut source)

@_coconut_tco  #860 (line in Coconut source)
def label(p: Parsec[_coconut_typevar_A_9], msg: str) -> Parsec[_coconut_typevar_A_9]:  #855 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(labels)(p, (msg,))  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #855 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #864 (line in Coconut source)

def labels(p: Parsec[_coconut_typevar_A_10], msgs: _coconut.typing.Iterable[str]) -> Parsec[_coconut_typevar_A_10]:  #864 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #867 (line in Coconut source)
    return _Label(asParsec(p), tuple(msgs))  #868 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #864 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], msg: str) -> Parsec[T.Any]:  #874 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #877 (line in Coconut source)
    return _coconut_tail_call_of(label)(p, msg)  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #874 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #881 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_11]) -> Parsec[T.List[_coconut_typevar_A_11]]:  #881 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #885 (line in Coconut source)
    return _Many(asParsec(p))  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #881 (line in Coconut source)


@_coconut_tco  #889 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #889 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #892 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(const(()))  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #889 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #896 (line in Coconut source)

@_coconut_tco  #900 (line in Coconut source)
def manyAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_12, T.List[_coconut_typevar_A_12]], T.List[_coconut_typevar_A_12]], p: Parsec[_coconut_typevar_A_12]) -> Parsec[T.List[_coconut_typevar_A_12]]:  #896 (line in Coconut source)
    """
    manyAccum :: (a -> [a] -> [a]) -> Parsec s u a -> Parsec s u [a]
    -- many, but func adds each result to a list, which starts out empty
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), xs, T.cast(T.List[_coconut_typevar_A_12], [])))  #901 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyAccum)  #896 (line in Coconut source)


getPosition: Parsec[SourcePos] = _Prim(  #907 (line in Coconut source)
    lambda st, idx: _Ok(_position(st, idx), idx, st, _unknown(idx, st)))  #908 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #907 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec[str] = _Prim(  #913 (line in Coconut source)
    lambda st, idx: _Ok(st.inp[idx - st.base:], idx, st, _unknown(idx, st)))  #914 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #913 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec[T.Any] = _Prim(lambda st, idx: _Ok(st.user, idx, st, _unknown(idx, st)))  #918 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #918 (line in Coconut source)


def _set(func: _coconut.typing.Callable[[_State, int], _State]) -> Parsec[Unit]:  #921 (line in Coconut source)
    """A parser that only changes the state."""  #922 (line in Coconut source)
    return _Prim(  #923 (line in Coconut source)
        lambda st, idx:  #924 (line in Coconut source)
            ((lambda new_state: _Ok((), idx, new_state, _unknown(idx, new_state))))(  #925 (line in Coconut source)
        func(st, idx)))  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #921 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def setPosition(pos: SourcePos) -> Parsec[Unit]:  #930 (line in Coconut source)
    """
    setPosition :: SourcePos -> Parsec s u ()
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(pos=pos, start=idx))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPosition)  #930 (line in Coconut source)


@_coconut_tco  #937 (line in Coconut source)
def setInput(inp: T.Any) -> Parsec[Unit]:  #937 (line in Coconut source)
    """
    setInput :: s -> Parsec s u ()
    -- goes on with inp in place of the rest of the input
    """  #941 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: _State(inp, idx, _position(st, idx), idx, st.user))  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #937 (line in Coconut source)


class State(_coconut.NamedTuple("State", [("stateInput", 'T.Any'), ("statePos", 'SourcePos'), ("stateUser", 'T.Any')])):  #945 (line in Coconut source)
    """
    data State s u = State {stateInput :: s, statePos :: SourcePos, stateUser :: u}
    -- the rest of the input, its position, and the user state
    """  #949 (line in Coconut source)


    #: getParserState :: Parsec s u (State s u)
    __slots__ = ()  #945 (line in Coconut source)
    _coconut_is_data = True  #945 (line in Coconut source)
    __match_args__ = ('stateInput', 'statePos', 'stateUser')  #945 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #945 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #945 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #945 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #945 (line in Coconut source)
    def __eq__(self, other):  #945 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #945 (line in Coconut source)
    def __hash__(self):  #945 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #945 (line in Coconut source)
    if not TYPE_CHECKING:  #945 (line in Coconut source)
        stateInput: T.Any  #945 (line in Coconut source)
        statePos: SourcePos  #945 (line in Coconut source)
        stateUser: T.Any  #945 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #945 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #945 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #945 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #945 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #945 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stateInput, statePos, stateUser,) = _coconut.data_field_getters(3)  #945 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #945 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stateInput', 'statePos', 'stateUser'))  #945 (line in Coconut source)

getParserState: Parsec[State] = _Prim(  #953 (line in Coconut source)
    lambda st, idx: _Ok(  #954 (line in Coconut source)
        State(st.inp[idx - st.base:], _position(st, idx), st.user),  #955 (line in Coconut source)
        idx,  #956 (line in Coconut source)
        st,  #957 (line in Coconut source)
        _unknown(idx, st)))  #958 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #953 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def setParserState(state: State) -> Parsec[State]:  #963 (line in Coconut source)
    """
    setParserState :: State s u -> Parsec s u (State s u)
    -- replaces the whole state, and returns the new one
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(_set(  #968 (line in Coconut source)
        lambda _, idx: _State(state.stateInput, idx, state.statePos, idx, state.stateUser)  #969 (line in Coconut source)
        ).__fmap__)(const(state))  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #963 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[State]:  #973 (line in Coconut source)
    """
    updateParserState :: (State s u -> State s u) -> Parsec s u (State s u)
    """  #976 (line in Coconut source)
    return _coconut_tail_call_of(getParserState.__bind__)(_coconut_base_compose(func, (setParserState, 0, False)))  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #973 (line in Coconut source)


@_coconut_tco  #980 (line in Coconut source)
def putState(state: T.Any) -> Parsec[Unit]:  #980 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #983 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=state))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #980 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #987 (line in Coconut source)

@_coconut_tco  #990 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_U_0], _coconut_typevar_U_0]) -> Parsec[Unit]:  #987 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #990 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, _: st._replace(user=func(st.user)))  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #987 (line in Coconut source)


setState = putState  #994 (line in Coconut source)
updateState = modifyState  #995 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #1001 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #1001 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #1001 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #1005 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #1005 (line in Coconut source)


@_coconut_tco  #1009 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #1009 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #1009 (line in Coconut source)


@_coconut_tco  #1013 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec[T.List[T.Any]]:  #1013 (line in Coconut source)
    # x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _map(lambda xs: [x,] + xs, rest))  #1015 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #1013 (line in Coconut source)


@_coconut_tco  #1021 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #1021 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #1024 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #1025 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #1021 (line in Coconut source)


@_coconut_tco  #1028 (line in Coconut source)
def oneOf(cs: str) -> Parsec[str]:  #1028 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #1031 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #1028 (line in Coconut source)


@_coconut_tco  #1035 (line in Coconut source)
def noneOf(cs: str) -> Parsec[str]:  #1035 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #1038 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #1039 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #1035 (line in Coconut source)


anyChar: Parsec[str] = satisfy(const(True))  #1043 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1043 (line in Coconut source)
anyToken = anyChar  #1044 (line in Coconut source)

space: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #1046 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1046 (line in Coconut source)
spaces: Parsec[Unit] = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #1047 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1047 (line in Coconut source)
newline: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #1048 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1048 (line in Coconut source)
crlf: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #1049 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1049 (line in Coconut source)
endOfLine: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #1050 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1050 (line in Coconut source)
tab: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #1051 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1051 (line in Coconut source)
upper: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #1052 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1052 (line in Coconut source)
lower: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #1053 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1053 (line in Coconut source)
alphaNum: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #1054 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1054 (line in Coconut source)
letter: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #1055 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1055 (line in Coconut source)
digit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #1056 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1056 (line in Coconut source)
hexDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #1057 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1057 (line in Coconut source)
octDigit: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #1058 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1058 (line in Coconut source)


# Text.Parsec.Combinator:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1064 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_13]]) -> Parsec[_coconut_typevar_A_13]:  #1064 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #1067 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #1068 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #1064 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1071 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1071 (line in Coconut source)

@_coconut_tco  #1074 (line in Coconut source)
def option(x: _coconut_typevar_A_14, p: Parsec[_coconut_typevar_B_3]) -> Parsec[_coconut.Union[_coconut_typevar_A_14, _coconut_typevar_B_3]]:  #1071 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #1074 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(p, _Pure(x))  #1075 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #1071 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1078 (line in Coconut source)

@_coconut_tco  #1081 (line in Coconut source)
def optionMaybe(p: Parsec[_coconut_typevar_A_15]) -> Parsec[Maybe[_coconut_typevar_A_15]]:  #1078 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #1081 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, _map(Just, p))  #1082 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #1078 (line in Coconut source)


@_coconut_tco  #1085 (line in Coconut source)
def optional(p: Parsec[T.Any]) -> Parsec[Unit]:  #1085 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #1088 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(p, _Pure(())), _Pure(()))  #1089 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #1085 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1092 (line in Coconut source)

@_coconut_tco  #1095 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_16]) -> Parsec[_coconut_typevar_A_16]:  #1092 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #1095 (line in Coconut source)
    return _coconut_tail_call_of(_then)(open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #1096 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #1092 (line in Coconut source)


@_coconut_tco  #1099 (line in Coconut source)
def skipMany1(p: Parsec[T.Any]) -> Parsec[Unit]:  #1099 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #1102 (line in Coconut source)
    return _coconut_tail_call_of(_then)(p, skipMany(p))  #1103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #1099 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1106 (line in Coconut source)

@_coconut_tco  #1109 (line in Coconut source)
def many1(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1106 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #1109 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(p))  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #1106 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1113 (line in Coconut source)

@_coconut_tco  #1116 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_18], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1113 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1116 (line in Coconut source)
    return _coconut_tail_call_of(_cons_onto)(p, many(_then(sep, p)))  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #1113 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1120 (line in Coconut source)

@_coconut_tco  #1123 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_19], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_19]]:  #1120 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1123 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepBy1(p, sep), _Pure([]))  #1124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #1120 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1127 (line in Coconut source)

@_coconut_tco  #1130 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_20], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_20]]:  #1127 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1130 (line in Coconut source)
    return _coconut_tail_call_of(many1)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #1127 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1134 (line in Coconut source)

@_coconut_tco  #1137 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_21], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_21]]:  #1134 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1137 (line in Coconut source)
    return _coconut_tail_call_of(many)(asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #1138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #1134 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1141 (line in Coconut source)

@_coconut_tco  #1145 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_22], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_22]]:  #1141 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #1145 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1146 (line in Coconut source)
        lambda x: _alt(  #1147 (line in Coconut source)
            _then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #1141 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1153 (line in Coconut source)

@_coconut_tco  #1156 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_23], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #1153 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #1156 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(sepEndBy1(p, sep), _Pure([]))  #1157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #1153 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1160 (line in Coconut source)

def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1160 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #1164 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #1165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #1160 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1168 (line in Coconut source)

@_coconut_tco  #1172 (line in Coconut source)
def chainl1(p: Parsec[_coconut_typevar_A_25], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], _coconut_typevar_A_25]]) -> Parsec[_coconut_typevar_A_25]:  #1168 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #1172 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(_coconut_partial(_chainl_rest, p, op))  #1173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #1168 (line in Coconut source)


@_coconut_tco  #1176 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #1176 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #1177 (line in Coconut source)
        asParsec(op).__bind__(  #1178 (line in Coconut source)
            lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))),  #1179 (line in Coconut source)
        _Pure(x))  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #1176 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1185 (line in Coconut source)

@_coconut_tco  #1188 (line in Coconut source)
def chainl(p: Parsec[_coconut_typevar_A_26], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_A_26], _coconut_typevar_A_26]], x: _coconut_typevar_A_26) -> Parsec[_coconut_typevar_A_26]:  #1185 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1188 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainl1(p, op))  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #1185 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1192 (line in Coconut source)

@_coconut_tco  #1196 (line in Coconut source)
def chainr1(p: Parsec[_coconut_typevar_A_27], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], _coconut_typevar_A_27]]) -> Parsec[_coconut_typevar_A_27]:  #1192 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #1196 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(  #1197 (line in Coconut source)
        lambda x: _alt(  #1198 (line in Coconut source)
            asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))),  #1199 (line in Coconut source)
            _Pure(x)))  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #1192 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1205 (line in Coconut source)

@_coconut_tco  #1208 (line in Coconut source)
def chainr(p: Parsec[_coconut_typevar_A_28], op: Parsec[_coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], _coconut_typevar_A_28]], x: _coconut_typevar_A_28) -> Parsec[_coconut_typevar_A_28]:  #1205 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #1208 (line in Coconut source)
    return _coconut_tail_call_of(option)(x, chainr1(p, op))  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #1205 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1212 (line in Coconut source)

@_coconut_tco  #1216 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_29], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1212 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #1216 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(_then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #1212 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #1220 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #1224 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1225 (line in Coconut source)
        _alt(  #1226 (line in Coconut source)
            try_(p).__bind__(lambda x: unexpected(_show_char(x))),  #1227 (line in Coconut source)
            _Pure(())))  #1228 (line in Coconut source)


# The rest of Text.Parsec.Prim and .Combinator:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #1220 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1236 (line in Coconut source)

def parserReturn(x: _coconut_typevar_A_30) -> Parsec[_coconut_typevar_A_30]:  #1236 (line in Coconut source)
    """
    parserReturn :: a -> Parsec s u a
    """  #1239 (line in Coconut source)
    return _Pure(x)  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserReturn)  #1236 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1243 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1243 (line in Coconut source)

@_coconut_tco  #1246 (line in Coconut source)
def parserBind(p: Parsec[_coconut_typevar_A_31], func: _coconut.typing.Callable[[_coconut_typevar_A_31], Parsec[_coconut_typevar_B_4]]) -> Parsec[_coconut_typevar_B_4]:  #1243 (line in Coconut source)
    """
    parserBind :: Parsec s u a -> (a -> Parsec s u b) -> Parsec s u b
    """  #1246 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserBind)  #1243 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1250 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1250 (line in Coconut source)

@_coconut_tco  #1253 (line in Coconut source)
def parserPlus(p: Parsec[_coconut_typevar_A_32], q: Parsec[_coconut_typevar_B_5]) -> Parsec[_coconut.Union[_coconut_typevar_A_32, _coconut_typevar_B_5]]:  #1250 (line in Coconut source)
    """
    parserPlus :: Parsec s u a -> Parsec s u a -> Parsec s u a
    """  #1253 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserPlus)  #1250 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1257 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1257 (line in Coconut source)

@_coconut_tco  #1260 (line in Coconut source)
def parsecMap(func: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_6], p: Parsec[_coconut_typevar_A_33]) -> Parsec[_coconut_typevar_B_6]:  #1257 (line in Coconut source)
    """
    parsecMap :: (a -> b) -> Parsec s u a -> Parsec s u b
    """  #1260 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #1261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMap)  #1257 (line in Coconut source)


@_coconut_tco  #1264 (line in Coconut source)
def parserTrace(msg: str) -> Parsec[Unit]:  #1264 (line in Coconut source)
    """
    parserTrace :: String -> Parsec s u ()
    -- prints msg and the rest of the input (if there is any) to stderr
    """  #1268 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda rest: trace(f"{msg}: {show(rest)}", ()) if rest else ())  #1269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTrace)  #1264 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1272 (line in Coconut source)

@_coconut_tco  #1277 (line in Coconut source)
def parserTraced(msg: str, p: Parsec[_coconut_typevar_A_34]) -> Parsec[_coconut_typevar_A_34]:  #1272 (line in Coconut source)
    """
    parserTraced :: String -> Parsec s u a -> Parsec s u a
    -- parserTrace, and then p, which also says so if it fails without
    --  consuming input
    """  #1277 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #1278 (line in Coconut source)
        parserTrace(msg),  #1279 (line in Coconut source)
        _alt(p, lazy(lambda: trace(msg + " backtracked", parserFail(msg)))))  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserTraced)  #1272 (line in Coconut source)


def _parse_file(p: Parsec[T.Any], path: str) -> Either[ParseError, T.Any]:  #1284 (line in Coconut source)
    with open(path) as f:  #1285 (line in Coconut source)
        return parse(p, path, f.read())  #1286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_file)  #1284 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1289 (line in Coconut source)

@_coconut_tco  #1292 (line in Coconut source)
def parseFromFile(p: Parsec[_coconut_typevar_A_35], path: str) -> IO[Either[ParseError, _coconut_typevar_A_35]]:  #1289 (line in Coconut source)
    """
    parseFromFile :: Parser a -> FilePath -> IO (Either ParseError a)
    """  #1292 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse_file(p, path))  #1293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromFile)  #1289 (line in Coconut source)


__all__ = [  #1296 (line in Coconut source)
    "SourcePos",  #1297 (line in Coconut source)
    "sourceName",  #1298 (line in Coconut source)
    "sourceLine",  #1299 (line in Coconut source)
    "sourceColumn",  #1300 (line in Coconut source)
    "Message",  #1301 (line in Coconut source)
    "SysUnExpect",  #1302 (line in Coconut source)
    "UnExpect",  #1303 (line in Coconut source)
    "Expect",  #1304 (line in Coconut source)
    "Msg",  #1305 (line in Coconut source)
    "messageString",  #1306 (line in Coconut source)
    "ParseError",  #1307 (line in Coconut source)
    "errorPos",  #1308 (line in Coconut source)
    "errorMessages",  #1309 (line in Coconut source)
    "errorIsUnknown",  #1310 (line in Coconut source)
    "showErrorMessages",  #1311 (line in Coconut source)
    "Parsec",  #1312 (line in Coconut source)
    "Parser",  #1313 (line in Coconut source)
    "GenParser",  #1314 (line in Coconut source)
    "parserZero",  #1315 (line in Coconut source)
    "asParsec",  #1316 (line in Coconut source)
    "lazy",  #1317 (line in Coconut source)
    "runParser",  #1318 (line in Coconut source)
    "runP",  #1319 (line in Coconut source)
    "parse",  #1320 (line in Coconut source)
    "parseTest",  #1321 (line in Coconut source)
    "satisfy",  #1322 (line in Coconut source)
    "string",  #1323 (line in Coconut source)
    "string_",  #1324 (line in Coconut source)
    "eof",  #1325 (line in Coconut source)
    "unexpected",  #1326 (line in Coconut source)
    "parserFail",  #1327 (line in Coconut source)
    "try_",  #1328 (line in Coconut source)
    "lookAhead",  #1329 (line in Coconut source)
    "label",  #1330 (line in Coconut source)
    "labels", "_coconut_op_U3c_U3f_U3e",  #1331 (line in Coconut source)
    "many",  #1333 (line in Coconut source)
    "skipMany",  #1334 (line in Coconut source)
    "getPosition",  #1335 (line in Coconut source)
    "getInput",  #1336 (line in Coconut source)
    "getState",  #1337 (line in Coconut source)
    "putState",  #1338 (line in Coconut source)
    "modifyState",  #1339 (line in Coconut source)
    "setState",  #1340 (line in Coconut source)
    "updateState",  #1341 (line in Coconut source)
    "char",  #1342 (line in Coconut source)
    "oneOf",  #1343 (line in Coconut source)
    "noneOf",  #1344 (line in Coconut source)
    "anyChar",  #1345 (line in Coconut source)
    "anyToken",  #1346 (line in Coconut source)
    "space",  #1347 (line in Coconut source)
    "spaces",  #1348 (line in Coconut source)
    "newline",  #1349 (line in Coconut source)
    "crlf",  #1350 (line in Coconut source)
    "endOfLine",  #1351 (line in Coconut source)
    "tab",  #1352 (line in Coconut source)
    "upper",  #1353 (line in Coconut source)
    "lower",  #1354 (line in Coconut source)
    "alphaNum",  #1355 (line in Coconut source)
    "letter",  #1356 (line in Coconut source)
    "digit",  #1357 (line in Coconut source)
    "hexDigit",  #1358 (line in Coconut source)
    "octDigit",  #1359 (line in Coconut source)
    "choice",  #1360 (line in Coconut source)
    "option",  #1361 (line in Coconut source)
    "optionMaybe",  #1362 (line in Coconut source)
    "optional",  #1363 (line in Coconut source)
    "between",  #1364 (line in Coconut source)
    "skipMany1",  #1365 (line in Coconut source)
    "many1",  #1366 (line in Coconut source)
    "sepBy",  #1367 (line in Coconut source)
    "sepBy1",  #1368 (line in Coconut source)
    "endBy",  #1369 (line in Coconut source)
    "endBy1",  #1370 (line in Coconut source)
    "sepEndBy",  #1371 (line in Coconut source)
    "sepEndBy1",  #1372 (line in Coconut source)
    "count",  #1373 (line in Coconut source)
    "chainl",  #1374 (line in Coconut source)
    "chainl1",  #1375 (line in Coconut source)
    "chainr",  #1376 (line in Coconut source)
    "chainr1",  #1377 (line in Coconut source)
    "manyTill",  #1378 (line in Coconut source)
    "notFollowedBy",  #1379 (line in Coconut source)
    "SourceName",  #1380 (line in Coconut source)
    "Line",  #1381 (line in Coconut source)
    "Column",  #1382 (line in Coconut source)
    "newPos",  #1383 (line in Coconut source)
    "initialPos",  #1384 (line in Coconut source)
    "updatePosChar",  #1385 (line in Coconut source)
    "updatePosString",  #1386 (line in Coconut source)
    "incSourceLine",  #1387 (line in Coconut source)
    "incSourceColumn",  #1388 (line in Coconut source)
    "setSourceName",  #1389 (line in Coconut source)
    "setSourceLine",  #1390 (line in Coconut source)
    "setSourceColumn",  #1391 (line in Coconut source)
    "messageCompare",  #1392 (line in Coconut source)
    "messageEq",  #1393 (line in Coconut source)
    "newErrorMessage",  #1394 (line in Coconut source)
    "newErrorUnknown",  #1395 (line in Coconut source)
    "addErrorMessage",  #1396 (line in Coconut source)
    "setErrorMessage",  #1397 (line in Coconut source)
    "setErrorPos",  #1398 (line in Coconut source)
    "mergeError",  #1399 (line in Coconut source)
    "token",  #1400 (line in Coconut source)
    "tokens",  #1401 (line in Coconut source)
    "tokenPrim",  #1402 (line in Coconut source)
    "setPosition",  #1403 (line in Coconut source)
    "setInput",  #1404 (line in Coconut source)
    "State",  #1405 (line in Coconut source)
    "getParserState",  #1406 (line in Coconut source)
    "setParserState",  #1407 (line in Coconut source)
    "updateParserState",  #1408 (line in Coconut source)
    "manyAccum",  #1409 (line in Coconut source)
    "parserReturn",  #1410 (line in Coconut source)
    "parserBind",  #1411 (line in Coconut source)
    "parserPlus",  #1412 (line in Coconut source)
    "parsecMap",  #1413 (line in Coconut source)
    "parserTrace",  #1414 (line in Coconut source)
    "parserTraced",  #1415 (line in Coconut source)
    "parseFromFile"]  #1416 (line in Coconut source)
