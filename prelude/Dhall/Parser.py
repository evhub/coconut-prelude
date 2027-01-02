#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4246fc5

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import datetime as _datetime  #8 (line in Coconut source)
import ipaddress as _ipaddress  #9 (line in Coconut source)
import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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


class Src(_coconut.NamedTuple("Src", [("start", 'int'), ("end", 'int'), ("source", 'str')])):  #78 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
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
        lines = self.source.split("\n")[  #93 (line in Coconut source)
            self.line - 1:self.line + self.text.count("\n")]  #94 (line in Coconut source)
        width = len(str(self.line + len(lines) - 1))  #96 (line in Coconut source)
        return "\n".join(  #97 (line in Coconut source)
            [f"{self.line + i:>{width}}│ {line}" for i, line in enumerate(lines)])  #98 (line in Coconut source)


    # Tokens:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'source'))  #97 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def _token(name: str, pattern: str) -> Parsec[_re.Match[str]]:  #105 (line in Coconut source)
    """What matches a regular expression, which can't be nothing."""  #106 (line in Coconut source)
    regex = _re.compile(pattern)  #107 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_re.Match[str], int])]:  #109 (line in Coconut source)
        match_ = regex.match(text, start)  #110 (line in Coconut source)
        return (match_, match_.end()) if match_ is not None else None  #111 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut, "_re": lambda: _re})  #109 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(name) if name else nothing, found)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #105 (line in Coconut source)


_SPACES = _re.compile(r"(?:[ \t\n]|\r\n|--[\t\x20-\U0010FFFF]*(?:\r?\n|\Z))*")  #116 (line in Coconut source)
_COMMENT_PART = _re.compile(r"\{-|-\}|(?:(?!\{-|-\})(?:[\t\n\x20-\U0010FFFF]|\r\n))+")  #117 (line in Coconut source)
_AFTER_SPACE = r"(?=[ \t\n]|\r\n|--|\{-)"  #118 (line in Coconut source)
_LABEL = _re.compile(r"[A-Za-z_][A-Za-z0-9_/-]*")  #119 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _space_end(text: str, start: int) -> _coconut.typing.Optional[int]:  #122 (line in Coconut source)
    """Where the white space and comments after an index end (None if a comment doesn't)."""  #123 (line in Coconut source)
    while True:  #122 (line in Coconut source)
        end = _SPACES.match(text, start).end()  # type: ignore  #124 (line in Coconut source)
        if not text.startswith("{-", end):  #125 (line in Coconut source)
            return end  #126 (line in Coconut source)
        after = _comment_end(text, end + 2, 1)  #127 (line in Coconut source)
        if after is not None:  #128 (line in Coconut source)
            try:  #128 (line in Coconut source)
                _coconut_tre_check_0 = _space_end is _coconut_recursive_func_0  #128 (line in Coconut source)
            except _coconut.NameError:  #128 (line in Coconut source)
                _coconut_tre_check_0 = False  #128 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
                (text, start,) = (text, after,)  #128 (line in Coconut source)
                continue  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                return _coconut_tail_call_of(_space_end)(text, after)  #128 (line in Coconut source)
        return None  #128 (line in Coconut source)
        return None  #122 (line in Coconut source)


_coconut_recursive_func_0 = _space_end  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_space_end)  #122 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _comment_end(text: str, start: int, depth: int) -> _coconut.typing.Optional[int]:  #131 (line in Coconut source)
    while True:  #131 (line in Coconut source)
        if depth == 0:  #132 (line in Coconut source)
            return start  #133 (line in Coconut source)
        part = _COMMENT_PART.match(text, start)  #134 (line in Coconut source)
        if part is None:  #135 (line in Coconut source)
            return None  #136 (line in Coconut source)
        try:  #137 (line in Coconut source)
            _coconut_tre_check_0 = _comment_end is _coconut_recursive_func_1  #137 (line in Coconut source)
        except _coconut.NameError:  #137 (line in Coconut source)
            _coconut_tre_check_0 = False  #137 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #137 (line in Coconut source)
            (text, start, depth,) = (text, part.end(), depth + {"{-": 1, "-}": -1}.get(part[0], 0),)  #137 (line in Coconut source)
            continue  #137 (line in Coconut source)
        else:  #137 (line in Coconut source)
            return _coconut_tail_call_of(_comment_end)(text, part.end(), depth + {"{-": 1, "-}": -1}.get(part[0], 0))  #137 (line in Coconut source)
        return None  #131 (line in Coconut source)


_coconut_recursive_func_1 = _comment_end  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end)  #131 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _white_space(least: int) -> Parsec[None]:  #140 (line in Coconut source)
    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #141 (line in Coconut source)
        end = _space_end(text, start)  #142 (line in Coconut source)
        return (None, end) if end is not None and end >= start + least else None  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #141 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just("whitespace"), found)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_white_space)  #140 (line in Coconut source)


_space: Parsec[None] = _white_space(0)  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
_space1: Parsec[None] = _white_space(1)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _after_space(name: str, func: _coconut.typing.Callable[[str, int], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, int])]]) -> Parsec[T.Any]:  #152 (line in Coconut source)
    """What a function finds after any white space, of which none is used up if there's nothing."""  #153 (line in Coconut source)

    @_coconut_tco  #155 (line in Coconut source)
    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, int])]:  #155 (line in Coconut source)
        end = _space_end(text, start)  #156 (line in Coconut source)
        if end is not None:  #157 (line in Coconut source)
            return _coconut_tail_call_of(func)(text, end)  #157 (line in Coconut source)
        return None  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T})  #155 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(name) if name else nothing, found)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_space)  #152 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _symbol(name: str, pattern: str) -> Parsec[str]:  #162 (line in Coconut source)
    """Something after any white space."""  #163 (line in Coconut source)
    regex = _re.compile(pattern)  #164 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #166 (line in Coconut source)
        match_ = regex.match(text, start)  #167 (line in Coconut source)
        return (match_[0], match_.end()) if match_ is not None else None  #168 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #166 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)(name, found)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #162 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _keyword(word: str) -> Parsec[str]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(f'"{word}"', word + _AFTER_SPACE)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _punctuation(char: str) -> Parsec[str]:  #176 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(f"'{char}'", _re.escape(char))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_punctuation)  #176 (line in Coconut source)


_comma = _punctuation(",")  #179 (line in Coconut source)
_arrow = _symbol('"→"', "→|->")  #180 (line in Coconut source)
_colon = _symbol("':' and a space", ":" + _AFTER_SPACE)  #181 (line in Coconut source)
_equals = _punctuation("=")  #182 (line in Coconut source)
_open_parens, _close_parens = _punctuation("("), _punctuation(")")  #183 (line in Coconut source)
_close_brace, _close_bracket = _punctuation("}"), _punctuation("]")  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _label_with(name: str, allowed: _coconut.typing.Callable[[str], bool]) -> Parsec[str]:  #187 (line in Coconut source)
    """A label, which might be in backticks (and then can be any)."""  #188 (line in Coconut source)
    quoted = _re.compile("`([\\x20-\\x5F\\x61-\\x7E]*)`")  #189 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #191 (line in Coconut source)
        word = _LABEL.match(text, start)  #192 (line in Coconut source)
        if word is not None:  #193 (line in Coconut source)
            return (word[0], word.end()) if allowed(word[0]) else None  #194 (line in Coconut source)
        in_quotes = quoted.match(text, start)  #195 (line in Coconut source)
        return (in_quotes[1], in_quotes.end()) if in_quotes is not None else None  #196 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #191 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)(name, found)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_with)  #187 (line in Coconut source)


_RESERVED = BUILTINS | {"Type", "Kind", "Sort", "True", "False"}  #201 (line in Coconut source)

_label = _label_with("label", (lambda word: word not in KEYWORDS and word not in _RESERVED))  #203 (line in Coconut source)
_any_label = _label_with("any label", (lambda word: word not in KEYWORDS))  #204 (line in Coconut source)
_any_label_or_some = _label_with(  #205 (line in Coconut source)
    "any label", (lambda word: word not in KEYWORDS or word == "Some"))  #206 (line in Coconut source)


# Expressions:


@_coconut_tco  #213 (line in Coconut source)
def _noted(p: Parsec[Expr]) -> Parsec[Expr]:  #213 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #214 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(p.__bind__(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))) for [text, start] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #214 (line in Coconut source)
    else:  # type: ignore  #214 (line in Coconut source)
        @_coconut_tco  # type: ignore  #214 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #214 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #214 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #214 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  # type: ignore  #214 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  # type: ignore  #214 (line in Coconut source)
                text = _coconut.unmatched  # type: ignore  #214 (line in Coconut source)
                start = _coconut.unmatched  # type: ignore  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #214 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #214 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  # type: ignore  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, start))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #214 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  # type: ignore  #214 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  # type: ignore  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, start))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #214 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  # type: ignore  #214 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_0[1]  # type: ignore  #214 (line in Coconut source)
            if _coconut_match_kwargs:  # type: ignore  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, start))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #214 (line in Coconut source)
            text = _coconut_match_set_name_text  # type: ignore  #214 (line in Coconut source)
            start = _coconut_match_set_name_start  # type: ignore  #214 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  # type: ignore  #214 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((text, start))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #214 (line in Coconut source)
            return _coconut_tail_call_of(p.__bind__)(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))  # type: ignore  #214 (line in Coconut source)

    return _coconut_tail_call_of(_here.__bind__)(((lambda _coconut_lambda_arg_0: ([(p.__bind__(lambda e: getOffset.__fmap__(lambda end: Note(Src(start, end, text), e)))) for [text, start] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  # type: ignore  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noted)  #213 (line in Coconut source)


_here: Parsec[(_coconut.typing.Tuple[str, int])] = scanned(nothing, lambda text, i: ((text, i), i))  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _peek(table: T.Dict[str, Parsec[T.Any]], otherwise: Parsec[T.Any]) -> Parsec[T.Any]:  #220 (line in Coconut source)
    """The parser for what starts with the next character."""  #221 (line in Coconut source)
    return _coconut_tail_call_of(scanned(nothing, lambda text, i: (text[i:i + 1], i)).__bind__)(  #222 (line in Coconut source)
        lambda c: table.get(c, otherwise))  #223 (line in Coconut source)


#: expr :: Parser (Expr Src Import)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek)  #220 (line in Coconut source)


expression: Parsec[Expr] = lazy(lambda: _noted(_expression))  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@lazy  #231 (line in Coconut source)
@do  #232 (line in Coconut source)
@_coconut_lazy_annotated  #233 (line in Coconut source)
async def _lambda() -> Parsec[Expr]:  #233 (line in Coconut source)
    await _token("lambda", r"λ|\\")  #234 (line in Coconut source)
    name, tp = await _binder  #235 (line in Coconut source)
    await _arrow  #236 (line in Coconut source)
    await _space  #237 (line in Coconut source)
    return expression.__fmap__(lambda body: Lam(name, tp, body))  #238 (line in Coconut source)



@lazy  #241 (line in Coconut source)
@do  #242 (line in Coconut source)
@_coconut_lazy_annotated  #243 (line in Coconut source)
async def _forall() -> Parsec[Expr]:  #243 (line in Coconut source)
    await _token("forall", r"∀|forall")  #244 (line in Coconut source)
    name, tp = await _binder  #245 (line in Coconut source)
    await _arrow  #246 (line in Coconut source)
    await _space  #247 (line in Coconut source)
    return expression.__fmap__(lambda body: Pi(name, tp, body))  #248 (line in Coconut source)



@lazy  #251 (line in Coconut source)
@do  #252 (line in Coconut source)
@_coconut_lazy_annotated  #253 (line in Coconut source)
async def _binder() -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #253 (line in Coconut source)
    """(x : A)"""  #254 (line in Coconut source)
    await _open_parens  #255 (line in Coconut source)
    name = await _label  #256 (line in Coconut source)
    await _colon  #257 (line in Coconut source)
    await _space  #258 (line in Coconut source)
    tp = await expression  #259 (line in Coconut source)
    await _close_parens  #260 (line in Coconut source)
    return pure((name, tp))  #261 (line in Coconut source)



@lazy  #264 (line in Coconut source)
@do  #265 (line in Coconut source)
@_coconut_lazy_annotated  #266 (line in Coconut source)
async def _if() -> Parsec[Expr]:  #266 (line in Coconut source)
    await _keyword("if")  #267 (line in Coconut source)
    await _space  #268 (line in Coconut source)
    condition = await expression  #269 (line in Coconut source)
    await _keyword("then")  #270 (line in Coconut source)
    await _space  #271 (line in Coconut source)
    yes = await expression  #272 (line in Coconut source)
    await _keyword("else")  #273 (line in Coconut source)
    await _space  #274 (line in Coconut source)
    return expression.__fmap__(lambda no: BoolIf(condition, yes, no))  #275 (line in Coconut source)



@lazy  #278 (line in Coconut source)
@do  #279 (line in Coconut source)
@_coconut_lazy_annotated  #280 (line in Coconut source)
async def _let() -> Parsec[Expr]:  #280 (line in Coconut source)
    bindings = await many(_binding)  #281 (line in Coconut source)
    await _keyword("in")  #282 (line in Coconut source)
    await _space  #283 (line in Coconut source)
    body = await expression  #284 (line in Coconut source)
    return pure(  #285 (line in Coconut source)
        reduce(lambda inner, binding: Let(*binding, inner), reversed(bindings), body))  #286 (line in Coconut source)



@lazy  #290 (line in Coconut source)
@do  #291 (line in Coconut source)
@_coconut_lazy_annotated  #292 (line in Coconut source)
async def _binding() -> Parsec[(_coconut.typing.Tuple[str, _coconut.typing.Optional[Expr], Expr])]:  #292 (line in Coconut source)
    await _keyword("let")  #293 (line in Coconut source)
    name = await _label  #294 (line in Coconut source)
    tp = await option(None, _annotation)  #295 (line in Coconut source)
    await _equals  #296 (line in Coconut source)
    await _space  #297 (line in Coconut source)
    value = await expression  #298 (line in Coconut source)
    await _space1  #299 (line in Coconut source)
    return pure((name, tp, value))  #300 (line in Coconut source)



_annotation: Parsec[Expr] = _colon.__bind__(lambda _: _space).__bind__(lambda _: expression)  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)
_assert: Parsec[Expr] = (  #304 (line in Coconut source)
    _token("assert", "assert").__bind__(lambda _: _annotation).__fmap__(Assert))  #305 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)


def _is_word(word: str) -> _coconut.typing.Callable[[str, int], bool]:  #309 (line in Coconut source)
    """Whether there's just this word at an index."""  #310 (line in Coconut source)
    return (  #311 (line in Coconut source)
        lambda text, i: (lambda found: found is not None and found[0] == word)(  #312 (line in Coconut source)
            _LABEL.match(text, i)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_word)  #309 (line in Coconut source)


def _expression_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[Expr], int]):  #318 (line in Coconut source)
    """The parser for the expression at an index."""  #319 (line in Coconut source)
    char = text[start:start + 1]  #320 (line in Coconut source)
    word = _LABEL.match(text, start)  #321 (line in Coconut source)
    return (  #322 (line in Coconut source)
        _lambda if char in ("λ", "\\")  #323 (line in Coconut source)
        else _forall if char == "∀"  #324 (line in Coconut source)
        else _statements.get(word[0], _operation) if word is not None  #325 (line in Coconut source)
        else _operation,  #326 (line in Coconut source)
        start)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expression_at)  #318 (line in Coconut source)


_statements: T.Dict[str, Parsec[Expr]] = {  #331 (line in Coconut source)
    "if": _if,  #332 (line in Coconut source)
    "let": _let,  #333 (line in Coconut source)
    "forall": _forall,  #334 (line in Coconut source)
    "assert": _assert}  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)

_expression: Parsec[Expr] = scanned(Just("expression"), _expression_at).__bind__(ident)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


@lazy  #341 (line in Coconut source)
@do  #342 (line in Coconut source)
@_coconut_lazy_annotated  #343 (line in Coconut source)
async def _operation() -> Parsec[Expr]:  #343 (line in Coconut source)
    """Operators, and what comes after them: with, an annotation, or the result of a function's type."""  #344 (line in Coconut source)
    kind, first = await _application_of  #345 (line in Coconut source)
    updates = await many(_update) if kind == "operand" else []  #346 (line in Coconut source)
    if updates:  #347 (line in Coconut source)
        return pure(reduce(lambda e, update: With(e, *update), updates, first))  #348 (line in Coconut source)
    e = await _operators(0, first)  #349 (line in Coconut source)
    arrow = await option("", _arrow_or_colon)  #350 (line in Coconut source)
    if not arrow:  #351 (line in Coconut source)
        return empty if _is_empty_list(e) else pure(e)  #352 (line in Coconut source)
    await _space  #353 (line in Coconut source)
    return expression.__fmap__(_coconut_partial(_annotated, e, kind) if arrow == ":" else _coconut_partial(Pi, "_", e))  #354 (line in Coconut source)



_arrow_or_colon = _symbol('"→" or \':\'', "→|->|:" + _AFTER_SPACE)  #357 (line in Coconut source)


def _is_empty_list(e: Expr) -> bool:  #360 (line in Coconut source)
    return shallowDenote(e) == ListLit(None, ())  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty_list)  #360 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _annotated(e: Expr, kind: str, tp: Expr) -> Expr:  #363 (line in Coconut source)
    _coconut_case_match_to_0 = (shallowDenote(e), kind)  #364 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #365 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #365 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #365 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #365 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #365 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, ListLit if TYPE_CHECKING or _coconut_type(ListLit) is _coconut_type else _coconut_checkable(ListLit)):  #365 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] is None):  #365 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[1]  #365 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #365 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #365 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #365 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ListLit(None, ()), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #365 (line in Coconut source)
        return _coconut_tail_call_of(ListLit)(tp, ())  #365 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #366 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #366 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut.unmatched  #366 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #366 (line in Coconut source)
                handlers = _coconut.unmatched  #366 (line in Coconut source)
                x = _coconut.unmatched  #366 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] == "keyword"):  #366 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Merge if TYPE_CHECKING or _coconut_type(Merge) is _coconut_type else _coconut_checkable(Merge)):  #366 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Merge, 'Merge', 3)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[2] is None):  #366 (line in Coconut source)
                        _coconut_match_set_name_handlers = _coconut_match_temp_5[0]  #366 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #366 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #366 (line in Coconut source)
            if _coconut_case_match_check_0:  #366 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #366 (line in Coconut source)
                x = _coconut_match_set_name_x  #366 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #366 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Merge(handlers, x, None), "keyword")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #366 (line in Coconut source)
            return _coconut_tail_call_of(Merge)(handlers, x, tp)  #366 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #367 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #367 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #367 (line in Coconut source)
                x = _coconut.unmatched  #367 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] == "keyword"):  #367 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ToMap if TYPE_CHECKING or _coconut_type(ToMap) is _coconut_type else _coconut_checkable(ToMap)):  #367 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ToMap, 'ToMap', 2)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[1] is None):  #367 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #367 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #367 (line in Coconut source)
            if _coconut_case_match_check_0:  #367 (line in Coconut source)
                x = _coconut_match_set_name_x  #367 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #367 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ToMap(x, None), "keyword")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #367 (line in Coconut source)
            return _coconut_tail_call_of(ToMap)(x, tp)  #367 (line in Coconut source)
    return _coconut_tail_call_of(Annot)(e, tp)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated)  #363 (line in Coconut source)


@lazy  #371 (line in Coconut source)
@do  #372 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
async def _update() -> Parsec[(_coconut.typing.Tuple[T.Tuple[_coconut.typing.Optional[str], ...], Expr])]:  #373 (line in Coconut source)
    """with a.b = x"""  #374 (line in Coconut source)
    await _spaced_word("with")  #375 (line in Coconut source)
    first = await _component  #376 (line in Coconut source)
    others = await many(_dot.__bind__(lambda _: _component))  #377 (line in Coconut source)
    await _equals  #378 (line in Coconut source)
    await _space  #379 (line in Coconut source)
    value = await _application.__bind__(_coconut_partial(_operators, 0))  #380 (line in Coconut source)
    return pure(((first, *others), value))  #381 (line in Coconut source)



@_coconut_tco  #384 (line in Coconut source)
def _spaced_word(word: str) -> Parsec[None]:  #384 (line in Coconut source)
    """A keyword that has white space on both sides."""  #385 (line in Coconut source)
    is_word = _is_word(word)  #386 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #388 (line in Coconut source)
        end = _space_end(text, start)  #389 (line in Coconut source)
        if end is None or end == start or not is_word(text, end):  #390 (line in Coconut source)
            return None  #391 (line in Coconut source)
        after = _space_end(text, end + len(word))  #392 (line in Coconut source)
        return (None, after) if after is not None and after > end + len(word) else None  #393 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #388 (line in Coconut source)


    return _coconut_tail_call_of(scanned)(Just(f'"{word}"'), found)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced_word)  #384 (line in Coconut source)


_component: Parsec[_coconut.typing.Optional[str]] = _any_label_or_some.__alt__(  #398 (line in Coconut source)
    _symbol("'?'", r"\?").__fmap__(const(None)))  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)
_dot = _symbol("'.'", r"\.(?!/|\./)")  #401 (line in Coconut source)


# Operators, each of which is parsed by how tightly it binds:


_OPERATOR = _re.compile(  #407 (line in Coconut source)
    r"===|≡|\?"  #408 (line in Coconut source)
    + _AFTER_SPACE  #409 (line in Coconut source)
    + r"|\|\||\+\+|\+"  #410 (line in Coconut source)
    + _AFTER_SPACE  #411 (line in Coconut source)
    + r"|#|&&|/\\|∧|//\\\\|⩓|//|⫽|\*|==|!=")  #412 (line in Coconut source)
_coconut_where__unicode_0 = {"≡": "===", "∧": "/\\", "⫽": "//", "⩓": "//\\\\"}  #418 (line in Coconut source)


_LEVELS: T.Dict[str, int] = {  #414 (line in Coconut source)
    **{op: i for i, op in enumerate(OPERATORS)},  #415 (line in Coconut source)
    **{also: OPERATORS.index(op) for also, op in _coconut_where__unicode_0.items()}}  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def _operator_from(least: int) -> Parsec[int]:  #421 (line in Coconut source)
    """The level of the next operator, if it's at least this one, and any white space after it."""  #422 (line in Coconut source)

    def found(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #424 (line in Coconut source)
        op = _OPERATOR.match(text, start)  #425 (line in Coconut source)
        if op is None or _LEVELS[op[0]] < least:  #426 (line in Coconut source)
            return None  #427 (line in Coconut source)
        after = _space_end(text, op.end())  #428 (line in Coconut source)
        return (_LEVELS[op[0]], after) if after is not None else None  #429 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #424 (line in Coconut source)


    return _coconut_tail_call_of(_after_space)("operator", found)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator_from)  #421 (line in Coconut source)


_operators_from: T.List[Parsec[int]] = [*map(_operator_from, range(len(OPERATORS))),]  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _operators(least: int, left: Expr) -> Parsec[Expr]:  #437 (line in Coconut source)
    """The rest of an expression that starts with left, whose operators are of at least this level."""  #438 (line in Coconut source)
    return _coconut_tail_call_of(option(-1, _operators_from[least]).__bind__)(lambda level: (  #439 (line in Coconut source)
        pure(left) if level < 0  #440 (line in Coconut source)
        else _application.__bind__(_coconut_partial(_operators, level + 1)).__bind__(  #441 (line in Coconut source)
            lambda right: _operators(least, _joined(level, left, right)))))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators)  #437 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _joined(level: int, left: Expr, right: Expr) -> Expr:  #447 (line in Coconut source)
    return _coconut_tail_call_of(_spanning)(  #447 (line in Coconut source)
        left, right, Op(OPERATORS[level], left, right))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #447 (line in Coconut source)


if TYPE_CHECKING:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def _spanning(left: Expr, right: Expr, e: Expr) -> Expr:  #452 (line in Coconut source)
        """An expression from the start of one Note to the end of another."""  #452 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #455 (line in Coconut source)
        if _coconut.isinstance(left, Note) and _coconut.isinstance(right, Note) and _coconut.bool():  #456 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Note)(left))[0]  #456 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Src)  #456 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Note)(right))[0]  #456 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Src)  #456 (line in Coconut source)
            start = _coconut_case_item_0.start  #456 (line in Coconut source)
            text = _coconut_case_item_0.source  #457 (line in Coconut source)
            end = _coconut_case_item_1.end  #457 (line in Coconut source)
            return Note(Src(start, end, text), e)  #459 (line in Coconut source)
        return e  #460 (line in Coconut source)


# Functions with their arguments:


else:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    @_coconut_match_params('2 left, right, e', {"left": 'Expr', "right": 'Expr', "e": 'Expr', "return": 'Expr'})  #452 (line in Coconut source)
    def _spanning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #452 (line in Coconut source)
        """An expression from the start of one Note to the end of another."""  #452 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #452 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #452 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #452 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #452 (line in Coconut source)
        if not _coconut_match_check_0:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #455 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #455 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Note if TYPE_CHECKING or _coconut_type(Note) is _coconut_type else _coconut_checkable(Note))) and (_coconut.isinstance(_coconut_match_temp_9, Note if TYPE_CHECKING or _coconut_type(Note) is _coconut_type else _coconut_checkable(Note))):  #455 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Note, 'Note', 2)  # type: _coconut_matched_fields  #455 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Note, 'Note', 2)  # type: _coconut_matched_fields  #455 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_10  #455 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #455 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[0]  #455 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #455 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_13, Src)) and (_coconut.isinstance(_coconut_match_temp_14, Src)):  #455 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Src and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, Src, 'Src', 3)  #455 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Src and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, Src, 'Src', 3)  #455 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #455 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_15[0]  #455 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_15[2]  #455 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_16[1]  #455 (line in Coconut source)
                                if not _coconut_match_kwargs:  #455 (line in Coconut source)
                                    _coconut_match_check_0 = True  #455 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #455 (line in Coconut source)
                        _coconut_match_check_0 = None  #455 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Note, 'Note', 2, ())  #455 (line in Coconut source)
            if _coconut_match_check_0:  #455 (line in Coconut source)
                start = _coconut_match_set_name_start  #455 (line in Coconut source)
                text = _coconut_match_set_name_text  #455 (line in Coconut source)
                end = _coconut_match_set_name_end  #455 (line in Coconut source)
                e = _coconut_match_set_name_e  #455 (line in Coconut source)

                return _coconut_tail_call_of(Note)(Src(start, end, text), e)  #459 (line in Coconut source)

        if not _coconut_match_check_0:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #460 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_17  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_0 = True  #460 (line in Coconut source)
            if _coconut_match_check_0:  #460 (line in Coconut source)
                e = _coconut_match_set_name_e  #460 (line in Coconut source)

                return e  #460 (line in Coconut source)






        if not _coconut_match_check_0:  #452 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _spanning', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #452 (line in Coconut source)




def _starts_argument(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[None, int])]:  #466 (line in Coconut source)
    """White space and then what could be a function's argument, which doesn't include keywords."""  #467 (line in Coconut source)
    end = _space_end(text, start)  #468 (line in Coconut source)
    if end is None or end == start:  #469 (line in Coconut source)
        return None  #470 (line in Coconut source)
    word = _LABEL.match(text, end)  #471 (line in Coconut source)
    return (  #472 (line in Coconut source)
        (None, end)  #473 (line in Coconut source)
        if (  #474 (line in Coconut source)
            word[0] not in KEYWORDS or word[0] in ("Infinity", "NaN", "missing")  #475 (line in Coconut source)
            if word is not None  #476 (line in Coconut source)
            else _ARGUMENT.match(text, end))  #477 (line in Coconut source)
        else None)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_argument)  #466 (line in Coconut source)


_ARGUMENT = _re.compile(  #483 (line in Coconut source)
    r"""["`(\[{<0-9]|''|[+-](?:[0-9]|Infinity)|\.\.?/|~/|/(?![/\\])""")  #484 (line in Coconut source)

_argument: Parsec[Expr] = scanned(nothing, _starts_argument).__bind__(lambda _: _operand)  #487 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #487 (line in Coconut source)


def _applied(f: Expr, args: _coconut.typing.Iterable[Expr]) -> Expr:  #490 (line in Coconut source)
    return reduce(  #490 (line in Coconut source)
        lambda f, x: _spanning(f, x, App(f, x)), args, f)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #490 (line in Coconut source)


_KEYWORD_FUNCTIONS: T.Dict[str, _coconut.typing.Callable[[Expr], Expr]] = {  #495 (line in Coconut source)
    "Some": Some,  #496 (line in Coconut source)
    "toMap": _coconut_complex_partial(ToMap, {1: None}, 2, ()),  #497 (line in Coconut source)
    "showConstructor": ShowConstructor}  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #495 (line in Coconut source)


@lazy  #502 (line in Coconut source)
@do  #503 (line in Coconut source)
@_coconut_lazy_annotated  #504 (line in Coconut source)
async def _of_keyword() -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #504 (line in Coconut source)
    """merge, Some, toMap, or showConstructor, with its argument, which can be a function with the arguments after it."""  #505 (line in Coconut source)
    word = await _token("", r"merge|Some|toMap|showConstructor")  #506 (line in Coconut source)
    await _space1  #507 (line in Coconut source)
    if word[0] == "merge":  #508 (line in Coconut source)
        handlers = await _operand  #509 (line in Coconut source)
        await _space1  #510 (line in Coconut source)
        x = await _operand  #511 (line in Coconut source)
        return _arguments_of("keyword", Merge(handlers, x, None))  #512 (line in Coconut source)
    argument = await _operand  #513 (line in Coconut source)
    return _arguments_of("keyword", _KEYWORD_FUNCTIONS[word[0]](argument))  #514 (line in Coconut source)



@_coconut_tco  #517 (line in Coconut source)
def _arguments_of(kind: str, f: Expr) -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(many(_argument).__fmap__)(  #518 (line in Coconut source)
        lambda args: ("application", _applied(f, args)) if args else (kind, f))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments_of)  #517 (line in Coconut source)


def _application_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[(_coconut.typing.Tuple[str, Expr])], int]):  #523 (line in Coconut source)
    word = _LABEL.match(text, start)  #524 (line in Coconut source)
    return (  #525 (line in Coconut source)
        _of_keyword  #526 (line in Coconut source)
        if word is not None and word[0] in ("merge", "Some", "toMap", "showConstructor")  #527 (line in Coconut source)
        else _operand.__bind__(_coconut_partial(_arguments_of, "operand")),  #528 (line in Coconut source)
        start)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application_at)  #523 (line in Coconut source)


_application_of: Parsec[(_coconut.typing.Tuple[str, Expr])] = scanned(  #533 (line in Coconut source)
    Just("expression"), _application_at  #534 (line in Coconut source)
    ).__bind__(ident)  #535 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #533 (line in Coconut source)
_application: Parsec[Expr] = _application_of.__fmap__(_coconut.operator.itemgetter((1)))  #536 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #536 (line in Coconut source)


# Fields:


def _operand_at(text: str, start: int) -> (_coconut.typing.Tuple[Parsec[Expr], int]):  #542 (line in Coconut source)
    return (_import if text[start:start + 1] in ("/", ".", "~") or _IMPORT_WORD.match(  #543 (line in Coconut source)
            text, start  #544 (line in Coconut source)
        ) else _completed,  #545 (line in Coconut source)
        start)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand_at)  #542 (line in Coconut source)


_IMPORT_WORD = _re.compile("env:|https?://|missing(?![A-Za-z0-9_/-])")  #550 (line in Coconut source)


@lazy  #553 (line in Coconut source)
@do  #554 (line in Coconut source)
@_coconut_lazy_annotated  #555 (line in Coconut source)
async def _completed() -> Parsec[Expr]:  #555 (line in Coconut source)
    first = await _selected  #556 (line in Coconut source)
    default = await option(  #557 (line in Coconut source)
        None, _symbol('"::"', "::").__bind__(lambda _: _space).__bind__(lambda _: _selected))  #558 (line in Coconut source)
    return pure(first if default is None else Op("::", first, default))  #560 (line in Coconut source)



_operand: Parsec[Expr] = _noted(scanned(nothing, _operand_at).__bind__(ident))  #563 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #563 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _selections(e: Expr) -> Parsec[Expr]:  #566 (line in Coconut source)
    """An expression with the fields after it."""  #567 (line in Coconut source)
    return _coconut_tail_call_of(many(_selection).__fmap__)(  #568 (line in Coconut source)
        lambda selections: reduce(lambda x, select: select(x), selections, e))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selections)  #566 (line in Coconut source)


_selected: Parsec[Expr] = lazy(lambda: _primitive.__bind__(_selections))  #573 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #573 (line in Coconut source)

_selection: Parsec[_coconut.typing.Callable[[Expr], Expr]] = lazy(lambda: _symbol("'.'", r"\.(?=(?:[ \t\r\n]|--|\{-)*[A-Za-z_`{(])").__bind__(lambda _: _space).__bind__(  #575 (line in Coconut source)
    lambda _: _peek(  #576 (line in Coconut source)
        {"{": _labels, "(": _type_selection},  #577 (line in Coconut source)
        _any_label.__fmap__(lambda name: _coconut_complex_partial(Field, {1: name}, 2, ())))))  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #575 (line in Coconut source)


@lazy  #583 (line in Coconut source)
@do  #584 (line in Coconut source)
@_coconut_lazy_annotated  #585 (line in Coconut source)
async def _type_selection() -> Parsec[_coconut.typing.Callable[[Expr], Expr]]:  #585 (line in Coconut source)
    await _open_parens  #586 (line in Coconut source)
    await _space  #587 (line in Coconut source)
    tp = await expression  #588 (line in Coconut source)
    await _close_parens  #589 (line in Coconut source)
    return pure(_coconut_complex_partial(ProjectByType, {1: tp}, 2, ()))  #590 (line in Coconut source)



@lazy  #593 (line in Coconut source)
@do  #594 (line in Coconut source)
@_coconut_lazy_annotated  #595 (line in Coconut source)
async def _labels() -> Parsec[_coconut.typing.Callable[[Expr], Expr]]:  #595 (line in Coconut source)
    await _punctuation("{")  #596 (line in Coconut source)
    await optional(_comma)  #597 (line in Coconut source)
    names = await _separated(_comma, _any_label_or_some)  #598 (line in Coconut source)
    await _close_brace  #599 (line in Coconut source)
    return pure(_coconut_complex_partial(Project, {1: tuple(names)}, 2, ()))  #600 (line in Coconut source)



@lazy  #603 (line in Coconut source)
@_coconut_tco  #604 (line in Coconut source)
def _nothing_more():  #604 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #604 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #607 (line in Coconut source)

@_coconut_tco  #608 (line in Coconut source)
def _separated(separator: Parsec[T.Any], item: Parsec[_coconut_typevar_A_0]) -> Parsec[T.List[_coconut_typevar_A_0]]:  #607 (line in Coconut source)
    """Any number of items, with separators between them, and maybe also after the last."""  #608 (line in Coconut source)
    return _coconut_tail_call_of(option(None, item.__fmap__(lambda x: (x,))).__bind__)(lambda first: (  #609 (line in Coconut source)
        pure([]) if first is None  #610 (line in Coconut source)
        else optional(separator).__bind__(lambda found: (  #611 (line in Coconut source)
            _separated(separator, item).__fmap__(lambda others: [*first, *others])  #612 (line in Coconut source)
            if (isinstance)(found, Just)  #613 (line in Coconut source)
            else pure([*first,])))))  #614 (line in Coconut source)


# Literals and the like:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #607 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def _literal(e: Expr) -> Parsec[Expr]:  #622 (line in Coconut source)
    return _coconut_tail_call_of(pure)(e)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #622 (line in Coconut source)


_NAMED: T.Dict[str, Expr] = {  #625 (line in Coconut source)
    **{name: Builtin(name) for name in BUILTINS},  #626 (line in Coconut source)
    **{sort: Const(sort) for sort in ("Type", "Kind", "Sort")},  #627 (line in Coconut source)
    "True": BoolLit(True),  #628 (line in Coconut source)
    "False": BoolLit(False),  #629 (line in Coconut source)
    "Infinity": DoubleLit(float("inf")),  #630 (line in Coconut source)
    "NaN": DoubleLit(float("nan"))}  #631 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #625 (line in Coconut source)

_index: Parsec[int] = _symbol("'@'", r"@").__bind__(lambda _: _space).__bind__(lambda _: _natural)  #634 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #634 (line in Coconut source)


def _word_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Parsec[Expr], int])]:  #637 (line in Coconut source)
    """The parser for what starts with a letter."""  #638 (line in Coconut source)
    word = _LABEL.match(text, start)  #639 (line in Coconut source)
    if word is None:  #640 (line in Coconut source)
        return None  #641 (line in Coconut source)
    name, end = word[0], word.end()  #642 (line in Coconut source)
    return (  #643 (line in Coconut source)
        (pure(_NAMED[name]), end) if name in _NAMED  #644 (line in Coconut source)
        else None if name in KEYWORDS  #645 (line in Coconut source)
        else (option(0, _index).__fmap__(lambda index: Var(name, index)), end))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word_at)  #637 (line in Coconut source)


_word: Parsec[Expr] = scanned(Just("expression"), _word_at).__bind__(ident)  #650 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #650 (line in Coconut source)
_quoted_variable: Parsec[Expr] = _label.__bind__(  #651 (line in Coconut source)
    lambda name: option(0, _index).__fmap__(lambda index: Var(name, index)))  #652 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #651 (line in Coconut source)


@lazy  #656 (line in Coconut source)
@do  #657 (line in Coconut source)
@_coconut_lazy_annotated  #658 (line in Coconut source)
async def _parenthesized() -> Parsec[Expr]:  #658 (line in Coconut source)
    await _open_parens  #659 (line in Coconut source)
    await _space  #660 (line in Coconut source)
    e = await expression  #661 (line in Coconut source)
    await _close_parens  #662 (line in Coconut source)
    return pure(e)  #663 (line in Coconut source)



_NATURAL = r"0x[0-9A-Fa-f]+|0b[01]+|[1-9][0-9]*|0"  #666 (line in Coconut source)
_NUMBER = _re.compile(fr"""
    (?P<bytes>0x"(?:[0-9A-Fa-f][0-9A-Fa-f])*")
    | (?P<date>\d{{4}}-\d\d-\d\d)(?:[Tt](?P<time>\d\d:\d\d:\d\d(?:\.\d+)?)(?P<zone>[Zz]|[+-]\d\d:\d\d)?)?
    | (?P<time2>\d\d:\d\d:\d\d(?:\.\d+)?)(?P<zone2>[Zz]|[+-]\d\d:\d\d)?
    | (?P<zone3>[+-]\d\d:\d\d)
    | (?P<double>[+-]?\d+(?:\.\d+(?:[eE][+-]?\d+)?|[eE][+-]?\d+)|-Infinity)
    | (?P<integer>[+-](?:{_NATURAL}))
    | (?P<natural>{_NATURAL})
""", _re.VERBOSE | _re.ASCII)  #675 (line in Coconut source)


def _natural_of(digits: str) -> int:  #678 (line in Coconut source)
    return int(digits, 0)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_of)  #678 (line in Coconut source)


_natural: Parsec[int] = _token("natural number", _NATURAL).__fmap__(  #681 (line in Coconut source)
    lambda m: _natural_of(m[0]))  #682 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #681 (line in Coconut source)


@lazy  #686 (line in Coconut source)
@do  #687 (line in Coconut source)
@_coconut_lazy_annotated  #688 (line in Coconut source)
async def _number() -> Parsec[Expr]:  #688 (line in Coconut source)
    found = await scanned(Just("literal"), _number_at)  #689 (line in Coconut source)
    return pure(found) if (_coconut.isinstance)(found, tuple) else Parsec.__fail__(found)  # type: ignore  #690 (line in Coconut source)



def _number_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Expr, str], int])]:  #693 (line in Coconut source)
    """A literal, or what's wrong with it."""  #694 (line in Coconut source)
    number = _NUMBER.match(text, start)  #695 (line in Coconut source)
    return (_number_of(number.groupdict()), number.end()) if number is not None else None  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_at)  #693 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def _number_of(parts: T.Dict[str, T.Any]) -> _coconut.typing.Union[Expr, str]:  #699 (line in Coconut source)
    _coconut_case_match_to_1 = {name: part for name, part in parts.items() if part is not None}  #700 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #701 (line in Coconut source)
    if not TYPE_CHECKING:  #701 (line in Coconut source)
        _coconut_case_fact_1 = (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping))  #701 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #701 (line in Coconut source)
        if TYPE_CHECKING:  #701 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #701 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut.unmatched  #701 (line in Coconut source)
            digits = _coconut.unmatched  #701 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #701 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_1.get("bytes", _coconut.missing_item)  #701 (line in Coconut source)
            if _coconut_match_temp_18 is not _coconut.missing_item:  #701 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_18  #701 (line in Coconut source)
                _coconut_case_match_check_1 = True  #701 (line in Coconut source)
        if _coconut_case_match_check_1:  #701 (line in Coconut source)
            digits = _coconut_match_set_name_digits  #701 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #701 (line in Coconut source)
        return _coconut_tail_call_of(BytesLit)(bytes.fromhex(digits[3:-1]))  #702 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #703 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #703 (line in Coconut source)
            if TYPE_CHECKING:  #703 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #703 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut.unmatched  #703 (line in Coconut source)
                digits = _coconut.unmatched  #703 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #703 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_1.get("natural", _coconut.missing_item)  #703 (line in Coconut source)
                if _coconut_match_temp_19 is not _coconut.missing_item:  #703 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_19  #703 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #703 (line in Coconut source)
            if _coconut_case_match_check_1:  #703 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #703 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #703 (line in Coconut source)
            return _coconut_tail_call_of(NaturalLit)(_natural_of(digits))  #704 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #705 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #705 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut.unmatched  #705 (line in Coconut source)
                digits = _coconut.unmatched  #705 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #705 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_1.get("integer", _coconut.missing_item)  #705 (line in Coconut source)
                if _coconut_match_temp_20 is not _coconut.missing_item:  #705 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_20  #705 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #705 (line in Coconut source)
            if _coconut_case_match_check_1:  #705 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #705 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #705 (line in Coconut source)
            return _coconut_tail_call_of(IntegerLit)(_natural_of(digits[1:]) * (-1 if digits[0] == "-" else 1))  #706 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #707 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #707 (line in Coconut source)
            if TYPE_CHECKING:  #707 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #707 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut.unmatched  #707 (line in Coconut source)
                digits = _coconut.unmatched  #707 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.dict) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Mapping)):  #707 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_1.get("double", _coconut.missing_item)  #707 (line in Coconut source)
                if _coconut_match_temp_21 is not _coconut.missing_item:  #707 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_21  #707 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #707 (line in Coconut source)
            if _coconut_case_match_check_1:  #707 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #707 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #707 (line in Coconut source)
            x = float(digits)  #708 (line in Coconut source)
            if x in (float("inf"), -float("inf")) and "I" not in digits:  #711 (line in Coconut source)
                return "double out of bounds"  #710 (line in Coconut source)
            return _coconut_tail_call_of(DoubleLit)(x)  #712 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #714 (line in Coconut source)
        if TYPE_CHECKING:  #714 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #714 (line in Coconut source)
        others = _coconut_case_match_to_1  #714 (line in Coconut source)
        try:  #715 (line in Coconut source)
            found = {  #716 (line in Coconut source)
                kind: value for kind, value in (  #717 (line in Coconut source)
                    ("date", _date_of(others.get("date"))),  #718 (line in Coconut source)
                    ("time", _time_of((((others.get("time2") if _coconut_x is None else _coconut_x) for _coconut_x in (others.get("time"),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: (others.get("time2") if _coconut_x is None else _coconut_x))(others.get("time"))))), (  #719 (line in Coconut source)
                        "timeZone",  #721 (line in Coconut source)
                        _zone_of(  #722 (line in Coconut source)
                            (((((others.get("zone3") if _coconut_x is None else _coconut_x) for _coconut_x in  #725 (line in Coconut source)
                            (others.get("zone2"),)).__next__() if _coconut_x is None else _coconut_x) for _coconut_x in  #724 (line in Coconut source)
                            (others.get("zone"),)).__next__() if TYPE_CHECKING else  #723 (line in Coconut source)
                            (lambda _coconut_x: ((lambda _coconut_x: (others.get("zone3") if _coconut_x is None else _coconut_x))(  #725 (line in Coconut source)
                            others.get("zone2")) if _coconut_x is None else _coconut_x))(  #724 (line in Coconut source)
                            others.get("zone")))))  #723 (line in Coconut source)
                ) if value is not None}  #728 (line in Coconut source)
        except ValueError as err:  #730 (line in Coconut source)
            return str(err)  #731 (line in Coconut source)
        if len(found) == 1:  # NOQA (found is only here)  #732 (line in Coconut source)
            return found.popitem()[1]  # NOQA (found is only here)  #732 (line in Coconut source)
        return _coconut_tail_call_of(RecordLit)(found)  # NOQA (found is only here)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_of)  #699 (line in Coconut source)


if TYPE_CHECKING:  #735 (line in Coconut source)
    @_coconut_tco  #735 (line in Coconut source)
    def _date_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #735 (line in Coconut source)

        if text is None:  #737 (line in Coconut source)
            return None  #737 (line in Coconut source)
        year, month, day = map(int, text.split("-"))  #739 (line in Coconut source)
        if not 1 <= day <= gregorianMonthLength(year, month) or not 1 <= month <= 12:  #740 (line in Coconut source)
            raise ValueError(f"Invalid date: {text}")  #741 (line in Coconut source)
        return DateLiteral(year, month, day)  #742 (line in Coconut source)


else:  #735 (line in Coconut source)
    @_coconut_tco  #735 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #735 (line in Coconut source)
    def _date_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #735 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #735 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #735 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #735 (line in Coconut source)
        if not _coconut_match_check_1:  #737 (line in Coconut source)
            if _coconut_match_args_len == 1:  #737 (line in Coconut source)
                if _coconut_match_args[0] is None:  #737 (line in Coconut source)
                    if not _coconut_match_kwargs:  #737 (line in Coconut source)
                        _coconut_match_check_1 = True  #737 (line in Coconut source)
            if _coconut_match_check_1:  #737 (line in Coconut source)

                return None  #737 (line in Coconut source)

        if not _coconut_match_check_1:  #738 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #738 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_22  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_1 = True  #738 (line in Coconut source)
            if _coconut_match_check_1:  #738 (line in Coconut source)
                text = _coconut_match_set_name_text  #738 (line in Coconut source)

                year, month, day = map(int, text.split("-"))  #739 (line in Coconut source)
                if not 1 <= day <= gregorianMonthLength(year, month) or not 1 <= month <= 12:  #740 (line in Coconut source)
                    raise ValueError(f"Invalid date: {text}")  #741 (line in Coconut source)
                return _coconut_tail_call_of(DateLiteral)(year, month, day)  #742 (line in Coconut source)



        if _coconut_match_check_1 is False:  #735 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _date_of', _coconut_match_args, _coconut_match_kwargs)  #735 (line in Coconut source)




if TYPE_CHECKING:  #745 (line in Coconut source)
    @_coconut_tco  #745 (line in Coconut source)
    def _time_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #745 (line in Coconut source)

        if text is None:  #747 (line in Coconut source)
            return None  #747 (line in Coconut source)
        whole, _, fraction = text.partition(".")  #749 (line in Coconut source)
        time = _datetime.time(*map(int, whole.split(":")))  # type: ignore  #750 (line in Coconut source)
        return TimeLiteral(time.hour, time.minute, time.second, fraction)  #751 (line in Coconut source)


else:  #745 (line in Coconut source)
    @_coconut_tco  #745 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #745 (line in Coconut source)
    def _time_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #745 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #745 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #745 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #745 (line in Coconut source)
        if not _coconut_match_check_2:  #747 (line in Coconut source)
            if _coconut_match_args_len == 1:  #747 (line in Coconut source)
                if _coconut_match_args[0] is None:  #747 (line in Coconut source)
                    if not _coconut_match_kwargs:  #747 (line in Coconut source)
                        _coconut_match_check_2 = True  #747 (line in Coconut source)
            if _coconut_match_check_2:  #747 (line in Coconut source)

                return None  #747 (line in Coconut source)

        if not _coconut_match_check_2:  #748 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #748 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #748 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_23  #748 (line in Coconut source)
                if not _coconut_match_kwargs:  #748 (line in Coconut source)
                    _coconut_match_check_2 = True  #748 (line in Coconut source)
            if _coconut_match_check_2:  #748 (line in Coconut source)
                text = _coconut_match_set_name_text  #748 (line in Coconut source)

                whole, _, fraction = text.partition(".")  #749 (line in Coconut source)
                time = _datetime.time(*map(int, whole.split(":")))  # type: ignore  #750 (line in Coconut source)
                return _coconut_tail_call_of(TimeLiteral)(time.hour, time.minute, time.second, fraction)  #751 (line in Coconut source)



        if _coconut_match_check_2 is False:  #745 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of', _coconut_match_args, _coconut_match_kwargs)  #745 (line in Coconut source)




if TYPE_CHECKING:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    def _zone_of(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Expr]:  #754 (line in Coconut source)

        if text is None:  #756 (line in Coconut source)
            return None  #756 (line in Coconut source)
        if (text == "Z" or text == "z"):  #757 (line in Coconut source)
            return TimeZoneLiteral(0)  #757 (line in Coconut source)
        time = _datetime.time(*map(int, text[1:].split(":")))  # type: ignore  #759 (line in Coconut source)
        return TimeZoneLiteral(  #760 (line in Coconut source)
            (time.hour * 60 + time.minute) * (-1 if text[0] == "-" else 1))  #761 (line in Coconut source)


# Text:


else:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Optional[str]', "return": '_coconut.typing.Optional[Expr]'})  #754 (line in Coconut source)
    def _zone_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #754 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #754 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #754 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #754 (line in Coconut source)
        if not _coconut_match_check_3:  #756 (line in Coconut source)
            if _coconut_match_args_len == 1:  #756 (line in Coconut source)
                if _coconut_match_args[0] is None:  #756 (line in Coconut source)
                    if not _coconut_match_kwargs:  #756 (line in Coconut source)
                        _coconut_match_check_3 = True  #756 (line in Coconut source)
            if _coconut_match_check_3:  #756 (line in Coconut source)

                return None  #756 (line in Coconut source)

        if not _coconut_match_check_3:  #757 (line in Coconut source)
            if _coconut_match_args_len == 1:  #757 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #757 (line in Coconut source)
                if not _coconut_match_kwargs:  #757 (line in Coconut source)
                    _coconut_match_check_3 = True  #757 (line in Coconut source)
            if _coconut_match_check_3:  #757 (line in Coconut source)
                _coconut_match_check_3 = False  #757 (line in Coconut source)
                if not _coconut_match_check_3:  #757 (line in Coconut source)
                    if _coconut_match_temp_24 == "Z":  #757 (line in Coconut source)
                        _coconut_match_check_3 = True  #757 (line in Coconut source)

                if not _coconut_match_check_3:  #757 (line in Coconut source)
                    if _coconut_match_temp_24 == "z":  #757 (line in Coconut source)
                        _coconut_match_check_3 = True  #757 (line in Coconut source)

            if _coconut_match_check_3:  #757 (line in Coconut source)

                return _coconut_tail_call_of(TimeZoneLiteral)(0)  #757 (line in Coconut source)

        if not _coconut_match_check_3:  #758 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #758 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #758 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_25  #758 (line in Coconut source)
                if not _coconut_match_kwargs:  #758 (line in Coconut source)
                    _coconut_match_check_3 = True  #758 (line in Coconut source)
            if _coconut_match_check_3:  #758 (line in Coconut source)
                text = _coconut_match_set_name_text  #758 (line in Coconut source)

                time = _datetime.time(*map(int, text[1:].split(":")))  # type: ignore  #759 (line in Coconut source)
                return _coconut_tail_call_of(TimeZoneLiteral)(  #760 (line in Coconut source)
                    (time.hour * 60 + time.minute) * (-1 if text[0] == "-" else 1))  #761 (line in Coconut source)






        if _coconut_match_check_3 is False:  #754 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone_of', _coconut_match_args, _coconut_match_kwargs)  #754 (line in Coconut source)




@lazy  #768 (line in Coconut source)
@do  #769 (line in Coconut source)
@_coconut_lazy_annotated  #770 (line in Coconut source)
async def _interpolation() -> Parsec[Expr]:  #770 (line in Coconut source)
    await _token("", r"\$\{")  #771 (line in Coconut source)
    await _space  #772 (line in Coconut source)
    e = await expression  #773 (line in Coconut source)
    await _close_brace  #774 (line in Coconut source)
    return pure(e)  #775 (line in Coconut source)



_ESCAPED: T.Dict[str, str] = {"b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}  #778 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #778 (line in Coconut source)


@lazy  #781 (line in Coconut source)
@do  #782 (line in Coconut source)
@_coconut_lazy_annotated  #783 (line in Coconut source)
async def _escape() -> Parsec[str]:  #783 (line in Coconut source)
    found = await _token(  #784 (line in Coconut source)
        "escape sequence",  #785 (line in Coconut source)
        r'\\(?:(["$\\/])|([bfnrt])|u([0-9A-Fa-f]{4})|u\{([0-9A-Fa-f]+)\})')  #786 (line in Coconut source)
    same, control, four, braced = found.groups()  #788 (line in Coconut source)
    if same is not None:  #789 (line in Coconut source)
        return pure(same)  #790 (line in Coconut source)
    if control is not None:  #791 (line in Coconut source)
        return pure(_ESCAPED[control])  #792 (line in Coconut source)
    code = int((braced if four is None else four), 16)  #793 (line in Coconut source)
    if 0xD800 <= code < 0xE000 or code & 0xFFFE == 0xFFFE or code > 0x10FFFD:  #794 (line in Coconut source)
        return Parsec.__fail__("Invalid Unicode code point")  # type: ignore  #795 (line in Coconut source)
    return pure(chr(code))  #796 (line in Coconut source)



_double_quoted: Parsec[Expr] = lazy(lambda: (  #799 (line in Coconut source)
    _token("", '"')  #800 (line in Coconut source)
    .__bind__(lambda _: many(_peek({"\\": _escape, "$": _dollar}, _plain)))  #801 (line in Coconut source)
    .__bind__(lambda parts: _token("'\"'", '"').__fmap__(lambda _: _text_of(parts)))))  #802 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #799 (line in Coconut source)
_plain: Parsec[str] = _token(  #804 (line in Coconut source)
    "text", r"[\x20\x21\x23\x25-\x5B\x5D-\U0010FFFF]+"  #805 (line in Coconut source)
    ).__fmap__(_coconut.operator.itemgetter((0)))  #806 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #804 (line in Coconut source)
_dollar: Parsec[_coconut.Union[str, Expr]] = _interpolation.__alt__(_token("", r"\$").__fmap__(_coconut.operator.itemgetter((0))))  #807 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #807 (line in Coconut source)


@lazy  #810 (line in Coconut source)
@do  #811 (line in Coconut source)
@_coconut_lazy_annotated  #812 (line in Coconut source)
async def _single_quoted() -> Parsec[Expr]:  #812 (line in Coconut source)
    await _token("", r"''\r?\n")  #813 (line in Coconut source)
    parts = await many(_peek({"$": _dollar, "'": _quotes}, _plain_lines))  #814 (line in Coconut source)
    await _token("\"''\"", "''")  #815 (line in Coconut source)
    return pure(_text_of(_without_indent(parts)))  #816 (line in Coconut source)



_plain_lines: Parsec[str] = _token(  #819 (line in Coconut source)
    "text", r"(?:[\x20-\x23\x25\x26\x28-\U0010FFFF\t\n]|\r\n)+"  #820 (line in Coconut source)
    ).__fmap__(_coconut.operator.itemgetter((0)))  #821 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #819 (line in Coconut source)
_quotes: Parsec[str] = _token("", r"'''|''(?=\$\{)|'(?!')").__bind__(lambda m: (  #822 (line in Coconut source)
    _token("", r"\$\{").__fmap__(_coconut.operator.itemgetter((0))) if m[0] == "''"  #823 (line in Coconut source)
    else pure("''" if m[0] == "'''" else "'")))  #824 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #822 (line in Coconut source)


def _without_indent(parts: _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]) -> _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]:  #828 (line in Coconut source)
    """The parts of a text in single quotes, without the indentation that all of its lines have."""  #829 (line in Coconut source)
    # (each expression is a \0, which can't be in a text)
    lines = (  #831 (line in Coconut source)
        "".join([part if (_coconut.isinstance)(part, str) else "\0" for part in parts])  #832 (line in Coconut source)
        .replace("\r\n", "\n")  #833 (line in Coconut source)
        .split("\n"))  #834 (line in Coconut source)
    indents = [  #836 (line in Coconut source)
        line[:len(line) - len(line.lstrip(" \t"))]  #837 (line in Coconut source)
        for i, line in enumerate(lines)  #838 (line in Coconut source)
        if line or i == len(lines) - 1]  #839 (line in Coconut source)
    indent = len(reduce(_common_start, indents))  #841 (line in Coconut source)
    texts = "\n".join([line[indent:] for line in lines]).split("\0")  #842 (line in Coconut source)
    exprs = [part for part in parts if not (_coconut.isinstance)(part, str)]  #843 (line in Coconut source)
    return [x for text, e in zip(texts, [*exprs, ""]) for x in (text, e)]  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_indent)  #828 (line in Coconut source)


def _common_start(x: str, y: str) -> str:  #847 (line in Coconut source)
    return x[:next((i for i, (a, b) in enumerate(zip(x, y)) if a != b), min(len(x), len(y)))]  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_start)  #847 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def _text_of(parts: _coconut.typing.Sequence[(_coconut.typing.Union[str, Expr])]) -> Expr:  #851 (line in Coconut source)
    def step(  #852 (line in Coconut source)
        done: (_coconut.typing.Tuple[T.Tuple[(_coconut.typing.Tuple[str, Expr]), ...], str]),  #853 (line in Coconut source)
        part: _coconut.typing.Union[str, Expr]) -> (  #854 (line in Coconut source)
        _coconut.typing.Tuple[T.Tuple[(_coconut.typing.Tuple[str, Expr]), ...], str]):  #855 (line in Coconut source)
        chunks, before = done  #856 (line in Coconut source)
        return (  #857 (line in Coconut source)
            (chunks, before + part)  #858 (line in Coconut source)
            if (_coconut.isinstance)(part, str)  #859 (line in Coconut source)
            else ((*chunks, (before, part)), ""))  #860 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str, "Expr": lambda: Expr})  #852 (line in Coconut source)


    return _coconut_tail_call_of(TextLit)(*reduce(step, parts, ((), "")))  #863 (line in Coconut source)


# Records, unions, and lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #851 (line in Coconut source)


@lazy  #869 (line in Coconut source)
@do  #870 (line in Coconut source)
@_coconut_lazy_annotated  #871 (line in Coconut source)
async def _record() -> Parsec[Expr]:  #871 (line in Coconut source)
    await _punctuation("{")  #872 (line in Coconut source)
    await optional(_comma)  #873 (line in Coconut source)
    end = await option("", _symbol("'='", r"=|\}"))  #874 (line in Coconut source)
    if end == "}":  #875 (line in Coconut source)
        return pure(Record({}))  #876 (line in Coconut source)
    if end == "=":  #877 (line in Coconut source)
        await optional(_comma)  #878 (line in Coconut source)
        await _close_brace  #879 (line in Coconut source)
        return pure(RecordLit({}))  #880 (line in Coconut source)
    first = await _any_label_or_some  #881 (line in Coconut source)
    colon = await optional(_colon)  #882 (line in Coconut source)
    if (isinstance)(colon, Just):  #883 (line in Coconut source)
        await _space  #884 (line in Coconut source)
        tp = await expression  #885 (line in Coconut source)
        others = await _separated_after(_field_type)  #886 (line in Coconut source)
        return _unique(Record, [(first, tp), *others])  #887 (line in Coconut source)
    field = await _field_value(first)  #888 (line in Coconut source)
    fields = await _separated_after(_any_label_or_some.__bind__(_field_value))  #889 (line in Coconut source)
    return pure(RecordLit(reduce(_with_field, [field, *fields], {})))  #890 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #893 (line in Coconut source)

@_coconut_tco  #894 (line in Coconut source)
def _separated_after(item: Parsec[_coconut_typevar_A_1]) -> Parsec[T.List[_coconut_typevar_A_1]]:  #893 (line in Coconut source)
    """The rest of a record's fields, and its end."""  #894 (line in Coconut source)
    return _coconut_tail_call_of(optional(_comma)  #895 (line in Coconut source)
        .__bind__(  #897 (line in Coconut source)
            lambda more: _separated(_comma, item) if (isinstance)(more, Just) else pure([]))  #898 (line in Coconut source)
        .__bind__)(lambda items: _close_brace.__fmap__(lambda _: items))  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated_after)  #893 (line in Coconut source)


_field_type: Parsec[(_coconut.typing.Tuple[str, Expr])] = lazy(  #904 (line in Coconut source)
    lambda: _any_label_or_some.__bind__(  #905 (line in Coconut source)
        lambda name: _annotation.__fmap__(lambda tp: (name, tp))))  #906 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #904 (line in Coconut source)


@do  #911 (line in Coconut source)
@_coconut_lazy_annotated  #912 (line in Coconut source)
async def _field_value(first: str) -> Parsec[(_coconut.typing.Tuple[str, Expr])]:  #912 (line in Coconut source)
    """The rest of a.b = x, or of a by itself, which is a = a."""  #913 (line in Coconut source)
    others = await many(_dot.__bind__(lambda _: _any_label_or_some))  #914 (line in Coconut source)
    if not others:  #915 (line in Coconut source)
        if not (isinstance)((await optional(_equals)), Just):  #916 (line in Coconut source)
            return pure((first, Var(first)))  #917 (line in Coconut source)
    else:  #918 (line in Coconut source)
        await _equals  #919 (line in Coconut source)
    await _space  #920 (line in Coconut source)
    value = await expression  #921 (line in Coconut source)
    return pure(  #922 (line in Coconut source)
        (first, reduce(lambda x, name: RecordLit({name: x}), reversed(others), value)))  #923 (line in Coconut source)



def _with_field(fields: T.Dict[str, Expr], field: (_coconut.typing.Tuple[str, Expr])) -> T.Dict[str, Expr]:  #927 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_x_0 = field  #929 (line in Coconut source)


    return {**fields, _coconut_where_name_0: Op("/\\", fields[_coconut_where_name_0], _coconut_where_x_0) if _coconut_where_name_0 in fields else _coconut_where_x_0}  #928 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_field)  #927 (line in Coconut source)


@_coconut_tco  #932 (line in Coconut source)
def _unique(con: T.Any, fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]) -> Parsec[Expr]:  #932 (line in Coconut source)
    names = [name for name, _ in fields]  #933 (line in Coconut source)
    twice = [name for i, name in enumerate(names) if name in names[:i]]  #934 (line in Coconut source)
    if twice:  # type: ignore  #935 (line in Coconut source)
        return _coconut_tail_call_of(Parsec.__fail__)(f"duplicate field: {twice[0]}")  # type: ignore  #935 (line in Coconut source)
    return _coconut_tail_call_of(pure)(con(dict(fields)))  # type: ignore  #935 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique)  #932 (line in Coconut source)


@lazy  #938 (line in Coconut source)
@do  #939 (line in Coconut source)
@_coconut_lazy_annotated  #940 (line in Coconut source)
async def _union() -> Parsec[Expr]:  #940 (line in Coconut source)
    await _punctuation("<")  #941 (line in Coconut source)
    await optional(_bar)  #942 (line in Coconut source)
    alternatives = await _separated(_bar, _alternative)  #943 (line in Coconut source)
    await _punctuation(">")  #944 (line in Coconut source)
    return _unique(Union, alternatives)  #945 (line in Coconut source)



_bar = _punctuation("|")  #948 (line in Coconut source)
_alternative: Parsec[(_coconut.typing.Tuple[str, _coconut.typing.Optional[Expr]])] = lazy(lambda: (  #949 (line in Coconut source)
    _any_label_or_some.__bind__(  #950 (line in Coconut source)
        lambda name: option(None, _annotation).__fmap__(lambda tp: (name, tp)))))  #951 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #949 (line in Coconut source)


@lazy  #956 (line in Coconut source)
@do  #957 (line in Coconut source)
@_coconut_lazy_annotated  #958 (line in Coconut source)
async def _list() -> Parsec[Expr]:  #958 (line in Coconut source)
    await _punctuation("[")  #959 (line in Coconut source)
    await optional(_comma)  #960 (line in Coconut source)
    items = await _separated(_comma, _item)  #961 (line in Coconut source)
    await _close_bracket  #962 (line in Coconut source)
    return pure(ListLit(None, tuple(items)))  #963 (line in Coconut source)



_item: Parsec[Expr] = _after_space("", lambda text, i: (None, i) if text[i:i + 1] not in ("]", "") else None).__bind__(  #966 (line in Coconut source)
    lambda _: expression)  #967 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #966 (line in Coconut source)


# Imports:


_PCHAR = r"(?:[A-Za-z0-9\-._~!$&'*+;=:@]|%[0-9A-Fa-f]{2})"  #974 (line in Coconut source)
_FILE = r"""(?:/(?:"[^"/\x00-\x1F]+"|[!$-'*+\-.0-;=@-Z^-z|~]+))+"""  #975 (line in Coconut source)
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
""", _re.VERBOSE | _re.ASCII)  #988 (line in Coconut source)
_COMPONENT = _re.compile(r'/(?:"([^"]+)"|([^/"]+))')  #989 (line in Coconut source)
_ENV_ESCAPES: T.Dict[str, str] = {  #990 (line in Coconut source)
    '"': '"',  #991 (line in Coconut source)
    "\\": "\\",  #992 (line in Coconut source)
    "a": "\a",  #993 (line in Coconut source)
    "b": "\b",  #994 (line in Coconut source)
    "f": "\f",  #995 (line in Coconut source)
    "n": "\n",  #996 (line in Coconut source)
    "r": "\r",  #997 (line in Coconut source)
    "t": "\t",  #998 (line in Coconut source)
    "v": "\v"}  #999 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #990 (line in Coconut source)


def _import_at(text: str, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[ImportType, int])]:  #1003 (line in Coconut source)
    found = _IMPORT.match(text, start)  #1004 (line in Coconut source)
    if found is None:  #1005 (line in Coconut source)
        return None  #1006 (line in Coconut source)
    parts = found.groupdict()  #1007 (line in Coconut source)
    if parts["ip"] is not None and not _is_ipv6(parts["ip"]):  #1008 (line in Coconut source)
        return None  #1009 (line in Coconut source)
    return ((  #1010 (line in Coconut source)
            Local(  #1012 (line in Coconut source)
                ("" if (__coconut_none_coalesce_0__ := parts["prefix"]) is None else __coconut_none_coalesce_0__),  #1013 (line in Coconut source)
                tuple((((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := m[1]) else m[2] if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else m[2] if (__coconut_none_coalesce_1__ := m[1]) is None else __coconut_none_coalesce_1__) for m in _COMPONENT.finditer(parts["file"]))))  #1014 (line in Coconut source)
            if parts["file"]  #1016 (line in Coconut source)
            else Remote(  #1017 (line in Coconut source)
                parts["scheme"],  #1018 (line in Coconut source)
                parts["authority"],  #1019 (line in Coconut source)
                tuple(parts["path"].split("/")[1:]) or ("",),  #1020 (line in Coconut source)
                parts["query"]  #1021 (line in Coconut source)
            ) if parts["scheme"]  #1022 (line in Coconut source)
            else Env(parts["name"]) if parts["name"]  #1023 (line in Coconut source)
            else Env(  #1024 (line in Coconut source)
                _re.sub(r"\\(.)", (lambda m: _ENV_ESCAPES[m[1]]), parts["quoted"])  #1025 (line in Coconut source)
            ) if parts["quoted"]  #1026 (line in Coconut source)
            else Missing()),  #1027 (line in Coconut source)
        found.end())  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_import_at)  #1003 (line in Coconut source)


def _is_ipv6(text: str) -> bool:  #1033 (line in Coconut source)
    try:  #1034 (line in Coconut source)
        return _ipaddress.IPv6Address(text) is not None  #1035 (line in Coconut source)
    except ValueError:  #1036 (line in Coconut source)
        return False  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ipv6)  #1033 (line in Coconut source)


@lazy  #1040 (line in Coconut source)
@do  #1041 (line in Coconut source)
@_coconut_lazy_annotated  #1042 (line in Coconut source)
async def _import() -> Parsec[Expr]:  #1042 (line in Coconut source)
    tp = await scanned(Just("import"), _import_at)  #1043 (line in Coconut source)
    whole = (  #1044 (line in Coconut source)
        tp._replace(  #1045 (line in Coconut source)
            headers=await option(None, _spaced_word("using").__bind__(lambda _: _operand)))  #1046 (line in Coconut source)
        if (isinstance)(tp, Remote)  #1048 (line in Coconut source)
        else tp)  #1049 (line in Coconut source)
    hash_ = await option(None, _hash)  #1051 (line in Coconut source)
    mode = await option("Code", _mode)  #1052 (line in Coconut source)
    return pure(Embed(Import(whole, hash_, mode)))  #1053 (line in Coconut source)



_hash: Parsec[bytes] = _symbol("hash", r"(?<=[ \t\n}])sha256:[0-9A-Fa-f]{64}(?![0-9A-Fa-f])").__fmap__(  #1056 (line in Coconut source)
    lambda s: bytes.fromhex(s[7:]))  #1057 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1056 (line in Coconut source)
_mode: Parsec[str] = (  #1059 (line in Coconut source)
    _spaced_word("as")  #1060 (line in Coconut source)
    .__bind__(lambda _: _token("Text, Location, or Bytes", "Text|Location|Bytes"))  #1061 (line in Coconut source)
    .__fmap__(_coconut.operator.itemgetter((0))))  #1062 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1059 (line in Coconut source)


_primitive: Parsec[Expr] = _peek({  #1066 (line in Coconut source)
        **{digit: _number for digit in "0123456789+-"},  #1068 (line in Coconut source)
        '"': _double_quoted,  #1069 (line in Coconut source)
        "'": _single_quoted,  #1070 (line in Coconut source)
        "(": _parenthesized,  #1071 (line in Coconut source)
        "{": _record,  #1072 (line in Coconut source)
        "[": _list,  #1073 (line in Coconut source)
        "<": _union,  #1074 (line in Coconut source)
        "`": _quoted_variable},  #1075 (line in Coconut source)
    _word)  #1077 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1066 (line in Coconut source)


# Whole files:


@lazy  #1084 (line in Coconut source)
@do  #1085 (line in Coconut source)
@_coconut_lazy_annotated  #1086 (line in Coconut source)
async def _whole() -> Parsec[(_coconut.typing.Tuple[int, Expr])]:  #1086 (line in Coconut source)
    await many(_token("", r"#![\t\x20-\U0010FFFF]*\r?\n"))  #1087 (line in Coconut source)
    await _space  #1088 (line in Coconut source)
    start = await getOffset  #1089 (line in Coconut source)
    e = await expression  #1090 (line in Coconut source)
    await _space  #1091 (line in Coconut source)
    await eof  #1092 (line in Coconut source)
    return pure((start, e))  #1093 (line in Coconut source)



class ParseError(Exception):  #1096 (line in Coconut source)
    """
    data ParseError = ParseError { unwrap :: ParseErrorBundle Text Void, input :: Text }
    """  #1099 (line in Coconut source)

    def __init__(self, unwrap: ParseErrorBundle, text: str):  #1101 (line in Coconut source)
        super().__init__(unwrap, text)  #1102 (line in Coconut source)
        self.unwrap = unwrap  # NOQA (exceptions have to be mutable)  #1103 (line in Coconut source)
        self.input = text  # NOQA (exceptions have to be mutable)  #1104 (line in Coconut source)


    def __str__(self) -> str:  #1106 (line in Coconut source)
        return f"Error: Invalid input\n\n{self.unwrap}"  #1106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1106 (line in Coconut source)

@_coconut_tco  #1109 (line in Coconut source)
def exprFromText(name: str, text: str) -> Either[ParseError, Expr]:  #1109 (line in Coconut source)
    """
    exprFromText :: String -> Text -> Either ParseError (Expr Src Import)
    -- the name is for error messages
    """  #1113 (line in Coconut source)
    return _coconut_tail_call_of(exprAndHeaderFromText(name, text).__fmap__)(_coconut.operator.itemgetter((1)))  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprFromText)  #1109 (line in Coconut source)


@_coconut_tco  #1117 (line in Coconut source)
def exprAndHeaderFromText(name: str, text: str) -> Either[ParseError, (_coconut.typing.Tuple[str, Expr])]:  #1117 (line in Coconut source)
    """
    exprAndHeaderFromText :: String -> Text -> Either ParseError (Header, Expr Src Import)
    -- an expression, and the comments before it
    """  #1121 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_whole, name, text)  #1122 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1123 (line in Coconut source)
    if TYPE_CHECKING:  #1123 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1123 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #1123 (line in Coconut source)
        err = _coconut.unmatched  #1123 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #1123 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #1123 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_26[0]  #1123 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1123 (line in Coconut source)
    if _coconut_case_match_check_2:  #1123 (line in Coconut source)
        err = _coconut_match_set_name_err  #1123 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1123 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ParseError(err, text))  #1123 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #1124 (line in Coconut source)
        if TYPE_CHECKING:  #1124 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1124 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #1124 (line in Coconut source)
            _coconut_match_set_name_e = _coconut.unmatched  #1124 (line in Coconut source)
            start = _coconut.unmatched  #1124 (line in Coconut source)
            e = _coconut.unmatched  #1124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #1124 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #1124 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #1124 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 2):  #1124 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_28[0]  #1124 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_28[1]  #1124 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #1124 (line in Coconut source)
        if _coconut_case_match_check_2:  #1124 (line in Coconut source)
            start = _coconut_match_set_name_start  #1124 (line in Coconut source)
            e = _coconut_match_set_name_e  #1124 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #1124 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((start, e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1124 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1124 (line in Coconut source)
            return _coconut_tail_call_of(Right)((_header(text[:start].strip(" \t\r\n")), e))  #1124 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #1122 (line in Coconut source)
        if TYPE_CHECKING:  #1122 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1122 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #1122 (line in Coconut source)
                _coconut.match_already_handled()  #1122 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #1122 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1122 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_2))[0]  #1122 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #1122 (line in Coconut source)
                    _coconut.match_already_handled()  #1122 (line in Coconut source)
                else:  #1122 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1122 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #1122 (line in Coconut source)
            else:  #1122 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #1122 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1122 (line in Coconut source)

    raise _coconut_MatchError('match runParser(_whole, name, text):', _coconut_case_match_to_2)  #1122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprAndHeaderFromText)  #1117 (line in Coconut source)


def _header(comments: str) -> str:  #1127 (line in Coconut source)
    return f"{comments}\n" if comments else ""  #1127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #1127 (line in Coconut source)


__all__ = [  #1130 (line in Coconut source)
    "Src",  #1131 (line in Coconut source)
    "expression",  #1132 (line in Coconut source)
    "ParseError",  #1133 (line in Coconut source)
    "exprFromText",  #1134 (line in Coconut source)
    "exprAndHeaderFromText"]  #1135 (line in Coconut source)
