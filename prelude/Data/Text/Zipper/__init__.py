#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x160d936c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Text/Zipper/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Zipper (the text-zipper package): text that's being edited, with a
cursor in it. Every operation gives a new one, so undoing is only keeping the
old ones.

    textZipper(["hello"], nothing) |> insertChar$("!") |> breakLine |> insertMany$("bye") |> getText == ["hello!", "bye"]

Text is always a str here, so there's only one kind of zipper.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


class TextZipper(_coconut.NamedTuple("TextZipper", [("toLeft", 'str'), ("toRight", 'str'), ("above", 'T.Tuple[str, ...]'), ("below", 'T.Tuple[str, ...]'), ("lineLimit", 'Maybe[int]')])):  #16 (line in Coconut source)
    """
    data TextZipper a -- instance Eq, Show
    -- what's on either side of the cursor in its line, and the other lines
    """  #26 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('toLeft', 'toRight', 'above', 'below', 'lineLimit')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        toLeft: str  #16 (line in Coconut source)
        toRight: str  #16 (line in Coconut source)
        above: T.Tuple[str, ...]  #16 (line in Coconut source)
        below: T.Tuple[str, ...]  #16 (line in Coconut source)
        lineLimit: Maybe[int]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toLeft, toRight, above, below, lineLimit,) = _coconut.data_field_getters(5)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        toLeft: str,  #17 (line in Coconut source)
        toRight: str,  #18 (line in Coconut source)
        above: T.Tuple[str, ...],  #19 (line in Coconut source)
        below: T.Tuple[str, ...],  #20 (line in Coconut source)
        lineLimit: Maybe[int]=nothing):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (toLeft, toRight, above, below, lineLimit))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #16 (line in Coconut source)
        _field_defaults = {"lineLimit": __new__.__defaults__[0]}  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toLeft', 'toRight', 'above', 'below', 'lineLimit'))  #16 (line in Coconut source)

def textZipper(lines: _coconut.typing.Iterable[str], limit: Maybe[int]) -> TextZipper:  #29 (line in Coconut source)
    """
    textZipper :: [Text] -> Maybe Int -> TextZipper Text
    -- from lines, and how many there can be; the cursor is at the end
    """  #33 (line in Coconut source)
    everything = list(lines)  #34 (line in Coconut source)
    first, rest = (everything[0], everything[1:]) if everything else ("", [])  #35 (line in Coconut source)
    return reduce(  #36 (line in Coconut source)
        lambda tz, line: _insert(line, breakLine(tz)),  #37 (line in Coconut source)
        rest,  #38 (line in Coconut source)
        _insert(first, TextZipper("", "", (), (), limit)))  #39 (line in Coconut source)


#: stringZipper :: [String] -> Maybe Int -> TextZipper String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(textZipper)  #29 (line in Coconut source)


stringZipper = textZipper  #44 (line in Coconut source)


def clearZipper(tz: TextZipper) -> TextZipper:  #47 (line in Coconut source)
    """clearZipper :: Monoid a => TextZipper a -> TextZipper a"""  #48 (line in Coconut source)
    return TextZipper("", "", (), (), tz.lineLimit)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearZipper)  #47 (line in Coconut source)


def getText(tz: TextZipper) -> T.List[str]:  #52 (line in Coconut source)
    """getText :: Monoid a => TextZipper a -> [a] -- its lines"""  #53 (line in Coconut source)
    return [*tz.above, currentLine(tz), *tz.below]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getText)  #52 (line in Coconut source)


def currentLine(tz: TextZipper) -> str:  #57 (line in Coconut source)
    """currentLine :: Monoid a => TextZipper a -> a"""  #58 (line in Coconut source)
    return tz.toLeft + tz.toRight  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(currentLine)  #57 (line in Coconut source)


def cursorPosition(tz: TextZipper) -> (_coconut.typing.Tuple[int, int]):  #62 (line in Coconut source)
    """cursorPosition :: TextZipper a -> (Int, Int) -- (row, column), from 0"""  #63 (line in Coconut source)
    return (len(tz.above), len(tz.toLeft))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorPosition)  #62 (line in Coconut source)


def lineLengths(tz: TextZipper) -> T.List[int]:  #67 (line in Coconut source)
    """lineLengths :: Monoid a => TextZipper a -> [Int]"""  #68 (line in Coconut source)
    return (  #69 (line in Coconut source)
        (list)(  #72 (line in Coconut source)
        (map)(len,  #71 (line in Coconut source)
        getText(tz))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineLengths)  #67 (line in Coconut source)


def getLineLimit(tz: TextZipper) -> Maybe[int]:  #76 (line in Coconut source)
    """getLineLimit :: TextZipper a -> Maybe Int"""  #77 (line in Coconut source)
    return tz.lineLimit  #78 (line in Coconut source)


# Moving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLineLimit)  #76 (line in Coconut source)


def _at(row: int, column: int, lines: T.List[str], tz: TextZipper) -> TextZipper:  #84 (line in Coconut source)
    return TextZipper(  #85 (line in Coconut source)
        lines[row][:column],  #86 (line in Coconut source)
        lines[row][column:],  #87 (line in Coconut source)
        tuple(lines[:row]),  #88 (line in Coconut source)
        tuple(lines[row + 1:]),  #89 (line in Coconut source)
        tz.lineLimit)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #84 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def moveCursor(position: (_coconut.typing.Tuple[int, int]), tz: TextZipper) -> TextZipper:  #94 (line in Coconut source)
    """moveCursor :: Monoid a => (Int, Int) -> TextZipper a -> TextZipper a -- if there is such a place"""  #95 (line in Coconut source)
    _coconut_where_row_0, _coconut_where_column_0 = position  #101 (line in Coconut source)
    _coconut_where_lines_0 = getText(tz)  #102 (line in Coconut source)


    if 0 <= _coconut_where_row_0 < len(_coconut_where_lines_0) and 0 <= _coconut_where_column_0 <= len(_coconut_where_lines_0[_coconut_where_row_0]):  #98 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_coconut_where_row_0, _coconut_where_column_0, _coconut_where_lines_0, tz)  #97 (line in Coconut source)
    return tz  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveCursor)  #94 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def moveCursorClosest(position: (_coconut.typing.Tuple[int, int]), tz: TextZipper) -> TextZipper:  #105 (line in Coconut source)
    """moveCursorClosest :: Monoid a => (Int, Int) -> TextZipper a -> TextZipper a"""  #106 (line in Coconut source)
    _coconut_where_lines_1 = getText(tz)  #108 (line in Coconut source)
    _coconut_where_row_1 = min(len(_coconut_where_lines_1) - 1, max(0, position[0]))  #109 (line in Coconut source)


    return _coconut_tail_call_of(_at)(_coconut_where_row_1, min(len(_coconut_where_lines_1[_coconut_where_row_1]), max(0, position[1])), _coconut_where_lines_1, tz)  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveCursorClosest)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def moveRight(tz: TextZipper) -> TextZipper:  #112 (line in Coconut source)
    """moveRight :: Monoid a => TextZipper a -> TextZipper a -- to the next line, from the end of one"""  #113 (line in Coconut source)
    row, column = cursorPosition(tz)  #114 (line in Coconut source)
    return _coconut_tail_call_of(moveCursor)((row, column + 1) if tz.toRight else (row + 1, 0), tz)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveRight)  #112 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def moveLeft(tz: TextZipper) -> TextZipper:  #118 (line in Coconut source)
    """moveLeft :: Monoid a => TextZipper a -> TextZipper a"""  #119 (line in Coconut source)
    row, column = cursorPosition(tz)  #120 (line in Coconut source)
    return _coconut_tail_call_of(moveCursor)(  #121 (line in Coconut source)
        (row, column - 1) if tz.toLeft else (  #122 (line in Coconut source)
            row - 1, len(tz.above[-1]) if tz.above else 0),  #123 (line in Coconut source)
        tz)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveLeft)  #118 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def moveUp(tz: TextZipper) -> TextZipper:  #129 (line in Coconut source)
    """moveUp :: Monoid a => TextZipper a -> TextZipper a -- to the start, from the first line"""  #130 (line in Coconut source)
    _coconut_where_row_2, _coconut_where_column_1 = cursorPosition(tz)  #132 (line in Coconut source)


    if tz.above:  #131 (line in Coconut source)
        return _coconut_tail_call_of(moveCursorClosest)((_coconut_where_row_2 - 1, _coconut_where_column_1), tz)  #131 (line in Coconut source)
    return _coconut_tail_call_of(gotoBOL)(tz)  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveUp)  #129 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def moveDown(tz: TextZipper) -> TextZipper:  #135 (line in Coconut source)
    """moveDown :: Monoid a => TextZipper a -> TextZipper a -- to the end, from the last line"""  #136 (line in Coconut source)
    _coconut_where_row_3, _coconut_where_column_2 = cursorPosition(tz)  #138 (line in Coconut source)


    if tz.below:  #137 (line in Coconut source)
        return _coconut_tail_call_of(moveCursorClosest)((_coconut_where_row_3 + 1, _coconut_where_column_2), tz)  #137 (line in Coconut source)
    return _coconut_tail_call_of(gotoEOL)(tz)  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveDown)  #135 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def gotoEOL(tz: TextZipper) -> TextZipper:  #141 (line in Coconut source)
    """gotoEOL :: Monoid a => TextZipper a -> TextZipper a -- the end of the line"""  #142 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft=currentLine(tz), toRight="")  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gotoEOL)  #141 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def gotoBOL(tz: TextZipper) -> TextZipper:  #146 (line in Coconut source)
    """gotoBOL :: Monoid a => TextZipper a -> TextZipper a -- the beginning of the line"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft="", toRight=currentLine(tz))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gotoBOL)  #146 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def gotoEOF(tz: TextZipper) -> TextZipper:  #151 (line in Coconut source)
    """gotoEOF :: Monoid a => TextZipper a -> TextZipper a -- the end of everything"""  #152 (line in Coconut source)
    _coconut_where_lines_2 = getText(tz)  #154 (line in Coconut source)


    return _coconut_tail_call_of(_at)(len(_coconut_where_lines_2) - 1, len(_coconut_where_lines_2[-1]), _coconut_where_lines_2, tz)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gotoEOF)  #151 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def gotoBOF(tz: TextZipper) -> TextZipper:  #157 (line in Coconut source)
    """gotoBOF :: Monoid a => TextZipper a -> TextZipper a -- the beginning of everything"""  #158 (line in Coconut source)
    return _coconut_tail_call_of(_at)(0, 0, getText(tz), tz)  #159 (line in Coconut source)


# Looking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gotoBOF)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def currentChar(tz: TextZipper) -> Maybe[str]:  #165 (line in Coconut source)
    """currentChar :: TextZipper a -> Maybe Char -- the one after the cursor, in its line"""  #166 (line in Coconut source)
    if tz.toRight:  #167 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tz.toRight[0])  #167 (line in Coconut source)
    return nothing  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(currentChar)  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def nextChar(tz: TextZipper) -> Maybe[str]:  #170 (line in Coconut source)
    """nextChar :: Monoid a => TextZipper a -> Maybe Char -- the one after that"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(currentChar)(moveRight(tz))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextChar)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def previousChar(tz: TextZipper) -> Maybe[str]:  #175 (line in Coconut source)
    """previousChar :: Monoid a => TextZipper a -> Maybe Char -- the one before the cursor"""  #176 (line in Coconut source)
    if not tz.toLeft and not any(tz.above):  #177 (line in Coconut source)
        return nothing  #177 (line in Coconut source)
    return _coconut_tail_call_of(currentChar)(moveLeft(tz))  #177 (line in Coconut source)


# Changing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previousChar)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _insert(line: str, tz: TextZipper) -> TextZipper:  #183 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft=tz.toLeft + "".join(filter(str.isprintable, line)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #183 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def insertChar(c: str, tz: TextZipper) -> TextZipper:  #187 (line in Coconut source)
    """insertChar :: Monoid a => Char -> TextZipper a -> TextZipper a -- unless it can't be shown"""  #188 (line in Coconut source)
    return _coconut_tail_call_of(insertMany)(c, tz)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertChar)  #187 (line in Coconut source)


def insertMany(text: str, tz: TextZipper) -> TextZipper:  #192 (line in Coconut source)
    """insertMany :: Monoid a => a -> TextZipper a -> TextZipper a"""  #193 (line in Coconut source)
    first, *rest = text.split("\n")  #194 (line in Coconut source)
    return reduce(  #195 (line in Coconut source)
        lambda so_far, line: _insert(line, breakLine(so_far)), rest, _insert(first, tz))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def breakLine(tz: TextZipper) -> TextZipper:  #200 (line in Coconut source)
    """breakLine :: Monoid a => TextZipper a -> TextZipper a -- unless there are as many lines as there can be"""  #201 (line in Coconut source)
    _coconut_case_match_to_0 = tz.lineLimit  #202 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_match_set_name_limit = _coconut_sentinel  #203 (line in Coconut source)
        limit = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #203 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_limit = _coconut_match_temp_0[0]  #203 (line in Coconut source)
            _coconut_case_match_check_0 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_0:  #203 (line in Coconut source)
        limit = _coconut_match_set_name_limit  #203 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(tz.above) + len(tz.below) + 2 > limit):  #203 (line in Coconut source)
        _coconut_case_match_check_0 = False  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            assert len(tz.above) + len(tz.below) + 2 > limit  #203 (line in Coconut source)
        return tz  #203 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(above=(*tz.above, tz.toLeft), toLeft="")  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakLine)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def killToEOL(tz: TextZipper) -> TextZipper:  #207 (line in Coconut source)
    """killToEOL :: Monoid a => TextZipper a -> TextZipper a -- or the line, if it's empty"""  #208 (line in Coconut source)
    if currentLine(tz) or not tz.below:  #209 (line in Coconut source)
        return _coconut_tail_call_of(tz._replace)(toRight="")  #209 (line in Coconut source)
    return _coconut_tail_call_of(deleteChar)(tz)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killToEOL)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def killToBOL(tz: TextZipper) -> TextZipper:  #212 (line in Coconut source)
    """killToBOL :: Monoid a => TextZipper a -> TextZipper a"""  #213 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft="")  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killToBOL)  #212 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def killToEOF(tz: TextZipper) -> TextZipper:  #217 (line in Coconut source)
    """killToEOF :: Monoid a => TextZipper a -> TextZipper a"""  #218 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toRight="", below=())  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killToEOF)  #217 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def killToBOF(tz: TextZipper) -> TextZipper:  #222 (line in Coconut source)
    """killToBOF :: Monoid a => TextZipper a -> TextZipper a"""  #223 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft="", above=())  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killToBOF)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def deleteChar(tz: TextZipper) -> TextZipper:  #227 (line in Coconut source)
    """deleteChar :: Monoid a => TextZipper a -> TextZipper a -- the one after the cursor"""  #228 (line in Coconut source)
    if tz.toRight:  #229 (line in Coconut source)
        return _coconut_tail_call_of(tz._replace)(toRight=tz.toRight[1:])  #229 (line in Coconut source)
    if tz.below:  #230 (line in Coconut source)
        return _coconut_tail_call_of(tz._replace)(toRight=tz.below[0], below=tz.below[1:])  #230 (line in Coconut source)
    return tz  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteChar)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def deletePrevChar(tz: TextZipper) -> TextZipper:  #234 (line in Coconut source)
    """deletePrevChar :: (Eq a, Monoid a) => TextZipper a -> TextZipper a -- the one before the cursor"""  #235 (line in Coconut source)
    if tz.toLeft or tz.above:  #236 (line in Coconut source)
        return _coconut_tail_call_of(deleteChar)(moveLeft(tz))  #236 (line in Coconut source)
    return tz  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deletePrevChar)  #234 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def transposeChars(tz: TextZipper) -> TextZipper:  #239 (line in Coconut source)
    """
    transposeChars :: Monoid a => TextZipper a -> TextZipper a
    -- the ones around the cursor, or at the end of the line, before it
    """  #243 (line in Coconut source)
    left, right = tz.toLeft, tz.toRight  #244 (line in Coconut source)
    if not left or not right and len(left) < 2:  #245 (line in Coconut source)
        return tz  #246 (line in Coconut source)
    if right:  #249 (line in Coconut source)
        return _coconut_tail_call_of(tz._replace)(  #247 (line in Coconut source)
            toLeft=left[:-1] + right[0] + left[-1], toRight=right[1:])  #248 (line in Coconut source)
    return _coconut_tail_call_of(tz._replace)(toLeft=left[:-2] + left[-1] + left[-2])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeChars)  #239 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "TextZipper",  #253 (line in Coconut source)
    "textZipper",  #254 (line in Coconut source)
    "stringZipper",  #255 (line in Coconut source)
    "clearZipper",  #256 (line in Coconut source)
    "getText",  #257 (line in Coconut source)
    "currentLine",  #258 (line in Coconut source)
    "cursorPosition",  #259 (line in Coconut source)
    "lineLengths",  #260 (line in Coconut source)
    "getLineLimit",  #261 (line in Coconut source)
    "moveCursor",  #262 (line in Coconut source)
    "moveCursorClosest",  #263 (line in Coconut source)
    "moveRight",  #264 (line in Coconut source)
    "moveLeft",  #265 (line in Coconut source)
    "moveUp",  #266 (line in Coconut source)
    "moveDown",  #267 (line in Coconut source)
    "gotoEOL",  #268 (line in Coconut source)
    "gotoBOL",  #269 (line in Coconut source)
    "gotoEOF",  #270 (line in Coconut source)
    "gotoBOF",  #271 (line in Coconut source)
    "currentChar",  #272 (line in Coconut source)
    "nextChar",  #273 (line in Coconut source)
    "previousChar",  #274 (line in Coconut source)
    "insertChar",  #275 (line in Coconut source)
    "insertMany",  #276 (line in Coconut source)
    "breakLine",  #277 (line in Coconut source)
    "killToEOL",  #278 (line in Coconut source)
    "killToBOL",  #279 (line in Coconut source)
    "killToEOF",  #280 (line in Coconut source)
    "killToBOF",  #281 (line in Coconut source)
    "deleteChar",  #282 (line in Coconut source)
    "deletePrevChar",  #283 (line in Coconut source)
    "transposeChars"]  #284 (line in Coconut source)
