#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd00ef8a3

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Dhall/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Parser (the dhall package): Dhall's syntax, parsed with Text.Megaparsec.

    exprFromText("(input)", "λ(x : Natural) → x + 1")   # an Either
    denote(...)                                         # without the Notes that say where each part was
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



import datetime as _datetime  #8 (line in Coconut source)
import ipaddress as _ipaddress  #9 (line in Coconut source)
import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import empty  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Data.Time.Calendar import gregorianMonthLength  #16 (line in Coconut source)
from prelude.Dhall.Syntax import Annot  #17 (line in Coconut source)
from prelude.Dhall.Syntax import App  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Assert  #17 (line in Coconut source)
from prelude.Dhall.Syntax import BoolIf  #17 (line in Coconut source)
from prelude.Dhall.Syntax import BoolLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #17 (line in Coconut source)
from prelude.Dhall.Syntax import BUILTINS  #17 (line in Coconut source)
from prelude.Dhall.Syntax import BytesLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Const  #17 (line in Coconut source)
from prelude.Dhall.Syntax import DateLiteral  #17 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Env  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Field  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Import  #17 (line in Coconut source)
from prelude.Dhall.Syntax import ImportType  #17 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import KEYWORDS  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Let  #17 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Local  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Merge  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Missing  #17 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Note  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #17 (line in Coconut source)
from prelude.Dhall.Syntax import OPERATORS  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Project  #17 (line in Coconut source)
from prelude.Dhall.Syntax import ProjectByType  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #17 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #17 (line in Coconut source)
from prelude.Dhall.Syntax import shallowDenote  #17 (line in Coconut source)
from prelude.Dhall.Syntax import ShowConstructor  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Some  #17 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #17 (line in Coconut source)
from prelude.Dhall.Syntax import TimeLiteral  #17 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZoneLiteral  #17 (line in Coconut source)
from prelude.Dhall.Syntax import ToMap  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #17 (line in Coconut source)
from prelude.Dhall.Syntax import Var  #17 (line in Coconut source)
from prelude.Dhall.Syntax import With  #17 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #64 (line in Coconut source)
from prelude.Text.Megaparsec import getOffset  #64 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #64 (line in Coconut source)
from prelude.Text.Megaparsec import many  #64 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #64 (line in Coconut source)
from prelude.Text.Megaparsec import option  #64 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #64 (line in Coconut source)
from prelude.Text.Megaparsec import ParseErrorBundle  #64 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #64 (line in Coconut source)
from prelude.Text.Megaparsec import scanned  #64 (line in Coconut source)


class Src(_coconut.typing.NamedTuple("Src", [("start", 'int'), ("end", 'int'), ("source", 'str')])):  #78 (line in Coconut source)
    """
    data Src = Src { srcStart :: !SourcePos, srcEnd :: !SourcePos, srcText :: Text }
    -- where a part of an expression is in its source, as indices
    """  #82 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('start', 'end', 'source')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        start: int  #78 (line in Coconut source)
        end: int  #78 (line in Coconut source)
        source: str  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, source,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __repr__(self):  #83 (line in Coconut source)
        return f"Src({self.start}, {self.end}, ...)"  #83 (line in Coconut source)


    @property  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def text(self) -> str:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self.source[self.start:self.end].rstrip)()  #86 (line in Coconut source)


    @property  #88 (line in Coconut source)
    def line(self) -> int:  #89 (line in Coconut source)
        return self.source.count("\n", 0, self.start) + 1  #89 (line in Coconut source)


    def __str__(self) -> str:  #91 (line in Coconut source)
        """The lines of the source that this is in, with their numbers."""  #92 (line in Coconut source)
        lines = self.source.split("\n")[self.line - 1:self.line + self.text.count("\n")]  #93 (line in Coconut source)
        width = len(str(self.line + len(lines) - 1))  #94 (line in Coconut source)
        return "\n".join((f"{self.line + i:>{width}}│ {line}" for i, line in enumerate(lines)))  #95 (line in Coconut source)


# Tokens:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'source'))  #95 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def _token(name: str, pattern: str) -> Parsec[_re.Match[str]]:  #101 (line in Coconut source)
    """What matches a regular expression, which can't be nothing."""  #102 (line in Coconut source)
    regex = _re.compile(pattern)  #103 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_re.Match[str], int])]:  #105 (line in Coconut source)
        match_ = regex.match(text, start)  #106 (line in Coconut source)
        return (match_, match_.end()) if match_ is not None else None  #107 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut, "_re": lambda: _re})  #105 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(name) if name else nothing, found)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #101 (line in Coconut source)


_SPACES = _re.compile(r"(?:[ \t\n]|\r\n|--[\t\x20-\U0010FFFF]*(?:\r?\n|\Z))*")  #112 (line in Coconut source)
_COMMENT_PART = _re.compile(r"\{-|-\}|(?:(?!\{-|-\})(?:[\t\n\x20-\U0010FFFF]|\r\n))+")  #113 (line in Coconut source)
_AFTER_SPACE = r"(?=[ \t\n]|\r\n|--|\{-)"  #114 (line in Coconut source)
_LABEL = _re.compile(r"[A-Za-z_][A-Za-z0-9_/-]*")  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _space_end(text: str, start: int) -> _coconut.typing.Optional[int]:  #118 (line in Coconut source)
    """Where the white space and comments after an index end (None if a comment doesn't)."""  #119 (line in Coconut source)
    while True:  #118 (line in Coconut source)
        end = _SPACES.match(text, start).end()  # type: ignore  #120 (line in Coconut source)
        if not text.startswith("{-", end):  #121 (line in Coconut source)
            return end  #122 (line in Coconut source)
        after = _comment_end(text, end + 2, 1)  #123 (line in Coconut source)
        if after is not None:  #124 (line in Coconut source)
            try:  #124 (line in Coconut source)
                _coconut_tre_check_0 = _space_end is _coconut_recursive_func_0  #124 (line in Coconut source)
            except _coconut.NameError:  #124 (line in Coconut source)
                _coconut_tre_check_0 = False  #124 (line in Coconut source)
            if _coconut_tre_check_0:  #124 (line in Coconut source)
                (text, start,) = (text, after,)  #124 (line in Coconut source)
                continue  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                return _coconut_tail_call_of(_space_end)(text, after)  #124 (line in Coconut source)
        return None  #124 (line in Coconut source)
        return None  #118 (line in Coconut source)


_coconut_recursive_func_0 = _space_end  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_space_end)  #118 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _comment_end(text: str, start: int, depth: int) -> _coconut.typing.Optional[int]:  #127 (line in Coconut source)
    while True:  #127 (line in Coconut source)
        if depth == 0:  #128 (line in Coconut source)
            return start  #129 (line in Coconut source)
        part = _COMMENT_PART.match(text, start)  #130 (line in Coconut source)
        if part is None:  #131 (line in Coconut source)
            return None  #132 (line in Coconut source)
        try:  #133 (line in Coconut source)
            _coconut_tre_check_0 = _comment_end is _coconut_recursive_func_1  #133 (line in Coconut source)
        except _coconut.NameError:  #133 (line in Coconut source)
            _coconut_tre_check_0 = False  #133 (line in Coconut source)
        if _coconut_tre_check_0:  #133 (line in Coconut source)
            (text, start, depth,) = (text, part.end(), depth + {"{-": 1, "-}": -1}.get(part[0], 0),)  #133 (line in Coconut source)
            continue  #133 (line in Coconut source)
        else:  #133 (line in Coconut source)
            return _coconut_tail_call_of(_comment_end)(text, part.end(), depth + {"{-": 1, "-}": -1}.get(part[0], 0))  #133 (line in Coconut source)
        return None  #127 (line in Coconut source)


_coconut_recursive_func_1 = _comment_end  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end)  #127 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _white_space(least: int) -> Parsec[None]:  #136 (line in Coconut source)
    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #137 (line in Coconut source)
        end = _space_end(text, start)  #138 (line in Coconut source)
        return (None, end) if end is not None and end >= start + least else None  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #137 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just("whitespace"), found)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_white_space)  #136 (line in Coconut source)


_space: Parsec[None] = _white_space(0)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
_space1: Parsec[None] = _white_space(1)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _after_space(name: str, func: _coconut.typing.Callable[[str, int], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, int])]]) -> Parsec[T.Any]:  #148 (line in Coconut source)
    """What a function finds after any white space, of which none is used up if there's nothing."""  #149 (line in Coconut source)

    @_coconut_tco  #151 (line in Coconut source)
    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, int])]:  #151 (line in Coconut source)
        end = _space_end(text, start)  #152 (line in Coconut source)
        if end is not None:  #153 (line in Coconut source)
            return _coconut_tail_call_of(func)(text, end)  #153 (line in Coconut source)
        return None  #153 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T})  #151 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(name) if name else nothing, found)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_space)  #148 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _symbol(name: str, pattern: str) -> Parsec[str]:  #158 (line in Coconut source)
    """Something after any white space."""  #159 (line in Coconut source)
    regex = _re.compile(pattern)  #160 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #162 (line in Coconut source)
        match_ = regex.match(text, start)  #163 (line in Coconut source)
        return (match_[0], match_.end()) if match_ is not None else None  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #162 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)(name, found)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #158 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _keyword(word: str) -> Parsec[str]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(f'"{word}"', word + _AFTER_SPACE)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _punctuation(char: str) -> Parsec[str]:  #172 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(f"'{char}'", _re.escape(char))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_punctuation)  #172 (line in Coconut source)


_comma = _punctuation(",")  #175 (line in Coconut source)
_arrow = _symbol('"→"', "→|->")  #176 (line in Coconut source)
_colon = _symbol("':' and a space", ":" + _AFTER_SPACE)  #177 (line in Coconut source)
_equals = _punctuation("=")  #178 (line in Coconut source)
_open_parens, _close_parens = _punctuation("("), _punctuation(")")  #179 (line in Coconut source)
_close_brace, _close_bracket = _punctuation("}"), _punctuation("]")  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _label_with(name: str, allowed: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #183 (line in Coconut source)
    """A label, which might be in backticks (and then can be any)."""  #184 (line in Coconut source)
    quoted = _re.compile("`([\\x20-\\x5F\\x61-\\x7E]*)`")  #185 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #187 (line in Coconut source)
        word = _LABEL.match(text, start)  #188 (line in Coconut source)
        if word is not None:  #189 (line in Coconut source)
            return (word[0], word.end()) if allowed(word[0]) else None  #190 (line in Coconut source)
        in_quotes = quoted.match(text, start)  #191 (line in Coconut source)
        return (in_quotes[1], in_quotes.end()) if in_quotes is not None else None  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #187 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)(name, found)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_with)  #183 (line in Coconut source)


_RESERVED = BUILTINS | {"Type", "Kind", "Sort", "True", "False"}  #197 (line in Coconut source)

_label = _label_with("label", (lambda word: word not in KEYWORDS and word not in _RESERVED))  #199 (line in Coconut source)
_any_label = _label_with("any label", (lambda word: word not in KEYWORDS))  #200 (line in Coconut source)
_any_label_or_some = _label_with("any label", (lambda word: word not in KEYWORDS or word == "Some"))  #201 (line in Coconut source)


# Expressions:


@_coconut_tco  #207 (line in Coconut source)
def _noted(p: Parsec[Expr]) -> Parsec[Expr]:  #207 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #208 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(p.__bind__(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))) for [text, start] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #208 (line in Coconut source)
    else:  # type: ignore  #208 (line in Coconut source)
        @_coconut_tco  # type: ignore  #208 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #208 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #208 (line in Coconut source)
            _coconut_match_check_0 = False  # type: ignore  #208 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #208 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
                text = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
                start = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #208 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #208 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  # type: ignore  #208 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  # type: ignore  #208 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_0[0]  # type: ignore  #208 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_0[1]  # type: ignore  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #208 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #208 (line in Coconut source)
                text = _coconut_match_set_name_text  # type: ignore  #208 (line in Coconut source)
                start = _coconut_match_set_name_start  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  # type: ignore  #208 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_here.__bind__(def ((text, start)) => p.__bind__(e => getOffset.__fmap__(end => Note(Src(start, end, text), e))))  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_check_0 is False:  # type: ignore  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('_here.__bind__(def ((text, start)) => p.__bind__(e => getOffset.__fmap__(end => Note(Src(start, end, text), e))))  # type: ignore', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #208 (line in Coconut source)
            return _coconut_tail_call_of(p.__bind__)(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))  # type: ignore  #208 (line in Coconut source)

    return _coconut_tail_call_of(_here.__bind__)(((lambda _coconut_lambda_arg_0: ([(p.__bind__(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))) for [text, start] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  # type: ignore  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noted)  #207 (line in Coconut source)


_here: Parsec[(_coconut.typing.Tuple[str, int])] = scanned(nothing, lambda text, i: ((text, i), i))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _peek(table: T.Dict[str, Parsec[T.Any]], otherwise: Parsec[T.Any]) -> Parsec[T.Any]:  #214 (line in Coconut source)
    """The parser for what starts with the next character."""  #215 (line in Coconut source)
    return _coconut_tail_call_of(scanned(nothing, lambda text, i: (text[i:i + 1], i)).__bind__)(lambda c: table.get(c, otherwise))  #216 (line in Coconut source)


#: expr :: Parser (Expr Src Import)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek)  #214 (line in Coconut source)


expression: Parsec[Expr] = lazy(lambda: _noted(_expression))  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


@lazy  #223 (line in Coconut source)
@do  #224 (line in Coconut source)
async def _lambda() -> Parsec[Expr]:  #225 (line in Coconut source)
    await _token("lambda", r"λ|\\")  #226 (line in Coconut source)
    name, tp = await _binder  #227 (line in Coconut source)
    await _arrow  #228 (line in Coconut source)
    await _space  #229 (line in Coconut source)
    return expression.__fmap__(lambda body: Lam(name, tp, body))  #230 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lambda)  #223 (line in Coconut source)


@lazy  #233 (line in Coconut source)
@do  #234 (line in Coconut source)
async def _forall() -> Parsec[Expr]:  #235 (line in Coconut source)
    await _token("forall", r"∀|forall")  #236 (line in Coconut source)
    name, tp = await _binder  #237 (line in Coconut source)
    await _arrow  #238 (line in Coconut source)
    await _space  #239 (line in Coconut source)
    return expression.__fmap__(lambda body: Pi(name, tp, body))  #240 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forall)  #233 (line in Coconut source)


@lazy  #243 (line in Coconut source)
@do  #244 (line in Coconut source)
async def _binder() -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #245 (line in Coconut source)
    """(x : A)"""  #246 (line in Coconut source)
    await _open_parens  #247 (line in Coconut source)
    name = await _label  #248 (line in Coconut source)
    await _colon  #249 (line in Coconut source)
    await _space  #250 (line in Coconut source)
    tp = await expression  #251 (line in Coconut source)
    await _close_parens  #252 (line in Coconut source)
    return pure((name, tp))  #253 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binder)  #243 (line in Coconut source)


@lazy  #256 (line in Coconut source)
@do  #257 (line in Coconut source)
async def _if() -> Parsec[Expr]:  #258 (line in Coconut source)
    await _keyword("if")  #259 (line in Coconut source)
    await _space  #260 (line in Coconut source)
    condition = await expression  #261 (line in Coconut source)
    await _keyword("then")  #262 (line in Coconut source)
    await _space  #263 (line in Coconut source)
    yes = await expression  #264 (line in Coconut source)
    await _keyword("else")  #265 (line in Coconut source)
    await _space  #266 (line in Coconut source)
    return expression.__fmap__(lambda no: BoolIf(condition, yes, no))  #267 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if)  #256 (line in Coconut source)


@lazy  #270 (line in Coconut source)
@do  #271 (line in Coconut source)
async def _let() -> Parsec[Expr]:  #272 (line in Coconut source)
    bindings = await many(_binding)  #273 (line in Coconut source)
    await _keyword("in")  #274 (line in Coconut source)
    await _space  #275 (line in Coconut source)
    body = await expression  #276 (line in Coconut source)
    return pure(reduce(lambda inner, binding: Let(*binding, inner), reversed(bindings), body))  #277 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_let)  #270 (line in Coconut source)


@lazy  #280 (line in Coconut source)
@do  #281 (line in Coconut source)
async def _binding() -> Parsec[(_coconut.typing.Tuple[str, _coconut.typing.Optional[Expr], Expr])]:  #282 (line in Coconut source)
    await _keyword("let")  #283 (line in Coconut source)
    name = await _label  #284 (line in Coconut source)
    tp = await option(None, _annotation)  #285 (line in Coconut source)
    await _equals  #286 (line in Coconut source)
    await _space  #287 (line in Coconut source)
    value = await expression  #288 (line in Coconut source)
    await _space1  #289 (line in Coconut source)
    return pure((name, tp, value))  #290 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binding)  #280 (line in Coconut source)


_annotation: Parsec[Expr] = _colon.__bind__(lambda _: _space).__bind__(lambda _: expression)  #293 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #293 (line in Coconut source)
_assert: Parsec[Expr] = _token("assert", "assert").__bind__(lambda _: _annotation).__fmap__(Assert)  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)


def _is_word(word: str) -> _coconut.typing.Callable[[str, int], bool]:  #297 (line in Coconut source)
    """Whether there's just this word at an index."""  #298 (line in Coconut source)
    return (lambda text, i: (lambda found: found is not None and found[0] == word)(_LABEL.match(text, i)))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_word)  #297 (line in Coconut source)


def _expression_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[Expr], int]):  #302 (line in Coconut source)
    """The parser for the expression at an index."""  #303 (line in Coconut source)
    char = text[start:start + 1]  #304 (line in Coconut source)
    word = _LABEL.match(text, start)  #305 (line in Coconut source)
    return (  #306 (line in Coconut source)
        _lambda if char in ("λ", "\\")  #307 (line in Coconut source)
        else _forall if char == "∀"  #308 (line in Coconut source)
        else _statements.get(word[0], _operation) if word is not None  #309 (line in Coconut source)
        else _operation,  #310 (line in Coconut source)
        start)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expression_at)  #302 (line in Coconut source)


_statements: T.Dict[str, Parsec[Expr]] = {  #315 (line in Coconut source)
    "if": _if,  #316 (line in Coconut source)
    "let": _let,  #317 (line in Coconut source)
    "forall": _forall,  #318 (line in Coconut source)
    "assert": _assert}  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)

_expression: Parsec[Expr] = scanned(Just("expression"), _expression_at).__bind__(ident)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@lazy  #325 (line in Coconut source)
@do  #326 (line in Coconut source)
async def _operation() -> Parsec[Expr]:  #327 (line in Coconut source)
    """Operators, and what comes after them: with, an annotation, or the result of a function's type."""  #328 (line in Coconut source)
    kind, first = await _application_of  #329 (line in Coconut source)
    updates = await many(_update) if kind == "operand" else []  #330 (line in Coconut source)
    if updates:  #331 (line in Coconut source)
        return pure(reduce(lambda e, update: With(e, *update), updates, first))  #332 (line in Coconut source)
    e = await _operators(0, first)  #333 (line in Coconut source)
    arrow = await option("", _arrow_or_colon)  #334 (line in Coconut source)
    if not arrow:  #335 (line in Coconut source)
        return empty if _is_empty_list(e) else pure(e)  #336 (line in Coconut source)
    await _space  #337 (line in Coconut source)
    return expression.__fmap__(_coconut_partial(_annotated, e, kind) if arrow == ":" else _coconut_partial(Pi, "_", e))  #338 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operation)  #325 (line in Coconut source)


_arrow_or_colon = _symbol('"→" or \':\'', "→|->|:" + _AFTER_SPACE)  #341 (line in Coconut source)


def _is_empty_list(e: Expr) -> bool:  #344 (line in Coconut source)
    return shallowDenote(e) == ListLit(None, ())  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty_list)  #344 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _annotated(e: Expr, kind: str, tp: Expr) -> Expr:  #347 (line in Coconut source)
    _coconut_case_match_to_0 = (shallowDenote(e), kind)  #348 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #349 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #349 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #349 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_1, ListLit):  #349 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] is None):  #349 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[1]  #349 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 0):  #349 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #349 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #349 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ListLit(None, ()), _) = ListLit(tp, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #349 (line in Coconut source)
        return _coconut_tail_call_of(ListLit)(tp, ())  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #350 (line in Coconut source)
        if not TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #350 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #350 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_sentinel  #350 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #350 (line in Coconut source)
                handlers = _coconut_sentinel  #350 (line in Coconut source)
                x = _coconut_sentinel  #350 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] == "keyword"):  #350 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Merge):  #350 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Merge, 'Merge', 3)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[2] is None):  #350 (line in Coconut source)
                        _coconut_match_set_name_handlers = _coconut_match_temp_5[0]  #350 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #350 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #350 (line in Coconut source)
            if _coconut_case_match_check_0:  #350 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #350 (line in Coconut source)
                x = _coconut_match_set_name_x  #350 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #350 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Merge(handlers, x, None), "keyword") = Merge(handlers, x, tp)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #350 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #350 (line in Coconut source)
            return _coconut_tail_call_of(Merge)(handlers, x, tp)  #350 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #351 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #351 (line in Coconut source)
                x = _coconut_sentinel  #351 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] == "keyword"):  #351 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ToMap):  #351 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ToMap, 'ToMap', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[1] is None):  #351 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #351 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #351 (line in Coconut source)
            if _coconut_case_match_check_0:  #351 (line in Coconut source)
                x = _coconut_match_set_name_x  #351 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #351 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ToMap(x, None), "keyword") = ToMap(x, tp)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #351 (line in Coconut source)
            return _coconut_tail_call_of(ToMap)(x, tp)  #351 (line in Coconut source)
    return _coconut_tail_call_of(Annot)(e, tp)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated)  #347 (line in Coconut source)


@lazy  #355 (line in Coconut source)
@do  #356 (line in Coconut source)
async def _update() -> Parsec[(_coconut.typing.Tuple[T.Tuple[_coconut.typing.Optional[str], ...], Expr])]:  #357 (line in Coconut source)
    """with a.b = x"""  #358 (line in Coconut source)
    await _spaced_word("with")  #359 (line in Coconut source)
    first = await _component  #360 (line in Coconut source)
    others = await many(_dot.__bind__(lambda _: _component))  #361 (line in Coconut source)
    await _equals  #362 (line in Coconut source)
    await _space  #363 (line in Coconut source)
    value = await _application.__bind__(_coconut_partial(_operators, 0))  #364 (line in Coconut source)
    return pure(((first, *others), value))  #365 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #355 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _spaced_word(word: str) -> Parsec[None]:  #368 (line in Coconut source)
    """A keyword that has white space on both sides."""  #369 (line in Coconut source)
    is_word = _is_word(word)  #370 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #372 (line in Coconut source)
        end = _space_end(text, start)  #373 (line in Coconut source)
        if end is None or end == start or not is_word(text, end):  #374 (line in Coconut source)
            return None  #375 (line in Coconut source)
        after = _space_end(text, end + len(word))  #376 (line in Coconut source)
        return (None, after) if after is not None and after > end + len(word) else None  #377 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #372 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(f'"{word}"'), found)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced_word)  #368 (line in Coconut source)


_component: Parsec[_coconut.typing.Optional[str]] = _any_label_or_some.__alt__(_symbol("'?'", r"\?").__fmap__(const(None)))  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)
_dot = _symbol("'.'", r"\.(?!/|\./)")  #383 (line in Coconut source)


# Operators, each of which is parsed by how tightly it binds:


_OPERATOR = _re.compile(  #389 (line in Coconut source)
    r"===|≡|\?" + _AFTER_SPACE + r"|\|\||\+\+|\+" + _AFTER_SPACE + r"|#|&&|/\\|∧|//\\\\|⩓|//|⫽|\*|==|!=")  #390 (line in Coconut source)
_coconut_where__unicode_0 = {"≡": "===", "∧": "/\\", "⫽": "//", "⩓": "//\\\\"}  #395 (line in Coconut source)


_LEVELS: T.Dict[str, int] = {  #392 (line in Coconut source)
    **{op: i for i, op in enumerate(OPERATORS)}, **{also: OPERATORS.index(op) for also, op in _coconut_where__unicode_0.items()}}  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def _operator_from(least: int) -> Parsec[int]:  #398 (line in Coconut source)
    """The level of the next operator, if it's at least this one, and any white space after it."""  #399 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #401 (line in Coconut source)
        op = _OPERATOR.match(text, start)  #402 (line in Coconut source)
        if op is None or _LEVELS[op[0]] < least:  #403 (line in Coconut source)
            return None  #404 (line in Coconut source)
        after = _space_end(text, op.end())  #405 (line in Coconut source)
        return (_LEVELS[op[0]], after) if after is not None else None  #406 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #401 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)("operator", found)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator_from)  #398 (line in Coconut source)


_operators_from: T.List[Parsec[int]] = [*map(_operator_from, range(len(OPERATORS))),]  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #411 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _operators(least: int, left: Expr) -> Parsec[Expr]:  #414 (line in Coconut source)
    """The rest of an expression that starts with left, whose operators are of at least this level."""  #415 (line in Coconut source)
    return _coconut_tail_call_of(option(-1, _operators_from[least]).__bind__)(lambda level: (  #416 (line in Coconut source)
        pure(left) if level < 0  #417 (line in Coconut source)
        else _application.__bind__(_coconut_partial(_operators, level + 1)).__bind__(  #418 (line in Coconut source)
            lambda right: _operators(least, _joined(level, left, right)))))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators)  #414 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _joined(level: int, left: Expr, right: Expr) -> Expr:  #424 (line in Coconut source)
    return _coconut_tail_call_of(_spanning)(left, right, Op(OPERATORS[level], left, right))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #424 (line in Coconut source)


if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _spanning(left: Expr, right: Expr, e: Expr) -> Expr:  #427 (line in Coconut source)
        """An expression from the start of one Note to the end of another."""  #427 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #430 (line in Coconut source)
        if _coconut.isinstance(left, Note) and _coconut.isinstance(right, Note) and _coconut.bool():  #430 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Note)(left)[0]  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Src)  #430 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Note)(right)[0]  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Src)  #430 (line in Coconut source)
            start = _coconut_case_item_0.start  #430 (line in Coconut source)
            text = _coconut_case_item_0.source  #430 (line in Coconut source)
            end = _coconut_case_item_1.end  #430 (line in Coconut source)
            return Note(Src(start, end, text), e)  #430 (line in Coconut source)
        return e  #431 (line in Coconut source)


# Functions with their arguments:


else:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    @_coconut_match_params('2 left, right, e', {"left": 'Expr', "right": 'Expr', "e": 'Expr', "return": 'Expr'})  #428 (line in Coconut source)
    def _spanning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
        """An expression from the start of one Note to the end of another."""  #427 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #427 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #427 (line in Coconut source)
        if not _coconut_match_check_1:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #430 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #430 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #430 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Note)) and (_coconut.isinstance(_coconut_match_temp_9, Note)):  #430 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Note, 'Note', 2)  # type: _coconut_matched_fields  #430 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Note, 'Note', 2)  # type: _coconut_matched_fields  #430 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_10  #430 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #430 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[0]  #430 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #430 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_13, Src)) and (_coconut.isinstance(_coconut_match_temp_14, Src)):  #430 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Src and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, Src, 'Src', 3)  #430 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Src and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, Src, 'Src', 3)  #430 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #430 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_15[0]  #430 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_15[2]  #430 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_16[1]  #430 (line in Coconut source)
                                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                                    _coconut_match_check_1 = True  #430 (line in Coconut source)
            if _coconut_match_check_1:  #430 (line in Coconut source)
                start = _coconut_match_set_name_start  #430 (line in Coconut source)
                text = _coconut_match_set_name_text  #430 (line in Coconut source)
                end = _coconut_match_set_name_end  #430 (line in Coconut source)
                e = _coconut_match_set_name_e  #430 (line in Coconut source)

                return _coconut_tail_call_of(Note)(Src(start, end, text), e)  #430 (line in Coconut source)

        if not _coconut_match_check_1:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #431 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_17  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_1 = True  #431 (line in Coconut source)
            if _coconut_match_check_1:  #431 (line in Coconut source)
                e = _coconut_match_set_name_e  #431 (line in Coconut source)

                return e  #431 (line in Coconut source)






        if _coconut_match_check_1 is False:  #427 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _spanning:', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)




def _starts_argument(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #437 (line in Coconut source)
    """White space and then what could be a function's argument, which doesn't include keywords."""  #438 (line in Coconut source)
    end = _space_end(text, start)  #439 (line in Coconut source)
    if end is None or end == start:  #440 (line in Coconut source)
        return None  #441 (line in Coconut source)
    word = _LABEL.match(text, end)  #442 (line in Coconut source)
    return (  #443 (line in Coconut source)
        (None, end)  #444 (line in Coconut source)
        if (  #445 (line in Coconut source)
            word[0] not in KEYWORDS or word[0] in ("Infinity", "NaN", "missing")  #446 (line in Coconut source)
            if word is not None  #447 (line in Coconut source)
            else _ARGUMENT.match(text, end))  #448 (line in Coconut source)
        else None)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_argument)  #437 (line in Coconut source)


_ARGUMENT = _re.compile(r"""["`(\[{<0-9]|''|[+-](?:[0-9]|Infinity)|\.\.?/|~/|/(?![/\\])""")  #454 (line in Coconut source)

_argument: Parsec[Expr] = scanned(nothing, _starts_argument).__bind__(lambda _: _operand)  #456 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #456 (line in Coconut source)


def _applied(f: Expr, args: _coconut.typing.Iterable[Expr]) -> Expr:  #459 (line in Coconut source)
    return reduce(lambda f, x: _spanning(f, x, App(f, x)), args, f)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #459 (line in Coconut source)


_KEYWORD_FUNCTIONS: T.Dict[str, _coconut.typing.Callable[[Expr], Expr]] = {  #462 (line in Coconut source)
    "Some": Some,  #463 (line in Coconut source)
    "toMap": _coconut_complex_partial(ToMap, {1: None}, 2, ()),  #464 (line in Coconut source)
    "showConstructor": ShowConstructor}  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #462 (line in Coconut source)


@lazy  #469 (line in Coconut source)
@do  #470 (line in Coconut source)
async def _of_keyword() -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #471 (line in Coconut source)
    """merge, Some, toMap, or showConstructor, with its argument, which can be a function with the arguments after it."""  #472 (line in Coconut source)
    word = await _token("", r"merge|Some|toMap|showConstructor")  #473 (line in Coconut source)
    await _space1  #474 (line in Coconut source)
    if word[0] == "merge":  #475 (line in Coconut source)
        handlers = await _operand  #476 (line in Coconut source)
        await _space1  #477 (line in Coconut source)
        x = await _operand  #478 (line in Coconut source)
        return _arguments_of("keyword", Merge(handlers, x, None))  #479 (line in Coconut source)
    argument = await _operand  #480 (line in Coconut source)
    return _arguments_of("keyword", _KEYWORD_FUNCTIONS[word[0]](argument))  #481 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_keyword)  #469 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _arguments_of(kind: str, f: Expr) -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #484 (line in Coconut source)
    return _coconut_tail_call_of(many(_argument).__fmap__)(lambda args: ("application", _applied(f, args)) if args else (kind, f))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments_of)  #484 (line in Coconut source)


def _application_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[(_coconut.typing.Tuple[str, Expr])], int]):  #488 (line in Coconut source)
    word = _LABEL.match(text, start)  #489 (line in Coconut source)
    return (  #490 (line in Coconut source)
        _of_keyword if word is not None and word[0] in ("merge", "Some", "toMap", "showConstructor")  #491 (line in Coconut source)
        else _operand.__bind__(_coconut_partial(_arguments_of, "operand")),  #492 (line in Coconut source)
        start)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application_at)  #488 (line in Coconut source)


_application_of: Parsec[(_coconut.typing.Tuple[str, Expr])] = scanned(Just("expression"), _application_at).__bind__(ident)  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)
_application: Parsec[Expr] = _application_of.__fmap__(_coconut.operator.itemgetter((1)))  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #498 (line in Coconut source)


# Fields:


def _operand_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[Expr], int]):  #504 (line in Coconut source)
    return (_import if text[start:start + 1] in ("/", ".", "~") or _IMPORT_WORD.match(text, start) else _completed, start)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand_at)  #504 (line in Coconut source)


_IMPORT_WORD = _re.compile("env:|https?://|missing(?![A-Za-z0-9_/-])")  #508 (line in Coconut source)


@lazy  #511 (line in Coconut source)
@do  #512 (line in Coconut source)
async def _completed() -> Parsec[Expr]:  #513 (line in Coconut source)
    first = await _selected  #514 (line in Coconut source)
    default = await option(None, _symbol('"::"', "::").__bind__(lambda _: _space).__bind__(lambda _: _selected))  #515 (line in Coconut source)
    return pure(first if default is None else Op("::", first, default))  #516 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #511 (line in Coconut source)


_operand: Parsec[Expr] = _noted(scanned(nothing, _operand_at).__bind__(ident))  #519 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #519 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _selections(e: Expr) -> Parsec[Expr]:  #522 (line in Coconut source)
    """An expression with the fields after it."""  #523 (line in Coconut source)
    return _coconut_tail_call_of(many(_selection).__fmap__)(lambda selections: reduce(lambda x, select: select(x), selections, e))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selections)  #522 (line in Coconut source)


_selected: Parsec[Expr] = lazy(lambda: _primitive.__bind__(_selections))  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)

_selection: Parsec[_coconut.typing.Callable[[Expr], Expr]] = lazy(lambda: _symbol("'.'", r"\.(?=(?:[ \t\r\n]|--|\{-)*[A-Za-z_`{(])").__bind__(lambda _: _space).__bind__(  #529 (line in Coconut source)
    lambda _: _peek({"{": _labels, "(": _type_selection}, _any_label.__fmap__(lambda name: _coconut_complex_partial(Field, {1: name}, 2, ())))))  #530 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #529 (line in Coconut source)


@lazy  #534 (line in Coconut source)
@do  #535 (line in Coconut source)
async def _type_selection() -> Parsec[_coconut.typing.Callable[[Expr], Expr]]:  #536 (line in Coconut source)
    await _open_parens  #537 (line in Coconut source)
    await _space  #538 (line in Coconut source)
    tp = await expression  #539 (line in Coconut source)
    await _close_parens  #540 (line in Coconut source)
    return pure(_coconut_complex_partial(ProjectByType, {1: tp}, 2, ()))  #541 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_selection)  #534 (line in Coconut source)


@lazy  #544 (line in Coconut source)
@do  #545 (line in Coconut source)
async def _labels() -> Parsec[_coconut.typing.Callable[[Expr], Expr]]:  #546 (line in Coconut source)
    await _punctuation("{")  #547 (line in Coconut source)
    await optional(_comma)  #548 (line in Coconut source)
    names = await _separated(_comma, _any_label_or_some)  #549 (line in Coconut source)
    await _close_brace  #550 (line in Coconut source)
    return pure(_coconut_complex_partial(Project, {1: tuple(names)}, 2, ()))  #551 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #544 (line in Coconut source)


@lazy  #554 (line in Coconut source)
@_coconut_tco  #555 (line in Coconut source)
def _nothing_more():  #555 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #555 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #558 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def _separated(separator: Parsec[T.Any], item: Parsec[_coconut_typevar_A_0]) -> Parsec[T.List[_coconut_typevar_A_0]]:  #558 (line in Coconut source)
    """Any number of items, with separators between them, and maybe also after the last."""  #559 (line in Coconut source)
    return _coconut_tail_call_of(option(None, item.__fmap__(lambda x: (x,))).__bind__)(lambda first: (  #560 (line in Coconut source)
        pure([]) if first is None  #561 (line in Coconut source)
        else optional(separator).__bind__(lambda found: (  #562 (line in Coconut source)
            _separated(separator, item).__fmap__(lambda others: [*first, *others]) if (isinstance)(found, Just)  #563 (line in Coconut source)
            else pure([*first,])))))  #564 (line in Coconut source)


# Literals and the like:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #558 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _literal(e: Expr) -> Parsec[Expr]:  #572 (line in Coconut source)
    return _coconut_tail_call_of(pure)(e)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #572 (line in Coconut source)


_NAMED: T.Dict[str, Expr] = {  #575 (line in Coconut source)
    **{name: Builtin(name) for name in BUILTINS},  #576 (line in Coconut source)
    **{sort: Const(sort) for sort in ("Type", "Kind", "Sort")},  #577 (line in Coconut source)
    "True": BoolLit(True),  #578 (line in Coconut source)
    "False": BoolLit(False),  #579 (line in Coconut source)
    "Infinity": DoubleLit(float("inf")),  #580 (line in Coconut source)
    "NaN": DoubleLit(float("nan"))}  #581 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #575 (line in Coconut source)

_index: Parsec[int] = _symbol("'@'", r"@").__bind__(lambda _: _space).__bind__(lambda _: _natural)  #584 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #584 (line in Coconut source)


def _word_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Parsec[Expr], int])]:  #587 (line in Coconut source)
    """The parser for what starts with a letter."""  #588 (line in Coconut source)
    word = _LABEL.match(text, start)  #589 (line in Coconut source)
    if word is None:  #590 (line in Coconut source)
        return None  #591 (line in Coconut source)
    name, end = word[0], word.end()  #592 (line in Coconut source)
    return (  #593 (line in Coconut source)
        (pure(_NAMED[name]), end) if name in _NAMED  #594 (line in Coconut source)
        else None if name in KEYWORDS  #595 (line in Coconut source)
        else (option(0, _index).__fmap__(lambda index: Var(name, index)), end))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word_at)  #587 (line in Coconut source)


_word: Parsec[Expr] = scanned(Just("expression"), _word_at).__bind__(ident)  #600 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #600 (line in Coconut source)
_quoted_variable: Parsec[Expr] = _label.__bind__(lambda name: option(0, _index).__fmap__(lambda index: Var(name, index)))  #601 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #601 (line in Coconut source)


@lazy  #604 (line in Coconut source)
@do  #605 (line in Coconut source)
async def _parenthesized() -> Parsec[Expr]:  #606 (line in Coconut source)
    await _open_parens  #607 (line in Coconut source)
    await _space  #608 (line in Coconut source)
    e = await expression  #609 (line in Coconut source)
    await _close_parens  #610 (line in Coconut source)
    return pure(e)  #611 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parenthesized)  #604 (line in Coconut source)


_NATURAL = r"0x[0-9A-Fa-f]+|0b[01]+|[1-9][0-9]*|0"  #614 (line in Coconut source)
_NUMBER = _re.compile(fr"""
    (?P<bytes>0x"(?:[0-9A-Fa-f][0-9A-Fa-f])*")
    | (?P<date>\d{{4}}-\d\d-\d\d)(?:[Tt](?P<time>\d\d:\d\d:\d\d(?:\.\d+)?)(?P<zone>[Zz]|[+-]\d\d:\d\d)?)?
    | (?P<time2>\d\d:\d\d:\d\d(?:\.\d+)?)(?P<zone2>[Zz]|[+-]\d\d:\d\d)?
    | (?P<zone3>[+-]\d\d:\d\d)
    | (?P<double>[+-]?\d+(?:\.\d+(?:[eE][+-]?\d+)?|[eE][+-]?\d+)|-Infinity)
    | (?P<integer>[+-](?:{_NATURAL}))
    | (?P<natural>{_NATURAL})
""", _re.VERBOSE | _re.ASCII)  #623 (line in Coconut source)


def _natural_of(digits: str) -> int:  #626 (line in Coconut source)
    return int(digits, 0)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_of)  #626 (line in Coconut source)


_natural: Parsec[int] = _token("natural number", _NATURAL).__fmap__(lambda m: _natural_of(m[0]))  #629 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #629 (line in Coconut source)


@lazy  #632 (line in Coconut source)
@do  #633 (line in Coconut source)
async def _number() -> Parsec[Expr]:  #634 (line in Coconut source)
    found = await scanned(Just("literal"), _number_at)  #635 (line in Coconut source)
    return pure(found) if (isinstance)(found, tuple) else Parsec.__fail__(found)  # type: ignore  #636 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #632 (line in Coconut source)


def _number_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Expr, str], int])]:  #639 (line in Coconut source)
    """A literal, or what's wrong with it."""  #640 (line in Coconut source)
    number = _NUMBER.match(text, start)  #641 (line in Coconut source)
    return (_number_of(number.groupdict()), number.end()) if number is not None else None  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_at)  #639 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def _number_of(parts: T.Dict[str, T.Any]) -> _coconut.typing.Union[Expr, str]:  #645 (line in Coconut source)
    _coconut_case_match_to_1 = {name: part for name, part in parts.items() if part is not None}  #646 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #647 (line in Coconut source)
    if TYPE_CHECKING:  #647 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #647 (line in Coconut source)
        _coconut_match_set_name_digits = _coconut_sentinel  #647 (line in Coconut source)
        digits = _coconut_sentinel  #647 (line in Coconut source)
    if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #647 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_case_match_to_1.get("bytes", _coconut_sentinel)  #647 (line in Coconut source)
        if _coconut_match_temp_18 is not _coconut_sentinel:  #647 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_match_temp_18  #647 (line in Coconut source)
            _coconut_case_match_check_1 = True  #647 (line in Coconut source)
    if _coconut_case_match_check_1:  #647 (line in Coconut source)
        digits = _coconut_match_set_name_digits  #647 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #647 (line in Coconut source)
        return _coconut_tail_call_of(BytesLit)(bytes.fromhex(digits[3:-1]))  #648 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #649 (line in Coconut source)
        if not TYPE_CHECKING:  #649 (line in Coconut source)
            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping))  #649 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #649 (line in Coconut source)
            if TYPE_CHECKING:  #649 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #649 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #649 (line in Coconut source)
                digits = _coconut_sentinel  #649 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #649 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_1.get("natural", _coconut_sentinel)  #649 (line in Coconut source)
                if _coconut_match_temp_19 is not _coconut_sentinel:  #649 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_19  #649 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #649 (line in Coconut source)
            if _coconut_case_match_check_1:  #649 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #649 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #649 (line in Coconut source)
            return _coconut_tail_call_of(NaturalLit)(_natural_of(digits))  #650 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #651 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #651 (line in Coconut source)
            if TYPE_CHECKING:  #651 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #651 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #651 (line in Coconut source)
                digits = _coconut_sentinel  #651 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #651 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_1.get("integer", _coconut_sentinel)  #651 (line in Coconut source)
                if _coconut_match_temp_20 is not _coconut_sentinel:  #651 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_20  #651 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #651 (line in Coconut source)
            if _coconut_case_match_check_1:  #651 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #651 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #651 (line in Coconut source)
            return _coconut_tail_call_of(IntegerLit)(_natural_of(digits[1:]) * (-1 if digits[0] == "-" else 1))  #652 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #653 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #653 (line in Coconut source)
            if TYPE_CHECKING:  #653 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #653 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #653 (line in Coconut source)
                digits = _coconut_sentinel  #653 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #653 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_1.get("double", _coconut_sentinel)  #653 (line in Coconut source)
                if _coconut_match_temp_21 is not _coconut_sentinel:  #653 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_21  #653 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #653 (line in Coconut source)
            if _coconut_case_match_check_1:  #653 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #653 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #653 (line in Coconut source)
            x = float(digits)  #654 (line in Coconut source)
            if x in (float("inf"), -float("inf")) and "I" not in digits:  #655 (line in Coconut source)
                return "double out of bounds"  #655 (line in Coconut source)
            return _coconut_tail_call_of(DoubleLit)(x)  #655 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #656 (line in Coconut source)
        if TYPE_CHECKING:  #656 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #656 (line in Coconut source)
        others = _coconut_case_match_to_1  #656 (line in Coconut source)
        try:  #657 (line in Coconut source)
            found = {  #658 (line in Coconut source)
                kind: value for kind, value in (  #659 (line in Coconut source)
                    ("date", _date_of(others.get("date"))),  #660 (line in Coconut source)
                    ("time", _time_of((lambda _coconut_x: (others.get("time2") if _coconut_x is None else _coconut_x))(others.get("time")))),  #661 (line in Coconut source)
                    ("timeZone", _zone_of((lambda _coconut_x: ((lambda _coconut_x: (others.get("zone3") if _coconut_x is None else _coconut_x))(others.get("zone2")) if _coconut_x is None else _coconut_x))(others.get("zone"))))  #662 (line in Coconut source)
                ) if value is not None}  #663 (line in Coconut source)
        except ValueError as err:  #665 (line in Coconut source)
            return str(err)  #666 (line in Coconut source)
        if len(found) == 1:  # NOQA (found is only here)  #667 (line in Coconut source)
            return found.popitem()[1]  # NOQA (found is only here)  #667 (line in Coconut source)
        return _coconut_tail_call_of(RecordLit)(found)  # NOQA (found is only here)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_of)  #645 (line in Coconut source)


if TYPE_CHECKING:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    def _date_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #670 (line in Coconut source)

        if text is None:  #672 (line in Coconut source)
            return None  #672 (line in Coconut source)
        year, month, day = map(int, text.split("-"))  #674 (line in Coconut source)
        if not 1 <= day <= gregorianMonthLength(year, month) or not 1 <= month <= 12:  #675 (line in Coconut source)
            raise ValueError(f"Invalid date: {text}")  #676 (line in Coconut source)
        return DateLiteral(year, month, day)  #677 (line in Coconut source)


else:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #671 (line in Coconut source)
    def _date_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #670 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #670 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #670 (line in Coconut source)
        if not _coconut_match_check_2:  #672 (line in Coconut source)
            if _coconut_match_args_len == 1:  #672 (line in Coconut source)
                if _coconut_match_args[0] is None:  #672 (line in Coconut source)
                    if not _coconut_match_kwargs:  #672 (line in Coconut source)
                        _coconut_match_check_2 = True  #672 (line in Coconut source)
            if _coconut_match_check_2:  #672 (line in Coconut source)

                return None  #672 (line in Coconut source)

        if not _coconut_match_check_2:  #673 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #673 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_22  #673 (line in Coconut source)
                if not _coconut_match_kwargs:  #673 (line in Coconut source)
                    _coconut_match_check_2 = True  #673 (line in Coconut source)
            if _coconut_match_check_2:  #673 (line in Coconut source)
                text = _coconut_match_set_name_text  #673 (line in Coconut source)

                year, month, day = map(int, text.split("-"))  #674 (line in Coconut source)
                if not 1 <= day <= gregorianMonthLength(year, month) or not 1 <= month <= 12:  #675 (line in Coconut source)
                    raise ValueError(f"Invalid date: {text}")  #676 (line in Coconut source)
                return _coconut_tail_call_of(DateLiteral)(year, month, day)  #677 (line in Coconut source)



        if _coconut_match_check_2 is False:  #670 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _date_of:', _coconut_match_args, _coconut_match_kwargs)  #670 (line in Coconut source)




if TYPE_CHECKING:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def _time_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #680 (line in Coconut source)

        if text is None:  #682 (line in Coconut source)
            return None  #682 (line in Coconut source)
        whole, _, fraction = text.partition(".")  #684 (line in Coconut source)
        time = _datetime.time(*map(int, whole.split(":")))  # type: ignore  #685 (line in Coconut source)
        return TimeLiteral(time.hour, time.minute, time.second, fraction)  #686 (line in Coconut source)


else:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #681 (line in Coconut source)
    def _time_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #680 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #680 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #680 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #680 (line in Coconut source)
        if not _coconut_match_check_3:  #682 (line in Coconut source)
            if _coconut_match_args_len == 1:  #682 (line in Coconut source)
                if _coconut_match_args[0] is None:  #682 (line in Coconut source)
                    if not _coconut_match_kwargs:  #682 (line in Coconut source)
                        _coconut_match_check_3 = True  #682 (line in Coconut source)
            if _coconut_match_check_3:  #682 (line in Coconut source)

                return None  #682 (line in Coconut source)

        if not _coconut_match_check_3:  #683 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #683 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_23  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_3 = True  #683 (line in Coconut source)
            if _coconut_match_check_3:  #683 (line in Coconut source)
                text = _coconut_match_set_name_text  #683 (line in Coconut source)

                whole, _, fraction = text.partition(".")  #684 (line in Coconut source)
                time = _datetime.time(*map(int, whole.split(":")))  # type: ignore  #685 (line in Coconut source)
                return _coconut_tail_call_of(TimeLiteral)(time.hour, time.minute, time.second, fraction)  #686 (line in Coconut source)



        if _coconut_match_check_3 is False:  #680 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of:', _coconut_match_args, _coconut_match_kwargs)  #680 (line in Coconut source)




if TYPE_CHECKING:  #689 (line in Coconut source)
    @_coconut_tco  #689 (line in Coconut source)
    def _zone_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #689 (line in Coconut source)

        if text is None:  #691 (line in Coconut source)
            return None  #691 (line in Coconut source)
        if (text == "Z" or text == "z"):  #692 (line in Coconut source)
            return TimeZoneLiteral(0)  #692 (line in Coconut source)
        time = _datetime.time(*map(int, text[1:].split(":")))  # type: ignore  #694 (line in Coconut source)
        return TimeZoneLiteral((time.hour * 60 + time.minute) * (-1 if text[0] == "-" else 1))  #695 (line in Coconut source)


# Text:


else:  #689 (line in Coconut source)
    @_coconut_tco  #689 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #690 (line in Coconut source)
    def _zone_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #689 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #689 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #689 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #689 (line in Coconut source)
        if not _coconut_match_check_4:  #691 (line in Coconut source)
            if _coconut_match_args_len == 1:  #691 (line in Coconut source)
                if _coconut_match_args[0] is None:  #691 (line in Coconut source)
                    if not _coconut_match_kwargs:  #691 (line in Coconut source)
                        _coconut_match_check_4 = True  #691 (line in Coconut source)
            if _coconut_match_check_4:  #691 (line in Coconut source)

                return None  #691 (line in Coconut source)

        if not _coconut_match_check_4:  #692 (line in Coconut source)
            if _coconut_match_args_len == 1:  #692 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #692 (line in Coconut source)
                if not _coconut_match_kwargs:  #692 (line in Coconut source)
                    _coconut_match_check_4 = True  #692 (line in Coconut source)
            if _coconut_match_check_4:  #692 (line in Coconut source)
                _coconut_match_check_4 = False  #692 (line in Coconut source)
                if not _coconut_match_check_4:  #692 (line in Coconut source)
                    if _coconut_match_temp_24 == "Z":  #692 (line in Coconut source)
                        _coconut_match_check_4 = True  #692 (line in Coconut source)

                if not _coconut_match_check_4:  #692 (line in Coconut source)
                    if _coconut_match_temp_24 == "z":  #692 (line in Coconut source)
                        _coconut_match_check_4 = True  #692 (line in Coconut source)


            if _coconut_match_check_4:  #692 (line in Coconut source)

                return _coconut_tail_call_of(TimeZoneLiteral)(0)  #692 (line in Coconut source)

        if not _coconut_match_check_4:  #693 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #693 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #693 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_25  #693 (line in Coconut source)
                if not _coconut_match_kwargs:  #693 (line in Coconut source)
                    _coconut_match_check_4 = True  #693 (line in Coconut source)
            if _coconut_match_check_4:  #693 (line in Coconut source)
                text = _coconut_match_set_name_text  #693 (line in Coconut source)

                time = _datetime.time(*map(int, text[1:].split(":")))  # type: ignore  #694 (line in Coconut source)
                return _coconut_tail_call_of(TimeZoneLiteral)((time.hour * 60 + time.minute) * (-1 if text[0] == "-" else 1))  #695 (line in Coconut source)






        if _coconut_match_check_4 is False:  #689 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone_of:', _coconut_match_args, _coconut_match_kwargs)  #689 (line in Coconut source)




@lazy  #701 (line in Coconut source)
@do  #702 (line in Coconut source)
async def _interpolation() -> Parsec[Expr]:  #703 (line in Coconut source)
    await _token("", r"\$\{")  #704 (line in Coconut source)
    await _space  #705 (line in Coconut source)
    e = await expression  #706 (line in Coconut source)
    await _close_brace  #707 (line in Coconut source)
    return pure(e)  #708 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpolation)  #701 (line in Coconut source)


_ESCAPED: T.Dict[str, str] = {"b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}  #711 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #711 (line in Coconut source)


@lazy  #714 (line in Coconut source)
@do  #715 (line in Coconut source)
async def _escape() -> Parsec[str]:  #716 (line in Coconut source)
    found = await _token("escape sequence", r'\\(?:(["$\\/])|([bfnrt])|u([0-9A-Fa-f]{4})|u\{([0-9A-Fa-f]+)\})')  #717 (line in Coconut source)
    same, control, four, braced = found.groups()  #718 (line in Coconut source)
    if same is not None:  #719 (line in Coconut source)
        return pure(same)  #720 (line in Coconut source)
    if control is not None:  #721 (line in Coconut source)
        return pure(_ESCAPED[control])  #722 (line in Coconut source)
    code = int((braced if four is None else four), 16)  #723 (line in Coconut source)
    if 0xD800 <= code < 0xE000 or code & 0xFFFE == 0xFFFE or code > 0x10FFFD:  #724 (line in Coconut source)
        return Parsec.__fail__("Invalid Unicode code point")  # type: ignore  #725 (line in Coconut source)
    return pure(chr(code))  #726 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #714 (line in Coconut source)


_double_quoted: Parsec[Expr] = lazy(lambda: (  #729 (line in Coconut source)
    _token("", '"')  #730 (line in Coconut source)
    .__bind__(lambda _: many(_peek({"\\": _escape, "$": _dollar}, _plain)))  #731 (line in Coconut source)
    .__bind__(lambda parts: _token("'\"'", '"').__fmap__(lambda _: _text_of(parts)))))  #732 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #729 (line in Coconut source)
_plain: Parsec[str] = _token("text", r"[\x20\x21\x23\x25-\x5B\x5D-\U0010FFFF]+").__fmap__(_coconut.operator.itemgetter((0)))  #734 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #734 (line in Coconut source)
_dollar: Parsec[_coconut.typing.Union[str, Expr]] = _interpolation.__alt__(_token("", r"\$").__fmap__(_coconut.operator.itemgetter((0))))  #735 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #735 (line in Coconut source)


@lazy  #738 (line in Coconut source)
@do  #739 (line in Coconut source)
async def _single_quoted() -> Parsec[Expr]:  #740 (line in Coconut source)
    await _token("", r"''\r?\n")  #741 (line in Coconut source)
    parts = await many(_peek({"$": _dollar, "'": _quotes}, _plain_lines))  #742 (line in Coconut source)
    await _token("\"''\"", "''")  #743 (line in Coconut source)
    return pure(_text_of(_without_indent(parts)))  #744 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_quoted)  #738 (line in Coconut source)


_plain_lines: Parsec[str] = _token("text", r"(?:[\x20-\x23\x25\x26\x28-\U0010FFFF\t\n]|\r\n)+").__fmap__(_coconut.operator.itemgetter((0)))  #747 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #747 (line in Coconut source)
_quotes: Parsec[str] = _token("", r"'''|''(?=\$\{)|'(?!')").__bind__(lambda m: (  #748 (line in Coconut source)
    _token("", r"\$\{").__fmap__(_coconut.operator.itemgetter((0))) if m[0] == "''"  #749 (line in Coconut source)
    else pure("''" if m[0] == "'''" else "'")))  #750 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #748 (line in Coconut source)


def _without_indent(parts: _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]) -> _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]:  #754 (line in Coconut source)
    """The parts of a text in single quotes, without the indentation that all of its lines have."""  #755 (line in Coconut source)
# (each expression is a \0, which can't be in a text)
    lines = "".join((part if (isinstance)(part, str) else "\0" for part in parts)).replace("\r\n", "\n").split("\n")  #757 (line in Coconut source)
    indents = [  #758 (line in Coconut source)
        line[:len(line) - len(line.lstrip(" \t"))] for i, line in enumerate(lines) if line or i == len(lines) - 1]  #759 (line in Coconut source)
    indent = len(reduce(_common_start, indents))  #761 (line in Coconut source)
    texts = "\n".join((line[indent:] for line in lines)).split("\0")  #762 (line in Coconut source)
    exprs = [part for part in parts if not (isinstance)(part, str)]  #763 (line in Coconut source)
    return [x for text, e in zip(texts, [*exprs, ""]) for x in (text, e)]  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_indent)  #754 (line in Coconut source)


def _common_start(x: str, y: str) -> str:  #767 (line in Coconut source)
    return x[:next((i for i, (a, b) in enumerate(zip(x, y)) if a != b), min(len(x), len(y)))]  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_start)  #767 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def _text_of(parts: _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]) -> Expr:  #771 (line in Coconut source)
    def step(done: (_coconut.typing.Tuple[T.Tuple[(_coconut.typing.Tuple[str, Expr]), ...], str]), part: _coconut.typing.Union[str, Expr]) -> (_coconut.typing.Tuple[T.Tuple[(_coconut.typing.Tuple[str, Expr]), ...], str]):  #772 (line in Coconut source)
        chunks, before = done  #773 (line in Coconut source)
        return (chunks, before + part) if (isinstance)(part, str) else ((*chunks, (before, part)), "")  #774 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str, "Expr": lambda: Expr})  #772 (line in Coconut source)


    return _coconut_tail_call_of(TextLit)(*reduce(step, parts, ((), "")))  #776 (line in Coconut source)


# Records, unions, and lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #771 (line in Coconut source)


@lazy  #782 (line in Coconut source)
@do  #783 (line in Coconut source)
async def _record() -> Parsec[Expr]:  #784 (line in Coconut source)
    await _punctuation("{")  #785 (line in Coconut source)
    await optional(_comma)  #786 (line in Coconut source)
    end = await option("", _symbol("'='", r"=|\}"))  #787 (line in Coconut source)
    if end == "}":  #788 (line in Coconut source)
        return pure(Record({}))  #789 (line in Coconut source)
    if end == "=":  #790 (line in Coconut source)
        await optional(_comma)  #791 (line in Coconut source)
        await _close_brace  #792 (line in Coconut source)
        return pure(RecordLit({}))  #793 (line in Coconut source)
    first = await _any_label_or_some  #794 (line in Coconut source)
    colon = await optional(_colon)  #795 (line in Coconut source)
    if (isinstance)(colon, Just):  #796 (line in Coconut source)
        await _space  #797 (line in Coconut source)
        tp = await expression  #798 (line in Coconut source)
        others = await _separated_after(_field_type)  #799 (line in Coconut source)
        return _unique(Record, [(first, tp), *others])  #800 (line in Coconut source)
    field = await _field_value(first)  #801 (line in Coconut source)
    fields = await _separated_after(_any_label_or_some.__bind__(_field_value))  #802 (line in Coconut source)
    return pure(RecordLit(reduce(_with_field, [field, *fields], {})))  #803 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #782 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #806 (line in Coconut source)

@_coconut_tco  #806 (line in Coconut source)
def _separated_after(item: Parsec[_coconut_typevar_A_1]) -> Parsec[T.List[_coconut_typevar_A_1]]:  #806 (line in Coconut source)
    """The rest of a record's fields, and its end."""  #807 (line in Coconut source)
    return _coconut_tail_call_of(optional(_comma)  #808 (line in Coconut source)
        .__bind__(lambda more: _separated(_comma, item) if (isinstance)(more, Just) else pure([]))  #810 (line in Coconut source)
        .__bind__)(lambda items: _close_brace.__fmap__(lambda _: items))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated_after)  #806 (line in Coconut source)


_field_type: Parsec[(_coconut.typing.Tuple[str, Expr])] = lazy(lambda: _any_label_or_some.__bind__(lambda name: _annotation.__fmap__(lambda tp: (name, tp))))  #815 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #815 (line in Coconut source)


@do  #818 (line in Coconut source)
async def _field_value(first: str) -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #819 (line in Coconut source)
    """The rest of a.b = x, or of a by itself, which is a = a."""  #820 (line in Coconut source)
    others = await many(_dot.__bind__(lambda _: _any_label_or_some))  #821 (line in Coconut source)
    if not others:  #822 (line in Coconut source)
        if not (isinstance)((await optional(_equals)), Just):  #823 (line in Coconut source)
            return pure((first, Var(first)))  #824 (line in Coconut source)
    else:  #825 (line in Coconut source)
        await _equals  #826 (line in Coconut source)
    await _space  #827 (line in Coconut source)
    value = await expression  #828 (line in Coconut source)
    return pure((first, reduce(lambda x, name: RecordLit({name: x}), reversed(others), value)))  #829 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_value)  #818 (line in Coconut source)


def _with_field(fields: T.Dict[str, Expr], field: (_coconut.typing.Tuple[str, Expr])) -> T.Dict[str, Expr]:  #832 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_x_0 = field  #834 (line in Coconut source)


    return {**fields, _coconut_where_name_0: Op("/\\", fields[_coconut_where_name_0], _coconut_where_x_0) if _coconut_where_name_0 in fields else _coconut_where_x_0}  #833 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_field)  #832 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def _unique(con: T.Any, fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]) -> Parsec[Expr]:  #837 (line in Coconut source)
    names = [name for name, _ in fields]  #838 (line in Coconut source)
    twice = [name for i, name in enumerate(names) if name in names[:i]]  #839 (line in Coconut source)
    if twice:  # type: ignore  #840 (line in Coconut source)
        return _coconut_tail_call_of(Parsec.__fail__)(f"duplicate field: {twice[0]}")  # type: ignore  #840 (line in Coconut source)
    return _coconut_tail_call_of(pure)(con(dict(fields)))  # type: ignore  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique)  #837 (line in Coconut source)


@lazy  #843 (line in Coconut source)
@do  #844 (line in Coconut source)
async def _union() -> Parsec[Expr]:  #845 (line in Coconut source)
    await _punctuation("<")  #846 (line in Coconut source)
    await optional(_bar)  #847 (line in Coconut source)
    alternatives = await _separated(_bar, _alternative)  #848 (line in Coconut source)
    await _punctuation(">")  #849 (line in Coconut source)
    return _unique(Union, alternatives)  #850 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union)  #843 (line in Coconut source)


_bar = _punctuation("|")  #853 (line in Coconut source)
_alternative: Parsec[(_coconut.typing.Tuple[str, _coconut.typing.Optional[Expr]])] = lazy(lambda: (  #854 (line in Coconut source)
    _any_label_or_some.__bind__(lambda name: option(None, _annotation).__fmap__(lambda tp: (name, tp)))))  #855 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #854 (line in Coconut source)


@lazy  #859 (line in Coconut source)
@do  #860 (line in Coconut source)
async def _list() -> Parsec[Expr]:  #861 (line in Coconut source)
    await _punctuation("[")  #862 (line in Coconut source)
    await optional(_comma)  #863 (line in Coconut source)
    items = await _separated(_comma, _item)  #864 (line in Coconut source)
    await _close_bracket  #865 (line in Coconut source)
    return pure(ListLit(None, tuple(items)))  #866 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #859 (line in Coconut source)


_item: Parsec[Expr] = _after_space("", lambda text, i: (None, i) if text[i:i + 1] not in ("]", "") else None).__bind__(  #869 (line in Coconut source)
    lambda _: expression)  #870 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #869 (line in Coconut source)


# Imports:


_PCHAR = r"(?:[A-Za-z0-9\-._~!$&'*+;=:@]|%[0-9A-Fa-f]{2})"  #877 (line in Coconut source)
_FILE = r"""(?:/(?:"[^"/\x00-\x1F]+"|[!$-'*+\-.0-;=@-Z^-z|~]+))+"""  #878 (line in Coconut source)
_IMPORT = _re.compile(fr"""
    (?P<prefix>\.\.?|~)?(?P<file>{_FILE})
    | (?P<scheme>https?)://
      (?P<authority>
        (?:(?:[A-Za-z0-9\-._~!$&'*+;=:]|%[0-9A-Fa-f]{{2}})*@)?
        (?:\[(?P<ip>[0-9A-Fa-f:.]+)\]|\[[vV][0-9A-Fa-f]+\.[A-Za-z0-9\-._~!$&'*+;=:]+\]|[A-Za-z0-9]+(?:-+[A-Za-z0-9]+)*(?:\.[A-Za-z0-9]+(?:-+[A-Za-z0-9]+)*)*\.?)
        (?::[0-9]*)?
      )
      (?P<path>(?:/{_PCHAR}*)*)
      (?:\?(?P<query>(?:{_PCHAR}|[/?])*))?
    | env:(?:(?P<name>[A-Za-z_][A-Za-z0-9_]*)|"(?P<quoted>(?:[\x20\x21\x23-\x3C\x3E-\x5B\x5D-\x7E]|\\["\\abfnrtv])+)")
    | missing(?![A-Za-z0-9_/-])
""", _re.VERBOSE | _re.ASCII)  #891 (line in Coconut source)
_COMPONENT = _re.compile(r'/(?:"([^"]+)"|([^/"]+))')  #892 (line in Coconut source)
_ENV_ESCAPES: T.Dict[str, str] = {  #893 (line in Coconut source)
    '"': '"', "\\": "\\", "a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v"}  #894 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #893 (line in Coconut source)


def _import_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[ImportType, int])]:  #898 (line in Coconut source)
    found = _IMPORT.match(text, start)  #899 (line in Coconut source)
    if found is None:  #900 (line in Coconut source)
        return None  #901 (line in Coconut source)
    parts = found.groupdict()  #902 (line in Coconut source)
    if parts["ip"] is not None and not _is_ipv6(parts["ip"]):  #903 (line in Coconut source)
        return None  #904 (line in Coconut source)
    return ((  #905 (line in Coconut source)
            Local(("" if (__coconut_none_coalesce_0__ := parts["prefix"]) is None else __coconut_none_coalesce_0__), tuple(((m[2] if (__coconut_none_coalesce_1__ := m[1]) is None else __coconut_none_coalesce_1__) for m in _COMPONENT.finditer(parts["file"]))))  #907 (line in Coconut source)
            if parts["file"]  #908 (line in Coconut source)
            else Remote(  #909 (line in Coconut source)
                parts["scheme"], parts["authority"], tuple(parts["path"].split("/")[1:]) or ("",), parts["query"]  #910 (line in Coconut source)
            ) if parts["scheme"]  #911 (line in Coconut source)
            else Env(parts["name"]) if parts["name"]  #912 (line in Coconut source)
            else Env(_re.sub(r"\\(.)", (lambda m: _ENV_ESCAPES[m[1]]), parts["quoted"])) if parts["quoted"]  #913 (line in Coconut source)
            else Missing()),  #914 (line in Coconut source)
        found.end())  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_import_at)  #898 (line in Coconut source)


def _is_ipv6(text: str) -> bool:  #920 (line in Coconut source)
    try:  #921 (line in Coconut source)
        return _ipaddress.IPv6Address(text) is not None  #922 (line in Coconut source)
    except ValueError:  #923 (line in Coconut source)
        return False  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ipv6)  #920 (line in Coconut source)


@lazy  #927 (line in Coconut source)
@do  #928 (line in Coconut source)
async def _import() -> Parsec[Expr]:  #929 (line in Coconut source)
    tp = await scanned(Just("import"), _import_at)  #930 (line in Coconut source)
    whole = (  #931 (line in Coconut source)
        tp._replace(headers=await option(None, _spaced_word("using").__bind__(lambda _: _operand)))  #932 (line in Coconut source)
        if (isinstance)(tp, Remote)  #933 (line in Coconut source)
        else tp)  #934 (line in Coconut source)
    hash_ = await option(None, _hash)  #936 (line in Coconut source)
    mode = await option("Code", _mode)  #937 (line in Coconut source)
    return pure(Embed(Import(whole, hash_, mode)))  #938 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_import)  #927 (line in Coconut source)


_hash: Parsec[bytes] = _symbol("hash", r"(?<=[ \t\n}])sha256:[0-9A-Fa-f]{64}(?![0-9A-Fa-f])").__fmap__(  #941 (line in Coconut source)
    lambda s: bytes.fromhex(s[7:]))  #942 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #941 (line in Coconut source)
_mode: Parsec[str] = (  #944 (line in Coconut source)
    _spaced_word("as").__bind__(lambda _: _token("Text, Location, or Bytes", "Text|Location|Bytes")).__fmap__(_coconut.operator.itemgetter((0))))  #945 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #944 (line in Coconut source)


_primitive: Parsec[Expr] = _peek({  #949 (line in Coconut source)
        **{digit: _number for digit in "0123456789+-"},  #951 (line in Coconut source)
        '"': _double_quoted,  #952 (line in Coconut source)
        "'": _single_quoted,  #953 (line in Coconut source)
        "(": _parenthesized,  #954 (line in Coconut source)
        "{": _record,  #955 (line in Coconut source)
        "[": _list,  #956 (line in Coconut source)
        "<": _union,  #957 (line in Coconut source)
        "`": _quoted_variable},  #958 (line in Coconut source)
    _word)  #960 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #949 (line in Coconut source)


# Whole files:


@lazy  #967 (line in Coconut source)
@do  #968 (line in Coconut source)
async def _whole() -> Parsec[(_coconut.typing.Tuple[int, Expr])]:  #969 (line in Coconut source)
    await many(_token("", r"#![\t\x20-\U0010FFFF]*\r?\n"))  #970 (line in Coconut source)
    await _space  #971 (line in Coconut source)
    start = await getOffset  #972 (line in Coconut source)
    e = await expression  #973 (line in Coconut source)
    await _space  #974 (line in Coconut source)
    await eof  #975 (line in Coconut source)
    return pure((start, e))  #976 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #967 (line in Coconut source)


class ParseError(Exception):  #979 (line in Coconut source)
    """
    data ParseError = ParseError { unwrap :: ParseErrorBundle Text Void, input :: Text }
    """  #982 (line in Coconut source)

    def __init__(self, unwrap: ParseErrorBundle, text: str):  #984 (line in Coconut source)
        super().__init__(unwrap, text)  #985 (line in Coconut source)
        self.unwrap = unwrap  # NOQA (exceptions have to be mutable)  #986 (line in Coconut source)
        self.input = text  # NOQA (exceptions have to be mutable)  #987 (line in Coconut source)


    def __str__(self) -> str:  #989 (line in Coconut source)
        return f"Error: Invalid input\n\n{self.unwrap}"  #989 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #989 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #989 (line in Coconut source)

@_coconut_tco  #992 (line in Coconut source)
def exprFromText(name: str, text: str) -> Either[ParseError, Expr]:  #992 (line in Coconut source)
    """
    exprFromText :: String -> Text -> Either ParseError (Expr Src Import)
    -- the name is for error messages
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(exprAndHeaderFromText(name, text).__fmap__)(_coconut.operator.itemgetter((1)))  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprFromText)  #992 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def exprAndHeaderFromText(name: str, text: str) -> Either[ParseError, (_coconut.typing.Tuple[str, Expr])]:  #1000 (line in Coconut source)
    """
    exprAndHeaderFromText :: String -> Text -> Either ParseError (Header, Expr Src Import)
    -- an expression, and the comments before it
    """  #1004 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_whole, name, text)  #1005 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1006 (line in Coconut source)
    if TYPE_CHECKING:  #1006 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1006 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #1006 (line in Coconut source)
        err = _coconut_sentinel  #1006 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #1006 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #1006 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #1006 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_26[0]  #1006 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1006 (line in Coconut source)
    if _coconut_case_match_check_2:  #1006 (line in Coconut source)
        err = _coconut_match_set_name_err  #1006 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1006 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ParseError(err, text))  #1006 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #1007 (line in Coconut source)
        if TYPE_CHECKING:  #1007 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1007 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #1007 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #1007 (line in Coconut source)
            start = _coconut_sentinel  #1007 (line in Coconut source)
            e = _coconut_sentinel  #1007 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #1007 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #1007 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #1007 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #1007 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #1007 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_28[0]  #1007 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_28[1]  #1007 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #1007 (line in Coconut source)
        if _coconut_case_match_check_2:  #1007 (line in Coconut source)
            start = _coconut_match_set_name_start  #1007 (line in Coconut source)
            e = _coconut_match_set_name_e  #1007 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #1007 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((start, e)) = Right((_header(text[:start].strip(" \\t\\r\\n")), e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1007 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1007 (line in Coconut source)
            return _coconut_tail_call_of(Right)((_header(text[:start].strip(" \t\r\n")), e))  #1007 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #1005 (line in Coconut source)
        if TYPE_CHECKING:  #1005 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1005 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #1005 (line in Coconut source)
                _coconut.match_already_handled()  #1005 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #1005 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1005 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_2)[0]  #1005 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #1005 (line in Coconut source)
                    _coconut.match_already_handled()  #1005 (line in Coconut source)
                else:  #1005 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1005 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #1005 (line in Coconut source)
            else:  #1005 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #1005 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1005 (line in Coconut source)

    raise _coconut_MatchError('match runParser(_whole, name, text):', _coconut_case_match_to_2)  #1005 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprAndHeaderFromText)  #1000 (line in Coconut source)


def _header(comments: str) -> str:  #1010 (line in Coconut source)
    return f"{comments}\n" if comments else ""  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #1010 (line in Coconut source)


__all__ = [  #1013 (line in Coconut source)
    "Src",  #1014 (line in Coconut source)
    "expression",  #1015 (line in Coconut source)
    "ParseError",  #1016 (line in Coconut source)
    "exprFromText",  #1017 (line in Coconut source)
    "exprAndHeaderFromText"]  #1018 (line in Coconut source)
