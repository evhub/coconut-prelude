#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6328cf73

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Term.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.Term: the terminal: what it sends for each key,
and what to send it to show a line and then another one in its place.

(This knows the escape sequences that nearly every terminal has, rather
than looking them up in terminfo; the preferences file can add others.
A dumb terminal, and any on Windows, is read as a file would be.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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

if TYPE_CHECKING:
    _coconut_recursive_func_1 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_2 = None  # type: _coconut.typing.Any


import codecs as _codecs  #10 (line in Coconut source)
import os as _os  #11 (line in Coconut source)
import queue as _queue  #12 (line in Coconut source)
import select as _select  #13 (line in Coconut source)
import signal as _signal  #14 (line in Coconut source)
import threading as _threading  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.masking import _interruptible_point  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import ClearScreen  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import CmdM  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Complete  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import DoEffect  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Edit  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Editor  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Effect  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import GetKey  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KeyMap  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import LineChange  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import PrintLines  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Result  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import RingBell  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Delete  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import DownKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import End  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import FunKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Home  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Key  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import KillLine  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import LeftKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import PageDown  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import PageUp  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import RightKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import UpKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #35 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import LineChars  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Prefix  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemeWidth  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemesToString  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import AudibleBell  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import VisualBell  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import lookupKeyBinding  #55 (line in Coconut source)

try:  #57 (line in Coconut source)
    import termios as _termios  #58 (line in Coconut source)
except ImportError:  #59 (line in Coconut source)
    _termios = T.cast(T.Any, None)  # (there isn't one on Windows)  #60 (line in Coconut source)


#: Can keys be read one at a time?
hasTermios = _termios is not None  #64 (line in Coconut source)


class Interrupt(Exception):  #67 (line in Coconut source)
    """
    data Interrupt = Interrupt deriving (Show, Eq); instance Exception Interrupt
    -- control-C was pressed, in withInterrupt
    """  #71 (line in Coconut source)


# Drawing. Where everything is on the screen follows from the line that's
#  shown and the terminal's width, so all of this is functions of those.

if TYPE_CHECKING:  #77 (line in Coconut source)
    _Position = _coconut.TypeAliasType("_Position", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _Position = _coconut_type_alias('_Position', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #77 (line in Coconut source)



def _advance(width: int, position: _Position, grapheme: str) -> _Position:  #80 (line in Coconut source)
    """Where the next grapheme goes, after one (which goes on the next row if it doesn't fit)."""  #81 (line in Coconut source)
    row, column = position  #82 (line in Coconut source)
    size = graphemeWidth(grapheme)  #83 (line in Coconut source)
    after = column + size  #84 (line in Coconut source)
    return (row + 1, size) if after > width else (row + 1, 0) if after == width and size else (row, after)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #80 (line in Coconut source)


def _position(width: int, graphemes: _coconut.typing.Iterable[str]) -> _Position:  #88 (line in Coconut source)
    return reduce(_coconut_partial(_advance, width), graphemes, (0, 0))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #88 (line in Coconut source)


def _move(start: _Position, end: _Position) -> str:  #91 (line in Coconut source)
    down, right = end[0] - start[0], end[1] - start[1]  #92 (line in Coconut source)
    if not down:  #93 (line in Coconut source)
        return f"\x1b[{right}C" if right > 0 else f"\x1b[{-right}D" if right else ""  #94 (line in Coconut source)
    return "\r" + (f"\x1b[{-down}A" if down < 0 else "\n" * down) + (f"\x1b[{end[1]}C" if end[1] else "")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #91 (line in Coconut source)


def _written(width: int, before: Graphemes, graphemes: Graphemes) -> str:  #98 (line in Coconut source)
    """Graphemes, after others; if they end at the right margin, this goes on to the next row, as _position does."""  #99 (line in Coconut source)
    ends_at_margin = graphemes and _position(width, before + graphemes)[1] == 0  #100 (line in Coconut source)
    return graphemesToString(graphemes) + (" \r" if ends_at_margin else "")  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #98 (line in Coconut source)


def _common(xs: Graphemes, ys: Graphemes) -> int:  #104 (line in Coconut source)
    return next((i for i, (x, y) in enumerate(zip(xs, ys)) if x != y), min(len(xs), len(ys)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #104 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def drawLineDiff(width: int, old: LineChars, new: LineChars) -> str:  #108 (line in Coconut source)
    """
    drawLineDiff :: Term m => LineChars -> LineChars -> m ()
    -- what to send to the terminal to show a line in place of another
    """  #112 (line in Coconut source)
    before, line = old[0], old[0] + old[1]  #113 (line in Coconut source)
    new_before, new_line = new[0], new[0] + new[1]  #114 (line in Coconut source)
    if line == new_line:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_move)(_position(width, before), _position(width, new_before))  #116 (line in Coconut source)
    same = min(_common(line, new_line), len(before))  #117 (line in Coconut source)
    end, new_end = _position(width, line), _position(width, new_line)  #118 (line in Coconut source)
    return "".join((  #119 (line in Coconut source)
        _move(_position(width, before), _position(width, new_line[:same])),  #120 (line in Coconut source)
        _written(width, new_line[:same], new_line[same:]),  #121 (line in Coconut source)
        "\x1b[J" if new_end < end else "",  #122 (line in Coconut source)
        _move(new_end, _position(width, new_before))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawLineDiff)  #108 (line in Coconut source)


_no_line: LineChars = ((), ())  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


def _next_line(width: int, shown: LineChars) -> str:  #130 (line in Coconut source)
    """What moves the cursor to the row after the line."""  #131 (line in Coconut source)
    return "\r" + "\n" * (_position(width, shown[0] + shown[1])[0] - _position(width, shown[0])[0] + 1)  #132 (line in Coconut source)


# Keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #130 (line in Coconut source)


_sequences: T.Dict[str, Key] = {**{  #138 (line in Coconut source)
        start + end: simpleKey(key)  #140 (line in Coconut source)
        for start in ("\x1b[", "\x1bO")  #141 (line in Coconut source)
        for end, key in {  #142 (line in Coconut source)
            "A": UpKey(), "B": DownKey(), "C": RightKey(), "D": LeftKey(), "H": Home(), "F": End()  #143 (line in Coconut source)
        }.items()}, **{  #144 (line in Coconut source)
        f"\x1b[{n}~": simpleKey(key)  #147 (line in Coconut source)
        for n, key in {  #148 (line in Coconut source)
            1: Home(), 3: Delete(), 4: End(), 5: PageUp(), 6: PageDown(), 7: Home(), 8: End(),  #149 (line in Coconut source)
            **dict(zip((11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 23, 24), map(FunKey, count(1))))  #150 (line in Coconut source)
        }.items()},  #151 (line in Coconut source)
    **{f"\x1bO{c}": simpleKey(FunKey(i)) for i, c in enumerate("PQRS", 1)}, **{  #153 (line in Coconut source)
        f"\x1b[{modifier}{end}": ctrlKey(simpleKey(key))  #155 (line in Coconut source)
        for modifier in ("1;5", "5", "O")  #156 (line in Coconut source)
        for end, key in {"C": RightKey(), "D": LeftKey()}.items()},  #157 (line in Coconut source)
    "\b": simpleKey(Backspace()),  #159 (line in Coconut source)
    "\x7f": simpleKey(Backspace()),  #160 (line in Coconut source)
    "\x15": simpleKey(KillLine())}  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


def _peel(sequences: T.Mapping[str, Key], text: str) -> Maybe[(_coconut.typing.Tuple[Key, str])]:  #165 (line in Coconut source)
    """The longest sequence that text starts with, and the rest of it."""  #166 (line in Coconut source)
    return next((  #167 (line in Coconut source)
            Just((sequences[text[:n]], text[n:]))  #169 (line in Coconut source)
            for n in range(max(map(len, sequences)), 0, -1)  #170 (line in Coconut source)
            if text[:n] in sequences),  #171 (line in Coconut source)
        Nothing())  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peel)  #165 (line in Coconut source)


def _is_partial(sequences: T.Mapping[str, Key], text: str) -> bool:  #177 (line in Coconut source)
    return any((len(sequence) > len(text) and sequence.startswith(text) for sequence in sequences))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_partial)  #177 (line in Coconut source)


def _with_meta(keys: T.Tuple[Key, ...]) -> T.Tuple[Key, ...]:  #181 (line in Coconut source)
    return (metaKey(keys[0]), *keys[1:])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_meta)  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def lexKeys(sequences: T.Mapping[str, Key], text: str, keys: T.Tuple[Key, ...]=()) -> T.Tuple[Key, ...]:  #184 (line in Coconut source)
    """
    lexKeys :: TreeMap Char Key -> [Char] -> [Key]
    -- (escape and then a key is what terminals send for the meta key and it)
    """  #188 (line in Coconut source)
    while True:  #184 (line in Coconut source)
        _coconut_case_match_to_0 = _peel(sequences, text)  #188 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #190 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #190 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #190 (line in Coconut source)
            key = _coconut_sentinel  #190 (line in Coconut source)
            rest = _coconut_sentinel  #190 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #190 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #190 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #190 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #190 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_1[0]  #190 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #190 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_0:  #190 (line in Coconut source)
            key = _coconut_match_set_name_key  #190 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #190 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #190 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((key, rest)) = lexKeys(sequences, rest, (*keys, key))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
            try:  #190 (line in Coconut source)
                _coconut_tre_check_0 = lexKeys is _coconut_recursive_func_0  #190 (line in Coconut source)
            except _coconut.NameError:  #190 (line in Coconut source)
                _coconut_tre_check_0 = False  #190 (line in Coconut source)
            if _coconut_tre_check_0:  #190 (line in Coconut source)
                (sequences, text, keys,) = (sequences, rest, (*keys, key),)  #190 (line in Coconut source)
                continue  #190 (line in Coconut source)
            else:  #190 (line in Coconut source)
                return _coconut_tail_call_of(lexKeys)(sequences, rest, (*keys, key))  #190 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #191 (line in Coconut source)
            _coconut_case_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_case_match_check_0 and not (len(text) > 1 and text[0] == "\x1b"):  #191 (line in Coconut source)
                _coconut_case_match_check_0 = False  #191 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #191 (line in Coconut source)
                if TYPE_CHECKING:  #191 (line in Coconut source)
                    assert len(text) > 1 and text[0] == "\x1b"  #191 (line in Coconut source)
                return (*keys, *_with_meta(lexKeys(sequences, text[1:])))  #192 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
            _coconut_case_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_0 and not (text):  #193 (line in Coconut source)
                _coconut_case_match_check_0 = False  #193 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    assert text  #193 (line in Coconut source)
                try:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = lexKeys is _coconut_recursive_func_0  #193 (line in Coconut source)
                except _coconut.NameError:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = False  #193 (line in Coconut source)
                if _coconut_tre_check_0:  #193 (line in Coconut source)
                    (sequences, text, keys,) = (sequences, text[1:], (*keys, simpleChar(text[0])),)  #193 (line in Coconut source)
                    continue  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    return _coconut_tail_call_of(lexKeys)(sequences, text[1:], (*keys, simpleChar(text[0])))  #193 (line in Coconut source)

        return keys  #194 (line in Coconut source)
        return None  #184 (line in Coconut source)





_coconut_recursive_func_0 = lexKeys  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexKeys)  #184 (line in Coconut source)


class _coconut_union__Event(_coconut.union_base):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Print], _coconut.typing.Type[_Resize]], ...]]'  #200 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Event]]'  #200 (line in Coconut source)
    else:  #200 (line in Coconut source)
        _coconut_union_variants = ('_Print', '_Resize')  #200 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Event'))(_coconut_union__Event)  #200 (line in Coconut source)
class _Print(_coconut_union__Event, _coconut.typing.NamedTuple("_Print", [("text", 'str')]), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('text',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        text: str  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #201 (line in Coconut source)
class _Resize(_coconut_union__Event, _coconut.collections.namedtuple("_Resize", ()), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ()  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)



if TYPE_CHECKING:  #200 (line in Coconut source)
    _Event = _Print | _Resize  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    _coconut_union__Event.__union_variants__ = (_Print, _Resize)  #200 (line in Coconut source)
    _coconut_union__Event.__union__ = _coconut_union__Event  #200 (line in Coconut source)
    _Event = _coconut_union__Event  #200 (line in Coconut source)

class Terminal():  #205 (line in Coconut source)
    """
    A terminal whose keys are read one at a time. (Other threads can put
    events in its queue, and then write to its pipe, to wake up the one
    that's waiting for a key.)
    """  #210 (line in Coconut source)
    __slots__ = ("source", "target", "events", "saved", "sequences", "decoder", "_wake")  #211 (line in Coconut source)

    def __init__(self, source: T.Any, target: T.Any) -> None:  #213 (line in Coconut source)
        self.source = source  # NOQA (a terminal's state)  #214 (line in Coconut source)
        self.target = target  # NOQA (a terminal's state)  #215 (line in Coconut source)
        self.events: _queue.SimpleQueue[_Event] = _queue.SimpleQueue()  # NOQA (a terminal's state)  #216 (line in Coconut source)
        self.saved: T.Tuple[Key, ...] = ()  # NOQA (a terminal's state)  #217 (line in Coconut source)
        self.sequences: T.Mapping[str, Key] = _sequences  # NOQA (a terminal's state)  #218 (line in Coconut source)
        self.decoder = _codecs.getincrementaldecoder("utf-8")("replace")  # NOQA (a terminal's state)  #219 (line in Coconut source)
        self._wake = _os.pipe()  # NOQA (a terminal's state)  #220 (line in Coconut source)


    def size(self) -> (_coconut.typing.Tuple[int, int]):  #222 (line in Coconut source)
        """Its width and height."""  #223 (line in Coconut source)
        try:  #224 (line in Coconut source)
            width, height = _os.get_terminal_size(self.target.fileno())  #225 (line in Coconut source)
        except (OSError, ValueError):  #226 (line in Coconut source)
            return (80, 24)  #227 (line in Coconut source)
        return (width, height) if width > 2 and height > 2 else (80, 24)  #228 (line in Coconut source)


    def write(self, text: str) -> None:  #230 (line in Coconut source)
        self.target.write(text)  #231 (line in Coconut source)
        self.target.flush()  #232 (line in Coconut source)


    def printAbove(self, text: str) -> Unit:  #234 (line in Coconut source)
        """Print something above the line that's being edited, or once one is; any thread can."""  #235 (line in Coconut source)
        self.tell(_Print(text))  #236 (line in Coconut source)
        return ()  #237 (line in Coconut source)


    def tell(self, event: _Event) -> None:  #239 (line in Coconut source)
        self.events.put(event)  #240 (line in Coconut source)
        _os.write(self._wake[1], b"\0")  #241 (line in Coconut source)


    def _ready(self, timeout: _coconut.typing.Optional[float]) -> T.List[int]:  #243 (line in Coconut source)
        return _select.select([self.source.fileno(), self._wake[0]], [], [], timeout)[0]  #244 (line in Coconut source)


    def _has_input(self, timeout: float) -> bool:  #246 (line in Coconut source)
        return self.source.fileno() in self._ready(timeout)  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def _read(self) -> str:  #248 (line in Coconut source)
        data = _os.read(self.source.fileno(), 4096)  #249 (line in Coconut source)
        if not data:  #250 (line in Coconut source)
            raise EOFError("the terminal was closed")  #251 (line in Coconut source)
        return _coconut_tail_call_of(self.decoder.decode)(data)  #252 (line in Coconut source)


    def _wait(self) -> None:  #254 (line in Coconut source)
        while _interruptible_point() or not self._ready(0.05):  #255 (line in Coconut source)
            pass  #256 (line in Coconut source)
        if self._wake[0] in self._ready(0):  #257 (line in Coconut source)
            _os.read(self._wake[0], 4096)  #258 (line in Coconut source)


    @_coconut_tco  #260 (line in Coconut source)
    def _keys_from(self, text: str, timeout: float) -> T.Tuple[Key, ...]:  #260 (line in Coconut source)
        """The keys in text and whatever comes right after it, waiting for the rest of an escape sequence."""  #261 (line in Coconut source)
        while True:  #260 (line in Coconut source)
            if self._has_input(timeout if self._is_unfinished(text) else 0):  #262 (line in Coconut source)
                _coconut_tre_method_0 = self._keys_from  #263 (line in Coconut source)
                try:  #263 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #263 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #263 (line in Coconut source)
                    _coconut_tre_check_0 = False  #263 (line in Coconut source)
                if _coconut_tre_check_0:  #263 (line in Coconut source)
                    (text, timeout,) = (text + self._read(), timeout,)  #263 (line in Coconut source)
                    continue  #263 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(text + self._read(), timeout)  #263 (line in Coconut source)

            return _coconut_tail_call_of(lexKeys)(self.sequences, text)  #264 (line in Coconut source)
            return None  #260 (line in Coconut source)

    global _coconut_recursive_func_1  #260 (line in Coconut source)
    _coconut_recursive_func_1 = _keys_from  #260 (line in Coconut source)


    def _is_unfinished(self, text: str) -> bool:  #266 (line in Coconut source)
        return not text or any((_is_partial(self.sequences, text[i:]) for i in [text.rfind("\x1b"),] if i >= 0))  #267 (line in Coconut source)


    @_coconut_tco  #269 (line in Coconut source)
    def next_event(self, prefs: Prefs) -> _coconut.typing.Union[_Event, T.Tuple[Key, ...]]:  #269 (line in Coconut source)
        """The next keys, or the next event."""  #270 (line in Coconut source)
        while True:  #269 (line in Coconut source)
            if self.saved:  #271 (line in Coconut source)
                keys = self.saved  #272 (line in Coconut source)
                self.saved = ()  # NOQA (a terminal's state)  #273 (line in Coconut source)
                return keys  #274 (line in Coconut source)
            if not self.events.empty():  #275 (line in Coconut source)
                return _coconut_tail_call_of(self.events.get)()  #276 (line in Coconut source)
            self._wait()  #277 (line in Coconut source)
            if self.events.empty() and self._has_input(0):  #281 (line in Coconut source)
                return tuple(  #278 (line in Coconut source)
                    (key for pressed in self._keys_from(self._read(), prefs.keyseqTimeoutMs / 1000)  #279 (line in Coconut source)
                    for key in lookupKeyBinding(pressed, prefs)))  #280 (line in Coconut source)
            _coconut_tre_method_0 = self.next_event  #278 (line in Coconut source)
            try:  #278 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #278 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #281 (line in Coconut source)
                _coconut_tre_check_0 = False  #281 (line in Coconut source)
            if _coconut_tre_check_0:  #281 (line in Coconut source)
                continue  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(prefs)  #281 (line in Coconut source)
            return None  #269 (line in Coconut source)

    global _coconut_recursive_func_2  #269 (line in Coconut source)
    _coconut_recursive_func_2 = next_event  #269 (line in Coconut source)


    def close(self) -> None:  #283 (line in Coconut source)
        """Print what's still waiting to be."""  #284 (line in Coconut source)
        while not self.events.empty():  #285 (line in Coconut source)
            self._flush(self.events.get())  #286 (line in Coconut source)
        consume(map(_os.close, self._wake))  #287 (line in Coconut source)


    if TYPE_CHECKING:  #289 (line in Coconut source)
        @_coconut_tco  #289 (line in Coconut source)
        def _flush(self, event: _Event) -> None:  #289 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #289 (line in Coconut source)
    else:  #289 (line in Coconut source)
        @_coconut_tco  #289 (line in Coconut source)
        @_coconut_match_params('2 self, event', {"event": '_Event', "return": 'None'}, classdict=_coconut.locals())  #290 (line in Coconut source)
        def _flush(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #289 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #289 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #289 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
            if not _coconut_match_check_0:  #291 (line in Coconut source)
                if TYPE_CHECKING:  #291 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #291 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #291 (line in Coconut source)
                    self = _coconut_sentinel  #291 (line in Coconut source)
                    text = _coconut_sentinel  #291 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #291 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #291 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #291 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _Print):  #291 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Print and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Print, '_Print', 1)  #291 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #291 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_3[0]  #291 (line in Coconut source)
                            if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                _coconut_match_check_0 = True  #291 (line in Coconut source)
                if _coconut_match_check_0:  #291 (line in Coconut source)
                    self = _coconut_match_set_name_self  #291 (line in Coconut source)
                    text = _coconut_match_set_name_text  #291 (line in Coconut source)

                    return _coconut_tail_call_of(self.write)(text + "\n")  #291 (line in Coconut source)

            if not _coconut_match_check_0:  #292 (line in Coconut source)
                if TYPE_CHECKING:  #292 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #292 (line in Coconut source)
                if _coconut_match_args_len == 2:  #292 (line in Coconut source)
                    if not _coconut_match_kwargs:  #292 (line in Coconut source)
                        _coconut_match_check_0 = True  #292 (line in Coconut source)
                if _coconut_match_check_0:  #292 (line in Coconut source)

                    return None  #292 (line in Coconut source)


            if _coconut_match_check_0 is False:  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _flush:', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)




    def enter(self, prefs: Prefs) -> T.Any:  #294 (line in Coconut source)
        """Read keys as they're pressed, without showing them; returns what leave needs to undo that."""  #295 (line in Coconut source)
        fd = self.source.fileno()  #296 (line in Coconut source)
        before = _termios.tcgetattr(fd)  #297 (line in Coconut source)
        iflag, oflag, cflag, lflag, ispeed, ospeed, chars = _termios.tcgetattr(fd)  #298 (line in Coconut source)
        local = lflag & ~(_termios.ECHO | _termios.ICANON | _termios.IEXTEN)  #299 (line in Coconut source)
        special = [{_termios.VMIN: 1, _termios.VTIME: 0}.get(i, c) for i, c in enumerate(chars)]  #300 (line in Coconut source)
        _termios.tcsetattr(fd, _termios.TCSADRAIN, T.cast(T.Any, [  #301 (line in Coconut source)
            (iflag | _termios.ICRNL) & ~_termios.IXON, oflag, cflag, local, ispeed, ospeed, special]))  #302 (line in Coconut source)
        self.sequences = {**_sequences, **{chars[_termios.VERASE].decode("latin-1"): simpleKey(Backspace())}, **{chars[_termios.VKILL].decode("latin-1"): simpleKey(KillLine())}, **{sequence: key for term, sequence, key in prefs.customKeySequences if term in (Nothing(), Just(_os.environ.get("TERM", "")))}}  # NOQA (a terminal's state)  #304 (line in Coconut source)
        return (before, self._watch_size())  #313 (line in Coconut source)


    @_coconut_tco  #315 (line in Coconut source)
    def _watch_size(self) -> T.Any:  #315 (line in Coconut source)
        """Python only lets the main thread have handlers for signals."""  #316 (line in Coconut source)
        if (_threading.current_thread() is _threading.main_thread()):  #318 (line in Coconut source)
            return _coconut_tail_call_of(_signal.signal)(_signal.SIGWINCH, lambda _signum, _frame: self.tell(_Resize()))  #317 (line in Coconut source)
        return None  #317 (line in Coconut source)


    def leave(self, state: T.Any) -> None:  #321 (line in Coconut source)
        before, handler = state  #322 (line in Coconut source)
        if handler is not None:  #323 (line in Coconut source)
            _signal.signal(_signal.SIGWINCH, handler)  #324 (line in Coconut source)
        _termios.tcsetattr(self.source.fileno(), _termios.TCSADRAIN, before)  #325 (line in Coconut source)


# Running commands:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #325 (line in Coconut source)

class Waiting(_coconut.typing.NamedTuple("Waiting", [("shown", 'LineChars'), ("editor", 'Editor'), ("line", '(_coconut.typing.Tuple[str, str])'), ("next", '_coconut.typing.Callable[[T.Any], CmdM[T.Any]]'), ("keys", 'T.Tuple[Key, ...]')])):  #331 (line in Coconut source)
    """A command that needs to know how the line can be completed."""  #332 (line in Coconut source)


    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ('shown', 'editor', 'line', 'next', 'keys')  #331 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        shown: LineChars  #331 (line in Coconut source)
        editor: Editor  #331 (line in Coconut source)
        line: (_coconut.typing.Tuple[str, str])  #331 (line in Coconut source)
        next: _coconut.typing.Callable[[T.Any], CmdM[T.Any]]  #331 (line in Coconut source)
        keys: T.Tuple[Key, ...]  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shown, editor, line, next, keys,) = _coconut.data_field_getters(5)  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shown', 'editor', 'line', 'next', 'keys'))  #331 (line in Coconut source)

class Done(_coconut.typing.NamedTuple("Done", [("value", 'T.Any'), ("editor", 'Editor')])):  #335 (line in Coconut source)
    """What a command returned, once the cursor is after the line."""  #336 (line in Coconut source)


    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ('value', 'editor')  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        value: T.Any  #335 (line in Coconut source)
        editor: Editor  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, editor,) = _coconut.data_field_getters(2)  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'editor'))  #335 (line in Coconut source)

if TYPE_CHECKING:  #339 (line in Coconut source)
    def _ring(prefs: Prefs) -> str:  #339 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    @_coconut_match_params('1 prefs', {"prefs": 'Prefs', "return": 'str'})  #339 (line in Coconut source)
    def _ring(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #339 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        if not _coconut_match_check_1:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Prefs):  #341 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prefs, 'Prefs', 0, ('bellStyle',), dubstar=True)  #341 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #341 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_4, 'bellStyle', _coconut_sentinel)  #341 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.dict((_coconut_match_temp_8, _coconut.getattr(obj, _coconut_match_temp_8)) for obj, obj_args in ((_coconut_match_temp_4, _coconut.getattr(_coconut_match_temp_4 if _coconut_is_data_type(Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_8 in obj_args[0:] if _coconut_match_temp_8 not in ('bellStyle',))  #341 (line in Coconut source)
                        if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_6, AudibleBell)):  #341 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, AudibleBell, 'AudibleBell', 0)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #341 (line in Coconut source)
                                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                    _coconut_match_check_1 = True  #341 (line in Coconut source)
            if _coconut_match_check_1:  #341 (line in Coconut source)

                return "\a"  #341 (line in Coconut source)

        if not _coconut_match_check_1:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Prefs):  #342 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Prefs, 'Prefs', 0, ('bellStyle',), dubstar=True)  #342 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #342 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_10, 'bellStyle', _coconut_sentinel)  #342 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.dict((_coconut_match_temp_14, _coconut.getattr(obj, _coconut_match_temp_14)) for obj, obj_args in ((_coconut_match_temp_10, _coconut.getattr(_coconut_match_temp_10 if _coconut_is_data_type(Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_14 in obj_args[0:] if _coconut_match_temp_14 not in ('bellStyle',))  #342 (line in Coconut source)
                        if (_coconut_match_temp_12 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_12, VisualBell)):  #342 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, VisualBell, 'VisualBell', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #342 (line in Coconut source)
                                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                    _coconut_match_check_1 = True  #342 (line in Coconut source)
            if _coconut_match_check_1:  #342 (line in Coconut source)

                return "\x1b[?5h\x1b[?5l"  #342 (line in Coconut source)

        if not _coconut_match_check_1:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                    _coconut_match_check_1 = True  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)

                return ""  #343 (line in Coconut source)



        if _coconut_match_check_1 is False:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ring:', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)




if TYPE_CHECKING:  #346 (line in Coconut source)
    def _drawn(effect: Effect, prefix: Prefix, shown: LineChars, editor: Editor) -> (_coconut.typing.Tuple[str, LineChars]):  #346 (line in Coconut source)
        """What to send to the terminal for an effect, and the line that's shown after it."""  #346 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #346 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(effect: Effect, prefix: Prefix, shown: LineChars, editor: Editor) -> None:  #346 (line in Coconut source)
        if _coconut.isinstance(effect, _coconut.unhandled_data_type(LineChange, 1)[0] or LineChange) or _coconut.isinstance(effect, _coconut.unhandled_data_type(ClearScreen, 0)[0] or ClearScreen) or _coconut.isinstance(effect, _coconut.unhandled_data_type(PrintLines, 1)[0] or PrintLines) or _coconut.isinstance(effect, _coconut.unhandled_data_type(RingBell, 0)[0] or RingBell):  #346 (line in Coconut source)
            pass  #346 (line in Coconut source)
        else:  #346 (line in Coconut source)
            _coconut.match_must_be_total(effect)  #346 (line in Coconut source)

else:  #346 (line in Coconut source)
    @_coconut_match_params('1 effect, prefix, shown, editor', {"effect": 'Effect', "prefix": 'Prefix', "shown": 'LineChars', "editor": 'Editor', "return": '(_coconut.typing.Tuple[str, LineChars])'})  #346 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)
        """What to send to the terminal for an effect, and the line that's shown after it."""  #346 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #346 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #346 (line in Coconut source)
        if not _coconut_match_check_2:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #349 (line in Coconut source)
                change = _coconut_sentinel  #349 (line in Coconut source)
                prefix = _coconut_sentinel  #349 (line in Coconut source)
                shown = _coconut_sentinel  #349 (line in Coconut source)
                editor = _coconut_sentinel  #349 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prefix")  #349 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #349 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, LineChange):  #349 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_16, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_17  #349 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_18  #349 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_19  #349 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #349 (line in Coconut source)
                        _coconut_match_set_name_change = _coconut_match_temp_20[0]  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_match_check_2:  #349 (line in Coconut source)
                change = _coconut_match_set_name_change  #349 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #349 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #349 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #349 (line in Coconut source)

                line = change(prefix)  #350 (line in Coconut source)
                return (drawLineDiff(editor.size[0], shown, line), line)  #351 (line in Coconut source)

        if not _coconut_match_check_2:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #352 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #352 (line in Coconut source)
                shown = _coconut_sentinel  #352 (line in Coconut source)
                editor = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #352 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #352 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ClearScreen):  #352 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, ClearScreen, 'ClearScreen', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_22  #352 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_23  #352 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_2 = True  #352 (line in Coconut source)
            if _coconut_match_check_2:  #352 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #352 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #352 (line in Coconut source)

                return ("\x1b[H\x1b[2J" + drawLineDiff(editor.size[0], _no_line, shown), shown)  #353 (line in Coconut source)

        if not _coconut_match_check_2:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #354 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #354 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #354 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #354 (line in Coconut source)
                lines = _coconut_sentinel  #354 (line in Coconut source)
                shown = _coconut_sentinel  #354 (line in Coconut source)
                editor = _coconut_sentinel  #354 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #354 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintLines):  #354 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, PrintLines, 'PrintLines', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_26  #354 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_27  #354 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_28[0]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_2 = True  #354 (line in Coconut source)
            if _coconut_match_check_2:  #354 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #354 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #354 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #354 (line in Coconut source)

                return ("".join((  #354 (line in Coconut source)
                    _next_line(editor.size[0], shown) if shown != _no_line else "",  #355 (line in Coconut source)
                    *(line + "\n" for line in lines),  #356 (line in Coconut source)
                    drawLineDiff(editor.size[0], _no_line, shown)))  #357 (line in Coconut source)
                    , shown)  #358 (line in Coconut source)

        if not _coconut_match_check_2:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #359 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #359 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #359 (line in Coconut source)
                shown = _coconut_sentinel  #359 (line in Coconut source)
                editor = _coconut_sentinel  #359 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #359 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #359 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, RingBell):  #359 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, RingBell, 'RingBell', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_30  #359 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_31  #359 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_2 = True  #359 (line in Coconut source)
            if _coconut_match_check_2:  #359 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #359 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #359 (line in Coconut source)

                return (_ring(editor.prefs), shown)  #359 (line in Coconut source)



        if _coconut_match_check_2 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn:', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)




if TYPE_CHECKING:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    def _handle(event: _Event, terminal: Terminal, shown: LineChars, editor: Editor) -> Editor:  #362 (line in Coconut source)
        """Handle what happened while the line was shown; returns the editor, which knows the terminal's size."""  #362 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #362 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(event: _Event, terminal: Terminal, shown: LineChars, editor: Editor) -> None:  #362 (line in Coconut source)
        if _coconut.isinstance(event, _Print) or _coconut.isinstance(event, _Resize):  #362 (line in Coconut source)
            pass  #362 (line in Coconut source)
        else:  #362 (line in Coconut source)
            _coconut.match_must_be_total(event)  #362 (line in Coconut source)

else:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    @_coconut_match_params('1 event, terminal, shown, editor', {"event": '_Event', "terminal": 'Terminal', "shown": 'LineChars', "editor": 'Editor', "return": 'Editor'})  #363 (line in Coconut source)
    def _handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)
        """Handle what happened while the line was shown; returns the editor, which knows the terminal's size."""  #362 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #362 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #362 (line in Coconut source)
        if not _coconut_match_check_3:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_terminal = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #365 (line in Coconut source)
                text = _coconut_sentinel  #365 (line in Coconut source)
                terminal = _coconut_sentinel  #365 (line in Coconut source)
                shown = _coconut_sentinel  #365 (line in Coconut source)
                editor = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("terminal" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("terminal")  #365 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #365 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, _Print):  #365 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Print and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, _Print, '_Print', 1)  #365 (line in Coconut source)
                    _coconut_match_set_name_terminal = _coconut_match_temp_34  #365 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_35  #365 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_36  #365 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_37[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)
                text = _coconut_match_set_name_text  #365 (line in Coconut source)
                terminal = _coconut_match_set_name_terminal  #365 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #365 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #365 (line in Coconut source)

                width = editor.size[0]  #366 (line in Coconut source)
                terminal.write("".join((  #367 (line in Coconut source)
                    drawLineDiff(width, shown, _no_line),  #368 (line in Coconut source)
                    *(line + "\n" for line in text.splitlines()),  #369 (line in Coconut source)
                    drawLineDiff(width, _no_line, shown))))  #370 (line in Coconut source)
                return editor  #372 (line in Coconut source)

        if not _coconut_match_check_3:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #373 (line in Coconut source)
                _coconut_match_set_name_terminal = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_sentinel  #373 (line in Coconut source)
                terminal = _coconut_sentinel  #373 (line in Coconut source)
                shown = _coconut_sentinel  #373 (line in Coconut source)
                editor = _coconut_sentinel  #373 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("terminal" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("terminal")  #373 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #373 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #373 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _Resize):  #373 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _Resize and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, _Resize, '_Resize', 0)  #373 (line in Coconut source)
                    _coconut_match_set_name_terminal = _coconut_match_temp_39  #373 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_40  #373 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_41  #373 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_3 = True  #373 (line in Coconut source)
            if _coconut_match_check_3:  #373 (line in Coconut source)
                terminal = _coconut_match_set_name_terminal  #373 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #373 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #373 (line in Coconut source)

                size = terminal.size()  #374 (line in Coconut source)
                if size != editor.size:  #375 (line in Coconut source)
                    terminal.write(drawLineDiff(editor.size[0], shown, _no_line) + drawLineDiff(size[0], _no_line, shown))  #376 (line in Coconut source)
                return _coconut_tail_call_of(editor._replace)(size=size)  #377 (line in Coconut source)



        if _coconut_match_check_3 is False:  #362 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle:', _coconut_match_args, _coconut_match_kwargs)  #362 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def runCommand(  #380 (line in Coconut source)
    terminal: Terminal,  #381 (line in Coconut source)
    prefix: Prefix,  #382 (line in Coconut source)
    shown: LineChars,  #383 (line in Coconut source)
    command: CmdM[T.Any],  #384 (line in Coconut source)
    editor: Editor,  #385 (line in Coconut source)
    keys: T.Tuple[Key, ...]=(),  #386 (line in Coconut source)
    ) -> _coconut.typing.Union[Done, Waiting]:  #387 (line in Coconut source)
    """
    Run a command until it's done, or needs a completion. The keys are ones
    that were pressed, but haven't been used, which are kept for the next
    line if it's done before it uses them.
    """  #392 (line in Coconut source)

    @_coconut_tco  #394 (line in Coconut source)
    def go_on(next_: CmdM[T.Any], now: LineChars, then: Editor, left: T.Tuple[Key, ...]) -> _coconut.typing.Union[Done, Waiting]:  #394 (line in Coconut source)
        return _coconut_tail_call_of(runCommand)(terminal, prefix, now, next_, then, left)  #395 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None, lambda: {"CmdM": lambda: CmdM, "T": lambda: T, "LineChars": lambda: LineChars, "Editor": lambda: Editor, "Key": lambda: Key, "_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting})  #394 (line in Coconut source)


    _coconut_case_match_to_1 = command  #397 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #398 (line in Coconut source)
    if TYPE_CHECKING:  #398 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #398 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #398 (line in Coconut source)
        value = _coconut_sentinel  #398 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Result):  #398 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_1, Result, 'Result', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #398 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_43[0]  #398 (line in Coconut source)
            _coconut_case_match_check_1 = True  #398 (line in Coconut source)
    if _coconut_case_match_check_1:  #398 (line in Coconut source)
        value = _coconut_match_set_name_value  #398 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #398 (line in Coconut source)
        terminal.saved = keys + terminal.saved  # NOQA (a terminal's state)  #399 (line in Coconut source)
        terminal.write(_next_line(editor.size[0], shown))  #400 (line in Coconut source)
        return Done(value, editor)  #401 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #402 (line in Coconut source)
            _coconut_match_set_name_latest = _coconut_sentinel  #402 (line in Coconut source)
            latest = _coconut_sentinel  #402 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DoEffect):  #402 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_1, DoEffect, 'DoEffect', 2)  # type: _coconut_matched_fields  #402 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #402 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_temp_44[0]  #402 (line in Coconut source)
                _coconut_match_set_name_latest = _coconut_match_temp_44[1]  #402 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_temp_44[1]  #402 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, LineChange)) and (_coconut.isinstance(_coconut_match_temp_46, DoEffect)):  #402 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, DoEffect, 'DoEffect', 2)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #402 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #402 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, LineChange):  #402 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #402 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_1:  #402 (line in Coconut source)
            latest = _coconut_match_set_name_latest  #402 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #402 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(latest, shown, editor, keys)  #403 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #404 (line in Coconut source)
            _coconut_match_set_name_what = _coconut_sentinel  #404 (line in Coconut source)
            _coconut_match_set_name_next_ = _coconut_sentinel  #404 (line in Coconut source)
            what = _coconut_sentinel  #404 (line in Coconut source)
            next_ = _coconut_sentinel  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DoEffect):  #404 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_1, DoEffect, 'DoEffect', 2)  # type: _coconut_matched_fields  #404 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #404 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_temp_51[0]  #404 (line in Coconut source)
                _coconut_match_set_name_next_ = _coconut_match_temp_51[1]  #404 (line in Coconut source)
                _coconut_case_match_check_1 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_1:  #404 (line in Coconut source)
            what = _coconut_match_set_name_what  #404 (line in Coconut source)
            next_ = _coconut_match_set_name_next_  #404 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #404 (line in Coconut source)
            text, line = _drawn(what, prefix, shown, editor)  #405 (line in Coconut source)
            terminal.write(text)  #406 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(next_, line, editor, keys)  #407 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #408 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #408 (line in Coconut source)
            func = _coconut_sentinel  #408 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Edit):  #408 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_1, Edit, 'Edit', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #408 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52[0]  #408 (line in Coconut source)
                _coconut_case_match_check_1 = True  #408 (line in Coconut source)
        if _coconut_case_match_check_1:  #408 (line in Coconut source)
            func = _coconut_match_set_name_func  #408 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #408 (line in Coconut source)
            edited, changed = func(editor)  #409 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(edited, shown, changed, keys)  #410 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #411 (line in Coconut source)
            _coconut_match_set_name_partly = _coconut_sentinel  #411 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #411 (line in Coconut source)
            partly = _coconut_sentinel  #411 (line in Coconut source)
            cont = _coconut_sentinel  #411 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Complete):  #411 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_1, Complete, 'Complete', 2)  # type: _coconut_matched_fields  #411 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #411 (line in Coconut source)
                _coconut_match_set_name_partly = _coconut_match_temp_53[0]  #411 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_53[1]  #411 (line in Coconut source)
                _coconut_case_match_check_1 = True  #411 (line in Coconut source)
        if _coconut_case_match_check_1:  #411 (line in Coconut source)
            partly = _coconut_match_set_name_partly  #411 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #411 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #411 (line in Coconut source)
            return Waiting(shown, editor, partly, cont, keys)  #412 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #413 (line in Coconut source)
            try: assert not _coconut.isinstance(command, (_coconut.unhandled_data_type(Result, 1)[0] or Result, _coconut.unhandled_data_type(DoEffect, 2)[0] or DoEffect, _coconut.unhandled_data_type(Edit, 1)[0] or Edit, _coconut.unhandled_data_type(Complete, 2)[0] or Complete))  #413 (line in Coconut source)
            finally: pass  #413 (line in Coconut source)
            _coconut_match_set_name_actions = _coconut_sentinel  #413 (line in Coconut source)
            actions = _coconut_sentinel  #413 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, GetKey):  #413 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_1, GetKey, 'GetKey', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #413 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_54[0]  #413 (line in Coconut source)
                _coconut_case_match_check_1 = True  #413 (line in Coconut source)
        if _coconut_case_match_check_1:  #413 (line in Coconut source)
            actions = _coconut_match_set_name_actions  #413 (line in Coconut source)
        if _coconut_case_match_check_1 and not (keys):  #413 (line in Coconut source)
            _coconut_case_match_check_1 = False  #413 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                try: assert _coconut.isinstance(command, GetKey)  #413 (line in Coconut source)
                finally: pass  #413 (line in Coconut source)
                assert keys  #413 (line in Coconut source)
            return _coconut_tail_call_of(_press)(actions, keys, command, lambda action, left: go_on(action, shown, editor, left))  #414 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #415 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, GetKey):  #415 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_1, GetKey, 'GetKey', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #415 (line in Coconut source)
                _coconut_case_match_check_1 = True  #415 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                try: assert _coconut.isinstance(command, GetKey)  #415 (line in Coconut source)
                finally: pass  #415 (line in Coconut source)
            event = _next_event(terminal, shown, editor)  #416 (line in Coconut source)
            if (isinstance)(event, tuple) and not (isinstance)(event, _Event):  #417 (line in Coconut source)
                return _coconut_tail_call_of(go_on)(command, shown, editor, event)  #417 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(command, shown, _handle(event, terminal, shown, editor), ())  #418 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #397 (line in Coconut source)
        if TYPE_CHECKING:  #397 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #397 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Result, 1)[0] or Result) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DoEffect, 2)[0] or DoEffect) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Edit, 1)[0] or Edit) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Complete, 2)[0] or Complete) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(GetKey, 1)[0] or GetKey):  #397 (line in Coconut source)
                _coconut.match_already_handled()  #397 (line in Coconut source)
            else:  #397 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #397 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #397 (line in Coconut source)
            try: assert not _coconut.isinstance(command, _coconut.unhandled_data_type(GetKey, 1)[0] or GetKey)  #397 (line in Coconut source)
            finally: pass  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommand)  #380 (line in Coconut source)


def _next_event(terminal: Terminal, shown: LineChars, editor: Editor) -> T.Any:  #422 (line in Coconut source)
    """The next event; if there's an exception instead, it's shown below the line."""  #423 (line in Coconut source)
    try:  #424 (line in Coconut source)
        return terminal.next_event(editor.prefs)  #425 (line in Coconut source)
    except BaseException:  #426 (line in Coconut source)
        terminal.write(_next_line(editor.size[0], shown))  #427 (line in Coconut source)
        raise  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_event)  #422 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def _press(  #431 (line in Coconut source)
    actions: KeyMap[CmdM[T.Any]],  #432 (line in Coconut source)
    keys: T.Tuple[Key, ...],  #433 (line in Coconut source)
    command: CmdM[T.Any],  #434 (line in Coconut source)
    go_on: _coconut.typing.Callable[[CmdM[T.Any], T.Tuple[Key, ...]], _coconut.typing.Union[Done, Waiting]],  #435 (line in Coconut source)
    ) -> _coconut.typing.Union[Done, Waiting]:  #436 (line in Coconut source)
    _coconut_case_match_to_2 = actions.lookupKM(keys[0])  #437 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_match_set_name_consumed = _coconut_sentinel  #438 (line in Coconut source)
        _coconut_match_set_name_action = _coconut_sentinel  #438 (line in Coconut source)
        consumed = _coconut_sentinel  #438 (line in Coconut source)
        action = _coconut_sentinel  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #438 (line in Coconut source)
        _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_56 is not None:  #438 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_match_temp_56[0]  #438 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2):  #438 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_match_temp_57[0]  #438 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_57[1]  #438 (line in Coconut source)
                _coconut_case_match_check_2 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_2:  #438 (line in Coconut source)
        consumed = _coconut_match_set_name_consumed  #438 (line in Coconut source)
        action = _coconut_match_set_name_action  #438 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #438 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((consumed, action)) = go_on(action, keys[1:] if consumed else keys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #438 (line in Coconut source)
        return _coconut_tail_call_of(go_on)(action, keys[1:] if consumed else keys)  #438 (line in Coconut source)
    return _coconut_tail_call_of(go_on)(DoEffect(RingBell(), command), keys[1:])  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_press)  #431 (line in Coconut source)


__all__ = [  #442 (line in Coconut source)
    "hasTermios",  #443 (line in Coconut source)
    "Interrupt",  #444 (line in Coconut source)
    "drawLineDiff",  #445 (line in Coconut source)
    "lexKeys",  #446 (line in Coconut source)
    "Terminal",  #447 (line in Coconut source)
    "Waiting",  #448 (line in Coconut source)
    "Done",  #449 (line in Coconut source)
    "runCommand"]  #450 (line in Coconut source)
