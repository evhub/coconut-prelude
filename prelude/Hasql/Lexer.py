#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dde6230

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Lexer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Lexer: the tokens of SQL, as far as Hasql.Interpolate and Hasql.TH have
to tell them apart.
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import error  #9 (line in Coconut source)


class Token(_coconut.NamedTuple("Token", [("kind", 'str'), ("text", 'str'), ("spaced", 'bool')])):  #12 (line in Coconut source)
    """
    A piece of SQL: its kind ("word", "string", "name", which is in quotes,
    "place", such as $1, "number", "param" or "splice", for #{…} and ^{…}, or
    "symbol"), its text, and whether there's any space before it.
    """  #17 (line in Coconut source)


    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('kind', 'text', 'spaced')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        kind: str  #12 (line in Coconut source)
        text: str  #12 (line in Coconut source)
        spaced: bool  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, text, spaced,) = _coconut.data_field_getters(3)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)
    def __new__(cls, kind: str, text: str, spaced: bool=False):  #12 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (kind, text, spaced))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #12 (line in Coconut source)
        _field_defaults = {"spaced": __new__.__defaults__[0]}  #12 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'text', 'spaced'))  #12 (line in Coconut source)

_TOKEN = _re.compile(  #20 (line in Coconut source)
    r"""
    (?P<space>\s+|--[^\n]*)
    | (?P<comment>/\*)
    | (?P<string>[eE]'(?:[^'\\]|\\.|'')*'|'(?:[^']|'')*'
        |\$(?P<tag>(?:[^\W\d]\w*)?)\$.*?\$(?P=tag)\$)
    | (?P<name>"(?:[^"]|"")*")
    | \#\{(?P<param>[^}]*)\}
    | \^\{(?P<splice>[^}]*)\}
    | (?P<place>\$\d+)
    | (?P<word>[^\W\d][\w$]*)
    | (?P<number>\d[\w.]*)
    | (?P<symbol>::|.)
    """,  #33 (line in Coconut source)
    _re.VERBOSE | _re.DOTALL)  #34 (line in Coconut source)

_COMMENT = _re.compile(r"/\*|\*/")  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _comment_end(sql: str, at: int, depth: int) -> int:  #40 (line in Coconut source)
    """Where a comment ends, which can have others in it."""  #41 (line in Coconut source)
    while True:  #40 (line in Coconut source)
        if depth == 0:  #42 (line in Coconut source)
            return at  #43 (line in Coconut source)
        found = _COMMENT.search(sql, at)  #44 (line in Coconut source)
        if found is None:  #45 (line in Coconut source)
            return _coconut_tail_call_of(error)("a comment that doesn't end")  #46 (line in Coconut source)
        try:  #47 (line in Coconut source)
            _coconut_tre_check_0 = _comment_end is _coconut_recursive_func_0  #47 (line in Coconut source)
        except _coconut.NameError:  #47 (line in Coconut source)
            _coconut_tre_check_0 = False  #47 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #47 (line in Coconut source)
            (sql, at, depth,) = (sql, found.end(), depth + (1 if found[0] == "/*" else -1),)  #47 (line in Coconut source)
            continue  #47 (line in Coconut source)
        else:  #47 (line in Coconut source)
            return _coconut_tail_call_of(_comment_end)(sql, found.end(), depth + (1 if found[0] == "/*" else -1))  #47 (line in Coconut source)
        return None  #40 (line in Coconut source)


_coconut_recursive_func_0 = _comment_end  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end)  #40 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _tokens(  #50 (line in Coconut source)
    sql: str,  #51 (line in Coconut source)
    at: int,  #52 (line in Coconut source)
    spaced: bool,  #53 (line in Coconut source)
    found: T.List[Token]) -> (  #54 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Token], bool]):  #55 (line in Coconut source)
    while True:  #50 (line in Coconut source)
        if at == len(sql):  #56 (line in Coconut source)
            return (found, spaced)  #57 (line in Coconut source)
        match_ = T.cast(T.Any, _TOKEN.match(sql, at))  #58 (line in Coconut source)
        kind: str = next(  #59 (line in Coconut source)
            (name  #60 (line in Coconut source)
            for name, text in match_.groupdict().items()  #61 (line in Coconut source)
            if text is not None and name != "tag"))  #62 (line in Coconut source)
        if kind == "comment":  #64 (line in Coconut source)
            try:  #65 (line in Coconut source)
                _coconut_tre_check_0 = _tokens is _coconut_recursive_func_1  #65 (line in Coconut source)
            except _coconut.NameError:  #65 (line in Coconut source)
                _coconut_tre_check_0 = False  #65 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #65 (line in Coconut source)
                (sql, at, spaced, found,) = (sql, _comment_end(sql, match_.end(), 1), spaced, found,)  #65 (line in Coconut source)
                continue  #65 (line in Coconut source)
            else:  #65 (line in Coconut source)
                return _coconut_tail_call_of(_tokens)(sql, _comment_end(sql, match_.end(), 1), spaced, found)  #65 (line in Coconut source)

        if kind == "space":  #66 (line in Coconut source)
            # (a comment of one line isn't a space, but the end of the line is)
            is_space = not match_[0].startswith("--")  #68 (line in Coconut source)
            try:  #69 (line in Coconut source)
                _coconut_tre_check_0 = _tokens is _coconut_recursive_func_1  #69 (line in Coconut source)
            except _coconut.NameError:  #69 (line in Coconut source)
                _coconut_tre_check_0 = False  #69 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #69 (line in Coconut source)
                (sql, at, spaced, found,) = (sql, match_.end(), spaced or is_space, found,)  #69 (line in Coconut source)
                continue  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                return _coconut_tail_call_of(_tokens)(sql, match_.end(), spaced or is_space, found)  #69 (line in Coconut source)

        if kind == "symbol" and match_[0] in "'\"":  #70 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"{match_[0]} without an end: {sql[at:at + 30]!r}")  #71 (line in Coconut source)
        found.append(Token(kind, match_[kind], spaced))  # NOQA (a list of its own)  #72 (line in Coconut source)
        try:  #73 (line in Coconut source)
            _coconut_tre_check_0 = _tokens is _coconut_recursive_func_1  #73 (line in Coconut source)
        except _coconut.NameError:  #73 (line in Coconut source)
            _coconut_tre_check_0 = False  #73 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #73 (line in Coconut source)
            (sql, at, spaced, found,) = (sql, match_.end(), False, found,)  #73 (line in Coconut source)
            continue  #73 (line in Coconut source)
        else:  #73 (line in Coconut source)
            return _coconut_tail_call_of(_tokens)(sql, match_.end(), False, found)  #73 (line in Coconut source)
        return None  #50 (line in Coconut source)


_coconut_recursive_func_1 = _tokens  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #50 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def tokens(sql: str) -> (_coconut.typing.Tuple[T.List[Token], bool]):  #76 (line in Coconut source)
    """The tokens of some SQL, and whether there's space after the last one."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(sql, 0, False, [])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #76 (line in Coconut source)


def rendered(parts: _coconut.typing.Iterable[Token]) -> str:  #81 (line in Coconut source)
    """Tokens as SQL again, with no more than one space between two of them."""  #82 (line in Coconut source)
    return "".join([(" " if part.spaced else "") + part.text for part in parts])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered)  #81 (line in Coconut source)


__all__ = ["Token", "tokens", "rendered"]  #86 (line in Coconut source)
