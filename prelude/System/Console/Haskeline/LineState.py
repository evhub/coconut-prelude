#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x378c7421

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/LineState.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.LineState: the states that a line can be in while
it's edited, and functions that edit it.

A line is made of graphemes: characters with the combining characters that
follow them, which the cursor moves over as one. (A grapheme that's an
escape sequence, which goes from "\\x1b" to "\\x02" in a prompt, takes up no
room on the screen.)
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



import re as _re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
import unicodedata as _unicodedata  #13 (line in Coconut source)
from functools import partial  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.Data.List import groupBy  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import charLength  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Grapheme = _coconut.TypeAliasType("Grapheme", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Grapheme = _coconut_type_alias('Grapheme', 'str', _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Graphemes = _coconut.TypeAliasType("Graphemes", 'T.Tuple[str, ...]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Graphemes = _coconut_type_alias('Graphemes', 'T.Tuple[str, ...]', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Prefix = _coconut.TypeAliasType("Prefix", 'Graphemes')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Prefix = _coconut_type_alias('Prefix', 'Graphemes', _coconut.globals())  #22 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    LineChars = _coconut.TypeAliasType("LineChars", '(_coconut.typing.Tuple[Graphemes, Graphemes])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    LineChars = _coconut_type_alias('LineChars', '(_coconut.typing.Tuple[Graphemes, Graphemes])', _coconut.globals())  #23 (line in Coconut source)



# Graphemes:


def _is_combining(c: str) -> bool:  #29 (line in Coconut source)
    return _unicodedata.category(c) == "Mn"  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_combining)  #29 (line in Coconut source)


def _clusters(text: str) -> _coconut.typing.Iterable[str]:  #32 (line in Coconut source)
    return map(str, groupBy(lambda _, c: _is_combining(c), text.lstrip("".join(filter(_is_combining, set(text))))))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clusters)  #32 (line in Coconut source)


def stringToGraphemes(text: str) -> Graphemes:  #36 (line in Coconut source)
    """
    stringToGraphemes :: String -> [Grapheme]
    """  #39 (line in Coconut source)
    return (  #40 (line in Coconut source)
        *_clusters(text),  #41 (line in Coconut source)
        ) if "\x1b" not in text else tuple(  #42 (line in Coconut source)
        (cluster  #43 (line in Coconut source)
        for i, piece in enumerate(_re.split(r"(\x1b[^\x02]*)\x02", text.replace("\x01", "")))  #44 (line in Coconut source)
        for cluster in ([piece,] if i % 2 else _clusters(piece))))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringToGraphemes)  #36 (line in Coconut source)


def graphemesToString(graphemes: _coconut.typing.Iterable[str]) -> str:  #49 (line in Coconut source)
    """
    graphemesToString :: [Grapheme] -> String
    """  #52 (line in Coconut source)
    return "".join(graphemes)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphemesToString)  #49 (line in Coconut source)


def baseChar(grapheme: str) -> str:  #56 (line in Coconut source)
    """
    baseChar :: Grapheme -> Char
    """  #59 (line in Coconut source)
    return grapheme[0]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseChar)  #56 (line in Coconut source)


def mapBaseChars(func: _coconut.typing.Callable[[str], str], graphemes: _coconut.typing.Iterable[str]) -> Graphemes:  #63 (line in Coconut source)
    """
    mapBaseChars :: (Char -> Char) -> [Grapheme] -> [Grapheme]
    """  #66 (line in Coconut source)
    return tuple((func(x[0]) + x[1:] for x in graphemes))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapBaseChars)  #63 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def graphemeWidth(grapheme: str) -> int:  #70 (line in Coconut source)
        """
    graphemeWidth :: Grapheme -> Int
    -- how many columns it takes up
    """  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 grapheme', {"grapheme": 'str', "return": 'int'})  #74 (line in Coconut source)
    def graphemeWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    graphemeWidth :: Grapheme -> Int
    -- how many columns it takes up
    """  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\x1b")):  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)

                return 0  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_grapheme = _coconut_sentinel  #77 (line in Coconut source)
                grapheme = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grapheme" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grapheme")  #77 (line in Coconut source)
                _coconut_match_set_name_grapheme = _coconut_match_temp_0  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                grapheme = _coconut_match_set_name_grapheme  #77 (line in Coconut source)

                return _coconut_tail_call_of(charLength)(grapheme[0])  #77 (line in Coconut source)


# States:



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def graphemeWidth:', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




class LineState(T.Protocol):  #83 (line in Coconut source)
    """
    class LineState s where
        beforeCursor :: Prefix -> s -> [Grapheme]  -- what's to the left of the cursor, after a prefix (the prompt)
        afterCursor :: s -> [Grapheme]             -- what's under and to the right of it
    """  #88 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix, /) -> Graphemes:  #89 (line in Coconut source)
        ...  #89 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #91 (line in Coconut source)
        ...  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #91 (line in Coconut source)

def lineChars(prefix: Prefix, state: LineState) -> LineChars:  #94 (line in Coconut source)
    """
    lineChars :: LineState s => Prefix -> s -> LineChars
    """  #97 (line in Coconut source)
    return (state.beforeCursor(prefix), state.afterCursor())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineChars)  #94 (line in Coconut source)


class InsertMode(_coconut.typing.NamedTuple("InsertMode", [("before", 'Graphemes'), ("after", 'Graphemes')])):  #101 (line in Coconut source)
    """
    data InsertMode = IMode [Grapheme] [Grapheme] deriving (Show, Eq)
    -- the cursor is between two graphemes (here, both parts of the line
    --  are in order)
    """  #106 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('before', 'after')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        before: Graphemes  #101 (line in Coconut source)
        after: Graphemes  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    def __new__(cls, before: Graphemes=(), after: Graphemes=()):  #101 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (before, after))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #101 (line in Coconut source)
        _field_defaults = {"before": __new__.__defaults__[0], "after": __new__.__defaults__[1]}  #101 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #107 (line in Coconut source)
        return prefix + self.before  #107 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #109 (line in Coconut source)
        return self.after  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def toResult(self) -> str:  #111 (line in Coconut source)
        return _coconut_tail_call_of(graphemesToString)(self.before + self.after)  #111 (line in Coconut source)


    def save(self) -> InsertMode:  #113 (line in Coconut source)
        return self  #113 (line in Coconut source)


    def restore(self, saved: InsertMode) -> InsertMode:  #115 (line in Coconut source)
        return saved  #115 (line in Coconut source)


    def goLeft(self) -> InsertMode:  #117 (line in Coconut source)
        return InsertMode(self.before[:-1], self.before[-1:] + self.after)  #117 (line in Coconut source)


    def goRight(self) -> InsertMode:  #119 (line in Coconut source)
        return InsertMode(self.before + self.after[:1], self.after[1:])  #119 (line in Coconut source)


    def moveToStart(self) -> InsertMode:  #121 (line in Coconut source)
        return InsertMode((), self.before + self.after)  #121 (line in Coconut source)


    def moveToEnd(self) -> InsertMode:  #123 (line in Coconut source)
        return InsertMode(self.before + self.after, ())  #123 (line in Coconut source)


#: emptyIM :: InsertMode

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #123 (line in Coconut source)

emptyIM = InsertMode()  #127 (line in Coconut source)


class CommandMode(_coconut.typing.NamedTuple("CommandMode", [("before", 'Graphemes'), ("after", 'Graphemes')])):  #130 (line in Coconut source)
    """
    data CommandMode = CMode [Grapheme] Grapheme [Grapheme] | CEmpty deriving Show
    -- the cursor is on a grapheme, the first one in after, which is only
    --  empty if the line is
    """  #135 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('before', 'after')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        before: Graphemes  #130 (line in Coconut source)
        after: Graphemes  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    def __new__(cls, before: Graphemes=(), after: Graphemes=()):  #130 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (before, after))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #130 (line in Coconut source)
        _field_defaults = {"before": __new__.__defaults__[0], "after": __new__.__defaults__[1]}  #130 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #136 (line in Coconut source)
        return prefix + self.before  #136 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #138 (line in Coconut source)
        return self.after  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def toResult(self) -> str:  #140 (line in Coconut source)
        return _coconut_tail_call_of(graphemesToString)(self.before + self.after)  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def save(self) -> InsertMode:  #142 (line in Coconut source)
        return _coconut_tail_call_of(insertFromCommandMode)(self)  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def restore(self, saved: InsertMode) -> CommandMode:  #144 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandModeRight)(saved)  #144 (line in Coconut source)


    def goLeft(self) -> CommandMode:  #146 (line in Coconut source)
        return CommandMode(self.before[:-1], self.before[-1:] + self.after)  #146 (line in Coconut source)


    def goRight(self) -> CommandMode:  #148 (line in Coconut source)
        return (CommandMode(self.before + self.after[:1], self.after[1:]) if len(self.after) > 1 else self)  #149 (line in Coconut source)


    def moveToStart(self) -> CommandMode:  #152 (line in Coconut source)
        return CommandMode((), self.before + self.after)  #152 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def moveToEnd(self) -> CommandMode:  #154 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandModeRight)(self.save().moveToEnd())  #154 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #154 (line in Coconut source)

def listSave(state: T.Any) -> Graphemes:  #157 (line in Coconut source)
    """
    listSave :: Save s => s -> [Grapheme]
    """  #160 (line in Coconut source)
    return (lambda im: im.before + im.after)(state.save())  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSave)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def listRestore(state: T.Any, line: Graphemes) -> T.Any:  #164 (line in Coconut source)
    """
    listRestore :: Save s => [Grapheme] -> s
    -- a line with the cursor at its end, in the same mode as state
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(state.restore)(InsertMode(line))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listRestore)  #164 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def goLeft(state: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #172 (line in Coconut source)
    """
    goLeft :: Move s => s -> s
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, state).goLeft)()  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goLeft)  #172 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def goRight(state: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #179 (line in Coconut source)
    """
    goRight :: Move s => s -> s
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, state).goRight)()  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goRight)  #179 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def moveToStart(state: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #186 (line in Coconut source)
    """
    moveToStart :: Move s => s -> s
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, state).moveToStart)()  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveToStart)  #186 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def moveToEnd(state: _coconut_typevar_S_3) -> _coconut_typevar_S_3:  #193 (line in Coconut source)
    """
    moveToEnd :: Move s => s -> s
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, state).moveToEnd)()  #197 (line in Coconut source)


# Editing in InsertMode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveToEnd)  #193 (line in Coconut source)


def insertGraphemes(graphemes: Graphemes, im: InsertMode) -> InsertMode:  #203 (line in Coconut source)
    """
    insertGraphemes :: [Grapheme] -> InsertMode -> InsertMode
    """  #206 (line in Coconut source)
    return InsertMode(im.before + graphemes, im.after)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertGraphemes)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def insertString(text: str, im: InsertMode) -> InsertMode:  #210 (line in Coconut source)
    """
    insertString :: String -> InsertMode -> InsertMode
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(insertGraphemes)(stringToGraphemes(text), im)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertString)  #210 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    def insertChar(c: str, im: InsertMode) -> InsertMode:  #217 (line in Coconut source)
        """
    insertChar :: Char -> InsertMode -> InsertMode
    -- (a combining character goes on the grapheme before it)
    """  #217 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #217 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(c: str, im: InsertMode) -> None:  #217 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode):  #217 (line in Coconut source)
            pass  #217 (line in Coconut source)
        else:  #217 (line in Coconut source)
            _coconut.match_must_be_total(im)  #217 (line in Coconut source)

else:  #217 (line in Coconut source)
    @_coconut_match_params('0 c, im', {"c": 'str', "im": 'InsertMode', "return": 'InsertMode'})  #217 (line in Coconut source)
    def insertChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
        """
    insertChar :: Char -> InsertMode -> InsertMode
    -- (a combining character goes on the grapheme before it)
    """  #217 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #217 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #223 (line in Coconut source)
                c = _coconut_sentinel  #223 (line in Coconut source)
                x = _coconut_sentinel  #223 (line in Coconut source)
                xs = _coconut_sentinel  #223 (line in Coconut source)
                ys = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, InsertMode):  #223 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is InsertMode and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, InsertMode, 'InsertMode', 2)  #223 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_2[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.abc.Iterable))):  #223 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.list(_coconut_match_temp_2[0])  #223 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_2[1]  #223 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) >= 1:  #223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[-1]  #223 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[:-1]  #223 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_4  #223 (line in Coconut source)
                            if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                c = _coconut_match_set_name_c  #223 (line in Coconut source)
                x = _coconut_match_set_name_x  #223 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #223 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #223 (line in Coconut source)
                if _is_combining(c):  #223 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_2[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.str_like_types))):  #223 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def insertChar:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)

                    return InsertMode((*xs, x + c), ys)  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut_match_check_1 = False  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_sentinel  #224 (line in Coconut source)
                c = _coconut_sentinel  #224 (line in Coconut source)
                im = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("im" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #224 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("im")  #224 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_5  #224 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_6  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                c = _coconut_match_set_name_c  #224 (line in Coconut source)
                im = _coconut_match_set_name_im  #224 (line in Coconut source)
                if _is_combining(c):  #224 (line in Coconut source)

                    return im  #224 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_1 = False  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #225 (line in Coconut source)
                c = _coconut_sentinel  #225 (line in Coconut source)
                xs = _coconut_sentinel  #225 (line in Coconut source)
                ys = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, InsertMode):  #225 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is InsertMode and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, InsertMode, 'InsertMode', 2)  #225 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_8[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_8[1]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                c = _coconut_match_set_name_c  #225 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #225 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #225 (line in Coconut source)

                return InsertMode((*xs, c), ys)  #225 (line in Coconut source)



        if _coconut_match_check_1 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insertChar:', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def replaceCharIM(c: str, im: InsertMode) -> InsertMode:  #228 (line in Coconut source)
        """
    replaceCharIM :: Char -> InsertMode -> InsertMode
    """  #228 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #228 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(c: str, im: InsertMode) -> None:  #228 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode):  #228 (line in Coconut source)
            pass  #228 (line in Coconut source)
        else:  #228 (line in Coconut source)
            _coconut.match_must_be_total(im)  #228 (line in Coconut source)

else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('0 c, im', {"c": 'str', "im": 'InsertMode', "return": 'InsertMode'})  #231 (line in Coconut source)
    def replaceCharIM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """
    replaceCharIM :: Char -> InsertMode -> InsertMode
    """  #228 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #228 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #233 (line in Coconut source)
                c = _coconut_sentinel  #233 (line in Coconut source)
                y = _coconut_sentinel  #233 (line in Coconut source)
                ys = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, InsertMode):  #233 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is InsertMode and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, InsertMode, 'InsertMode', 2)  #233 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_10[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.abc.Iterable))):  #233 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #233 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_10[1])  #233 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0) and (_coconut.len(_coconut_match_temp_12) >= 1):  #233 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[0]  #233 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[1:]  #233 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_13  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                c = _coconut_match_set_name_c  #233 (line in Coconut source)
                y = _coconut_match_set_name_y  #233 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #233 (line in Coconut source)
                if _is_combining(c):  #233 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.str_like_types))):  #233 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def replaceCharIM:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                    return InsertMode((), (y + c, *ys))  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_2 = False  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #234 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_sentinel  #234 (line in Coconut source)
                c = _coconut_sentinel  #234 (line in Coconut source)
                im = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("im" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #234 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("im")  #234 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_14  #234 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_15  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_2 = True  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                c = _coconut_match_set_name_c  #234 (line in Coconut source)
                im = _coconut_match_set_name_im  #234 (line in Coconut source)
                if _is_combining(c):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(insertChar)(c, im)  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_2 = False  #234 (line in Coconut source)

        if not _coconut_match_check_2:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #235 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #235 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #235 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #235 (line in Coconut source)
                c = _coconut_sentinel  #235 (line in Coconut source)
                xs = _coconut_sentinel  #235 (line in Coconut source)
                ys = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, InsertMode):  #235 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is InsertMode and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, InsertMode, 'InsertMode', 2)  #235 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_17[1]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                c = _coconut_match_set_name_c  #235 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #235 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #235 (line in Coconut source)

                return InsertMode((*xs, c), ys[1:])  #235 (line in Coconut source)



        if _coconut_match_check_2 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def replaceCharIM:', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




def deleteNext(im: InsertMode) -> InsertMode:  #238 (line in Coconut source)
    """
    deleteNext :: InsertMode -> InsertMode
    """  #241 (line in Coconut source)
    return InsertMode(im.before, im.after[1:])  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteNext)  #238 (line in Coconut source)


def deletePrev(im: InsertMode) -> InsertMode:  #245 (line in Coconut source)
    """
    deletePrev :: InsertMode -> InsertMode
    """  #248 (line in Coconut source)
    return InsertMode(im.before[:-1], im.after)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deletePrev)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def skipRight(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> InsertMode:  #252 (line in Coconut source)
    """
    skipRight :: (Char -> Bool) -> InsertMode -> InsertMode
    """  #255 (line in Coconut source)
    while True:  #252 (line in Coconut source)
        if im.after and pred(baseChar(im.after[0])):  #256 (line in Coconut source)
            try:  #256 (line in Coconut source)
                _coconut_tre_check_0 = skipRight is _coconut_recursive_func_0  #256 (line in Coconut source)
            except _coconut.NameError:  #256 (line in Coconut source)
                _coconut_tre_check_0 = False  #256 (line in Coconut source)
            if _coconut_tre_check_0:  #256 (line in Coconut source)
                (pred, im,) = (pred, im.goRight(),)  #256 (line in Coconut source)
                continue  #256 (line in Coconut source)
            else:  #256 (line in Coconut source)
                return _coconut_tail_call_of(skipRight)(pred, im.goRight())  #256 (line in Coconut source)
        return im  #256 (line in Coconut source)
        return None  #252 (line in Coconut source)


_coconut_recursive_func_0 = skipRight  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipRight)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def skipLeft(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> InsertMode:  #259 (line in Coconut source)
    """
    skipLeft :: (Char -> Bool) -> InsertMode -> InsertMode
    """  #262 (line in Coconut source)
    while True:  #259 (line in Coconut source)
        if im.before and pred(baseChar(im.before[-1])):  #263 (line in Coconut source)
            try:  #263 (line in Coconut source)
                _coconut_tre_check_0 = skipLeft is _coconut_recursive_func_1  #263 (line in Coconut source)
            except _coconut.NameError:  #263 (line in Coconut source)
                _coconut_tre_check_0 = False  #263 (line in Coconut source)
            if _coconut_tre_check_0:  #263 (line in Coconut source)
                (pred, im,) = (pred, im.goLeft(),)  #263 (line in Coconut source)
                continue  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                return _coconut_tail_call_of(skipLeft)(pred, im.goLeft())  #263 (line in Coconut source)
        return im  #263 (line in Coconut source)
        return None  #259 (line in Coconut source)


_coconut_recursive_func_1 = skipLeft  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipLeft)  #259 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    def transposeChars(im: InsertMode) -> InsertMode:  #266 (line in Coconut source)
        """
    transposeChars :: InsertMode -> InsertMode
    """  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_match_params('0 im', {"im": 'InsertMode', "return": 'InsertMode'})  #266 (line in Coconut source)
    def transposeChars(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    transposeChars :: InsertMode -> InsertMode
    """  #266 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #266 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_3:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #271 (line in Coconut source)
                x = _coconut_sentinel  #271 (line in Coconut source)
                xs = _coconut_sentinel  #271 (line in Coconut source)
                y = _coconut_sentinel  #271 (line in Coconut source)
                ys = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, InsertMode):  #271 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is InsertMode and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, InsertMode, 'InsertMode', 2)  #271 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_19[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19[0], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_19[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19[1], _coconut.abc.Iterable))):  #271 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_19[0])  #271 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.list(_coconut_match_temp_19[1])  #271 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_20) >= 1) and (_coconut.len(_coconut_match_temp_21) >= 1):  #271 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[-1]  #271 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[0]  #271 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_20[:-1]  #271 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_21[1:]  #271 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_22  #271 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_23  #271 (line in Coconut source)
                            if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                _coconut_match_check_3 = True  #271 (line in Coconut source)
            if _coconut_match_check_3:  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #271 (line in Coconut source)
                y = _coconut_match_set_name_y  #271 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #271 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_19[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_19[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_19[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_19[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_19[1], _coconut.str_like_types))):  #271 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def transposeChars:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)

                return InsertMode((*xs, y, x), tuple(ys))  #271 (line in Coconut source)

        if not _coconut_match_check_3:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #272 (line in Coconut source)
                x = _coconut_sentinel  #272 (line in Coconut source)
                y = _coconut_sentinel  #272 (line in Coconut source)
                xs = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, InsertMode):  #272 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is InsertMode and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, InsertMode, 'InsertMode', 2)  #272 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_25[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_25[0], _coconut.abc.Iterable))):  #272 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_temp_25[0])  #272 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_25[1]  #272 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_26) >= 2) and ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 0):  #272 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[-2]  #272 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_26[-1]  #272 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[:-2]  #272 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_28  #272 (line in Coconut source)
                            if not _coconut_match_kwargs:  #272 (line in Coconut source)
                                _coconut_match_check_3 = True  #272 (line in Coconut source)
            if _coconut_match_check_3:  #272 (line in Coconut source)
                x = _coconut_match_set_name_x  #272 (line in Coconut source)
                y = _coconut_match_set_name_y  #272 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #272 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_25[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_25[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #272 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def transposeChars:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)

                return InsertMode((*xs, y, x), ())  #272 (line in Coconut source)

        if not _coconut_match_check_3:  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_sentinel  #273 (line in Coconut source)
                im = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("im" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("im")  #273 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_29  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_3 = True  #273 (line in Coconut source)
            if _coconut_match_check_3:  #273 (line in Coconut source)
                im = _coconut_match_set_name_im  #273 (line in Coconut source)

                return im  #273 (line in Coconut source)



        if _coconut_match_check_3 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transposeChars:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




@_coconut_tco  #276 (line in Coconut source)
def goRightUntil(pred: _coconut.typing.Callable[[InsertMode], bool], im: InsertMode) -> InsertMode:  #276 (line in Coconut source)
    """
    goRightUntil :: (InsertMode -> Bool) -> InsertMode -> InsertMode
    -- (which moves at least once)
    """  #280 (line in Coconut source)
    while True:  #276 (line in Coconut source)
        moved = im.goRight()  #281 (line in Coconut source)
        if not moved.after or pred(moved):  #282 (line in Coconut source)
            return moved  #282 (line in Coconut source)
        try:  #282 (line in Coconut source)
            _coconut_tre_check_0 = goRightUntil is _coconut_recursive_func_2  #282 (line in Coconut source)
        except _coconut.NameError:  #282 (line in Coconut source)
            _coconut_tre_check_0 = False  #282 (line in Coconut source)
        if _coconut_tre_check_0:  #282 (line in Coconut source)
            (pred, im,) = (pred, moved,)  #282 (line in Coconut source)
            continue  #282 (line in Coconut source)
        else:  #282 (line in Coconut source)
            return _coconut_tail_call_of(goRightUntil)(pred, moved)  #282 (line in Coconut source)
        return None  #276 (line in Coconut source)


_coconut_recursive_func_2 = goRightUntil  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(goRightUntil)  #276 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def goLeftUntil(pred: _coconut.typing.Callable[[InsertMode], bool], im: InsertMode) -> InsertMode:  #285 (line in Coconut source)
    """
    goLeftUntil :: (InsertMode -> Bool) -> InsertMode -> InsertMode
    """  #288 (line in Coconut source)
    while True:  #285 (line in Coconut source)
        moved = im.goLeft()  #289 (line in Coconut source)
        if not moved.before or pred(moved):  #290 (line in Coconut source)
            return moved  #290 (line in Coconut source)
        try:  #290 (line in Coconut source)
            _coconut_tre_check_0 = goLeftUntil is _coconut_recursive_func_3  #290 (line in Coconut source)
        except _coconut.NameError:  #290 (line in Coconut source)
            _coconut_tre_check_0 = False  #290 (line in Coconut source)
        if _coconut_tre_check_0:  #290 (line in Coconut source)
            (pred, im,) = (pred, moved,)  #290 (line in Coconut source)
            continue  #290 (line in Coconut source)
        else:  #290 (line in Coconut source)
            return _coconut_tail_call_of(goLeftUntil)(pred, moved)  #290 (line in Coconut source)
        return None  #285 (line in Coconut source)


_coconut_recursive_func_3 = goLeftUntil  #285 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(goLeftUntil)  #285 (line in Coconut source)


if TYPE_CHECKING:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    def atStart(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #293 (line in Coconut source)
        """
    atStart :: (Char -> Bool) -> InsertMode -> Bool
    -- is the cursor at the start of a run of characters that satisfy pred?
    """  #293 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    @_coconut_match_params('2 pred, im', {"pred": '_coconut.typing.Callable[[str], bool]', "im": 'InsertMode', "return": 'bool'})  #297 (line in Coconut source)
    def atStart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)
        """
    atStart :: (Char -> Bool) -> InsertMode -> Bool
    -- is the cursor at the start of a run of characters that satisfy pred?
    """  #293 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #293 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        if not _coconut_match_check_4:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #299 (line in Coconut source)
                pred = _coconut_sentinel  #299 (line in Coconut source)
                x = _coconut_sentinel  #299 (line in Coconut source)
                y = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, InsertMode):  #299 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is InsertMode and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, InsertMode, 'InsertMode', 2)  #299 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_31[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31[0], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_31[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31[1], _coconut.abc.Iterable))):  #299 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.list(_coconut_match_temp_31[0])  #299 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_temp_31[1])  #299 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_32) >= 1) and (_coconut.len(_coconut_match_temp_33) >= 1):  #299 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_32[-1]  #299 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_33[0]  #299 (line in Coconut source)
                            if not _coconut_match_kwargs:  #299 (line in Coconut source)
                                _coconut_match_check_4 = True  #299 (line in Coconut source)
            if _coconut_match_check_4:  #299 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #299 (line in Coconut source)
                x = _coconut_match_set_name_x  #299 (line in Coconut source)
                y = _coconut_match_set_name_y  #299 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_31[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_31[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_31[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_31[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_31[1], _coconut.str_like_types))):  #299 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def atStart:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)

                if pred(baseChar(x)):  #299 (line in Coconut source)
                    return False  #299 (line in Coconut source)
                return _coconut_tail_call_of(pred)(baseChar(y))  #299 (line in Coconut source)

        if not _coconut_match_check_4:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #300 (line in Coconut source)
            if _coconut_match_args_len == 2:  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_4 = True  #300 (line in Coconut source)
            if _coconut_match_check_4:  #300 (line in Coconut source)

                return False  #300 (line in Coconut source)



        if _coconut_match_check_4 is False:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atStart:', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)




if TYPE_CHECKING:  #303 (line in Coconut source)
    def atEnd(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #303 (line in Coconut source)
        """
    atEnd :: (Char -> Bool) -> InsertMode -> Bool
    -- is it on the last character of one?
    """  #303 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    @_coconut_match_params('2 pred, im', {"pred": '_coconut.typing.Callable[[str], bool]', "im": 'InsertMode', "return": 'bool'})  #303 (line in Coconut source)
    def atEnd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """
    atEnd :: (Char -> Bool) -> InsertMode -> Bool
    -- is it on the last character of one?
    """  #303 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #303 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_5:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #309 (line in Coconut source)
                pred = _coconut_sentinel  #309 (line in Coconut source)
                x = _coconut_sentinel  #309 (line in Coconut source)
                y = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #309 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, InsertMode):  #309 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is InsertMode and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, InsertMode, 'InsertMode', 2)  #309 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_35[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_35[1], _coconut.abc.Iterable))):  #309 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut.list(_coconut_match_temp_35[1])  #309 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_36) >= 2:  #309 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #309 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_36[1]  #309 (line in Coconut source)
                            if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                _coconut_match_check_5 = True  #309 (line in Coconut source)
            if _coconut_match_check_5:  #309 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #309 (line in Coconut source)
                x = _coconut_match_set_name_x  #309 (line in Coconut source)
                y = _coconut_match_set_name_y  #309 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_35[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_35[1], _coconut.str_like_types))):  #309 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def atEnd:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)

                return pred(baseChar(x)) and not pred(baseChar(y))  #309 (line in Coconut source)

        if not _coconut_match_check_5:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #310 (line in Coconut source)
            if _coconut_match_args_len == 2:  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                    _coconut_match_check_5 = True  #310 (line in Coconut source)
            if _coconut_match_check_5:  #310 (line in Coconut source)

                return False  #310 (line in Coconut source)



        if _coconut_match_check_5 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atEnd:', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)




def overChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #313 (line in Coconut source)
    """
    overChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #316 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.after[:1]))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overChar)  #313 (line in Coconut source)


def beforeChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #320 (line in Coconut source)
    """
    beforeChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #323 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.after[1:2]))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeChar)  #320 (line in Coconut source)


def afterChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #327 (line in Coconut source)
    """
    afterChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #330 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.before[-1:]))  #331 (line in Coconut source)


# Editing in CommandMode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterChar)  #327 (line in Coconut source)


def enterCommandModeRight(im: InsertMode) -> CommandMode:  #337 (line in Coconut source)
    """
    enterCommandModeRight :: InsertMode -> CommandMode
    -- on the grapheme that's after the cursor, if there's one
    """  #341 (line in Coconut source)
    return CommandMode(im.before, im.after) if im.after else CommandMode(im.before[:-1], im.before[-1:])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enterCommandModeRight)  #337 (line in Coconut source)


def enterCommandMode(im: InsertMode) -> CommandMode:  #345 (line in Coconut source)
    """
    enterCommandMode :: InsertMode -> CommandMode
    -- on the grapheme that's before the cursor, if there's one
    """  #349 (line in Coconut source)
    return CommandMode(im.before[:-1], im.before[-1:] + im.after)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enterCommandMode)  #345 (line in Coconut source)


def insertFromCommandMode(cm: CommandMode) -> InsertMode:  #353 (line in Coconut source)
    """
    insertFromCommandMode :: CommandMode -> InsertMode
    """  #356 (line in Coconut source)
    return InsertMode(cm.before, cm.after)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertFromCommandMode)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def appendFromCommandMode(cm: CommandMode) -> InsertMode:  #360 (line in Coconut source)
    """
    appendFromCommandMode :: CommandMode -> InsertMode
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(InsertMode(cm.before, cm.after).goRight)()  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFromCommandMode)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def withCommandMode(func: _coconut.typing.Callable[[InsertMode], InsertMode], cm: CommandMode) -> CommandMode:  #367 (line in Coconut source)
    """
    withCommandMode :: (InsertMode -> InsertMode) -> CommandMode -> CommandMode
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of((enterCommandModeRight))(  #371 (line in Coconut source)
        (func)(  #374 (line in Coconut source)
        (insertFromCommandMode)(cm)))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCommandMode)  #367 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def deleteChar(cm: CommandMode) -> CommandMode:  #379 (line in Coconut source)
    """
    deleteChar :: CommandMode -> CommandMode
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(withCommandMode)(deleteNext, cm)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteChar)  #379 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    def replaceChar(c: str, cm: CommandMode) -> CommandMode:  #386 (line in Coconut source)
        """
    replaceChar :: Char -> CommandMode -> CommandMode
    """  #386 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_match_params('0 c, cm', {"c": 'str', "cm": 'CommandMode', "return": 'CommandMode'})  #386 (line in Coconut source)
    def replaceChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)
        """
    replaceChar :: Char -> CommandMode -> CommandMode
    """  #386 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #386 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        if not _coconut_match_check_6:  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #391 (line in Coconut source)
                c = _coconut_sentinel  #391 (line in Coconut source)
                xs = _coconut_sentinel  #391 (line in Coconut source)
                x = _coconut_sentinel  #391 (line in Coconut source)
                ys = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #391 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, CommandMode):  #391 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is CommandMode and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, CommandMode, 'CommandMode', 2)  #391 (line in Coconut source)
                    if (_coconut_match_temp_38 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_38[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_38[1], _coconut.abc.Iterable))):  #391 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_38[0]  #391 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut.list(_coconut_match_temp_38[1])  #391 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_39) >= 1:  #391 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #391 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[1:]  #391 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_40  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_6 = True  #391 (line in Coconut source)
            if _coconut_match_check_6:  #391 (line in Coconut source)
                c = _coconut_match_set_name_c  #391 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #391 (line in Coconut source)
                x = _coconut_match_set_name_x  #391 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #391 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_38[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_38[1], _coconut.str_like_types))):  #391 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def replaceChar:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                return CommandMode(xs, (x + c if _is_combining(c) else c, *ys))  #391 (line in Coconut source)

        if not _coconut_match_check_6:  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #392 (line in Coconut source)
                _coconut_match_set_name_cm = _coconut_sentinel  #392 (line in Coconut source)
                cm = _coconut_sentinel  #392 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cm" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cm")  #392 (line in Coconut source)
                _coconut_match_set_name_cm = _coconut_match_temp_41  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_6 = True  #392 (line in Coconut source)
            if _coconut_match_check_6:  #392 (line in Coconut source)
                cm = _coconut_match_set_name_cm  #392 (line in Coconut source)

                return cm  #392 (line in Coconut source)



        if _coconut_match_check_6 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def replaceChar:', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




@_coconut_tco  #395 (line in Coconut source)
def pasteGraphemesBefore(graphemes: Graphemes, cm: CommandMode) -> CommandMode:  #395 (line in Coconut source)
    """
    pasteGraphemesBefore :: [Grapheme] -> CommandMode -> CommandMode
    """  #398 (line in Coconut source)
    if graphemes:  #399 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandMode)(insertGraphemes(graphemes, insertFromCommandMode(cm)))  #399 (line in Coconut source)
    return cm  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteGraphemesBefore)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def pasteGraphemesAfter(graphemes: Graphemes, cm: CommandMode) -> CommandMode:  #402 (line in Coconut source)
    """
    pasteGraphemesAfter :: [Grapheme] -> CommandMode -> CommandMode
    """  #405 (line in Coconut source)
    if graphemes:  #406 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandMode)(insertGraphemes(graphemes, appendFromCommandMode(cm)))  #406 (line in Coconut source)
    return cm  #406 (line in Coconut source)


# Commands with a count, such as vi's 3x:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteGraphemesAfter)  #402 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #412 (line in Coconut source)
if TYPE_CHECKING:  #412 (line in Coconut source)
    class _coconut_data_fields_ArgMode(_coconut.typing.Tuple['int', '_coconut_typevar_S_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4]):  #412 (line in Coconut source)
        __match_args__ = ('arg', 'argState')  #412 (line in Coconut source)
        def __new__(cls, arg: 'int', argState: '_coconut_typevar_S_4'):  #412 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #412 (line in Coconut source)
        @_coconut.property  #412 (line in Coconut source)
        def arg(self) -> 'int':  #412 (line in Coconut source)
            raise _coconut.NotImplementedError()  #412 (line in Coconut source)
        @_coconut.property  #412 (line in Coconut source)
        def argState(self) -> '_coconut_typevar_S_4':  #412 (line in Coconut source)
            raise _coconut.NotImplementedError()  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    class _coconut_data_fields_ArgMode(_coconut.typing.NamedTuple("ArgMode", [("arg", 'int'), ("argState", '_coconut_typevar_S_4')]), _coconut.typing.Generic[_coconut_typevar_S_4]):  #412 (line in Coconut source)
        __slots__ = ()  #412 (line in Coconut source)
class ArgMode(_coconut_data_fields_ArgMode[_coconut_typevar_S_4], _coconut.typing.Generic[_coconut_typevar_S_4]):  #412 (line in Coconut source)
    """
    data ArgMode s = ArgMode {arg :: Int, argState :: s}
    """  #415 (line in Coconut source)

    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ('arg', 'argState')  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        arg: int  #412 (line in Coconut source)
        argState: _coconut_typevar_S_4  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg, argState,) = _coconut.data_field_getters(2)  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

    @_coconut_tco  #417 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #417 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(LineState, self.argState).beforeCursor)(tuple(f"(arg: {self.arg}) "))  #418 (line in Coconut source)


    @_coconut_tco  #420 (line in Coconut source)
    def afterCursor(self) -> Graphemes:  #420 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(LineState, self.argState).afterCursor)()  #420 (line in Coconut source)


    @_coconut_tco  #422 (line in Coconut source)
    def save(self) -> InsertMode:  #422 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(T.Any, self.argState).save)()  #422 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg', 'argState'))  #422 (line in Coconut source)

_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #425 (line in Coconut source)

def startArg(arg: int, state: _coconut_typevar_S_5) -> ArgMode[_coconut_typevar_S_5]:  #425 (line in Coconut source)
    """
    startArg :: Int -> s -> ArgMode s
    """  #428 (line in Coconut source)
    return ArgMode(arg, state)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startArg)  #425 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #432 (line in Coconut source)

def addNum(digit: int, state: ArgMode[_coconut_typevar_S_6]) -> ArgMode[_coconut_typevar_S_6]:  #432 (line in Coconut source)
    """
    addNum :: Int -> ArgMode s -> ArgMode s
    -- (which stops at four digits)
    """  #436 (line in Coconut source)
    return state if state.arg >= 1000 else ArgMode(state.arg * 10 + digit, state.argState)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNum)  #432 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def _repeated(n: int, func: _coconut.typing.Callable[[_coconut_typevar_S_7], _coconut_typevar_S_7], state: _coconut_typevar_S_7) -> _coconut_typevar_S_7:  #440 (line in Coconut source)
    while True:  #440 (line in Coconut source)
        if n <= 1:  #440 (line in Coconut source)
            return _coconut_tail_call_of(func)(state)  #440 (line in Coconut source)
        try:  #440 (line in Coconut source)
            _coconut_tre_check_0 = _repeated is _coconut_recursive_func_4  #440 (line in Coconut source)
        except _coconut.NameError:  #440 (line in Coconut source)
            _coconut_tre_check_0 = False  #440 (line in Coconut source)
        if _coconut_tre_check_0:  #440 (line in Coconut source)
            (n, func, state,) = (n - 1, func, func(state),)  #440 (line in Coconut source)
            continue  #440 (line in Coconut source)
        else:  #440 (line in Coconut source)
            return _coconut_tail_call_of(_repeated)(n - 1, func, func(state))  #440 (line in Coconut source)
        return None  #440 (line in Coconut source)


_coconut_recursive_func_4 = _repeated  #440 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #440 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def applyArg(func: _coconut.typing.Callable[[_coconut_typevar_S_8], _coconut_typevar_S_8], state: ArgMode[_coconut_typevar_S_8]) -> _coconut_typevar_S_8:  #443 (line in Coconut source)
    """
    applyArg :: (s -> s) -> ArgMode s -> s
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(state.arg, func, state.argState)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArg)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def applyCmdArg(func: _coconut.typing.Callable[[InsertMode], InsertMode], state: ArgMode[CommandMode]) -> CommandMode:  #450 (line in Coconut source)
    """
    applyCmdArg :: (InsertMode -> InsertMode) -> ArgMode CommandMode -> CommandMode
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(withCommandMode)(partial(_repeated, state.arg, func), state.argState)  #454 (line in Coconut source)


# Other things that are shown in place of the line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCmdArg)  #450 (line in Coconut source)


class Message(_coconut.typing.NamedTuple("Message", [("messageText", 'str')])):  #460 (line in Coconut source)
    """
    newtype Message = Message {messageText :: String}
    """  #463 (line in Coconut source)
    __slots__ = ()  #460 (line in Coconut source)
    _coconut_is_data = True  #460 (line in Coconut source)
    __match_args__ = ('messageText',)  #460 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #460 (line in Coconut source)
    def __eq__(self, other):  #460 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #460 (line in Coconut source)
    def __hash__(self):  #460 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #460 (line in Coconut source)
    if not TYPE_CHECKING:  #460 (line in Coconut source)
        messageText: str  #460 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #460 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #460 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #460 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #460 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #460 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageText,) = _coconut.data_field_getters(1)  #460 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #460 (line in Coconut source)

    @_coconut_tco  #464 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #464 (line in Coconut source)
        return _coconut_tail_call_of(stringToGraphemes)(self.messageText)  #464 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #466 (line in Coconut source)
        return ()  #466 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageText',))  #466 (line in Coconut source)

class Password(_coconut.typing.NamedTuple("Password", [("passwordState", 'str'), ("passwordChar", 'Maybe[str]')])):  #469 (line in Coconut source)
    """
    data Password = Password {passwordState :: [Char], passwordChar :: Maybe Char}
    -- (here, what's been typed is in order)
    """  #473 (line in Coconut source)
    __slots__ = ()  #469 (line in Coconut source)
    _coconut_is_data = True  #469 (line in Coconut source)
    __match_args__ = ('passwordState', 'passwordChar')  #469 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #469 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #469 (line in Coconut source)
    def __eq__(self, other):  #469 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #469 (line in Coconut source)
    def __hash__(self):  #469 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #469 (line in Coconut source)
    if not TYPE_CHECKING:  #469 (line in Coconut source)
        passwordState: str  #469 (line in Coconut source)
        passwordChar: Maybe[str]  #469 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #469 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #469 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #469 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #469 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #469 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passwordState, passwordChar,) = _coconut.data_field_getters(2)  #469 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #469 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #474 (line in Coconut source)
        return prefix + tuple(  #474 (line in Coconut source)
            (mask for mask in self.passwordChar.__toList__() for _ in self.passwordState))  #475 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #478 (line in Coconut source)
        return ()  #478 (line in Coconut source)


    def toResult(self) -> str:  #480 (line in Coconut source)
        return self.passwordState  #480 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passwordState', 'passwordChar'))  #480 (line in Coconut source)

def addPasswordChar(c: str, password: Password) -> Password:  #483 (line in Coconut source)
    """
    addPasswordChar :: Char -> Password -> Password
    """  #486 (line in Coconut source)
    return Password(password.passwordState + c, password.passwordChar)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPasswordChar)  #483 (line in Coconut source)


def deletePasswordChar(password: Password) -> Password:  #490 (line in Coconut source)
    """
    deletePasswordChar :: Password -> Password
    """  #493 (line in Coconut source)
    return Password(password.passwordState[:-1], password.passwordChar)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deletePasswordChar)  #490 (line in Coconut source)


__all__ = [  #497 (line in Coconut source)
    "stringToGraphemes",  #498 (line in Coconut source)
    "graphemesToString",  #499 (line in Coconut source)
    "baseChar",  #500 (line in Coconut source)
    "mapBaseChars",  #501 (line in Coconut source)
    "graphemeWidth",  #502 (line in Coconut source)
    "LineState",  #503 (line in Coconut source)
    "lineChars",  #504 (line in Coconut source)
    "InsertMode",  #505 (line in Coconut source)
    "emptyIM",  #506 (line in Coconut source)
    "CommandMode",  #507 (line in Coconut source)
    "listSave",  #508 (line in Coconut source)
    "listRestore",  #509 (line in Coconut source)
    "goLeft",  #510 (line in Coconut source)
    "goRight",  #511 (line in Coconut source)
    "moveToStart",  #512 (line in Coconut source)
    "moveToEnd",  #513 (line in Coconut source)
    "insertGraphemes",  #514 (line in Coconut source)
    "insertString",  #515 (line in Coconut source)
    "insertChar",  #516 (line in Coconut source)
    "replaceCharIM",  #517 (line in Coconut source)
    "deleteNext",  #518 (line in Coconut source)
    "deletePrev",  #519 (line in Coconut source)
    "skipRight",  #520 (line in Coconut source)
    "skipLeft",  #521 (line in Coconut source)
    "transposeChars",  #522 (line in Coconut source)
    "goRightUntil",  #523 (line in Coconut source)
    "goLeftUntil",  #524 (line in Coconut source)
    "atStart",  #525 (line in Coconut source)
    "atEnd",  #526 (line in Coconut source)
    "overChar",  #527 (line in Coconut source)
    "beforeChar",  #528 (line in Coconut source)
    "afterChar",  #529 (line in Coconut source)
    "enterCommandModeRight",  #530 (line in Coconut source)
    "enterCommandMode",  #531 (line in Coconut source)
    "insertFromCommandMode",  #532 (line in Coconut source)
    "appendFromCommandMode",  #533 (line in Coconut source)
    "withCommandMode",  #534 (line in Coconut source)
    "deleteChar",  #535 (line in Coconut source)
    "replaceChar",  #536 (line in Coconut source)
    "pasteGraphemesBefore",  #537 (line in Coconut source)
    "pasteGraphemesAfter",  #538 (line in Coconut source)
    "ArgMode",  #539 (line in Coconut source)
    "startArg",  #540 (line in Coconut source)
    "addNum",  #541 (line in Coconut source)
    "applyArg",  #542 (line in Coconut source)
    "applyCmdArg",  #543 (line in Coconut source)
    "Message",  #544 (line in Coconut source)
    "Password",  #545 (line in Coconut source)
    "addPasswordChar",  #546 (line in Coconut source)
    "deletePasswordChar",  #547 (line in Coconut source)
    "Grapheme",  #548 (line in Coconut source)
    "Graphemes",  #549 (line in Coconut source)
    "Prefix",  #550 (line in Coconut source)
    "LineChars"]  #551 (line in Coconut source)
