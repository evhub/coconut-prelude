#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8fcd0af7

# Compiled with Coconut version 3.4.0-post_dev141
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
from prelude.System.Console.Haskeline.Prefs import AudibleBell  #61 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  #61 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import VisualBell  #61 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import lookupKeyBinding  #61 (line in Coconut source)

try:  #68 (line in Coconut source)
    import termios as _termios  #69 (line in Coconut source)
except ImportError:  #70 (line in Coconut source)
    _termios = T.cast(T.Any, None)  # (there isn't one on Windows)  #71 (line in Coconut source)


#: Can keys be read one at a time?
hasTermios = _termios is not None  #75 (line in Coconut source)


class Interrupt(Exception):  #78 (line in Coconut source)
    """
    data Interrupt = Interrupt deriving (Show, Eq); instance Exception Interrupt
    -- control-C was pressed, in withInterrupt
    """  #82 (line in Coconut source)


# Drawing. Where everything is on the screen follows from the line that's
#  shown and the terminal's width, so all of this is functions of those.

if TYPE_CHECKING:  #88 (line in Coconut source)
    _Position = _coconut.TypeAliasType("_Position", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _Position = _coconut_type_alias('_Position', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #88 (line in Coconut source)



def _advance(width: int, position: _Position, grapheme: str) -> _Position:  #91 (line in Coconut source)
    """Where the next grapheme goes, after one (which goes on the next row if it doesn't fit)."""  #92 (line in Coconut source)
    row, column = position  #93 (line in Coconut source)
    size = graphemeWidth(grapheme)  #94 (line in Coconut source)
    after = column + size  #95 (line in Coconut source)
    return (  #96 (line in Coconut source)
        (row + 1, size)  #97 (line in Coconut source)
        if after > width  #98 (line in Coconut source)
        else (row + 1, 0)  #99 (line in Coconut source)
        if after == width and size  #100 (line in Coconut source)
        else (row, after))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #91 (line in Coconut source)


def _position(width: int, graphemes: _coconut.typing.Iterable[str]) -> _Position:  #105 (line in Coconut source)
    return reduce(  #105 (line in Coconut source)
        _coconut_partial(_advance, width), graphemes, (0, 0))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #105 (line in Coconut source)


def _move(start: _Position, end: _Position) -> str:  #110 (line in Coconut source)
    down, right = end[0] - start[0], end[1] - start[1]  #111 (line in Coconut source)
    if not down:  #112 (line in Coconut source)
        return f"\x1b[{right}C" if right > 0 else f"\x1b[{-right}D" if right else ""  #113 (line in Coconut source)
    return (  #114 (line in Coconut source)
        "\r"  #115 (line in Coconut source)
        + (f"\x1b[{-down}A" if down < 0 else "\n" * down)  #116 (line in Coconut source)
        + (f"\x1b[{end[1]}C" if end[1] else ""))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #110 (line in Coconut source)


def _written(width: int, before: Graphemes, graphemes: Graphemes) -> str:  #121 (line in Coconut source)
    """Graphemes, after others; if they end at the right margin, this goes on to the next row, as _position does."""  #122 (line in Coconut source)
    ends_at_margin = graphemes and _position(width, before + graphemes)[1] == 0  #123 (line in Coconut source)
    return graphemesToString(graphemes) + (" \r" if ends_at_margin else "")  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #121 (line in Coconut source)


def _common(xs: Graphemes, ys: Graphemes) -> int:  #127 (line in Coconut source)
    return next((i for i, (x, y) in enumerate(zip(xs, ys)) if x != y), min(len(xs), len(ys)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #127 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def drawLineDiff(width: int, old: LineChars, new: LineChars) -> str:  #131 (line in Coconut source)
    """
    drawLineDiff :: Term m => LineChars -> LineChars -> m ()
    -- what to send to the terminal to show a line in place of another
    """  #135 (line in Coconut source)
    before, line = old[0], old[0] + old[1]  #136 (line in Coconut source)
    new_before, new_line = new[0], new[0] + new[1]  #137 (line in Coconut source)
    if line == new_line:  #138 (line in Coconut source)
        return _coconut_tail_call_of(_move)(_position(width, before), _position(width, new_before))  #139 (line in Coconut source)
    same = min(_common(line, new_line), len(before))  #140 (line in Coconut source)
    end, new_end = _position(width, line), _position(width, new_line)  #141 (line in Coconut source)
    return "".join((  #142 (line in Coconut source)
        _move(_position(width, before), _position(width, new_line[:same])),  #143 (line in Coconut source)
        _written(width, new_line[:same], new_line[same:]),  #144 (line in Coconut source)
        "\x1b[J" if new_end < end else "",  #145 (line in Coconut source)
        _move(new_end, _position(width, new_before))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawLineDiff)  #131 (line in Coconut source)


_no_line: LineChars = ((), ())  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


def _next_line(width: int, shown: LineChars) -> str:  #153 (line in Coconut source)
    """What moves the cursor to the row after the line."""  #154 (line in Coconut source)
    return "\r" + "\n" * (  #155 (line in Coconut source)
        _position(width, shown[0] + shown[1])[0] - _position(width, shown[0])[0] + 1)  #156 (line in Coconut source)


# Keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #153 (line in Coconut source)


_sequences: T.Dict[str, Key] = {**{  #163 (line in Coconut source)
        start + end: simpleKey(key)  #165 (line in Coconut source)
        for start in ("\x1b[", "\x1bO")  #166 (line in Coconut source)
        for end, key in {  #167 (line in Coconut source)
            "A": UpKey(),  #168 (line in Coconut source)
            "B": DownKey(),  #169 (line in Coconut source)
            "C": RightKey(),  #170 (line in Coconut source)
            "D": LeftKey(),  #171 (line in Coconut source)
            "H": Home(),  #172 (line in Coconut source)
            "F": End()  #173 (line in Coconut source)
        }.items()}, **{  #174 (line in Coconut source)
        f"\x1b[{n}~": simpleKey(key)  #177 (line in Coconut source)
        for n, key in {  #178 (line in Coconut source)
            1: Home(),  #179 (line in Coconut source)
            3: Delete(),  #180 (line in Coconut source)
            4: End(),  #181 (line in Coconut source)
            5: PageUp(),  #182 (line in Coconut source)
            6: PageDown(),  #183 (line in Coconut source)
            7: Home(),  #184 (line in Coconut source)
            8: End(),  #185 (line in Coconut source)
            **dict(  #186 (line in Coconut source)
                zip(  #187 (line in Coconut source)
                    (11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 23, 24),  #188 (line in Coconut source)
                    map(FunKey, count(1))))  #189 (line in Coconut source)
        }.items()},  #192 (line in Coconut source)
    **{f"\x1bO{c}": simpleKey(FunKey(i)) for i, c in enumerate("PQRS", 1)}, **{  #194 (line in Coconut source)
        f"\x1b[{modifier}{end}": ctrlKey(simpleKey(key))  #196 (line in Coconut source)
        for modifier in ("1;5", "5", "O")  #197 (line in Coconut source)
        for end, key in {"C": RightKey(), "D": LeftKey()}.items()},  #198 (line in Coconut source)
    "\b": simpleKey(Backspace()),  #200 (line in Coconut source)
    "\x7f": simpleKey(Backspace()),  #201 (line in Coconut source)
    "\x15": simpleKey(KillLine())}  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


def _peel(sequences: T.Mapping[str, Key], text: str) -> Maybe[(_coconut.typing.Tuple[Key, str])]:  #206 (line in Coconut source)
    """The longest sequence that text starts with, and the rest of it."""  #207 (line in Coconut source)
    return next((  #208 (line in Coconut source)
            Just((sequences[text[:n]], text[n:]))  #210 (line in Coconut source)
            for n in range(max(_coconut.map(len, sequences)), 0, -1)  #211 (line in Coconut source)
            if text[:n] in sequences),  #212 (line in Coconut source)
        Nothing())  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peel)  #206 (line in Coconut source)


def _is_partial(sequences: T.Mapping[str, Key], text: str) -> bool:  #218 (line in Coconut source)
    return any(  #219 (line in Coconut source)
        (len(sequence) > len(text) and sequence.startswith(text) for sequence in sequences))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_partial)  #218 (line in Coconut source)


def _with_meta(keys: T.Tuple[Key, ...]) -> T.Tuple[Key, ...]:  #224 (line in Coconut source)
    return (metaKey(keys[0]), *keys[1:])  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_meta)  #224 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def lexKeys(  #229 (line in Coconut source)
    sequences: T.Mapping[str, Key],  #230 (line in Coconut source)
    text: str,  #231 (line in Coconut source)
    keys: T.Tuple[Key, ...]=()  #232 (line in Coconut source)
    ) -> T.Tuple[Key, ...]:  #233 (line in Coconut source)
    """
    lexKeys :: TreeMap Char Key -> [Char] -> [Key]
    -- (escape and then a key is what terminals send for the meta key and it)
    """  #237 (line in Coconut source)
    while True:  #229 (line in Coconut source)
        _coconut_case_match_to_0 = _peel(sequences, text)  #237 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #239 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #239 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #239 (line in Coconut source)
            key = _coconut.unmatched  #239 (line in Coconut source)
            rest = _coconut.unmatched  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #239 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #239 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #239 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #239 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_1[0]  #239 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #239 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_0:  #239 (line in Coconut source)
            key = _coconut_match_set_name_key  #239 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #239 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #239 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((key, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
            try:  #239 (line in Coconut source)
                _coconut_tre_check_0 = lexKeys is _coconut_recursive_func_0  #239 (line in Coconut source)
            except _coconut.NameError:  #239 (line in Coconut source)
                _coconut_tre_check_0 = False  #239 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #239 (line in Coconut source)
                (sequences, text, keys,) = (sequences, rest, (*keys, key),)  #239 (line in Coconut source)
                continue  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                return _coconut_tail_call_of(lexKeys)(sequences, rest, (*keys, key))  #239 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #240 (line in Coconut source)
            _coconut_case_match_check_0 = True  #240 (line in Coconut source)
            if _coconut_case_match_check_0 and not (len(text) > 1 and text[0] == "\x1b"):  #240 (line in Coconut source)
                _coconut_case_match_check_0 = False  #240 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #240 (line in Coconut source)
                if TYPE_CHECKING:  #240 (line in Coconut source)
                    assert len(text) > 1 and text[0] == "\x1b"  #240 (line in Coconut source)
                return (*keys, *_with_meta(lexKeys(sequences, text[1:])))  #241 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #242 (line in Coconut source)
            _coconut_case_match_check_0 = True  #242 (line in Coconut source)
            if _coconut_case_match_check_0 and not (text):  #242 (line in Coconut source)
                _coconut_case_match_check_0 = False  #242 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #242 (line in Coconut source)
                if TYPE_CHECKING:  #242 (line in Coconut source)
                    assert text  #242 (line in Coconut source)
                try:  #242 (line in Coconut source)
                    _coconut_tre_check_0 = lexKeys is _coconut_recursive_func_0  #242 (line in Coconut source)
                except _coconut.NameError:  #242 (line in Coconut source)
                    _coconut_tre_check_0 = False  #242 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #242 (line in Coconut source)
                    (sequences, text, keys,) = (sequences, text[1:], (*keys, simpleChar(text[0])),)  #242 (line in Coconut source)
                    continue  #242 (line in Coconut source)
                else:  #242 (line in Coconut source)
                    return _coconut_tail_call_of(lexKeys)(sequences, text[1:], (*keys, simpleChar(text[0])))  #242 (line in Coconut source)

        return keys  #243 (line in Coconut source)
        return None  #229 (line in Coconut source)





_coconut_recursive_func_0 = lexKeys  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexKeys)  #229 (line in Coconut source)


# Terminals:
class _coconut_union__Event(_coconut.union_base):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Print], _coconut.typing.Type[_Resize]], ...]]'  #249 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Event]]'  #249 (line in Coconut source)
    else:  #249 (line in Coconut source)
        _coconut_union_variants = ('_Print', '_Resize')  #249 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Event = _coconut.class_named(_coconut_py_str('_Event'))(_coconut_union__Event)  #249 (line in Coconut source)
class _Print(_coconut_union__Event, _coconut.NamedTuple("_Print", [("text", 'str')]), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('text',)  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        text: str  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #250 (line in Coconut source)
class _Resize(_coconut_union__Event, _coconut.collections.namedtuple("_Resize", ()), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ()  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)



if TYPE_CHECKING:  #249 (line in Coconut source)
    _Event: _coconut.typing.TypeAlias = _Print | _Resize  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    _coconut_union__Event.__union_variants__ = (_Print, _Resize)  #249 (line in Coconut source)
    _coconut_union__Event.__union__ = _coconut_union__Event  #249 (line in Coconut source)
    _Event = _coconut_union__Event  #249 (line in Coconut source)

class Terminal():  #254 (line in Coconut source)
    """
    A terminal whose keys are read one at a time. (Other threads can put
    events in its queue, and then write to its pipe, to wake up the one
    that's waiting for a key.)
    """  #259 (line in Coconut source)
    __slots__ = ("source", "target", "events", "saved", "sequences", "decoder", "_wake")  #260 (line in Coconut source)

    def __init__(self, source: T.Any, target: T.Any) -> None:  #262 (line in Coconut source)
        self.source = source  # NOQA (a terminal's state)  #263 (line in Coconut source)
        self.target = target  # NOQA (a terminal's state)  #264 (line in Coconut source)
        self.events: _queue.SimpleQueue[_Event] = _queue.SimpleQueue()  # NOQA (a terminal's state)  #265 (line in Coconut source)
        self.saved: T.Tuple[Key, ...] = ()  # NOQA (a terminal's state)  #266 (line in Coconut source)
        self.sequences: T.Mapping[str, Key] = _sequences  # NOQA (a terminal's state)  #267 (line in Coconut source)
        self.decoder = _codecs.getincrementaldecoder("utf-8")("replace")  # NOQA (a terminal's state)  #268 (line in Coconut source)
        self._wake = _os.pipe()  # NOQA (a terminal's state)  #269 (line in Coconut source)


    def size(self) -> (_coconut.typing.Tuple[int, int]):  #271 (line in Coconut source)
        """Its width and height."""  #272 (line in Coconut source)
        try:  #273 (line in Coconut source)
            width, height = _os.get_terminal_size(self.target.fileno())  #274 (line in Coconut source)
        except (OSError, ValueError):  #275 (line in Coconut source)
            return (80, 24)  #276 (line in Coconut source)
        return (width, height) if width > 2 and height > 2 else (80, 24)  #277 (line in Coconut source)


    def write(self, text: str) -> None:  #279 (line in Coconut source)
        self.target.write(text)  #280 (line in Coconut source)
        self.target.flush()  #281 (line in Coconut source)


    def printAbove(self, text: str) -> Unit:  #283 (line in Coconut source)
        """Print something above the line that's being edited, or once one is; any thread can."""  #284 (line in Coconut source)
        self.tell(_Print(text))  #285 (line in Coconut source)
        return ()  #286 (line in Coconut source)


    def tell(self, event: _Event) -> None:  #288 (line in Coconut source)
        self.events.put(event)  #289 (line in Coconut source)
        _os.write(self._wake[1], b"\0")  #290 (line in Coconut source)


    def _ready(self, timeout: _coconut.typing.Optional[float]) -> T.List[int]:  #292 (line in Coconut source)
        return _select.select([self.source.fileno(), self._wake[0]], [], [], timeout)[0]  #293 (line in Coconut source)


    def _has_input(self, timeout: float) -> bool:  #295 (line in Coconut source)
        return self.source.fileno() in self._ready(  #295 (line in Coconut source)
            timeout)  #296 (line in Coconut source)


    @_coconut_tco  #299 (line in Coconut source)
    def _read(self) -> str:  #299 (line in Coconut source)
        data = _os.read(self.source.fileno(), 4096)  #300 (line in Coconut source)
        if not data:  #301 (line in Coconut source)
            raise EOFError("the terminal was closed")  #302 (line in Coconut source)
        return _coconut_tail_call_of(self.decoder.decode)(data)  #303 (line in Coconut source)


    def _wait(self) -> None:  #305 (line in Coconut source)
        while _interruptible_point() or not self._ready(0.05):  #306 (line in Coconut source)
            pass  #307 (line in Coconut source)
        if self._wake[0] in self._ready(0):  #308 (line in Coconut source)
            _os.read(self._wake[0], 4096)  #309 (line in Coconut source)


    @_coconut_tco  #311 (line in Coconut source)
    def _keys_from(self, text: str, timeout: float) -> T.Tuple[Key, ...]:  #311 (line in Coconut source)
        """The keys in text and whatever comes right after it, waiting for the rest of an escape sequence."""  #312 (line in Coconut source)
        while True:  #311 (line in Coconut source)
            if self._has_input(timeout if self._is_unfinished(text) else 0):  #313 (line in Coconut source)
                _coconut_tre_method_0 = self._keys_from  #314 (line in Coconut source)
                try:  #314 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #314 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #314 (line in Coconut source)
                    _coconut_tre_check_0 = False  #314 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #314 (line in Coconut source)
                    (text, timeout,) = (text + self._read(), timeout,)  #314 (line in Coconut source)
                    continue  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(text + self._read(), timeout)  #314 (line in Coconut source)

            return _coconut_tail_call_of(lexKeys)(self.sequences, text)  #315 (line in Coconut source)
            return None  #311 (line in Coconut source)

    if not TYPE_CHECKING:  #311 (line in Coconut source)
        global _coconut_recursive_func_1  #311 (line in Coconut source)
        _coconut_recursive_func_1 = _keys_from  #311 (line in Coconut source)


    def _is_unfinished(self, text: str) -> bool:  #317 (line in Coconut source)
        return not text or any(  #318 (line in Coconut source)
            (_is_partial(self.sequences, text[i:]) for i in [text.rfind("\x1b"),] if i >= 0))  #319 (line in Coconut source)


    @_coconut_tco  #322 (line in Coconut source)
    def next_event(self, prefs: Prefs) -> _coconut.typing.Union[_Event, T.Tuple[Key, ...]]:  #322 (line in Coconut source)
        """The next keys, or the next event."""  #323 (line in Coconut source)
        while True:  #322 (line in Coconut source)
            if self.saved:  #324 (line in Coconut source)
                keys = self.saved  #325 (line in Coconut source)
                self.saved = ()  # NOQA (a terminal's state)  #326 (line in Coconut source)
                return keys  #327 (line in Coconut source)
            if not self.events.empty():  #328 (line in Coconut source)
                return _coconut_tail_call_of(self.events.get)()  #329 (line in Coconut source)
            self._wait()  #330 (line in Coconut source)
            if self.events.empty() and self._has_input(0):  #336 (line in Coconut source)
                return tuple(  #331 (line in Coconut source)
                    (key for pressed in self._keys_from(  #332 (line in Coconut source)
                        self._read(), prefs.keyseqTimeoutMs / 1000)  #333 (line in Coconut source)
                    for key in lookupKeyBinding(pressed, prefs)))  #335 (line in Coconut source)
            _coconut_tre_method_0 = self.next_event  #331 (line in Coconut source)
            try:  #331 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #331 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #336 (line in Coconut source)
                _coconut_tre_check_0 = False  #336 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #336 (line in Coconut source)
                continue  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(prefs)  #336 (line in Coconut source)
            return None  #322 (line in Coconut source)

    if not TYPE_CHECKING:  #322 (line in Coconut source)
        global _coconut_recursive_func_2  #322 (line in Coconut source)
        _coconut_recursive_func_2 = next_event  #322 (line in Coconut source)


    def close(self) -> None:  #338 (line in Coconut source)
        """Print what's still waiting to be."""  #339 (line in Coconut source)
        while not self.events.empty():  #340 (line in Coconut source)
            self._flush(self.events.get())  #341 (line in Coconut source)
        consume(map(_os.close, self._wake))  #342 (line in Coconut source)


    if TYPE_CHECKING:  #344 (line in Coconut source)
        @_coconut_tco  #344 (line in Coconut source)
        def _flush(self, event: _Event) -> None:  #344 (line in Coconut source)

            if _coconut.isinstance(event, _Print):  #346 (line in Coconut source)
                text = event.text  #346 (line in Coconut source)
                return self.write(text + "\n")  #346 (line in Coconut source)
            return None  #347 (line in Coconut source)

    else:  #344 (line in Coconut source)
        @_coconut_tco  #344 (line in Coconut source)
        @_coconut_match_params('2 self, event', {"event": '_Event', "return": 'None'}, classdict=_coconut.locals())  #344 (line in Coconut source)
        def _flush(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #344 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #344 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #344 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
            if not _coconut_match_check_0:  #346 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #346 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #346 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _Print):  #346 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Print and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Print, '_Print', 1)  #346 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #346 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_3[0]  #346 (line in Coconut source)
                            if not _coconut_match_kwargs:  #346 (line in Coconut source)
                                _coconut_match_check_0 = True  #346 (line in Coconut source)
                if _coconut_match_check_0:  #346 (line in Coconut source)
                    self = _coconut_match_set_name_self  #346 (line in Coconut source)
                    text = _coconut_match_set_name_text  #346 (line in Coconut source)

                    return _coconut_tail_call_of(self.write)(text + "\n")  #346 (line in Coconut source)

            if not _coconut_match_check_0:  #347 (line in Coconut source)
                if _coconut_match_args_len == 2:  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_0 = True  #347 (line in Coconut source)
                if _coconut_match_check_0:  #347 (line in Coconut source)

                    return None  #347 (line in Coconut source)


            if _coconut_match_check_0 is False:  #344 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _flush', _coconut_match_args, _coconut_match_kwargs)  #344 (line in Coconut source)




    def enter(self, prefs: Prefs) -> T.Any:  #349 (line in Coconut source)
        """Read keys as they're pressed, without showing them; returns what leave needs to undo that."""  #350 (line in Coconut source)
        fd = self.source.fileno()  #351 (line in Coconut source)
        before = _termios.tcgetattr(fd)  #352 (line in Coconut source)
        iflag, oflag, cflag, lflag, ispeed, ospeed, chars = _termios.tcgetattr(fd)  #353 (line in Coconut source)
        local = lflag & ~(_termios.ECHO | _termios.ICANON | _termios.IEXTEN)  #354 (line in Coconut source)
        special = [  #355 (line in Coconut source)
            {_termios.VMIN: 1, _termios.VTIME: 0}.get(i, c) for i, c in enumerate(chars)]  #356 (line in Coconut source)
        _termios.tcsetattr(fd, _termios.TCSADRAIN, T.cast(T.Any, [  #358 (line in Coconut source)
            (iflag | _termios.ICRNL) & ~_termios.IXON,  #359 (line in Coconut source)
            oflag,  #360 (line in Coconut source)
            cflag,  #361 (line in Coconut source)
            local,  #362 (line in Coconut source)
            ispeed,  #363 (line in Coconut source)
            ospeed,  #364 (line in Coconut source)
            special]))  #365 (line in Coconut source)
        self.sequences = {**_sequences, **{chars[_termios.VERASE].decode("latin-1"): simpleKey(Backspace())}, **{chars[_termios.VKILL].decode("latin-1"): simpleKey(KillLine())}, **{sequence: key for term, sequence, key in prefs.customKeySequences if term in (Nothing(), Just(_os.environ.get("TERM", "")))}}  # NOQA (a terminal's state)  #367 (line in Coconut source)
        return (before, self._watch_size())  #376 (line in Coconut source)


    @_coconut_tco  #378 (line in Coconut source)
    def _watch_size(self) -> T.Any:  #378 (line in Coconut source)
        """Python only lets the main thread have handlers for signals."""  #379 (line in Coconut source)
        if (_threading.current_thread() is _threading.main_thread()):  #381 (line in Coconut source)
            return _coconut_tail_call_of(_signal.signal)(_signal.SIGWINCH, lambda _signum, _frame: self.tell(_Resize()))  #380 (line in Coconut source)
        return None  #380 (line in Coconut source)


    def leave(self, state: T.Any) -> None:  #384 (line in Coconut source)
        before, handler = state  #385 (line in Coconut source)
        if handler is not None:  #386 (line in Coconut source)
            _signal.signal(_signal.SIGWINCH, handler)  #387 (line in Coconut source)
        _termios.tcsetattr(self.source.fileno(), _termios.TCSADRAIN, before)  #388 (line in Coconut source)


    # Running commands:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #388 (line in Coconut source)

class Waiting(_coconut.NamedTuple("Waiting", [("shown", 'LineChars'), ("editor", 'Editor'), ("line", '(_coconut.typing.Tuple[str, str])'), ("next", '_coconut.typing.Callable[[T.Any], CmdM[T.Any]]'), ("keys", 'T.Tuple[Key, ...]')])):  #394 (line in Coconut source)
    """A command that needs to know how the line can be completed."""  #401 (line in Coconut source)


    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('shown', 'editor', 'line', 'next', 'keys')  #394 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        shown: LineChars  #394 (line in Coconut source)
        editor: Editor  #394 (line in Coconut source)
        line: (_coconut.typing.Tuple[str, str])  #394 (line in Coconut source)
        next: _coconut.typing.Callable[[T.Any], CmdM[T.Any]]  #394 (line in Coconut source)
        keys: T.Tuple[Key, ...]  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shown, editor, line, next, keys,) = _coconut.data_field_getters(5)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shown', 'editor', 'line', 'next', 'keys'))  #394 (line in Coconut source)

class Done(_coconut.NamedTuple("Done", [("value", 'T.Any'), ("editor", 'Editor')])):  #404 (line in Coconut source)
    """What a command returned, once the cursor is after the line."""  #405 (line in Coconut source)


    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('value', 'editor')  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        value: T.Any  #404 (line in Coconut source)
        editor: Editor  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, editor,) = _coconut.data_field_getters(2)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'editor'))  #404 (line in Coconut source)

if TYPE_CHECKING:  #408 (line in Coconut source)
    def _ring(prefs: Prefs) -> str:  #408 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, AudibleBell, 'AudibleBell', 0)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, VisualBell, 'VisualBell', 0)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #410 (line in Coconut source)
            return "\a"  #410 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #411 (line in Coconut source)
            return "\x1b[?5h\x1b[?5l"  #411 (line in Coconut source)
        return ""  #412 (line in Coconut source)


else:  #408 (line in Coconut source)
    @_coconut_match_params('1 prefs', {"prefs": 'Prefs', "return": 'str'})  #408 (line in Coconut source)
    def _ring(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        if not TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #408 (line in Coconut source)
        if not _coconut_match_check_1:  #410 (line in Coconut source)
            if not TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Prefs if TYPE_CHECKING or _coconut_type(Prefs) is _coconut_type else _coconut_checkable(Prefs))) if _coconut_match_args_len == 1 else False  #410 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #410 (line in Coconut source)
                if _coconut_match_args_len == 1:  #410 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #410 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Prefs if TYPE_CHECKING or _coconut_type(Prefs) is _coconut_type else _coconut_checkable(Prefs))):  #410 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_5, Prefs, 'Prefs', 0, ('bellStyle',), dubstar=True)  #410 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #410 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_5, 'bellStyle', _coconut_sentinel)  #410 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_6, AudibleBell if TYPE_CHECKING or _coconut_type(AudibleBell) is _coconut_type else _coconut_checkable(AudibleBell))):  #410 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, AudibleBell, 'AudibleBell', 0)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #410 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                                        _coconut_match_check_1 = True  #410 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #410 (line in Coconut source)
                                    _coconut_match_check_1 = None  #410 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, AudibleBell, 'AudibleBell', 0, ())  #410 (line in Coconut source)
                if _coconut_match_check_1:  #410 (line in Coconut source)

                    return "\a"  #410 (line in Coconut source)

        if not _coconut_match_check_1:  #411 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #411 (line in Coconut source)
                if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #411 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Prefs if TYPE_CHECKING or _coconut_type(Prefs) is _coconut_type else _coconut_checkable(Prefs))):  #411 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Prefs, 'Prefs', 0, ('bellStyle',), dubstar=True) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_8 else _coconut_match_temp_8  #411 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #411 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_8, 'bellStyle', _coconut_sentinel)  #411 (line in Coconut source)
                            if (_coconut_match_temp_10 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_10, VisualBell if TYPE_CHECKING or _coconut_type(VisualBell) is _coconut_type else _coconut_checkable(VisualBell))):  #411 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, VisualBell, 'VisualBell', 0)  # type: _coconut_matched_fields  #411 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #411 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                                        _coconut_match_check_1 = True  #411 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #411 (line in Coconut source)
                                    _coconut_match_check_1 = None  #411 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_10, VisualBell, 'VisualBell', 0, ())  #411 (line in Coconut source)
                if _coconut_match_check_1:  #411 (line in Coconut source)

                    return "\x1b[?5h\x1b[?5l"  #411 (line in Coconut source)

        if not _coconut_match_check_1:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_1 = True  #412 (line in Coconut source)
            if _coconut_match_check_1:  #412 (line in Coconut source)

                return ""  #412 (line in Coconut source)



        if not _coconut_match_check_1:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ring', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #408 (line in Coconut source)




if TYPE_CHECKING:  #415 (line in Coconut source)
    def _drawn(effect: Effect, prefix: Prefix, shown: LineChars, editor: Editor) -> (_coconut.typing.Tuple[str, LineChars]):  #415 (line in Coconut source)
        """What to send to the terminal for an effect, and the line that's shown after it."""  #415 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #415 (line in Coconut source)
            if _coconut.isinstance(effect, _coconut.unhandled_data_type(LineChange, 1)[0] or LineChange) or _coconut.isinstance(effect, _coconut.unhandled_data_type(ClearScreen, 0)[0] or ClearScreen) or _coconut.isinstance(effect, _coconut.unhandled_data_type(PrintLines, 1)[0] or PrintLines) or _coconut.isinstance(effect, _coconut.unhandled_data_type(RingBell, 0)[0] or RingBell):  #415 (line in Coconut source)
                pass  #415 (line in Coconut source)
            else:  #415 (line in Coconut source)
                _coconut.match_must_be_total(effect)  #415 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ClearScreen, 'ClearScreen', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PrintLines, 'PrintLines', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RingBell, 'RingBell', 0)  # type: _coconut_matched_fields  #433 (line in Coconut source)
        if _coconut.isinstance(effect, LineChange):  #423 (line in Coconut source)
            change = _coconut.data_fields_tuple(_coconut.fields_of(LineChange)(effect))[0]  #423 (line in Coconut source)
            _coconut_case_line_0 = change(prefix)  #424 (line in Coconut source)
            return (drawLineDiff(editor.size[0], shown, _coconut_case_line_0), _coconut_case_line_0)  #425 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ClearScreen, _coconut.typing.cast(ClearScreen, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #426 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_0):  #426 (line in Coconut source)
            return ("\x1b[H\x1b[2J" + drawLineDiff(editor.size[0], _no_line, shown), shown)  #427 (line in Coconut source)
        if _coconut.isinstance(effect, PrintLines):  #428 (line in Coconut source)
            lines = _coconut.data_fields_tuple(_coconut.fields_of(PrintLines)(effect))[0]  #428 (line in Coconut source)
            return ("".join((  #428 (line in Coconut source)
                _next_line(editor.size[0], shown) if shown != _no_line else "",  #429 (line in Coconut source)
                *(line + "\n" for line in lines),  #430 (line in Coconut source)
                drawLineDiff(editor.size[0], _no_line, shown))), shown)  #431 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RingBell, _coconut.typing.cast(RingBell, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #433 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_1):  #433 (line in Coconut source)
            return (_ring(editor.prefs), shown)  #433 (line in Coconut source)


        raise _coconut.NotImplementedError  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    @_coconut_match_params('1 effect, prefix, shown, editor', {"effect": 'Effect', "prefix": 'Prefix', "shown": 'LineChars', "editor": 'Editor', "return": '(_coconut.typing.Tuple[str, LineChars])'})  #415 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)
        """What to send to the terminal for an effect, and the line that's shown after it."""  #415 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #415 (line in Coconut source)
        if not _coconut_match_check_2:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prefix")  #423 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #423 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, LineChange if TYPE_CHECKING or _coconut_type(LineChange) is _coconut_type else _coconut_checkable(LineChange)):  #423 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_12, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_13  #423 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_14  #423 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_15  #423 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #423 (line in Coconut source)
                        _coconut_match_set_name_change = _coconut_match_temp_16[0]  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_2 = True  #423 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #423 (line in Coconut source)
                        _coconut_match_check_2 = None  #423 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, LineChange, 'LineChange', 1, ())  #423 (line in Coconut source)
            if _coconut_match_check_2:  #423 (line in Coconut source)
                change = _coconut_match_set_name_change  #423 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #423 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #423 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #423 (line in Coconut source)

                line = change(prefix)  #424 (line in Coconut source)
                return (drawLineDiff(editor.size[0], shown, line), line)  #425 (line in Coconut source)

        if not _coconut_match_check_2:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #426 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ClearScreen if TYPE_CHECKING or _coconut_type(ClearScreen) is _coconut_type else _coconut_checkable(ClearScreen)):  #426 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_17, ClearScreen, 'ClearScreen', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_18  #426 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_19  #426 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_2 = True  #426 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #426 (line in Coconut source)
                        _coconut_match_check_2 = None  #426 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, ClearScreen, 'ClearScreen', 0, ())  #426 (line in Coconut source)
            if _coconut_match_check_2:  #426 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #426 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #426 (line in Coconut source)

                return ("\x1b[H\x1b[2J" + drawLineDiff(editor.size[0], _no_line, shown), shown)  #427 (line in Coconut source)

        if not _coconut_match_check_2:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #428 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #428 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, PrintLines if TYPE_CHECKING or _coconut_type(PrintLines) is _coconut_type else _coconut_checkable(PrintLines)):  #428 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, PrintLines, 'PrintLines', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_22  #428 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_23  #428 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_24[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_2 = True  #428 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #428 (line in Coconut source)
                        _coconut_match_check_2 = None  #428 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, PrintLines, 'PrintLines', 1, ())  #428 (line in Coconut source)
            if _coconut_match_check_2:  #428 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #428 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #428 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #428 (line in Coconut source)

                return ("".join((  #428 (line in Coconut source)
                    _next_line(editor.size[0], shown) if shown != _no_line else "",  #429 (line in Coconut source)
                    *(line + "\n" for line in lines),  #430 (line in Coconut source)
                    drawLineDiff(editor.size[0], _no_line, shown)))  #431 (line in Coconut source)
                    , shown)  #432 (line in Coconut source)

        if not _coconut_match_check_2:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #433 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #433 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #433 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #433 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, RingBell if TYPE_CHECKING or _coconut_type(RingBell) is _coconut_type else _coconut_checkable(RingBell)):  #433 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, RingBell, 'RingBell', 0)  # type: _coconut_matched_fields  #433 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_26  #433 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_27  #433 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #433 (line in Coconut source)
                        if not _coconut_match_kwargs:  #433 (line in Coconut source)
                            _coconut_match_check_2 = True  #433 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #433 (line in Coconut source)
                        _coconut_match_check_2 = None  #433 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, RingBell, 'RingBell', 0, ())  #433 (line in Coconut source)
            if _coconut_match_check_2:  #433 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #433 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #433 (line in Coconut source)

                return (_ring(editor.prefs), shown)  #433 (line in Coconut source)



        if not _coconut_match_check_2:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #415 (line in Coconut source)




if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _handle(event: _Event, terminal: Terminal, shown: LineChars, editor: Editor) -> Editor:  #436 (line in Coconut source)
        """Handle what happened while the line was shown; returns the editor, which knows the terminal's size."""  #436 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #436 (line in Coconut source)
            if _coconut.isinstance(event, _Print) or _coconut.isinstance(event, _Resize):  #436 (line in Coconut source)
                pass  #436 (line in Coconut source)
            else:  #436 (line in Coconut source)
                _coconut.match_must_be_total(event)  #436 (line in Coconut source)
        if _coconut.isinstance(event, _Print):  #439 (line in Coconut source)
            text = event.text  #439 (line in Coconut source)
            width = editor.size[0]  #440 (line in Coconut source)
            terminal.write("".join((  #441 (line in Coconut source)
                drawLineDiff(width, shown, _no_line),  #442 (line in Coconut source)
                *(line + "\n" for line in text.splitlines()),  #443 (line in Coconut source)
                drawLineDiff(width, _no_line, shown))))  #444 (line in Coconut source)
            return editor  #446 (line in Coconut source)
        if _coconut.isinstance(event, _Resize):  #447 (line in Coconut source)
            size = terminal.size()  #448 (line in Coconut source)
            if size != editor.size:  #449 (line in Coconut source)
                terminal.write(  #450 (line in Coconut source)
                    drawLineDiff(editor.size[0], shown, _no_line)  #451 (line in Coconut source)
                    + drawLineDiff(size[0], _no_line, shown))  #452 (line in Coconut source)
            return editor._replace(size=size)  #454 (line in Coconut source)


        raise _coconut.NotImplementedError  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('1 event, terminal, shown, editor', {"event": '_Event', "terminal": 'Terminal', "shown": 'LineChars', "editor": 'Editor', "return": 'Editor'})  #436 (line in Coconut source)
    def _handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)
        """Handle what happened while the line was shown; returns the editor, which knows the terminal's size."""  #436 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #436 (line in Coconut source)
        if not _coconut_match_check_3:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("terminal" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("terminal")  #439 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #439 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Print):  #439 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Print and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, _Print, '_Print', 1)  #439 (line in Coconut source)
                    _coconut_match_set_name_terminal = _coconut_match_temp_30  #439 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_31  #439 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_32  #439 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_33[0]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_3 = True  #439 (line in Coconut source)
            if _coconut_match_check_3:  #439 (line in Coconut source)
                text = _coconut_match_set_name_text  #439 (line in Coconut source)
                terminal = _coconut_match_set_name_terminal  #439 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #439 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #439 (line in Coconut source)

                width = editor.size[0]  #440 (line in Coconut source)
                terminal.write("".join((  #441 (line in Coconut source)
                    drawLineDiff(width, shown, _no_line),  #442 (line in Coconut source)
                    *(line + "\n" for line in text.splitlines()),  #443 (line in Coconut source)
                    drawLineDiff(width, _no_line, shown))))  #444 (line in Coconut source)
                return editor  #446 (line in Coconut source)

        if not _coconut_match_check_3:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("terminal" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("editor" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #447 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("terminal")  #447 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #447 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("editor")  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _Resize):  #447 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _Resize and _coconut.len(_coconut_match_temp_34) == 0 else _coconut_match_data_fields(_coconut_match_temp_34, _Resize, '_Resize', 0)  #447 (line in Coconut source)
                    _coconut_match_set_name_terminal = _coconut_match_temp_35  #447 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_36  #447 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_37  #447 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_3 = True  #447 (line in Coconut source)
            if _coconut_match_check_3:  #447 (line in Coconut source)
                terminal = _coconut_match_set_name_terminal  #447 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #447 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #447 (line in Coconut source)

                size = terminal.size()  #448 (line in Coconut source)
                if size != editor.size:  #449 (line in Coconut source)
                    terminal.write(  #450 (line in Coconut source)
                        drawLineDiff(editor.size[0], shown, _no_line)  #451 (line in Coconut source)
                        + drawLineDiff(size[0], _no_line, shown))  #452 (line in Coconut source)
                return _coconut_tail_call_of(editor._replace)(size=size)  #454 (line in Coconut source)



        if _coconut_match_check_3 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




@_coconut_tco  #457 (line in Coconut source)
def runCommand(  #457 (line in Coconut source)
    terminal: Terminal,  #458 (line in Coconut source)
    prefix: Prefix,  #459 (line in Coconut source)
    shown: LineChars,  #460 (line in Coconut source)
    command: CmdM[T.Any],  #461 (line in Coconut source)
    editor: Editor,  #462 (line in Coconut source)
    keys: T.Tuple[Key, ...]=()) -> _coconut.typing.Union[Done, Waiting]:  #463 (line in Coconut source)
    """
    Run a command until it's done, or needs a completion. The keys are ones
    that were pressed, but haven't been used, which are kept for the next
    line if it's done before it uses them.
    """  #469 (line in Coconut source)

    @_coconut_tco  #471 (line in Coconut source)
    def go_on(  #471 (line in Coconut source)
        next_: CmdM[T.Any],  #472 (line in Coconut source)
        now: LineChars,  #473 (line in Coconut source)
        then: Editor,  #474 (line in Coconut source)
        left: T.Tuple[Key, ...]) -> _coconut.typing.Union[Done, Waiting]:  #475 (line in Coconut source)
        return _coconut_tail_call_of(runCommand)(terminal, prefix, now, next_, then, left)  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None,  #471 (line in Coconut source)
        lambda: {"CmdM": lambda: CmdM, "T": lambda: T,  #472 (line in Coconut source)
        "LineChars": lambda: LineChars,  #473 (line in Coconut source)
        "Editor": lambda: Editor,  #474 (line in Coconut source)
        "Key": lambda: Key, "_coconut": lambda: _coconut,  #475 (line in Coconut source)
        "Done": lambda: Done, "Waiting": lambda: Waiting})  #476 (line in Coconut source)


    _coconut_case_match_to_1 = command  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_temp_40 = _coconut_sentinel  #480 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #480 (line in Coconut source)
    if TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #480 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #480 (line in Coconut source)
        value = _coconut.unmatched  #480 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result)):  #480 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Result, 'Result', 1)  # type: _coconut_matched_fields  #480 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #480 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_41[0]  #480 (line in Coconut source)
            _coconut_case_match_check_1 = True  #480 (line in Coconut source)
    if _coconut_case_match_check_1:  #480 (line in Coconut source)
        value = _coconut_match_set_name_value  #480 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #480 (line in Coconut source)
        terminal.saved = keys + terminal.saved  # NOQA (a terminal's state)  #481 (line in Coconut source)
        terminal.write(_next_line(editor.size[0], shown))  #482 (line in Coconut source)
        return Done(value, editor)  #483 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #484 (line in Coconut source)
        if not TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, DoEffect if TYPE_CHECKING or _coconut_type(DoEffect) is _coconut_type else _coconut_checkable(DoEffect))  #484 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #484 (line in Coconut source)
                _coconut_match_set_name_latest = _coconut.unmatched  #484 (line in Coconut source)
                latest = _coconut.unmatched  #484 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, DoEffect if TYPE_CHECKING or _coconut_type(DoEffect) is _coconut_type else _coconut_checkable(DoEffect))):  #484 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_1, DoEffect, 'DoEffect', 2)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #484 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_39[0]  #484 (line in Coconut source)
                    _coconut_match_set_name_latest = _coconut_match_temp_39[1]  #484 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_39[1]  #484 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_42, LineChange if TYPE_CHECKING or _coconut_type(LineChange) is _coconut_type else _coconut_checkable(LineChange))) and (_coconut.isinstance(_coconut_match_temp_43, DoEffect if TYPE_CHECKING or _coconut_type(DoEffect) is _coconut_type else _coconut_checkable(DoEffect))):  #484 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, DoEffect, 'DoEffect', 2)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                        if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_45 is not None):  #484 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[0]  #484 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_46, LineChange if TYPE_CHECKING or _coconut_type(LineChange) is _coconut_type else _coconut_checkable(LineChange)):  #484 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, LineChange, 'LineChange', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                                if _coconut_match_temp_47 is not None:  #484 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #484 (line in Coconut source)
            if _coconut_case_match_check_1:  #484 (line in Coconut source)
                latest = _coconut_match_set_name_latest  #484 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                assert _coconut.isinstance(latest, DoEffect)  #484 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(latest, shown, editor, keys)  #485 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #486 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #486 (line in Coconut source)
                _coconut_match_set_name_what = _coconut.unmatched  #486 (line in Coconut source)
                _coconut_match_set_name_next_ = _coconut.unmatched  #486 (line in Coconut source)
                what = _coconut.unmatched  #486 (line in Coconut source)
                next_ = _coconut.unmatched  #486 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, DoEffect if TYPE_CHECKING or _coconut_type(DoEffect) is _coconut_type else _coconut_checkable(DoEffect))):  #486 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_1, DoEffect, 'DoEffect', 2) if TYPE_CHECKING or _coconut_match_temp_39 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #486 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #486 (line in Coconut source)
                    _coconut_match_set_name_what = _coconut_match_temp_48[0]  #486 (line in Coconut source)
                    _coconut_match_set_name_next_ = _coconut_match_temp_48[1]  #486 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #486 (line in Coconut source)
            if _coconut_case_match_check_1:  #486 (line in Coconut source)
                what = _coconut_match_set_name_what  #486 (line in Coconut source)
                next_ = _coconut_match_set_name_next_  #486 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #486 (line in Coconut source)
            text, line = _drawn(what, prefix, shown, editor)  #487 (line in Coconut source)
            terminal.write(text)  #488 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(next_, line, editor, keys)  #489 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #490 (line in Coconut source)
        if TYPE_CHECKING:  #490 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #490 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #490 (line in Coconut source)
            func = _coconut.unmatched  #490 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Edit if TYPE_CHECKING or _coconut_type(Edit) is _coconut_type else _coconut_checkable(Edit)):  #490 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_1, Edit, 'Edit', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #490 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49[0]  #490 (line in Coconut source)
                _coconut_case_match_check_1 = True  #490 (line in Coconut source)
        if _coconut_case_match_check_1:  #490 (line in Coconut source)
            func = _coconut_match_set_name_func  #490 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #490 (line in Coconut source)
            edited, changed = func(editor)  #491 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(edited, shown, changed, keys)  #492 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #493 (line in Coconut source)
        if TYPE_CHECKING:  #493 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #493 (line in Coconut source)
            _coconut_match_set_name_partly = _coconut.unmatched  #493 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #493 (line in Coconut source)
            partly = _coconut.unmatched  #493 (line in Coconut source)
            cont = _coconut.unmatched  #493 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Complete if TYPE_CHECKING or _coconut_type(Complete) is _coconut_type else _coconut_checkable(Complete)):  #493 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_fields(_coconut_case_match_to_1, Complete, 'Complete', 2)  # type: _coconut_matched_fields  #493 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #493 (line in Coconut source)
                _coconut_match_set_name_partly = _coconut_match_temp_50[0]  #493 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_50[1]  #493 (line in Coconut source)
                _coconut_case_match_check_1 = True  #493 (line in Coconut source)
        if _coconut_case_match_check_1:  #493 (line in Coconut source)
            partly = _coconut_match_set_name_partly  #493 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #493 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #493 (line in Coconut source)
            return Waiting(shown, editor, partly, cont, keys)  #494 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #495 (line in Coconut source)
            assert not _coconut.isinstance(command, (_coconut.unhandled_data_type(Result, 1)[0] or Result, _coconut.unhandled_data_type(DoEffect, 2)[0] or DoEffect, _coconut.unhandled_data_type(Edit, 1)[0] or Edit, _coconut.unhandled_data_type(Complete, 2)[0] or Complete))  #495 (line in Coconut source)
            _coconut_match_set_name_actions = _coconut.unmatched  #495 (line in Coconut source)
            actions = _coconut.unmatched  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, GetKey if TYPE_CHECKING or _coconut_type(GetKey) is _coconut_type else _coconut_checkable(GetKey)):  #495 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_1, GetKey, 'GetKey', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #495 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_40[0]  #495 (line in Coconut source)
                _coconut_case_match_check_1 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_1:  #495 (line in Coconut source)
            actions = _coconut_match_set_name_actions  #495 (line in Coconut source)
        if _coconut_case_match_check_1 and not (keys):  #495 (line in Coconut source)
            _coconut_case_match_check_1 = False  #495 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                assert _coconut.isinstance(command, GetKey)  #495 (line in Coconut source)
                assert keys  #495 (line in Coconut source)
            return _coconut_tail_call_of(_press)(  #496 (line in Coconut source)
                actions,  #497 (line in Coconut source)
                keys,  #498 (line in Coconut source)
                command,  #499 (line in Coconut source)
                lambda action, left: go_on(action, shown, editor, left))  #500 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #502 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_40 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, GetKey if TYPE_CHECKING or _coconut_type(GetKey) is _coconut_type else _coconut_checkable(GetKey))):  #502 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_1, GetKey, 'GetKey', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #502 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #502 (line in Coconut source)
                _coconut_case_match_check_1 = True  #502 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                assert _coconut.isinstance(command, GetKey)  #502 (line in Coconut source)
            event = _next_event(terminal, shown, editor)  #503 (line in Coconut source)
            if (_coconut.isinstance)(event, tuple) and not (_coconut.isinstance)(event, _Event):  #504 (line in Coconut source)
                return _coconut_tail_call_of(go_on)(command, shown, editor, event)  #504 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(command, shown, _handle(event, terminal, shown, editor), ())  #505 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #479 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Result, 1)[0] or Result) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DoEffect, 2)[0] or DoEffect) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Edit, 1)[0] or Edit) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Complete, 2)[0] or Complete) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(GetKey, 1)[0] or GetKey):  #479 (line in Coconut source)
                _coconut.match_already_handled()  #479 (line in Coconut source)
            else:  #479 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #479 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #479 (line in Coconut source)
            assert not _coconut.isinstance(command, _coconut.unhandled_data_type(GetKey, 1)[0] or GetKey)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommand)  #457 (line in Coconut source)


def _next_event(terminal: Terminal, shown: LineChars, editor: Editor) -> T.Any:  #509 (line in Coconut source)
    """The next event; if there's an exception instead, it's shown below the line."""  #510 (line in Coconut source)
    try:  #511 (line in Coconut source)
        return terminal.next_event(editor.prefs)  #512 (line in Coconut source)
    except BaseException:  #513 (line in Coconut source)
        terminal.write(_next_line(editor.size[0], shown))  #514 (line in Coconut source)
        raise  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_event)  #509 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def _press(  #518 (line in Coconut source)
    actions: KeyMap[CmdM[T.Any]],  #519 (line in Coconut source)
    keys: T.Tuple[Key, ...],  #520 (line in Coconut source)
    command: CmdM[T.Any],  #521 (line in Coconut source)
    go_on: _coconut.typing.Callable[[CmdM[T.Any], T.Tuple[Key, ...]], _coconut.typing.Union[Done, Waiting]]) -> _coconut.typing.Union[Done, Waiting]:  #522 (line in Coconut source)
    _coconut_case_match_to_2 = actions.lookupKM(keys[0])  #524 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #525 (line in Coconut source)
    if TYPE_CHECKING:  #525 (line in Coconut source)
        _coconut_match_set_name_consumed = _coconut.unmatched  #525 (line in Coconut source)
        _coconut_match_set_name_action = _coconut.unmatched  #525 (line in Coconut source)
        consumed = _coconut.unmatched  #525 (line in Coconut source)
        action = _coconut.unmatched  #525 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #525 (line in Coconut source)
        _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
        if _coconut_match_temp_52 is not None:  #525 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_temp_52[0]  #525 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2):  #525 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_match_temp_53[0]  #525 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_53[1]  #525 (line in Coconut source)
                _coconut_case_match_check_2 = True  #525 (line in Coconut source)
    if _coconut_case_match_check_2:  #525 (line in Coconut source)
        consumed = _coconut_match_set_name_consumed  #525 (line in Coconut source)
        action = _coconut_match_set_name_action  #525 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #525 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((consumed, action))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #525 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #525 (line in Coconut source)
        return _coconut_tail_call_of(go_on)(action, keys[1:] if consumed else keys)  #525 (line in Coconut source)
    return _coconut_tail_call_of(go_on)(DoEffect(RingBell(), command), keys[1:])  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_press)  #518 (line in Coconut source)


__all__ = [  #529 (line in Coconut source)
    "hasTermios",  #530 (line in Coconut source)
    "Interrupt",  #531 (line in Coconut source)
    "drawLineDiff",  #532 (line in Coconut source)
    "lexKeys",  #533 (line in Coconut source)
    "Terminal",  #534 (line in Coconut source)
    "Waiting",  #535 (line in Coconut source)
    "Done",  #536 (line in Coconut source)
    "runCommand"]  #537 (line in Coconut source)
