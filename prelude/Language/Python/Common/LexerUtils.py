#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8efb36da

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Common/LexerUtils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Common.LexerUtils: turns a source into tokens, by a regular
expression for everything that one can be, which each version of Python has its
own of, and a stack of how far things are indented.

Strings are read as Python reads them, also where Haskell's regular
expressions don't see that a backslash before a quote is escaped itself. Names
can have any letters in them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from bisect import bisect_right  #13 (line in Coconut source)

from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import ParseError  #16 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import StrError  #16 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import UnexpectedChar  #16 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import prettyText  #21 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import Sloc  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SpanEmpty  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcLocation  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcSpan  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import decColumn  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import incTab  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import mkSrcSpan  #22 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import spanStartPoint  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Python.Common.Token")  # NOQA (most of them are used)  #25 (line in Coconut source)
from prelude.Language.Python.Common.Token import *  # NOQA (most of them are used)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of them are used)  #25 (line in Coconut source)


class Lexer(_coconut.NamedTuple("Lexer", [("pattern", 're.Pattern[str]'), ("makers", 'T.Mapping[str, _coconut.typing.Callable[[SrcSpan, str], Token]]'), ("keywords", 'T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]]'), ("symbols", 'T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]]')])):  #28 (line in Coconut source)
    """
    What the tokens of a version of Python are. makers has the groups of the
    pattern that are tokens whose text matters, by their names.
    """  #37 (line in Coconut source)


    # What tokens look like:


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('pattern', 'makers', 'keywords', 'symbols')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        pattern: re.Pattern[str]  #28 (line in Coconut source)
        makers: T.Mapping[str, _coconut.typing.Callable[[SrcSpan, str], Token]]  #28 (line in Coconut source)
        keywords: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]]  #28 (line in Coconut source)
        symbols: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern, makers, keywords, symbols,) = _coconut.data_field_getters(4)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern', 'makers', 'keywords', 'symbols'))  #28 (line in Coconut source)

def _group(item: (_coconut.typing.Tuple[str, str])) -> str:  #43 (line in Coconut source)
    """A token's group."""  #44 (line in Coconut source)
    return f"(?P<{item[0]}>{item[1]})"  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #43 (line in Coconut source)


def stringPattern(prefixes: _coconut.typing.Sequence[str], only_ascii: bool) -> str:  #48 (line in Coconut source)
    """A string or bytes with any of these prefixes, which can be in any case."""  #49 (line in Coconut source)
    # Characters that can't be in it, if it's bytes:
    _coconut_where_no_0 = r"\x80-\U0010ffff" if only_ascii else ""  #52 (line in Coconut source)
    _coconut_where_kinds_0 = [  #53 (line in Coconut source)
        form  #54 (line in Coconut source)
        for q in ("'", '"')  #55 (line in Coconut source)
        for form in (  #56 (line in Coconut source)
            fr"{q * 3}[^\\{q}{_coconut_where_no_0}]*(?:(?:\\{'[^' + _coconut_where_no_0 + ']' if _coconut_where_no_0 else '.'}|{q}(?!{q * 2}))[^\\{q}{_coconut_where_no_0}]*)*{q * 3}",  #57 (line in Coconut source)
            fr"{q}[^\\{q}\r\n{_coconut_where_no_0}]*(?:\\(?:\r?\n|[^\r\n{_coconut_where_no_0}])[^\\{q}\r\n{_coconut_where_no_0}]*)*{q}")]  #58 (line in Coconut source)


    return f"(?:{'|'.join(map(_any_case, prefixes))})(?:{'|'.join(_coconut_where_kinds_0)})"  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringPattern)  #48 (line in Coconut source)


def _any_case(prefix: str) -> str:  #63 (line in Coconut source)
    return "".join([f"[{c}{c.upper()}]" for c in prefix])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_case)  #63 (line in Coconut source)


def makeLexer(  #66 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])],  #67 (line in Coconut source)
    makers: T.Mapping[str, _coconut.typing.Callable[[SrcSpan, str], Token]],  #68 (line in Coconut source)
    keywords: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]],  #69 (line in Coconut source)
    symbols: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]]  #70 (line in Coconut source)
    ) -> Lexer:  #71 (line in Coconut source)
    """
    A lexer from the patterns of what's in makers, those that go first before
    others that the same text could be.
    """  #75 (line in Coconut source)
    _coconut_where_everything_0 = [  #82 (line in Coconut source)
        ("space", r"[ \f\v\t]+"),  #83 (line in Coconut source)
        ("comment", r"\#[^\n\r]*"),  #84 (line in Coconut source)
        ("join", r"\\\r?\n"),  #85 (line in Coconut source)
        ("eol", r"\r?\n"),  #86 (line in Coconut source)
        *groups,  #87 (line in Coconut source)
        ("word", r"[^\W\d]\w*"),  #88 (line in Coconut source)
        ("symbol", "|".join(map(re.escape, sorted(symbols, key=(lambda s: -len(s)))))),  #89 (line in Coconut source)
        ("bad", ".")]  #90 (line in Coconut source)


    # Numbers:


    return Lexer(  #76 (line in Coconut source)
        re.compile("|".join(map(_group, _coconut_where_everything_0)), re.DOTALL),  #77 (line in Coconut source)
        makers,  #78 (line in Coconut source)
        keywords,  #79 (line in Coconut source)
        symbols)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLexer)  #66 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def readInteger(literal: str) -> int:  #97 (line in Coconut source)
    """An int, which can be hexadecimal, octal, or binary, and have underscores."""  #98 (line in Coconut source)
    _coconut_where_digits_0 = literal.replace("_", "")  #100 (line in Coconut source)


    if _coconut_where_digits_0.isdigit():  #99 (line in Coconut source)
        return _coconut_tail_call_of(int)(_coconut_where_digits_0)  #99 (line in Coconut source)
    return _coconut_tail_call_of(int)(_coconut_where_digits_0, 0)  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInteger)  #97 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def readFloat(literal: str) -> float:  #103 (line in Coconut source)
    """
    readFloat :: String -> Double
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(float)(literal.replace("_", ""))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFloat)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def readOctNoO(literal: str) -> int:  #110 (line in Coconut source)
    """
    readOctNoO :: String -> Integer
    -- an int in Python 2, which is octal if it starts with a 0
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(int)(literal, 8)  #115 (line in Coconut source)


# Where things are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readOctNoO)  #110 (line in Coconut source)


class _Places(_coconut.NamedTuple("_Places", [("name", 'str'), ("source", 'str'), ("starts", '_coconut.typing.Sequence[int]')])):  #121 (line in Coconut source)
    """A source, and where its lines start."""  #122 (line in Coconut source)

    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('name', 'source', 'starts')  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        name: str  #121 (line in Coconut source)
        source: str  #121 (line in Coconut source)
        starts: _coconut.typing.Sequence[int]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, source, starts,) = _coconut.data_field_getters(3)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

    @_coconut_tco  #124 (line in Coconut source)
    def at(self, index: int) -> SrcLocation:  #124 (line in Coconut source)
        _coconut_where_row_0 = bisect_right(self.starts, index)  #128 (line in Coconut source)
        _coconut_where_start_0 = self.starts[_coconut_where_row_0 - 1]  #129 (line in Coconut source)
        _coconut_where_line_0 = self.source[_coconut_where_start_0:index]  #130 (line in Coconut source)


        if _coconut_where_line_0.isprintable():  #125 (line in Coconut source)
            return _coconut_tail_call_of(Sloc)(self.name, _coconut_where_row_0, 1 + index - _coconut_where_start_0)  #125 (line in Coconut source)
        return _coconut_tail_call_of(reduce)(_after, _coconut_where_line_0, Sloc(self.name, _coconut_where_row_0, 1))  #126 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'source', 'starts'))  #130 (line in Coconut source)

if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _after(loc: SrcLocation, c: str) -> SrcLocation:  #133 (line in Coconut source)
        """The place after a character that isn't the end of a line."""  #133 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Sloc, 'Sloc', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if c == "\t":  #136 (line in Coconut source)
            return incTab(loc)  #136 (line in Coconut source)
        if c == "\r":  #137 (line in Coconut source)
            return loc  #137 (line in Coconut source)
        if _coconut.isinstance(loc, Sloc):  #138 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Sloc)(loc))[0]  #138 (line in Coconut source)
            row = _coconut.data_fields_tuple(_coconut.fields_of(Sloc)(loc))[1]  #138 (line in Coconut source)
            column = _coconut.data_fields_tuple(_coconut.fields_of(Sloc)(loc))[2]  #138 (line in Coconut source)
            return Sloc(name, row, column + 1)  #138 (line in Coconut source)
        return loc  #139 (line in Coconut source)


# Tokens:


#: The brackets that are open, and how to close them.
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('2 loc, c', {"loc": 'SrcLocation', "c": 'str', "return": 'SrcLocation'})  #133 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """The place after a character that isn't the end of a line."""  #133 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("loc" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                if _coconut_match_args[1] == "\t":  #136 (line in Coconut source)
                    _coconut_match_set_name_loc = _coconut_match_args[0]  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #136 (line in Coconut source)

                return _coconut_tail_call_of(incTab)(loc)  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("loc" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                if _coconut_match_args[1] == "\r":  #137 (line in Coconut source)
                    _coconut_match_set_name_loc = _coconut_match_args[0]  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #137 (line in Coconut source)

                return loc  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Sloc if TYPE_CHECKING or _coconut_type(Sloc) is _coconut_type else _coconut_checkable(Sloc)):  #138 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Sloc, 'Sloc', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_1[1]  #138 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_1[2]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #138 (line in Coconut source)
                        _coconut_match_check_0 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Sloc, 'Sloc', 3, ())  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                name = _coconut_match_set_name_name  #138 (line in Coconut source)
                row = _coconut_match_set_name_row  #138 (line in Coconut source)
                column = _coconut_match_set_name_column  #138 (line in Coconut source)

                return _coconut_tail_call_of(Sloc)(name, row, column + 1)  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("loc" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_args[0]  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #139 (line in Coconut source)

                return loc  #139 (line in Coconut source)







        if not _coconut_match_check_0:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #133 (line in Coconut source)




_CLOSING = {"(": ")", "[": "]", "{": "}"}  #146 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("out", '_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]'), ("line", 'str'), ("indents", '_coconut.typing.Sequence[int]'), ("brackets", '_coconut.typing.Sequence[str]'), ("eol", 'SrcSpan'), ("newline", 'bool')])):  #149 (line in Coconut source)
    """
    What was just found, whether this is the start of a file ("bof") or a line
    ("bol"), how far what's around it is indented, the brackets that are open,
    the last end of a line, and whether that was the last token.
    """  #161 (line in Coconut source)


    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('out', 'line', 'indents', 'brackets', 'eol', 'newline')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        out: _coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]  #149 (line in Coconut source)
        line: str  #149 (line in Coconut source)
        indents: _coconut.typing.Sequence[int]  #149 (line in Coconut source)
        brackets: _coconut.typing.Sequence[str]  #149 (line in Coconut source)
        eol: SrcSpan  #149 (line in Coconut source)
        newline: bool  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (out, line, indents, brackets, eol, newline,) = _coconut.data_field_getters(6)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('out', 'line', 'indents', 'brackets', 'eol', 'newline'))  #149 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def _step(lexer: Lexer, places: _Places, state: _State, found: re.Match[str]) -> _State:  #164 (line in Coconut source)
    return _coconut_tail_call_of(_stepped)(lexer, state, ("bad" if (__coconut_none_coalesce_0__ := found.lastgroup) is None else __coconut_none_coalesce_0__), found[0], places.at(found.start()), (_coconut_implicit_lambda(lambda _=None:  #165 (line in Coconut source)
        mkSrcSpan(places.at(found.start()), decColumn(1, places.at(found.end()))))))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #164 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _stepped(lexer: Lexer, state: _State, kind: str, text: str, loc: SrcLocation, span: _coconut.typing.Callable[[], SrcSpan]) -> _State:  #170 (line in Coconut source)

        if kind == "space":  #179 (line in Coconut source)
            return state._replace(out=())  #179 (line in Coconut source)
        if kind == "comment":  #180 (line in Coconut source)
            return state._replace(  #180 (line in Coconut source)
                out=(CommentToken(span(), text),), newline=False)  #181 (line in Coconut source)
        if kind == "join":  #183 (line in Coconut source)
            return state._replace(  #183 (line in Coconut source)
                out=(LineJoinToken(spanStartPoint(span())),), newline=False)  #184 (line in Coconut source)
        if kind == "eol":  #186 (line in Coconut source)
            return state._replace(  #186 (line in Coconut source)
                out=(), line=state.line or "bol", eol=spanStartPoint(span()))  #187 (line in Coconut source)
        _coconut_where_before_0, _coconut_where_indents_0 = _indented(state, loc)  #196 (line in Coconut source)
        _coconut_where_token_0 = _token(lexer, state.brackets, kind, text, loc, span)  #197 (line in Coconut source)


        return state._replace(  #189 (line in Coconut source)
            out=(*_coconut_where_before_0, _coconut_where_token_0),  #190 (line in Coconut source)
            line="",  #191 (line in Coconut source)
            indents=_coconut_where_indents_0,  #192 (line in Coconut source)
            brackets=_bracketed(state.brackets, text),  #193 (line in Coconut source)
            newline=False)  #194 (line in Coconut source)

else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 lexer, state, kind, text, loc, span', {"lexer": 'Lexer', "state": '_State', "kind": 'str', "text": 'str', "loc": 'SrcLocation', "span": '_coconut.typing.Callable[[], SrcSpan]', "return": '_State'})  #170 (line in Coconut source)
    def _stepped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_1:  #179 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("state" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                if _coconut_match_args[2] == "space":  #179 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                state = _coconut_match_set_name_state  #179 (line in Coconut source)

                return _coconut_tail_call_of(state._replace)(out=())  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("state" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                if _coconut_match_args[2] == "comment":  #180 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #180 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[3]  #180 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #180 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_2  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                state = _coconut_match_set_name_state  #180 (line in Coconut source)
                text = _coconut_match_set_name_text  #180 (line in Coconut source)
                span = _coconut_match_set_name_span  #180 (line in Coconut source)

                return _coconut_tail_call_of(state._replace)(  #180 (line in Coconut source)
                    out=(CommentToken(span(), text),), newline=False)  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                if _coconut_match_args[2] == "join":  #183 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #183 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #183 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_3  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                state = _coconut_match_set_name_state  #183 (line in Coconut source)
                span = _coconut_match_set_name_span  #183 (line in Coconut source)

                return _coconut_tail_call_of(state._replace)(  #183 (line in Coconut source)
                    out=(LineJoinToken(spanStartPoint(span())),), newline=False)  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                if _coconut_match_args[2] == "eol":  #186 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #186 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #186 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_4  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                state = _coconut_match_set_name_state  #186 (line in Coconut source)
                span = _coconut_match_set_name_span  #186 (line in Coconut source)

                return _coconut_tail_call_of(state._replace)(  #186 (line in Coconut source)
                    out=(), line=state.line or "bol", eol=spanStartPoint(span()))  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("lexer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("loc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lexer")  #189 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #189 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #189 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("text")  #189 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("loc")  #189 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #189 (line in Coconut source)
                _coconut_match_set_name_lexer = _coconut_match_temp_5  #189 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_6  #189 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_7  #189 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_8  #189 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_temp_9  #189 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_10  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                lexer = _coconut_match_set_name_lexer  #189 (line in Coconut source)
                state = _coconut_match_set_name_state  #189 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #189 (line in Coconut source)
                text = _coconut_match_set_name_text  #189 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #189 (line in Coconut source)
                span = _coconut_match_set_name_span  #189 (line in Coconut source)

                _coconut_where_before_0, _coconut_where_indents_0 = _indented(state, loc)  #196 (line in Coconut source)
                _coconut_where_token_0 = _token(lexer, state.brackets, kind, text, loc, span)  #197 (line in Coconut source)


                return _coconut_tail_call_of(state._replace)(  #189 (line in Coconut source)
                    out=(*_coconut_where_before_0, _coconut_where_token_0),  #190 (line in Coconut source)
                    line="",  #191 (line in Coconut source)
                    indents=_coconut_where_indents_0,  #192 (line in Coconut source)
                    brackets=_bracketed(state.brackets, text),  #193 (line in Coconut source)
                    newline=False)  #194 (line in Coconut source)


        if _coconut_match_check_1 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stepped', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _indented(state: _State, loc: SrcLocation) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])], _coconut.typing.Sequence[int]]):  #200 (line in Coconut source)
        """What the start of a line means, and how far things are indented then."""  #200 (line in Coconut source)

        if not state.line or state.brackets:  #203 (line in Coconut source)
            return ((), state.indents)  #203 (line in Coconut source)
        _coconut_case_state_0 = _coconut_sentinel  #204 (line in Coconut source)
        return _indent(  #204 (line in Coconut source)
            _coconut_case_state_0.indents,  #205 (line in Coconut source)
            T.cast(Sloc, loc).sloc_column,  #206 (line in Coconut source)
            loc,  #207 (line in Coconut source)
            [NewlineToken(_coconut_case_state_0.eol),] if _coconut_case_state_0.line == "bol" else [])  #208 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 state, loc', {"state": '_State', "loc": 'SrcLocation', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])], _coconut.typing.Sequence[int]])'})  #200 (line in Coconut source)
    def _indented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """What the start of a line means, and how far things are indented then."""  #200 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_2:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)
                state = _coconut_match_set_name_state  #203 (line in Coconut source)
                if not state.line or state.brackets:  #203 (line in Coconut source)

                    return ((), state.indents)  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_2 = False  #203 (line in Coconut source)

        if not _coconut_match_check_2:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("loc" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #204 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("loc")  #204 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_11  #204 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_temp_12  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_2 = True  #204 (line in Coconut source)
            if _coconut_match_check_2:  #204 (line in Coconut source)
                state = _coconut_match_set_name_state  #204 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #204 (line in Coconut source)

                return _coconut_tail_call_of(_indent)(  #204 (line in Coconut source)
                    state.indents,  #205 (line in Coconut source)
                    T.cast(Sloc, loc).sloc_column,  #206 (line in Coconut source)
                    loc,  #207 (line in Coconut source)
                    [NewlineToken(state.eol),] if state.line == "bol" else [])  #208 (line in Coconut source)



        if _coconut_match_check_2 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indented', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    def _indent(indents: _coconut.typing.Sequence[int], column: int, loc: SrcLocation, newline: _coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])], _coconut.typing.Sequence[int]]):  #212 (line in Coconut source)

        if column == indents[0]:  #219 (line in Coconut source)
            return newline, indents  #219 (line in Coconut source)
        if column > indents[0]:  #220 (line in Coconut source)
            return ([IndentToken(mkSrcSpan(loc, loc)),], [column, *indents])  #221 (line in Coconut source)
        _coconut_where_outer_0 = [n for n in indents if n <= column]  #224 (line in Coconut source)
        _coconut_where_dedents_0 = [DedentToken(SpanEmpty()),] * (len(indents) - len(_coconut_where_outer_0))  #225 (line in Coconut source)
        _coconut_where_wrong_0 = [] if _coconut_where_outer_0[0] == column else [_problem(loc, "indentation error"),]  #226 (line in Coconut source)


        return [*newline, *_coconut_where_dedents_0, *_coconut_where_wrong_0], _coconut_where_outer_0  #223 (line in Coconut source)

else:  #212 (line in Coconut source)
    @_coconut_match_params('0 indents, column, loc, newline', {"indents": '_coconut.typing.Sequence[int]', "column": 'int', "loc": 'SrcLocation', "newline": '_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])], _coconut.typing.Sequence[int]])'})  #212 (line in Coconut source)
    def _indent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("indents" not in _coconut_match_kwargs) and ("column" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("newline" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_set_name_indents = _coconut_match_args[0]  #219 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_match_args[1]  #219 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("newline")  #219 (line in Coconut source)
                _coconut_match_set_name_newline = _coconut_match_temp_13  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                indents = _coconut_match_set_name_indents  #219 (line in Coconut source)
                column = _coconut_match_set_name_column  #219 (line in Coconut source)
                newline = _coconut_match_set_name_newline  #219 (line in Coconut source)
                if column == indents[0]:  #219 (line in Coconut source)

                    return newline, indents  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_3 = False  #219 (line in Coconut source)

        if not _coconut_match_check_3:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("indents" not in _coconut_match_kwargs) and ("column" not in _coconut_match_kwargs) and ("loc" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_indents = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_match_args[1]  #220 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_args[2]  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_3 = True  #220 (line in Coconut source)
            if _coconut_match_check_3:  #220 (line in Coconut source)
                indents = _coconut_match_set_name_indents  #220 (line in Coconut source)
                column = _coconut_match_set_name_column  #220 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #220 (line in Coconut source)
                if column > indents[0]:  #220 (line in Coconut source)

                    return ([IndentToken(mkSrcSpan(loc, loc)),], [column, *indents])  #221 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_3 = False  #220 (line in Coconut source)

        if not _coconut_match_check_3:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("indents" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("loc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("newline" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("indents")  #223 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #223 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("loc")  #223 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("newline")  #223 (line in Coconut source)
                _coconut_match_set_name_indents = _coconut_match_temp_14  #223 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_match_temp_15  #223 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_temp_16  #223 (line in Coconut source)
                _coconut_match_set_name_newline = _coconut_match_temp_17  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)
                indents = _coconut_match_set_name_indents  #223 (line in Coconut source)
                column = _coconut_match_set_name_column  #223 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #223 (line in Coconut source)
                newline = _coconut_match_set_name_newline  #223 (line in Coconut source)

                _coconut_where_outer_0 = [n for n in indents if n <= column]  #224 (line in Coconut source)
                _coconut_where_dedents_0 = [DedentToken(SpanEmpty()),] * (len(indents) - len(_coconut_where_outer_0))  #225 (line in Coconut source)
                _coconut_where_wrong_0 = [] if _coconut_where_outer_0[0] == column else [_problem(loc, "indentation error"),]  #226 (line in Coconut source)


                return [*newline, *_coconut_where_dedents_0, *_coconut_where_wrong_0], _coconut_where_outer_0  #223 (line in Coconut source)


        if _coconut_match_check_3 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indent', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




@_coconut_tco  #229 (line in Coconut source)
def _problem(loc: SrcLocation, message: str) -> ParseError:  #229 (line in Coconut source)
    return _coconut_tail_call_of(StrError)(  #229 (line in Coconut source)
        f"{prettyText(loc)} {message}")  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem)  #229 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    def _bracketed(brackets: _coconut.typing.Sequence[str], text: str) -> _coconut.typing.Sequence[str]:  #234 (line in Coconut source)
        """The brackets that are open after a token."""  #234 (line in Coconut source)

        if text in _CLOSING:  #237 (line in Coconut source)
            return (text, *brackets)  #237 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((brackets,)))  #238 (line in Coconut source)
        _coconut_case_item_0 = brackets  #238 (line in Coconut source)
        _coconut_case_item_1 = text  #238 (line in Coconut source)
        if _coconut.bool():  #238 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #238 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #238 (line in Coconut source)
            assert (_coconut_case_item_1 == ")" or _coconut_case_item_1 == "]" or _coconut_case_item_1 == "}")  #238 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #238 (line in Coconut source)
            return rest  #238 (line in Coconut source)
        return brackets  #239 (line in Coconut source)


else:  #234 (line in Coconut source)
    @_coconut_match_params('0 brackets, text', {"brackets": '_coconut.typing.Sequence[str]', "text": 'str', "return": '_coconut.typing.Sequence[str]'})  #234 (line in Coconut source)
    def _bracketed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
        """The brackets that are open after a token."""  #234 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_4:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("brackets" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("brackets")  #237 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #237 (line in Coconut source)
                _coconut_match_set_name_brackets = _coconut_match_temp_18  #237 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_19  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_4 = True  #237 (line in Coconut source)
            if _coconut_match_check_4:  #237 (line in Coconut source)
                brackets = _coconut_match_set_name_brackets  #237 (line in Coconut source)
                text = _coconut_match_set_name_text  #237 (line in Coconut source)
                if text in _CLOSING:  #237 (line in Coconut source)

                    return (text, *brackets)  #237 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut_match_check_4 = False  #237 (line in Coconut source)

        if not _coconut_match_check_4:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 2:  #238 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #238 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) >= 1):  #238 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.list(_coconut_match_temp_20)[1:]  #238 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_22  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_4 = True  #238 (line in Coconut source)
            if _coconut_match_check_4:  #238 (line in Coconut source)
                _coconut_match_check_4 = False  #238 (line in Coconut source)
                if not _coconut_match_check_4:  #238 (line in Coconut source)
                    if _coconut_match_temp_21 == ")":  #238 (line in Coconut source)
                        _coconut_match_check_4 = True  #238 (line in Coconut source)

                if not _coconut_match_check_4:  #238 (line in Coconut source)
                    if _coconut_match_temp_21 == "]":  #238 (line in Coconut source)
                        _coconut_match_check_4 = True  #238 (line in Coconut source)

                if not _coconut_match_check_4:  #238 (line in Coconut source)
                    if _coconut_match_temp_21 == "}":  #238 (line in Coconut source)
                        _coconut_match_check_4 = True  #238 (line in Coconut source)

            if _coconut_match_check_4:  #238 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #238 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_] + rest, ")" | "]" | "}")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)

                return rest  #238 (line in Coconut source)

        if not _coconut_match_check_4:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("brackets" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_brackets = _coconut_match_args[0]  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_4 = True  #239 (line in Coconut source)
            if _coconut_match_check_4:  #239 (line in Coconut source)
                brackets = _coconut_match_set_name_brackets  #239 (line in Coconut source)

                return brackets  #239 (line in Coconut source)



        if _coconut_match_check_4 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bracketed', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _token(lexer: Lexer, brackets: _coconut.typing.Sequence[str], kind: str, text: str, loc: SrcLocation, span: _coconut.typing.Callable[[], SrcSpan]) -> _coconut.typing.Union[Token, ParseError]:  #242 (line in Coconut source)

        if kind == "bad":  #251 (line in Coconut source)
            c = text  #251 (line in Coconut source)
            return UnexpectedChar(c, loc)  #251 (line in Coconut source)
        _coconut_case_item_2 = text  #252 (line in Coconut source)
        if kind == "symbol" and _coconut.bool():  #255 (line in Coconut source)
            assert (_coconut_case_item_2 == ")" or _coconut_case_item_2 == "]" or _coconut_case_item_2 == "}")  #256 (line in Coconut source)
            _coconut_case_text_0 = _coconut_case_item_2  #259 (line in Coconut source)
            if not brackets or _CLOSING[brackets[0]] != _coconut_case_text_0:  #259 (line in Coconut source)
                return _problem(loc, "Lexical error ! unmatched closing paren")  #260 (line in Coconut source)
        if kind == "symbol":  #261 (line in Coconut source)
            return lexer.symbols[text](span())  #261 (line in Coconut source)
        if kind == "word":  #262 (line in Coconut source)
            if text in lexer.keywords:  #262 (line in Coconut source)
                return (lexer.keywords[text](span()))  #263 (line in Coconut source)
        if kind == "word":  #265 (line in Coconut source)
            return IdentifierToken(span(), text)  #265 (line in Coconut source)
        return lexer.makers[kind](span(), text)  #266 (line in Coconut source)


else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('0 lexer, brackets, kind, text, loc, span', {"lexer": 'Lexer', "brackets": '_coconut.typing.Sequence[str]', "kind": 'str', "text": 'str', "loc": 'SrcLocation', "span": '_coconut.typing.Callable[[], SrcSpan]', "return": '_coconut.typing.Union[Token, ParseError]'})  #242 (line in Coconut source)
    def _token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_5:  #251 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("c" not in _coconut_match_kwargs) and ("loc" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                if _coconut_match_args[2] == "bad":  #251 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[3]  #251 (line in Coconut source)
                    _coconut_match_set_name_loc = _coconut_match_args[4]  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_5 = True  #251 (line in Coconut source)
            if _coconut_match_check_5:  #251 (line in Coconut source)
                c = _coconut_match_set_name_c  #251 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #251 (line in Coconut source)

                return _coconut_tail_call_of(UnexpectedChar)(c, loc)  #251 (line in Coconut source)

        if not _coconut_match_check_5:  #252 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("brackets" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs) and ("loc" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                if _coconut_match_args[2] == "symbol":  #252 (line in Coconut source)
                    _coconut_match_set_name_brackets = _coconut_match_args[1]  #252 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[3]  #252 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[3]  #252 (line in Coconut source)
                    _coconut_match_set_name_loc = _coconut_match_args[4]  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_5 = True  #252 (line in Coconut source)
            if _coconut_match_check_5:  #252 (line in Coconut source)
                _coconut_match_check_5 = False  #252 (line in Coconut source)
                if not _coconut_match_check_5:  #252 (line in Coconut source)
                    if _coconut_match_temp_23 == ")":  #252 (line in Coconut source)
                        _coconut_match_check_5 = True  #252 (line in Coconut source)

                if not _coconut_match_check_5:  #252 (line in Coconut source)
                    if _coconut_match_temp_23 == "]":  #252 (line in Coconut source)
                        _coconut_match_check_5 = True  #252 (line in Coconut source)

                if not _coconut_match_check_5:  #252 (line in Coconut source)
                    if _coconut_match_temp_23 == "}":  #252 (line in Coconut source)
                        _coconut_match_check_5 = True  #252 (line in Coconut source)

            if _coconut_match_check_5:  #252 (line in Coconut source)
                brackets = _coconut_match_set_name_brackets  #252 (line in Coconut source)
                text = _coconut_match_set_name_text  #252 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #252 (line in Coconut source)
                if not brackets or _CLOSING[brackets[0]] != text:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_problem)(loc, "Lexical error ! unmatched closing paren")  #260 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_5 = False  #252 (line in Coconut source)

        if not _coconut_match_check_5:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("lexer" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                if _coconut_match_args[2] == "symbol":  #261 (line in Coconut source)
                    _coconut_match_set_name_lexer = _coconut_match_args[0]  #261 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[3]  #261 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #261 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_24  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_5 = True  #261 (line in Coconut source)
            if _coconut_match_check_5:  #261 (line in Coconut source)
                lexer = _coconut_match_set_name_lexer  #261 (line in Coconut source)
                text = _coconut_match_set_name_text  #261 (line in Coconut source)
                span = _coconut_match_set_name_span  #261 (line in Coconut source)

                return _coconut_tail_call_of(lexer.symbols[text])(span())  #261 (line in Coconut source)

        if not _coconut_match_check_5:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("lexer" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                if _coconut_match_args[2] == "word":  #262 (line in Coconut source)
                    _coconut_match_set_name_lexer = _coconut_match_args[0]  #262 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[3]  #262 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #262 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_25  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_5 = True  #262 (line in Coconut source)
            if _coconut_match_check_5:  #262 (line in Coconut source)
                lexer = _coconut_match_set_name_lexer  #262 (line in Coconut source)
                text = _coconut_match_set_name_text  #262 (line in Coconut source)
                span = _coconut_match_set_name_span  #262 (line in Coconut source)
                if text in lexer.keywords:  #262 (line in Coconut source)

                    return _coconut_tail_call_of(lexer.keywords[text])(span())  #263 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_5 = False  #262 (line in Coconut source)

        if not _coconut_match_check_5:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                if _coconut_match_args[2] == "word":  #265 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[3]  #265 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #265 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_26  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_5 = True  #265 (line in Coconut source)
            if _coconut_match_check_5:  #265 (line in Coconut source)
                text = _coconut_match_set_name_text  #265 (line in Coconut source)
                span = _coconut_match_set_name_span  #265 (line in Coconut source)

                return _coconut_tail_call_of(IdentifierToken)(span(), text)  #265 (line in Coconut source)

        if not _coconut_match_check_5:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("lexer" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("span" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_set_name_lexer = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[2]  #266 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[3]  #266 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("span")  #266 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_27  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_5 = True  #266 (line in Coconut source)
            if _coconut_match_check_5:  #266 (line in Coconut source)
                lexer = _coconut_match_set_name_lexer  #266 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #266 (line in Coconut source)
                text = _coconut_match_set_name_text  #266 (line in Coconut source)
                span = _coconut_match_set_name_span  #266 (line in Coconut source)

                return _coconut_tail_call_of(lexer.makers[kind])(span(), text)  #266 (line in Coconut source)



        if _coconut_match_check_5 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def _ending(state: _State, end: SrcLocation) -> _coconut.typing.Sequence[Token]:  #269 (line in Coconut source)
    """What the end of a file adds, since every line and block ends there."""  #270 (line in Coconut source)
    _coconut_where_bol_0 = state.line == "bol"  #276 (line in Coconut source)


    return [  #271 (line in Coconut source)
        *([NewlineToken(state.eol),] if _coconut_where_bol_0 else []), *([] if  #272 (line in Coconut source)
        _coconut_where_bol_0 or state.newline else [NewlineToken(mkSrcSpan(end, end)),]),  #273 (line in Coconut source)
        *([DedentToken(SpanEmpty()),] * (len(state.indents) - 1))]  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #269 (line in Coconut source)


def lexemes(lexer: Lexer, source: str, srcName: str) -> T.List[_coconut.Union[Token, ParseError]]:  #279 (line in Coconut source)
    """
    All of a source's tokens, with the comments and the places where lines are
    joined, until something is wrong, which is last.
    """  #283 (line in Coconut source)
    _coconut_where_starts_0 = [0, *(m.end() for m in re.finditer("\n", source))]  #285 (line in Coconut source)
    _coconut_where_places_0 = _Places(srcName, source, _coconut_where_starts_0)  #286 (line in Coconut source)
    _coconut_where_states_0 = list(scan(  #287 (line in Coconut source)
        _coconut_partial(_step, lexer, _coconut_where_places_0),  #288 (line in Coconut source)
        lexer.pattern.finditer(source),  #289 (line in Coconut source)
        _State((), "bof", (1,), (), SpanEmpty(), True)))  #290 (line in Coconut source)
    _coconut_where_found_0 = [  #292 (line in Coconut source)
        *flatten(map(((lambda _coconut_obj: _coconut_obj.out) if TYPE_CHECKING else _coconut.operator.attrgetter("out")), _coconut_where_states_0)),  #293 (line in Coconut source)
        *_ending(_coconut_where_states_0[-1], _coconut_where_places_0.at(len(source)))]  #294 (line in Coconut source)
    _coconut_where_wrong_1 = next((i for i, t in enumerate(_coconut_where_found_0) if (isinstance)(t, ParseError)), None)  #296 (line in Coconut source)


    return _coconut_where_found_0 if _coconut_where_wrong_1 is None else _coconut_where_found_0[:_coconut_where_wrong_1 + 1]  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexemes)  #279 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def lexed(lexer: Lexer, source: str, srcName: str) -> Either[ParseError, _coconut.typing.Sequence[Token]]:  #299 (line in Coconut source)
    """All of a source's tokens, or what's wrong with one."""  #300 (line in Coconut source)
    _coconut_where_found_1 = lexemes(lexer, source, srcName)  #306 (line in Coconut source)


    if _coconut_where_found_1 and (isinstance)(_coconut_where_found_1[-1], ParseError):  #303 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_found_1[-1])  #302 (line in Coconut source)
    return _coconut_tail_call_of(Right)(T.cast(T.Any, _coconut_where_found_1))  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexed)  #299 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def firstLexeme(  #309 (line in Coconut source)
    lexer: Lexer,  #310 (line in Coconut source)
    source: str,  #311 (line in Coconut source)
    srcName: str  #312 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[Token, str])]:  #313 (line in Coconut source)
    """The first token, and the source after it."""  #314 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lexer, source, srcName, lexemes(lexer, source, srcName))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstLexeme)  #309 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def _first_of(lexer: Lexer, source: str, srcName: str, found: _coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]) -> Either[ParseError, (_coconut.typing.Tuple[Token, str])]:  #318 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, IndentToken, 'IndentToken', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #325 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #325 (line in Coconut source)
            return Right((EOFToken(SpanEmpty()), ""))  #325 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #326 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ParseError, _coconut.typing.cast(ParseError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #326 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) >= 1 and _coconut.bool():  #326 (line in Coconut source)
            _coconut_case_item_3 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_0)  #326 (line in Coconut source)
            problem = _coconut_case_item_3  #326 (line in Coconut source)
            return Left(problem)  #326 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #327 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) >= 1 and _coconut.bool():  #327 (line in Coconut source)
            _coconut_case_token_0 = _coconut_sentinel  #327 (line in Coconut source)
            _coconut_case_item_4 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, IndentToken)  #327 (line in Coconut source)
            return Right((_coconut_case_token_0, source.lstrip()))  #327 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #328 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) >= 1:  #328 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #328 (line in Coconut source)
            _coconut_where_end_0 = next(  #329 (line in Coconut source)
                (m.end()  #330 (line in Coconut source)
                for m in lexer.pattern.finditer(source)  #331 (line in Coconut source)
                if m.lastgroup not in ("space", "eol")))  #332 (line in Coconut source)


            #: The words that Python 2 and 3 share.
            return Right((_coconut_case_token_1, source[_coconut_where_end_0:]))  #328 (line in Coconut source)

        raise _coconut.NotImplementedError  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('4 lexer, source, srcName, found', {"lexer": 'Lexer', "source": 'str', "srcName": 'str', "found": '_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]', "return": 'Either[ParseError, (_coconut.typing.Tuple[Token, str])]'})  #318 (line in Coconut source)
    def _first_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        if not _coconut_match_check_6:  #325 (line in Coconut source)
            if not TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #325 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #325 (line in Coconut source)
                if _coconut_match_args_len == 4:  #325 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[3]  #325 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 0):  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_6 = True  #325 (line in Coconut source)
                if _coconut_match_check_6:  #325 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #325 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #325 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((EOFToken(SpanEmpty()), ""))  #325 (line in Coconut source)

        if not _coconut_match_check_6:  #326 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #326 (line in Coconut source)
                if _coconut_match_args_len == 4:  #326 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3]  #326 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) >= 1) and ((isinstance)(_coconut_match_temp_29[0], ParseError)):  #326 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_29[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_6 = True  #326 (line in Coconut source)
                if _coconut_match_check_6:  #326 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #326 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #326 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, [problem `isinstance` ParseError] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(problem)  #326 (line in Coconut source)

        if not _coconut_match_check_6:  #327 (line in Coconut source)
            if not TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #327 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #327 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("source" not in _coconut_match_kwargs):  #327 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_args[1]  #327 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[3]  #327 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) >= 1):  #327 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_30[0]  #327 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #327 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, IndentToken if TYPE_CHECKING or _coconut_type(IndentToken) is _coconut_type else _coconut_checkable(IndentToken)):  #327 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, IndentToken, 'IndentToken', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #327 (line in Coconut source)
                                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                    _coconut_match_check_6 = True  #327 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #327 (line in Coconut source)
                                _coconut_match_check_6 = None  #327 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_31, IndentToken, 'IndentToken', 1, ())  #327 (line in Coconut source)
                if _coconut_match_check_6:  #327 (line in Coconut source)
                    source = _coconut_match_set_name_source  #327 (line in Coconut source)
                    token = _coconut_match_set_name_token  #327 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #327 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, source, _, [IndentToken(_) as token] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((token, source.lstrip()))  #327 (line in Coconut source)

        if not _coconut_match_check_6:  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #328 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("lexer" not in _coconut_match_kwargs) and ("source" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                    _coconut_match_set_name_lexer = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_args[1]  #328 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[3]  #328 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) >= 1):  #328 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_33[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_6 = True  #328 (line in Coconut source)
                if _coconut_match_check_6:  #328 (line in Coconut source)
                    lexer = _coconut_match_set_name_lexer  #328 (line in Coconut source)
                    source = _coconut_match_set_name_source  #328 (line in Coconut source)
                    token = _coconut_match_set_name_token  #328 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(lexer, source, _, [token] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    _coconut_where_end_0 = next(  #329 (line in Coconut source)
                        (m.end()  #330 (line in Coconut source)
                        for m in lexer.pattern.finditer(source)  #331 (line in Coconut source)
                        if m.lastgroup not in ("space", "eol")))  #332 (line in Coconut source)



                    return _coconut_tail_call_of(Right)((token, source[_coconut_where_end_0:]))  #328 (line in Coconut source)


        if not _coconut_match_check_6:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #318 (line in Coconut source)




commonKeywords: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]] = {  #337 (line in Coconut source)
    "and": AndToken, "as": AsToken, "assert": AssertToken, "break": BreakToken,  #338 (line in Coconut source)
    "class": ClassToken, "continue": ContinueToken, "def": DefToken, "del": DeleteToken,  #339 (line in Coconut source)
    "elif": ElifToken, "else": ElseToken, "except": ExceptToken, "finally": FinallyToken,  #340 (line in Coconut source)
    "for": ForToken, "from": FromToken, "global": GlobalToken, "if": IfToken,  #341 (line in Coconut source)
    "import": ImportToken, "in": InToken, "is": IsToken, "lambda": LambdaToken,  #342 (line in Coconut source)
    "not": NotToken, "or": OrToken, "pass": PassToken, "raise": RaiseToken,  #343 (line in Coconut source)
    "return": ReturnToken, "try": TryToken, "while": WhileToken, "with": WithToken,  #344 (line in Coconut source)
    "yield": YieldToken}  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)

#: The symbols that they share.
commonSymbols: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Token]] = {  #349 (line in Coconut source)
    "(": LeftRoundBracketToken, ")": RightRoundBracketToken, "[": LeftSquareBracketToken,  #350 (line in Coconut source)
    "]": RightSquareBracketToken, "{": LeftBraceToken, "}": RightBraceToken,  #351 (line in Coconut source)
    "->": RightArrowToken, ".": DotToken, "...": EllipsisToken, "~": TildeToken,  #352 (line in Coconut source)
    "+": PlusToken, "-": MinusToken, "**": ExponentToken, "*": MultToken, "/": DivToken,  #353 (line in Coconut source)
    "//": FloorDivToken, "%": ModuloToken, "<<": ShiftLeftToken, ">>": ShiftRightToken,  #354 (line in Coconut source)
    "<": LessThanToken, "<=": LessThanEqualsToken, ">": GreaterThanToken,  #355 (line in Coconut source)
    ">=": GreaterThanEqualsToken,  #356 (line in Coconut source)
    "==": EqualityToken,  #357 (line in Coconut source)
    "!=": NotEqualsToken,  #358 (line in Coconut source)
    "^": XorToken,  #359 (line in Coconut source)
    "|": BinaryOrToken,  #360 (line in Coconut source)
    "&&": AndToken,  #361 (line in Coconut source)
    "&": BinaryAndToken,  #362 (line in Coconut source)
    "||": OrToken,  #363 (line in Coconut source)
    ":": ColonToken,  #364 (line in Coconut source)
    "=": AssignToken,  #365 (line in Coconut source)
    "+=": PlusAssignToken,  #366 (line in Coconut source)
    "-=": MinusAssignToken,  #367 (line in Coconut source)
    "*=": MultAssignToken,  #368 (line in Coconut source)
    "/=": DivAssignToken, "%=": ModAssignToken, "**=": PowAssignToken,  #369 (line in Coconut source)
    "&=": BinAndAssignToken, "|=": BinOrAssignToken, "^=": BinXorAssignToken,  #370 (line in Coconut source)
    "<<=": LeftShiftAssignToken,  #371 (line in Coconut source)
    ">>=": RightShiftAssignToken,  #372 (line in Coconut source)
    "//=": FloorDivAssignToken,  #373 (line in Coconut source)
    ",": CommaToken, "@": AtToken, ";": SemiColonToken}  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "commonKeywords",  #379 (line in Coconut source)
    "commonSymbols",  #380 (line in Coconut source)
    "firstLexeme",  #381 (line in Coconut source)
    "lexed",  #382 (line in Coconut source)
    "lexemes",  #383 (line in Coconut source)
    "Lexer",  #384 (line in Coconut source)
    "makeLexer",  #385 (line in Coconut source)
    "readFloat",  #386 (line in Coconut source)
    "readInteger",  #387 (line in Coconut source)
    "readOctNoO",  #388 (line in Coconut source)
    "stringPattern"]  #389 (line in Coconut source)
