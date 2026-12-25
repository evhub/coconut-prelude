#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12f48b7d

# Compiled with Coconut version 3.4.0-post_dev57
# This file was compiled from ../../../../prelude-source/System/FilePath/Glob/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath.Glob (the Glob package): patterns for the names of files, and
the files that match them.

    unIO(glob("src/**/*.coco"))              # every .coco file anywhere in src
    unIO(globDir1("report-<1-12>.csv", d))   # report-1.csv, ..., report-12.csv, in d
    match("*.[ch]", "main.c")                # True

A pattern is made of these, and of characters that stand for themselves:

    ?         any character, except for a path separator
    *         any number of them
    [a-z_]    one of these characters ([^a-z] or [!a-z], any but these)
    [[:digit:]]  a class of characters, from POSIX
    <m-n>     an integer from m to n, either of which can be left out
    **/       any number of directories

What isn't literal never matches a . at the beginning of a file's or a
directory's name, unless matchDotsImplicitly is set, and never matches a path
separator. A str can be given for a pattern anywhere, and is then compiled
with compDefault.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev57', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_match_iterators, _coconut_pattern_call_args, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import re as _re  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)
from os import curdir as _curdir  #26 (line in Coconut source)
from os import getcwd as _getcwd  #26 (line in Coconut source)
from os import listdir as _listdir  #26 (line in Coconut source)
from os import pardir as _pardir  #26 (line in Coconut source)
from os import sep as _sep  #26 (line in Coconut source)
from os.path import isdir as _isdir  #33 (line in Coconut source)
from os.path import islink as _islink  #33 (line in Coconut source)
from os.path import join as _join  #33 (line in Coconut source)

from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.show import ShowS  #37 (line in Coconut source)
from prelude.base.show import show  #37 (line in Coconut source)
from prelude.base.show import showParen  #37 (line in Coconut source)
from prelude.base.types import Either  #38 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)
from prelude.base.types import either  #38 (line in Coconut source)
from prelude.base.types import error  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)
from prelude.Data.List import groupBy  #39 (line in Coconut source)
from prelude.Data.List import nub  #39 (line in Coconut source)
from prelude.Data.List import span  #39 (line in Coconut source)
from prelude.System.FilePath import isDrive  #40 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #40 (line in Coconut source)
from prelude.System.FilePath import splitDrive  #40 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #40 (line in Coconut source)
from prelude.System.FilePath import takeDrive  #40 (line in Coconut source)
from prelude.util import readable_function  #47 (line in Coconut source)


# Patterns:


#: -- what a [] matches: a character, or a range of them (Haskell's Either Char (Char, Char))
if TYPE_CHECKING:  #54 (line in Coconut source)
    CharOrRange = _coconut.TypeAliasType("CharOrRange", '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str])]')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    CharOrRange = _coconut_type_alias('CharOrRange', '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str])]', _coconut.globals())  #54 (line in Coconut source)



class _coconut_union_Token(_coconut.union_base):  #57 (line in Coconut source)
    """A part of a pattern."""  #58 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Literal], _coconut.typing.Type[PathSeparator], _coconut.typing.Type[NonPathSeparator], _coconut.typing.Type[CharRange], _coconut.typing.Type[OpenRange], _coconut.typing.Type[AnyNonPathSeparator], _coconut.typing.Type[AnyDirectory], _coconut.typing.Type[Unmatchable]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('Literal', 'PathSeparator', 'NonPathSeparator', 'CharRange', 'OpenRange', 'AnyNonPathSeparator', 'AnyDirectory', 'Unmatchable')  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Token = _coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #57 (line in Coconut source)
class Literal(_coconut_union_Token, _coconut.NamedTuple("Literal", [("text", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('text',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        text: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #59 (line in Coconut source)
class PathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("PathSeparator", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class NonPathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("NonPathSeparator", ()), _coconut.union_variant):  # ?  #61 (line in Coconut source)
    __slots__ = ()  # ?  #61 (line in Coconut source)
    _coconut_is_data = True  # ?  #61 (line in Coconut source)
    __match_args__ = ()  # ?  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ?  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ?  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ?  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ?  #61 (line in Coconut source)
    def __eq__(self, other):  # ?  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ?  #61 (line in Coconut source)
    def __hash__(self):  # ?  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ?  #61 (line in Coconut source)
    if not TYPE_CHECKING:  # ?  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ?  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ?  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ?  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ?  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ?  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ?  #61 (line in Coconut source)

class CharRange(_coconut_union_Token, _coconut.NamedTuple("CharRange", [("included", 'bool'), ("ranges", '_coconut.typing.Sequence[CharOrRange]')]), _coconut.union_variant):  # []  #62 (line in Coconut source)
    __slots__ = ()  # []  #62 (line in Coconut source)
    _coconut_is_data = True  # []  #62 (line in Coconut source)
    __match_args__ = ('included', 'ranges')  # []  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # []  #62 (line in Coconut source)
    def __eq__(self, other):  # []  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # []  #62 (line in Coconut source)
    def __hash__(self):  # []  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # []  #62 (line in Coconut source)
    if not TYPE_CHECKING:  # []  #62 (line in Coconut source)
        included: bool  # []  #62 (line in Coconut source)
        ranges: _coconut.typing.Sequence[CharOrRange]  # []  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # []  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # []  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # []  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # []  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # []  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (included, ranges,) = _coconut.data_field_getters(2)  # []  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # []  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('included', 'ranges'))  # []  #62 (line in Coconut source)
class OpenRange(_coconut_union_Token, _coconut.NamedTuple("OpenRange", [("low", '_coconut.typing.Optional[str]'), ("high", '_coconut.typing.Optional[str]')]), _coconut.union_variant):  # <>  #63 (line in Coconut source)
    __slots__ = ()  # <>  #63 (line in Coconut source)
    _coconut_is_data = True  # <>  #63 (line in Coconut source)
    __match_args__ = ('low', 'high')  # <>  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # <>  #63 (line in Coconut source)
    def __eq__(self, other):  # <>  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # <>  #63 (line in Coconut source)
    def __hash__(self):  # <>  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # <>  #63 (line in Coconut source)
    if not TYPE_CHECKING:  # <>  #63 (line in Coconut source)
        low: _coconut.typing.Optional[str]  # <>  #63 (line in Coconut source)
        high: _coconut.typing.Optional[str]  # <>  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # <>  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # <>  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # <>  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # <>  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # <>  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  # <>  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # <>  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  # <>  #63 (line in Coconut source)
class AnyNonPathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("AnyNonPathSeparator", ()), _coconut.union_variant):  # *  #64 (line in Coconut source)
    __slots__ = ()  # *  #64 (line in Coconut source)
    _coconut_is_data = True  # *  #64 (line in Coconut source)
    __match_args__ = ()  # *  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # *  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # *  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # *  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # *  #64 (line in Coconut source)
    def __eq__(self, other):  # *  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # *  #64 (line in Coconut source)
    def __hash__(self):  # *  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # *  #64 (line in Coconut source)
    if not TYPE_CHECKING:  # *  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # *  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # *  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # *  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # *  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # *  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # *  #64 (line in Coconut source)

class AnyDirectory(_coconut_union_Token, _coconut.collections.namedtuple("AnyDirectory", ()), _coconut.union_variant):  # **/  #65 (line in Coconut source)
    __slots__ = ()  # **/  #65 (line in Coconut source)
    _coconut_is_data = True  # **/  #65 (line in Coconut source)
    __match_args__ = ()  # **/  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # **/  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # **/  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # **/  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # **/  #65 (line in Coconut source)
    def __eq__(self, other):  # **/  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # **/  #65 (line in Coconut source)
    def __hash__(self):  # **/  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # **/  #65 (line in Coconut source)
    if not TYPE_CHECKING:  # **/  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # **/  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # **/  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # **/  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # **/  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # **/  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # **/  #65 (line in Coconut source)

class Unmatchable(_coconut_union_Token, _coconut.collections.namedtuple("Unmatchable", ()), _coconut.union_variant):  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    __slots__ = ()  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    _coconut_is_data = True  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    __match_args__ = ()  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __eq__(self, other):  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __hash__(self):  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    if not TYPE_CHECKING:  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)



if TYPE_CHECKING:  #57 (line in Coconut source)
    Token = Literal | PathSeparator | NonPathSeparator | CharRange | OpenRange | AnyNonPathSeparator | AnyDirectory | Unmatchable  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (Literal, PathSeparator, NonPathSeparator, CharRange, OpenRange, AnyNonPathSeparator, AnyDirectory, Unmatchable)  #57 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #57 (line in Coconut source)
    Token = _coconut_union_Token  #57 (line in Coconut source)

class Pattern(_coconut.NamedTuple("Pattern", [("unPattern", '_coconut.typing.Sequence[Token]')])):  #69 (line in Coconut source)
    """
    data Pattern
    -- made with compile, or from other patterns with (<>)
    """  #73 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('unPattern',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        unPattern: _coconut.typing.Sequence[Token]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPattern,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    @_coconut_tco  #75 (line in Coconut source)
    def __mappend__(self, other: Pattern) -> Pattern:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_optimize)(  #75 (line in Coconut source)
            [*self.unPattern, *other.unPattern])  #76 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    def __mempty__() -> Pattern:  #80 (line in Coconut source)
        return Pattern(())  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #82 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, lambda rest: f"compile {show(decompile(self))}{rest}")  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPattern',))  #83 (line in Coconut source)

class CompOptions(_coconut.NamedTuple("CompOptions", [("characterClasses", 'bool'), ("characterRanges", 'bool'), ("numberRanges", 'bool'), ("wildcards", 'bool'), ("recursiveWildcards", 'bool'), ("pathSepInRanges", 'bool'), ("errorRecovery", 'bool')])):  #86 (line in Coconut source)
    """
    data CompOptions = CompOptions
        { characterClasses   :: Bool  -- [[:...:]]
        , characterRanges    :: Bool  -- [...]
        , numberRanges       :: Bool  -- <...>
        , wildcards          :: Bool  -- * and ?
        , recursiveWildcards :: Bool  -- **/
        , pathSepInRanges    :: Bool  -- a / in a [] is allowed, though it never matches
        , errorRecovery      :: Bool  -- what can't be compiled is taken literally
        }
    """  #105 (line in Coconut source)


    #: compDefault :: CompOptions
    #: -- everything there is
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('characterClasses', 'characterRanges', 'numberRanges', 'wildcards', 'recursiveWildcards', 'pathSepInRanges', 'errorRecovery')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        characterClasses: bool  #86 (line in Coconut source)
        characterRanges: bool  #86 (line in Coconut source)
        numberRanges: bool  #86 (line in Coconut source)
        wildcards: bool  #86 (line in Coconut source)
        recursiveWildcards: bool  #86 (line in Coconut source)
        pathSepInRanges: bool  #86 (line in Coconut source)
        errorRecovery: bool  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (characterClasses, characterRanges, numberRanges, wildcards, recursiveWildcards, pathSepInRanges, errorRecovery,) = _coconut.data_field_getters(7)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    def __new__(cls,  #86 (line in Coconut source)
        characterClasses: bool=True,  #87 (line in Coconut source)
        characterRanges: bool=True,  #88 (line in Coconut source)
        numberRanges: bool=True,  #89 (line in Coconut source)
        wildcards: bool=True,  #90 (line in Coconut source)
        recursiveWildcards: bool=True,  #91 (line in Coconut source)
        pathSepInRanges: bool=True,  #92 (line in Coconut source)
        errorRecovery: bool=True):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (characterClasses, characterRanges, numberRanges, wildcards, recursiveWildcards, pathSepInRanges, errorRecovery))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #86 (line in Coconut source)
        _field_defaults = {"characterClasses": __new__.__defaults__[0], "characterRanges": __new__.__defaults__[1], "numberRanges": __new__.__defaults__[2], "wildcards": __new__.__defaults__[3], "recursiveWildcards": __new__.__defaults__[4], "pathSepInRanges": __new__.__defaults__[5], "errorRecovery": __new__.__defaults__[6]}  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('characterClasses', 'characterRanges', 'numberRanges', 'wildcards', 'recursiveWildcards', 'pathSepInRanges', 'errorRecovery'))  #86 (line in Coconut source)

compDefault = CompOptions()  #110 (line in Coconut source)

#: compPosix :: CompOptions
#: -- what POSIX describes
compPosix = CompOptions(  #114 (line in Coconut source)
    numberRanges=False, recursiveWildcards=False, pathSepInRanges=False)  #115 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def tryCompileWith(opts: CompOptions, pattern: str) -> Either[str, Pattern]:  #119 (line in Coconut source)
    """
    tryCompileWith :: CompOptions -> String -> Either String Pattern
    -- it only fails without errorRecovery
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_optimize, _tokenize(opts, pattern, ()))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryCompileWith)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def compileWith(opts: CompOptions, pattern: str) -> Pattern:  #127 (line in Coconut source)
    """
    compileWith :: CompOptions -> String -> Pattern
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, tryCompileWith(opts, pattern))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileWith)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def compile(pattern: str) -> Pattern:  #134 (line in Coconut source)
    """
    compile :: String -> Pattern
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(compileWith)(compDefault, pattern)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #134 (line in Coconut source)


readable_function(compile, 1)  #141 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _compiled(pattern: _coconut.typing.Union[Pattern, str]) -> Pattern:  #144 (line in Coconut source)
        """A pattern, or a str to make one from."""  #144 (line in Coconut source)

        if _coconut.isinstance(pattern, str):  #147 (line in Coconut source)
            _coconut_case_pattern_0 = pattern  #147 (line in Coconut source)
            return compile(_coconut_case_pattern_0)  #147 (line in Coconut source)
        return pattern  #148 (line in Coconut source)


else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('0 pattern', {"pattern": '_coconut.typing.Union[Pattern, str]', "return": 'Pattern'})  #144 (line in Coconut source)
    def _compiled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """A pattern, or a str to make one from."""  #144 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, str):  #147 (line in Coconut source)
                    _coconut_match_temp_1 = (_coconut_match_temp_0,) if str is _coconut.str else _coconut_match_fields(_coconut_match_temp_0, str, 'str', 1)  #147 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_1[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #147 (line in Coconut source)

                return _coconut_tail_call_of(compile)(pattern)  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #148 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_2  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #148 (line in Coconut source)

                return pattern  #148 (line in Coconut source)



        if _coconut_match_check_0 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compiled', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




def decompile(pattern: Pattern) -> str:  #151 (line in Coconut source)
    """
    decompile :: Pattern -> String
    -- a str that makes the same pattern, if it's compiled
    """  #155 (line in Coconut source)
    return "".join(map(_show_token, pattern.unPattern))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompile)  #151 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _show_token(token: Token) -> str:  #159 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #159 (line in Coconut source)
            if _coconut.isinstance(token, Literal) or _coconut.isinstance(token, PathSeparator) or _coconut.isinstance(token, NonPathSeparator) or _coconut.isinstance(token, AnyNonPathSeparator) or _coconut.isinstance(token, AnyDirectory) or _coconut.isinstance(token, OpenRange) or _coconut.isinstance(token, Unmatchable) or _coconut.isinstance(token, CharRange):  #159 (line in Coconut source)
                pass  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(token)  #159 (line in Coconut source)
        if _coconut.isinstance(token, Literal):  #161 (line in Coconut source)
            text = token.text  #161 (line in Coconut source)
            return _re.sub(r"[*?\[<]", r"[\g<0>]", text)  #161 (line in Coconut source)
        if _coconut.isinstance(token, PathSeparator):  #162 (line in Coconut source)
            return _sep  #162 (line in Coconut source)
        if _coconut.isinstance(token, NonPathSeparator):  #163 (line in Coconut source)
            return "?"  #163 (line in Coconut source)
        if _coconut.isinstance(token, AnyNonPathSeparator):  #164 (line in Coconut source)
            return "*"  #164 (line in Coconut source)
        if _coconut.isinstance(token, AnyDirectory):  #165 (line in Coconut source)
            return "**/"  #165 (line in Coconut source)
        if _coconut.isinstance(token, OpenRange):  #166 (line in Coconut source)
            low = token.low  #166 (line in Coconut source)
            high = token.high  #166 (line in Coconut source)
            return f"<{low or ''}-{high or ''}>"  #166 (line in Coconut source)
        if _coconut.isinstance(token, Unmatchable):  #167 (line in Coconut source)
            return "[.]"  #167 (line in Coconut source)
        if _coconut.isinstance(token, CharRange):  #168 (line in Coconut source)
            included = token.included  #168 (line in Coconut source)
            ranges = token.ranges  #168 (line in Coconut source)
            # ^ and ! can't come first, and nor can - after a ^
            special = "".join((c for c in "^!" if c in ranges))  #170 (line in Coconut source)
            shown = "".join(  #171 (line in Coconut source)
                (r if (isinstance)(r, str) else "-".join(r)  #172 (line in Coconut source)
                for r in ranges  #173 (line in Coconut source)
                if r not in ("^", "!")))  #174 (line in Coconut source)
            first, rest = shown[:1], shown[1:]  #176 (line in Coconut source)
            return (  #177 (line in Coconut source)
                f"[^{rest}{special}{first}]" if not included and first == "-"  #178 (line in Coconut source)
                else f"[^{shown}{special}]" if not included  #179 (line in Coconut source)
                else f"[/{special}]" if not shown and special  #180 (line in Coconut source)
                else f"[{first}{special}{rest}]")  #181 (line in Coconut source)


        raise _coconut.NotImplementedError  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #159 (line in Coconut source)
    def _show_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Literal):  #161 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Literal and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Literal, 'Literal', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                text = _coconut_match_set_name_text  #161 (line in Coconut source)

                return _coconut_tail_call_of(_re.sub)(r"[*?\[<]", r"[\g<0>]", text)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PathSeparator):  #162 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is PathSeparator and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, PathSeparator, 'PathSeparator', 0)  #162 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)

                return _sep  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NonPathSeparator):  #163 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is NonPathSeparator and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, NonPathSeparator, 'NonPathSeparator', 0)  #163 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)

                return "?"  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AnyNonPathSeparator):  #164 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #164 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)

                return "*"  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, AnyDirectory):  #165 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is AnyDirectory and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, AnyDirectory, 'AnyDirectory', 0)  #165 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)

                return "**/"  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OpenRange):  #166 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is OpenRange and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, OpenRange, 'OpenRange', 2)  #166 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_14[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_14[1]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                low = _coconut_match_set_name_low  #166 (line in Coconut source)
                high = _coconut_match_set_name_high  #166 (line in Coconut source)

                return f"<{low or ''}-{high or ''}>"  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Unmatchable):  #167 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Unmatchable and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Unmatchable, 'Unmatchable', 0)  #167 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)

                return "[.]"  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CharRange):  #168 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CharRange and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, CharRange, 'CharRange', 2)  #168 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_included = _coconut_match_temp_18[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_ranges = _coconut_match_temp_18[1]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                included = _coconut_match_set_name_included  #168 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #168 (line in Coconut source)

                special = "".join((c for c in "^!" if c in ranges))  #170 (line in Coconut source)
                shown = "".join(  #171 (line in Coconut source)
                    (r if (isinstance)(r, str) else "-".join(r)  #172 (line in Coconut source)
                    for r in ranges  #173 (line in Coconut source)
                    if r not in ("^", "!")))  #174 (line in Coconut source)
                first, rest = shown[:1], shown[1:]  #176 (line in Coconut source)
                return (f"[^{rest}{special}{first}]" if not included and first == "-"  #178 (line in Coconut source)
                    else f"[^{shown}{special}]" if not included  #179 (line in Coconut source)
                    else f"[/{special}]" if not shown and special  #180 (line in Coconut source)
                    else f"[{first}{special}{rest}]")  #181 (line in Coconut source)



        if _coconut_match_check_1 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_token', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




def isLiteral(pattern: Pattern) -> bool:  #185 (line in Coconut source)
    """
    isLiteral :: Pattern -> Bool
    -- is there only one path that it matches?
    """  #189 (line in Coconut source)
    return all(((isinstance)(token, (Literal, PathSeparator)) for token in pattern.unPattern))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLiteral)  #185 (line in Coconut source)


def simplify(pattern: Pattern) -> Pattern:  #193 (line in Coconut source)
    """
    simplify :: Pattern -> Pattern
    -- without a ./ at the beginning, and repeated separators and /./
    """  #197 (line in Coconut source)
    return Pattern(_simplified(_after_dot_slash(pattern.unPattern), ()))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #193 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _after_dot_slash(tokens: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #201 (line in Coconut source)

        _coconut_case_item_0 = tokens  #203 (line in Coconut source)
        if _coconut.bool():  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #203 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #203 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Literal)  #203 (line in Coconut source)
            assert _coconut_case_item_1.text == "."  #203 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, PathSeparator)  #203 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[2:]  #203 (line in Coconut source)
            return _after_dot_slash(  #203 (line in Coconut source)
                _dropwhile_slash(rest))  #204 (line in Coconut source)
        return tokens  #206 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 tokens', {"tokens": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #201 (line in Coconut source)
    def _after_dot_slash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #201 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #201 (line in Coconut source)
        while True:  #201 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #201 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #201 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
            if not _coconut_match_check_2:  #203 (line in Coconut source)
                if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #203 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.list(_coconut_match_iterators_0.take(_coconut_match_args[0]))  #203 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_19) >= 2:  #203 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #203 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_19[1]  #203 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_20, Literal)) and (_coconut.isinstance(_coconut_match_temp_21, PathSeparator)):  #203 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Literal and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Literal, 'Literal', 1)  #203 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is PathSeparator and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, PathSeparator, 'PathSeparator', 0)  #203 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_temp_19[2:]  #203 (line in Coconut source)
                                if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[0] == ".") and (_coconut_match_temp_23 is not None):  #203 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_24  #203 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                        _coconut_match_check_2 = True  #203 (line in Coconut source)
                if _coconut_match_check_2:  #203 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #203 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #203 (line in Coconut source)
                        _coconut_match_iterators_0.finish()  #203 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #203 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Literal("."), PathSeparator(), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                    try:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = _after_dot_slash is _coconut_recursive_func_0  #203 (line in Coconut source)
                    except _coconut.NameError:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = False  #203 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #203 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #203 (line in Coconut source)
                            _dropwhile_slash(rest))  #204 (line in Coconut source)
                        continue  #203 (line in Coconut source)
                    else:  #203 (line in Coconut source)
                        return _coconut_tail_call_of(_after_dot_slash)(  #203 (line in Coconut source)
                            _dropwhile_slash(rest))  #204 (line in Coconut source)


            if not _coconut_match_check_2:  #206 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tokens" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tokens")  #206 (line in Coconut source)
                    _coconut_match_set_name_tokens = _coconut_match_temp_25  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_2 = True  #206 (line in Coconut source)
                if _coconut_match_check_2:  #206 (line in Coconut source)
                    tokens = _coconut_match_set_name_tokens  #206 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #206 (line in Coconut source)
                        tokens, = _coconut_match_iterators_0.finish(tokens)  #206 (line in Coconut source)

                    return tokens  #206 (line in Coconut source)



            if _coconut_match_check_2 is False:  #201 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after_dot_slash', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)
            return None  #201 (line in Coconut source)

    _coconut_recursive_func_0 = _after_dot_slash  #201 (line in Coconut source)



def _dropwhile_slash(tokens: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #209 (line in Coconut source)
    return list(  #209 (line in Coconut source)
        dropwhile((_coconut_complex_partial(isinstance, {1: PathSeparator}, 2, ())), tokens))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropwhile_slash)  #209 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _simplified(todo: _coconut.typing.Sequence[Token], done: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #214 (line in Coconut source)

        _coconut_case_item_3 = todo  #216 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #216 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 3  #216 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, PathSeparator)  #216 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Literal)  #216 (line in Coconut source)
            assert _coconut_case_item_5.text == "."  #216 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_3[2]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, PathSeparator)  #216 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_3)[3:]  #216 (line in Coconut source)
            return _simplified([PathSeparator(), *_coconut_case_rest_0], done)  #217 (line in Coconut source)
        _coconut_case_item_7 = todo  #218 (line in Coconut source)
        if _coconut.bool():  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #218 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 2  #218 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, PathSeparator)  #218 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, PathSeparator)  #221 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_7)[2:]  #221 (line in Coconut source)
            return _simplified([PathSeparator(), *_coconut_case_rest_1], done)  #221 (line in Coconut source)
        _coconut_case_item_10 = todo  #222 (line in Coconut source)
        if _coconut.bool():  #222 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #222 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) >= 1  #222 (line in Coconut source)
            token = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_10)[1:]  #222 (line in Coconut source)
            return _simplified(_coconut_case_rest_2, (*done, token))  #222 (line in Coconut source)
        return done  #223 (line in Coconut source)


# Compiling: each of these adds what it reads to what's done, and goes on with the rest.


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #214 (line in Coconut source)
    def _simplified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #214 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #214 (line in Coconut source)
        while True:  #214 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            _coconut_match_iterators_1 = _coconut_match_iterators()  #214 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
            if not _coconut_match_check_3:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #216 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_iterators_1.take(_coconut_match_args[0]))  #216 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #216 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) >= 3:  #216 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[0]  #216 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_26[1]  #216 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_26[2]  #216 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_27  #216 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_28, PathSeparator)) and (_coconut.isinstance(_coconut_match_temp_29, Literal)) and (_coconut.isinstance(_coconut_match_temp_30, PathSeparator)):  #216 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is PathSeparator and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, PathSeparator, 'PathSeparator', 0)  #216 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Literal and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Literal, 'Literal', 1)  #216 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is PathSeparator and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, PathSeparator, 'PathSeparator', 0)  #216 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_26[3:]  #216 (line in Coconut source)
                                if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None) and (_coconut_match_temp_32[0] == ".") and (_coconut_match_temp_33 is not None):  #216 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_34  #216 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                                        _coconut_match_check_3 = True  #216 (line in Coconut source)
                if _coconut_match_check_3:  #216 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #216 (line in Coconut source)
                    done = _coconut_match_set_name_done  #216 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #216 (line in Coconut source)
                        _coconut_match_iterators_1.finish()  #216 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #216 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([PathSeparator(), Literal("."), PathSeparator(), *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                    try:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #217 (line in Coconut source)
                    except _coconut.NameError:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = False  #217 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #217 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #217 (line in Coconut source)
                        continue  #217 (line in Coconut source)
                    else:  #217 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #217 (line in Coconut source)


            if not _coconut_match_check_3:  #218 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #218 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.list(_coconut_match_iterators_1.take(_coconut_match_args[0]))  #218 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #218 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_35) >= 2:  #218 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_35[0]  #218 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_35[1]  #218 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_36  #218 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_37, PathSeparator)) and (_coconut.isinstance(_coconut_match_temp_38, PathSeparator)):  #218 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is PathSeparator and _coconut.len(_coconut_match_temp_37) == 0 else _coconut_match_data_fields(_coconut_match_temp_37, PathSeparator, 'PathSeparator', 0)  #218 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is PathSeparator and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, PathSeparator, 'PathSeparator', 0)  #218 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_35[2:]  #218 (line in Coconut source)
                                if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #218 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_41  #218 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                                        _coconut_match_check_3 = True  #218 (line in Coconut source)
                if _coconut_match_check_3:  #218 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #218 (line in Coconut source)
                    done = _coconut_match_set_name_done  #218 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #218 (line in Coconut source)
                        _coconut_match_iterators_1.finish()  #218 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #218 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([PathSeparator(), PathSeparator(), *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)

                    try:  #221 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #221 (line in Coconut source)
                    except _coconut.NameError:  #221 (line in Coconut source)
                        _coconut_tre_check_0 = False  #221 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #221 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #218 (line in Coconut source)
                        continue  #218 (line in Coconut source)
                    else:  #221 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #221 (line in Coconut source)


            if not _coconut_match_check_3:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #222 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.list(_coconut_match_iterators_1.take(_coconut_match_args[0]))  #222 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #222 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_42) >= 1:  #222 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_42[0]  #222 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_43  #222 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_42[1:]  #222 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_44  #222 (line in Coconut source)
                            if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                _coconut_match_check_3 = True  #222 (line in Coconut source)
                if _coconut_match_check_3:  #222 (line in Coconut source)
                    token = _coconut_match_set_name_token  #222 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #222 (line in Coconut source)
                    done = _coconut_match_set_name_done  #222 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #222 (line in Coconut source)
                        _coconut_match_iterators_1.finish()  #222 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #222 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([token, *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)

                    try:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #222 (line in Coconut source)
                    except _coconut.NameError:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = False  #222 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #222 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(rest, (*done, token))  #222 (line in Coconut source)
                        continue  #222 (line in Coconut source)
                    else:  #222 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)(rest, (*done, token))  #222 (line in Coconut source)


            if not _coconut_match_check_3:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #223 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_45  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_3 = True  #223 (line in Coconut source)
                if _coconut_match_check_3:  #223 (line in Coconut source)
                    done = _coconut_match_set_name_done  #223 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #223 (line in Coconut source)
                        _coconut_match_iterators_1.finish()  #223 (line in Coconut source)

                    return done  #223 (line in Coconut source)






            if _coconut_match_check_3 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _simplified', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            return None  #214 (line in Coconut source)

    _coconut_recursive_func_1 = _simplified  #214 (line in Coconut source)



def _plain(c: str) -> Token:  #229 (line in Coconut source)
    return PathSeparator() if isPathSeparator(c) else Literal(c)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #229 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _tokenize(opts: CompOptions, s: str, done: _coconut.typing.Sequence[Token]) -> Either[str, _coconut.typing.Sequence[Token]]:  #232 (line in Coconut source)

        if s == "":  #234 (line in Coconut source)
            return Right(done)  #234 (line in Coconut source)
        _coconut_case_item_11 = s  #235 (line in Coconut source)
        if _coconut.bool():  #235 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #235 (line in Coconut source)
            if opts.wildcards:  #235 (line in Coconut source)
                return _tokenize(  #235 (line in Coconut source)
                    opts, _coconut_case_rest_3, (*done, NonPathSeparator()))  #236 (line in Coconut source)
        _coconut_case_item_12 = s  #238 (line in Coconut source)
        if _coconut.bool():  #239 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_sentinel  #238 (line in Coconut source)
            if (opts.wildcards and opts.recursiveWildcards and _coconut_case_rest_4 and isPathSeparator(_coconut_case_rest_4[0])):  #239 (line in Coconut source)
                return _tokenize(opts, _coconut_case_rest_4[1:], (*done, AnyDirectory()))  #240 (line in Coconut source)
        _coconut_case_item_13 = s  #241 (line in Coconut source)
        if _coconut.bool():  #241 (line in Coconut source)
            _coconut_case_rest_5 = _coconut_sentinel  #241 (line in Coconut source)
            if opts.wildcards:  #241 (line in Coconut source)
                return _tokenize(  #241 (line in Coconut source)
                    opts, _coconut_case_rest_5, (*done, AnyNonPathSeparator()))  #242 (line in Coconut source)
        _coconut_case_item_14 = s  #244 (line in Coconut source)
        if _coconut.bool():  #244 (line in Coconut source)
            _coconut_case_rest_6 = _coconut_sentinel  #244 (line in Coconut source)
            if opts.characterRanges:  #244 (line in Coconut source)
                return _tokenize_range(opts, "[", _coconut_case_rest_6, _char_range(opts, _coconut_case_rest_6), done)  #245 (line in Coconut source)
        _coconut_case_item_15 = s  #246 (line in Coconut source)
        if _coconut.bool():  #246 (line in Coconut source)
            _coconut_case_rest_7 = _coconut_sentinel  #246 (line in Coconut source)
            if opts.numberRanges:  #246 (line in Coconut source)
                return _tokenize_range(opts, "<", _coconut_case_rest_7, _open_range(_coconut_case_rest_7), done)  #247 (line in Coconut source)
        return _tokenize(opts, s[1:], (*done, _plain(s[0])))  #248 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #232 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #232 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #232 (line in Coconut source)
        while True:  #232 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
            if not _coconut_match_check_4:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #234 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #234 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_46  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_4 = True  #234 (line in Coconut source)
                if _coconut_match_check_4:  #234 (line in Coconut source)
                    done = _coconut_match_set_name_done  #234 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(done)  #234 (line in Coconut source)

            if not _coconut_match_check_4:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("?")):  #235 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #235 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #235 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[1][1:]  #235 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_47  #235 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_48  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_4 = True  #235 (line in Coconut source)
                if _coconut_match_check_4:  #235 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #235 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #235 (line in Coconut source)
                    done = _coconut_match_set_name_done  #235 (line in Coconut source)
                    if opts.wildcards:  #235 (line in Coconut source)

                        try:  #235 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #235 (line in Coconut source)
                        except _coconut.NameError:  #235 (line in Coconut source)
                            _coconut_tre_check_0 = False  #235 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #235 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(  #235 (line in Coconut source)
                                opts, rest, (*done, NonPathSeparator()))  #236 (line in Coconut source)
                            continue  #235 (line in Coconut source)
                        else:  #235 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(  #235 (line in Coconut source)
                                opts, rest, (*done, NonPathSeparator()))  #236 (line in Coconut source)

                    else:  #235 (line in Coconut source)
                        _coconut_match_check_4 = False  #235 (line in Coconut source)

            if not _coconut_match_check_4:  #238 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("**")):  #238 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #238 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #238 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[1][2:]  #238 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_49  #238 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_50  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_4 = True  #238 (line in Coconut source)
                if _coconut_match_check_4:  #238 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #238 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
                    done = _coconut_match_set_name_done  #238 (line in Coconut source)
                    if (opts.wildcards and opts.recursiveWildcards and rest and isPathSeparator(rest[0])):  #239 (line in Coconut source)

                        try:  #240 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #240 (line in Coconut source)
                        except _coconut.NameError:  #240 (line in Coconut source)
                            _coconut_tre_check_0 = False  #240 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #240 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, rest[1:], (*done, AnyDirectory()))  #238 (line in Coconut source)
                            continue  #238 (line in Coconut source)
                        else:  #240 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(opts, rest[1:], (*done, AnyDirectory()))  #240 (line in Coconut source)

                    else:  #239 (line in Coconut source)
                        _coconut_match_check_4 = False  #238 (line in Coconut source)

            if not _coconut_match_check_4:  #241 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("*")):  #241 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #241 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #241 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[1][1:]  #241 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_51  #241 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_52  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_4 = True  #241 (line in Coconut source)
                if _coconut_match_check_4:  #241 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #241 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #241 (line in Coconut source)
                    done = _coconut_match_set_name_done  #241 (line in Coconut source)
                    if opts.wildcards:  #241 (line in Coconut source)

                        try:  #241 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #241 (line in Coconut source)
                        except _coconut.NameError:  #241 (line in Coconut source)
                            _coconut_tre_check_0 = False  #241 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #241 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(  #241 (line in Coconut source)
                                opts, rest, (*done, AnyNonPathSeparator()))  #242 (line in Coconut source)
                            continue  #241 (line in Coconut source)
                        else:  #241 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(  #241 (line in Coconut source)
                                opts, rest, (*done, AnyNonPathSeparator()))  #242 (line in Coconut source)

                    else:  #241 (line in Coconut source)
                        _coconut_match_check_4 = False  #241 (line in Coconut source)

            if not _coconut_match_check_4:  #244 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("[")):  #244 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #244 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #244 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[1][1:]  #244 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_53  #244 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_54  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_4 = True  #244 (line in Coconut source)
                if _coconut_match_check_4:  #244 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #244 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #244 (line in Coconut source)
                    done = _coconut_match_set_name_done  #244 (line in Coconut source)
                    if opts.characterRanges:  #244 (line in Coconut source)

                        return _coconut_tail_call_of(_tokenize_range)(opts, "[", rest, _char_range(opts, rest), done)  #245 (line in Coconut source)
                    else:  #244 (line in Coconut source)
                        _coconut_match_check_4 = False  #244 (line in Coconut source)

            if not _coconut_match_check_4:  #246 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("<")):  #246 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #246 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #246 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[1][1:]  #246 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_55  #246 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_56  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_4 = True  #246 (line in Coconut source)
                if _coconut_match_check_4:  #246 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #246 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #246 (line in Coconut source)
                    done = _coconut_match_set_name_done  #246 (line in Coconut source)
                    if opts.numberRanges:  #246 (line in Coconut source)

                        return _coconut_tail_call_of(_tokenize_range)(opts, "<", rest, _open_range(rest), done)  #247 (line in Coconut source)
                    else:  #246 (line in Coconut source)
                        _coconut_match_check_4 = False  #246 (line in Coconut source)

            if not _coconut_match_check_4:  #248 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #248 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #248 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #248 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_57  #248 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_58  #248 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_59  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_4 = True  #248 (line in Coconut source)
                if _coconut_match_check_4:  #248 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #248 (line in Coconut source)
                    s = _coconut_match_set_name_s  #248 (line in Coconut source)
                    done = _coconut_match_set_name_done  #248 (line in Coconut source)

                    try:  #248 (line in Coconut source)
                        _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #248 (line in Coconut source)
                    except _coconut.NameError:  #248 (line in Coconut source)
                        _coconut_tre_check_0 = False  #248 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #248 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, s[1:], (*done, _plain(s[0])))  #248 (line in Coconut source)
                        continue  #248 (line in Coconut source)
                    else:  #248 (line in Coconut source)
                        return _coconut_tail_call_of(_tokenize)(opts, s[1:], (*done, _plain(s[0])))  #248 (line in Coconut source)




            if _coconut_match_check_4 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _tokenize', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            return None  #232 (line in Coconut source)

    _coconut_recursive_func_2 = _tokenize  #232 (line in Coconut source)



if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _tokenize_range(opts: CompOptions, start: str, after: str, found: Either[str, (_coconut.typing.Tuple[Token, str])], done: _coconut.typing.Sequence[Token]) -> Either[str, _coconut.typing.Sequence[Token]]:  #251 (line in Coconut source)
        """What comes after a [ or <, given what it turned out to be, with the rest of the pattern."""  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #251 (line in Coconut source)
                _coconut.match_unhandled(found)  #251 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(found)[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #251 (line in Coconut source)
                    pass  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(found)  #251 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #260 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Right)(found)[0]  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #260 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #260 (line in Coconut source)
            token = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            rest = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            return _tokenize(opts, rest, (*done, token))  #260 (line in Coconut source)
        if opts.errorRecovery:  #261 (line in Coconut source)
            return _tokenize(opts, after, (*done, Literal(start)))  #262 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #263 (line in Coconut source)
            err = _coconut_sentinel  #263 (line in Coconut source)
            return Left(err)  #263 (line in Coconut source)


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('4 opts, start, after, found, done', {"opts": 'CompOptions', "start": 'str', "after": 'str', "found": 'Either[str, (_coconut.typing.Tuple[Token, str])]', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #251 (line in Coconut source)
    def _tokenize_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """What comes after a [ or <, given what it turned out to be, with the rest of the pattern."""  #251 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_5:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3]  #260 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Right):  #260 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_61  #260 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #260 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #260 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 2):  #260 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_63[0]  #260 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_63[1]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_5 = True  #260 (line in Coconut source)
            if _coconut_match_check_5:  #260 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #260 (line in Coconut source)
                token = _coconut_match_set_name_token  #260 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #260 (line in Coconut source)
                done = _coconut_match_set_name_done  #260 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #260 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, _, _, Right((token, rest)), done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)

                return _coconut_tail_call_of(_tokenize)(opts, rest, (*done, token))  #260 (line in Coconut source)

        if not _coconut_match_check_5:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ("start" not in _coconut_match_kwargs) and ("after" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #261 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_args[2]  #261 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #261 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_5 = True  #261 (line in Coconut source)
            if _coconut_match_check_5:  #261 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #261 (line in Coconut source)
                start = _coconut_match_set_name_start  #261 (line in Coconut source)
                after = _coconut_match_set_name_after  #261 (line in Coconut source)
                done = _coconut_match_set_name_done  #261 (line in Coconut source)
                if opts.errorRecovery:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(_tokenize)(opts, after, (*done, Literal(start)))  #262 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    _coconut_match_check_5 = False  #261 (line in Coconut source)

        if not _coconut_match_check_5:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 5:  #263 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Left):  #263 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Left, 'Left', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_66[0]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_5 = True  #263 (line in Coconut source)
            if _coconut_match_check_5:  #263 (line in Coconut source)
                err = _coconut_match_set_name_err  #263 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #263 (line in Coconut source)



        if _coconut_match_check_5 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize_range', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




@_coconut_tco  #266 (line in Coconut source)
def _open_range(s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #266 (line in Coconut source)
    inside, closed, rest = s.partition(">")  #267 (line in Coconut source)
    if not closed:  #268 (line in Coconut source)
        return _coconut_tail_call_of(Left)("compile :: unclosed <> in pattern")  #269 (line in Coconut source)
    bounds = _re.fullmatch("([0-9]*)-([0-9]*)", inside)  #270 (line in Coconut source)
    if bounds is None:  #271 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"compile :: bad <>, expected numbers around a -, got {inside}")  #272 (line in Coconut source)
    low, high = (n.lstrip("0") or "0" if n else None for n in bounds.groups())  #273 (line in Coconut source)
    return _coconut_tail_call_of(Right)((OpenRange(low, high), rest))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_range)  #266 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    _Ranges = _coconut.TypeAliasType("_Ranges", '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])')  # type: _coconut.typing.TypeAlias  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    _Ranges = _coconut_type_alias('_Ranges', '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])', _coconut.globals())  #277 (line in Coconut source)



if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _char_range(opts: CompOptions, s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #280 (line in Coconut source)

        _coconut_case_item_17 = s  #282 (line in Coconut source)
        if _coconut.bool():  #282 (line in Coconut source)
            _coconut_case_rest_8 = _coconut_sentinel  #282 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_8))  #282 (line in Coconut source)
        _coconut_case_item_18 = s  #283 (line in Coconut source)
        if _coconut.bool():  #283 (line in Coconut source)
            _coconut_case_rest_9 = _coconut_sentinel  #283 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_9))  #283 (line in Coconut source)
        if s[:1] in ("^", "!") and s[1:2] != "-":  #284 (line in Coconut source)
            return (fmap)(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #285 (line in Coconut source)
        return (fmap)(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #286 (line in Coconut source)


else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, (_coconut.typing.Tuple[Token, str])]'})  #280 (line in Coconut source)
    def _char_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #280 (line in Coconut source)
        if not _coconut_match_check_6:  #282 (line in Coconut source)
            if _coconut_match_args_len == 2:  #282 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("^-]")):  #282 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][3:]  #282 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_6 = True  #282 (line in Coconut source)
            if _coconut_match_check_6:  #282 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #282 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #282 (line in Coconut source)

        if not _coconut_match_check_6:  #283 (line in Coconut source)
            if _coconut_match_args_len == 2:  #283 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("!-]")):  #283 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1][3:]  #283 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_68  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_6 = True  #283 (line in Coconut source)
            if _coconut_match_check_6:  #283 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #283 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #283 (line in Coconut source)

        if not _coconut_match_check_6:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #284 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #284 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_69  #284 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_70  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_6 = True  #284 (line in Coconut source)
            if _coconut_match_check_6:  #284 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #284 (line in Coconut source)
                s = _coconut_match_set_name_s  #284 (line in Coconut source)
                if s[:1] in ("^", "!") and s[1:2] != "-":  #284 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #285 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut_match_check_6 = False  #284 (line in Coconut source)

        if not _coconut_match_check_6:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #286 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #286 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_71  #286 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_72  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_6 = True  #286 (line in Coconut source)
            if _coconut_match_check_6:  #286 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #286 (line in Coconut source)
                s = _coconut_match_set_name_s  #286 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #286 (line in Coconut source)



        if _coconut_match_check_6 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _char_range', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




def _ranged(included: bool, found: _Ranges) -> (_coconut.typing.Tuple[Token, str]):  #289 (line in Coconut source)
    return (CharRange(included, found[0]), found[1])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ranged)  #289 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def _first_in_range(opts: CompOptions, s: str) -> Either[str, _Ranges]:  #294 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #294 (line in Coconut source)

        if s[:1] in ("]", "-"):  #297 (line in Coconut source)
            return _in_range_from(opts, s[0], s[1:], ())  #297 (line in Coconut source)
        return _in_range(opts, s, ())  #298 (line in Coconut source)


else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, _Ranges]'})  #294 (line in Coconut source)
    def _first_in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #294 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #294 (line in Coconut source)
        if not _coconut_match_check_7:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #297 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #297 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_73  #297 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_74  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_7 = True  #297 (line in Coconut source)
            if _coconut_match_check_7:  #297 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #297 (line in Coconut source)
                s = _coconut_match_set_name_s  #297 (line in Coconut source)
                if s[:1] in ("]", "-"):  #297 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], ())  #297 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_7 = False  #297 (line in Coconut source)

        if not _coconut_match_check_7:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #298 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #298 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_75  #298 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_76  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_7 = True  #298 (line in Coconut source)
            if _coconut_match_check_7:  #298 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #298 (line in Coconut source)
                s = _coconut_match_set_name_s  #298 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, ())  #298 (line in Coconut source)



        if _coconut_match_check_7 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_in_range', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




if TYPE_CHECKING:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    def _in_range(opts: CompOptions, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #301 (line in Coconut source)

        if s == "":  #303 (line in Coconut source)
            return Left("compile :: unclosed [] in pattern")  #303 (line in Coconut source)
        _coconut_case_item_19 = s  #304 (line in Coconut source)
        if _coconut.bool():  #304 (line in Coconut source)
            _coconut_case_rest_10 = _coconut_sentinel  #304 (line in Coconut source)
            return Right((done, _coconut_case_rest_10))  #304 (line in Coconut source)
        _coconut_case_item_20 = s  #305 (line in Coconut source)
        if _coconut.bool():  #305 (line in Coconut source)
            _coconut_case_rest_11 = _coconut_sentinel  #305 (line in Coconut source)
            if opts.characterClasses:  #305 (line in Coconut source)
                name, end = span(str.isalpha, _coconut_case_rest_11)  #306 (line in Coconut source)
                return (  #307 (line in Coconut source)
                    _in_range(opts, _coconut_case_rest_11, (*done, "[", ":")) if not "".join(end).startswith(":]")  #308 (line in Coconut source)
                    else Left(  #309 (line in Coconut source)
                        f"compile :: unknown character class '{''.join(name)}'"  #310 (line in Coconut source)
                    ) if "".join(name) not in _classes  #311 (line in Coconut source)
                    else _in_range(opts, "".join(end)[2:], (*done, *_classes["".join(name)])))  #312 (line in Coconut source)
        if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #314 (line in Coconut source)
            return Left("compile :: path separator within []")  #315 (line in Coconut source)
        return _in_range_from(opts, s[0], s[1:], done)  #316 (line in Coconut source)


else:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #301 (line in Coconut source)
    def _in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)

        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #301 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #301 (line in Coconut source)
        while True:  #301 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #301 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #301 (line in Coconut source)
            if not _coconut_match_check_8:  #303 (line in Coconut source)
                if _coconut_match_args_len == 3:  #303 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_8 = True  #303 (line in Coconut source)
                if _coconut_match_check_8:  #303 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("compile :: unclosed [] in pattern")  #303 (line in Coconut source)

            if not _coconut_match_check_8:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("]")):  #304 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #304 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_args[1][1:]  #304 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_77  #304 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_78  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_8 = True  #304 (line in Coconut source)
                if _coconut_match_check_8:  #304 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #304 (line in Coconut source)
                    done = _coconut_match_set_name_done  #304 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((done, rest))  #304 (line in Coconut source)

            if not _coconut_match_check_8:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("[:")):  #305 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #305 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #305 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_args[1][2:]  #305 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_79  #305 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_80  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_8 = True  #305 (line in Coconut source)
                if _coconut_match_check_8:  #305 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #305 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #305 (line in Coconut source)
                    done = _coconut_match_set_name_done  #305 (line in Coconut source)
                    if opts.characterClasses:  #305 (line in Coconut source)

                        name, end = span(str.isalpha, rest)  #306 (line in Coconut source)
                        if not "".join(end).startswith(":]"):  #308 (line in Coconut source)
                            try:  #308 (line in Coconut source)
                                _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #308 (line in Coconut source)
                            except _coconut.NameError:  #308 (line in Coconut source)
                                _coconut_tre_check_0 = False  #308 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, rest, (*done, "[", ":"))  #307 (line in Coconut source)
                                continue  #307 (line in Coconut source)
                            else:  #308 (line in Coconut source)
                                return _coconut_tail_call_of(_in_range)(opts, rest, (*done, "[", ":"))  #308 (line in Coconut source)
                        if "".join(name) not in _classes:  #311 (line in Coconut source)
                            return _coconut_tail_call_of(Left)(  #309 (line in Coconut source)
                                    f"compile :: unknown character class '{''.join(name)}'")  #310 (line in Coconut source)
                        try:  #312 (line in Coconut source)
                            _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #312 (line in Coconut source)
                        except _coconut.NameError:  #312 (line in Coconut source)
                            _coconut_tre_check_0 = False  #312 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #312 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #307 (line in Coconut source)
                            continue  #307 (line in Coconut source)
                        else:  #312 (line in Coconut source)
                            return _coconut_tail_call_of(_in_range)(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #312 (line in Coconut source)

                    else:  #305 (line in Coconut source)
                        _coconut_match_check_8 = False  #305 (line in Coconut source)

            if not _coconut_match_check_8:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_8 = True  #314 (line in Coconut source)
                if _coconut_match_check_8:  #314 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #314 (line in Coconut source)
                    s = _coconut_match_set_name_s  #314 (line in Coconut source)
                    if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #314 (line in Coconut source)

                        return _coconut_tail_call_of(Left)("compile :: path separator within []")  #315 (line in Coconut source)
                    else:  #314 (line in Coconut source)
                        _coconut_match_check_8 = False  #314 (line in Coconut source)

            if not _coconut_match_check_8:  #316 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #316 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #316 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #316 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_81  #316 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_82  #316 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_83  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_8 = True  #316 (line in Coconut source)
                if _coconut_match_check_8:  #316 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #316 (line in Coconut source)
                    s = _coconut_match_set_name_s  #316 (line in Coconut source)
                    done = _coconut_match_set_name_done  #316 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], done)  #316 (line in Coconut source)



            if _coconut_match_check_8 is False:  #301 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _in_range', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)
            return None  #301 (line in Coconut source)

    _coconut_recursive_func_3 = _in_range  #301 (line in Coconut source)



if TYPE_CHECKING:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def _in_range_from(opts: CompOptions, c: str, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #319 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #319 (line in Coconut source)

        _coconut_case_item_21 = s  #322 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            rest = _coconut_sentinel  #322 (line in Coconut source)
            return Right(((*done, c, "-"), rest))  #322 (line in Coconut source)
        if s[:1] == "-" and len(s) > 1:  #327 (line in Coconut source)
            return _in_range(opts, s[2:], (*done, (c, s[1])))  #328 (line in Coconut source)
        return _in_range(opts, s, (*done, c))  #329 (line in Coconut source)


else:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    @_coconut_match_params('0 opts, c, s, done', {"opts": 'CompOptions', "c": 'str', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #319 (line in Coconut source)
    def _in_range_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #319 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #319 (line in Coconut source)
        if not _coconut_match_check_9:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("c" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[2], _coconut.str)) and (_coconut.len(_coconut_match_args[2]) >= 2) and (_coconut_match_args[2].startswith("-]")):  #322 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[1]  #322 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #322 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2][2:]  #322 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_84  #322 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_85  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_9 = True  #322 (line in Coconut source)
            if _coconut_match_check_9:  #322 (line in Coconut source)
                c = _coconut_match_set_name_c  #322 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #322 (line in Coconut source)
                done = _coconut_match_set_name_done  #322 (line in Coconut source)

                return _coconut_tail_call_of(Right)(((*done, c, "-"), rest))  #322 (line in Coconut source)

        if not _coconut_match_check_9:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #323 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #323 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #323 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #323 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_86  #323 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_87  #323 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_88  #323 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_89  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_9 = True  #323 (line in Coconut source)
            if _coconut_match_check_9:  #323 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #323 (line in Coconut source)
                c = _coconut_match_set_name_c  #323 (line in Coconut source)
                s = _coconut_match_set_name_s  #323 (line in Coconut source)
                done = _coconut_match_set_name_done  #323 (line in Coconut source)
                if s[:1] == "-" and len(s) > 1:  #327 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range)(opts, s[2:], (*done, (c, s[1])))  #328 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_9 = False  #323 (line in Coconut source)

        if not _coconut_match_check_9:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #329 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #329 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #329 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #329 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_90  #329 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_91  #329 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_92  #329 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_93  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_9 = True  #329 (line in Coconut source)
            if _coconut_match_check_9:  #329 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #329 (line in Coconut source)
                c = _coconut_match_set_name_c  #329 (line in Coconut source)
                s = _coconut_match_set_name_s  #329 (line in Coconut source)
                done = _coconut_match_set_name_done  #329 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, (*done, c))  #329 (line in Coconut source)



        if _coconut_match_check_9 is False:  #319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_range_from', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)




_digit, _upper, _lower = ("0", "9"), ("A", "Z"), ("a", "z")  #332 (line in Coconut source)

_classes: T.Dict[str, _coconut.typing.Sequence[CharOrRange]] = {  #334 (line in Coconut source)
    "alnum": [_digit, _upper, _lower],  #335 (line in Coconut source)
    "alpha": [_upper, _lower],  #336 (line in Coconut source)
    "blank": ["\t", " "],  #337 (line in Coconut source)
    "cntrl": [("\0", "\x1f"), "\x7f"],  #338 (line in Coconut source)
    "digit": [_digit,],  #339 (line in Coconut source)
    "graph": [("!", "~"),],  #340 (line in Coconut source)
    "lower": [_lower,],  #341 (line in Coconut source)
    "print": [(" ", "~"),],  #342 (line in Coconut source)
    "punct": [("!", "/"), (":", "@"), ("[", "`"), ("{", "~")],  #343 (line in Coconut source)
    "space": [("\t", "\r"), " "],  #344 (line in Coconut source)
    "upper": [_upper,],  #345 (line in Coconut source)
    "xdigit": [_digit, ("A", "F"), ("a", "f")]}  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)


# Optimizing, which also finds what can't match:


_any_digit = CharRange(True, (_digit,))  #353 (line in Coconut source)


def _optimize(tokens: _coconut.typing.Sequence[Token]) -> Pattern:  #356 (line in Coconut source)
    done = _optimized(tokens, ())  #357 (line in Coconut source)
    if (  #358 (line in Coconut source)
        Unmatchable() in done  #359 (line in Coconut source)
        or done[:1] == (Literal("."),)  #360 (line in Coconut source)
        and tokens[0] != Literal(".")):  #361 (line in Coconut source)
        # (a . that was a [.] can't be at the beginning)
        return Pattern((Unmatchable(),))  #364 (line in Coconut source)
    groups = groupBy(lambda a, b: (isinstance)(a, Literal) and (isinstance)(b, Literal), done)  #365 (line in Coconut source)
    return Pattern(tuple(map(_joined_literals, groups)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimize)  #356 (line in Coconut source)


def _joined_literals(tokens: _coconut.typing.Sequence[Token]) -> Token:  #369 (line in Coconut source)
    return (  #370 (line in Coconut source)
        tokens[0]  #371 (line in Coconut source)
        if len(tokens) == 1  #372 (line in Coconut source)
        else Literal(  #373 (line in Coconut source)
            "".join((token.text for token in tokens if (isinstance)(token, Literal)))))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_literals)  #369 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _optimized(todo: _coconut.typing.Sequence[T.Any], done: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #379 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #381 (line in Coconut source)
            return done  #381 (line in Coconut source)
        _coconut_case_item_22 = todo  #382 (line in Coconut source)
        if _coconut.bool():  #382 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #382 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) >= 1  #382 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[0]  # pyright: ignore[reportGeneralTypeIssues]  #382 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, CharRange)  #382 (line in Coconut source)
            included = _coconut_case_item_23.included  #382 (line in Coconut source)
            ranges = _coconut_case_item_23.ranges  #382 (line in Coconut source)
            _coconut_case_rest_12 = _coconut.list(_coconut_case_item_22)[1:]  #382 (line in Coconut source)
            at_start = bool(done) and done[-1] == PathSeparator()  #383 (line in Coconut source)
            return _optimized(_coconut_case_rest_12, (*done, _optimized_range(included, ranges, at_start)))  #384 (line in Coconut source)
        _coconut_case_item_24 = todo  #385 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #385 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) >= 1  #385 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, OpenRange)  #387 (line in Coconut source)
            assert _coconut_case_item_25.low is None  #387 (line in Coconut source)
            assert _coconut_case_item_25.high is None  #387 (line in Coconut source)
            _coconut_case_rest_13 = _coconut.list(_coconut_case_item_24)[1:]  #387 (line in Coconut source)
            if _coconut_case_rest_13 and (_coconut_case_rest_13[0] == _any_digit or _coconut_case_rest_13[0] == OpenRange(None, None)):  #387 (line in Coconut source)
                return _optimized([OpenRange(None, None), *_coconut_case_rest_13[1:]], (*done, _any_digit))  #390 (line in Coconut source)
        _coconut_case_item_26 = todo  #391 (line in Coconut source)
        if _coconut.bool():  #391 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_26, (_coconut.str, _coconut.bytes))  #391 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) >= 2  #391 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #391 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, AnyNonPathSeparator)  #391 (line in Coconut source)
            _coconut_case_item_28 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #391 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, AnyNonPathSeparator)  #391 (line in Coconut source)
            _coconut_case_rest_14 = _coconut.list(_coconut_case_item_26)[2:]  #391 (line in Coconut source)
            return _optimized([AnyNonPathSeparator(), *_coconut_case_rest_14], done)  #392 (line in Coconut source)
        _coconut_case_item_29 = todo  #393 (line in Coconut source)
        if _coconut.bool():  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_29, (_coconut.str, _coconut.bytes))  #393 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_29) >= 2  #393 (line in Coconut source)
            _coconut_case_item_30 = _coconut_case_item_29[0]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, AnyDirectory)  #393 (line in Coconut source)
            _coconut_case_item_31 = _coconut_case_item_29[1]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, AnyDirectory)  #396 (line in Coconut source)
            _coconut_case_rest_15 = _coconut.list(_coconut_case_item_29)[2:]  #396 (line in Coconut source)
            return _optimized([AnyDirectory(), *_coconut_case_rest_15], done)  #396 (line in Coconut source)
        _coconut_case_item_32 = todo  #397 (line in Coconut source)
        if _coconut.bool():  #397 (line in Coconut source)
            token = _coconut_case_rest_16 = _coconut_sentinel  #397 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_32, (_coconut.str, _coconut.bytes))  #397 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_32) >= 1  #397 (line in Coconut source)
            return _optimized(_coconut_case_rest_16, (*done, token))  #397 (line in Coconut source)


        raise _coconut.NotImplementedError  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[T.Any]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #379 (line in Coconut source)
    def _optimized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        def _coconut_mock_4(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #379 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #379 (line in Coconut source)
        while True:  #379 (line in Coconut source)
            _coconut_match_check_10 = False  # type: _coconut.bool  #379 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

            _coconut_match_iterators_2 = _coconut_match_iterators()  #379 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
            if not _coconut_match_check_10:  #381 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0]  #381 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #381 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list) or _coconut.isinstance(_coconut_match_temp_94, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_94) == 0):  #381 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_95  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_10 = True  #381 (line in Coconut source)
                if _coconut_match_check_10:  #381 (line in Coconut source)
                    done = _coconut_match_set_name_done  #381 (line in Coconut source)
                    if _coconut_match_iterators_2 and not TYPE_CHECKING:  #381 (line in Coconut source)
                        _coconut_match_iterators_2.finish()  #381 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_94, _coconut.str_like_types)):  #381 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #381 (line in Coconut source)

                    return done  #381 (line in Coconut source)

            if not _coconut_match_check_10:  #382 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #382 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut.list(_coconut_match_iterators_2.take(_coconut_match_args[0]))  #382 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #382 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_96) >= 1:  #382 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_temp_96[0]  #382 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_97  #382 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_98, CharRange):  #382 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is CharRange and _coconut.len(_coconut_match_temp_98) == 2 else _coconut_match_data_fields(_coconut_match_temp_98, CharRange, 'CharRange', 2)  #382 (line in Coconut source)
                                _coconut_match_temp_100 = _coconut_match_temp_96[1:]  #382 (line in Coconut source)
                                if _coconut_match_temp_99 is not None:  #382 (line in Coconut source)
                                    _coconut_match_set_name_included = _coconut_match_temp_99[0]  #382 (line in Coconut source)
                                    _coconut_match_set_name_ranges = _coconut_match_temp_99[1]  #382 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_100  #382 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                                        _coconut_match_check_10 = True  #382 (line in Coconut source)
                if _coconut_match_check_10:  #382 (line in Coconut source)
                    included = _coconut_match_set_name_included  #382 (line in Coconut source)
                    ranges = _coconut_match_set_name_ranges  #382 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #382 (line in Coconut source)
                    done = _coconut_match_set_name_done  #382 (line in Coconut source)
                    if _coconut_match_iterators_2 and not TYPE_CHECKING:  #382 (line in Coconut source)
                        _coconut_match_iterators_2.finish()  #382 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #382 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([CharRange(included, ranges), *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)

                    at_start = bool(done) and done[-1] == PathSeparator()  #383 (line in Coconut source)
                    try:  #384 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #384 (line in Coconut source)
                    except _coconut.NameError:  #384 (line in Coconut source)
                        _coconut_tre_check_0 = False  #384 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #384 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, _optimized_range(included, ranges, at_start)))  #384 (line in Coconut source)
                        continue  #384 (line in Coconut source)
                    else:  #384 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, _optimized_range(included, ranges, at_start)))  #384 (line in Coconut source)


            if not _coconut_match_check_10:  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #385 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut.list(_coconut_match_iterators_2.take(_coconut_match_args[0]))  #385 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #385 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) >= 1:  #385 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut_match_temp_101[0]  #385 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_102  #385 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_103, OpenRange):  #385 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is OpenRange and _coconut.len(_coconut_match_temp_103) == 2 else _coconut_match_data_fields(_coconut_match_temp_103, OpenRange, 'OpenRange', 2)  #385 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut_match_temp_101[1:]  #385 (line in Coconut source)
                                if (_coconut_match_temp_104 is not None) and (_coconut_match_temp_104[0] is None) and (_coconut_match_temp_104[1] is None):  #385 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_105  #385 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                                        _coconut_match_check_10 = True  #385 (line in Coconut source)
                if _coconut_match_check_10:  #385 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #385 (line in Coconut source)
                    done = _coconut_match_set_name_done  #385 (line in Coconut source)
                    if rest and (rest[0] == _any_digit or rest[0] == OpenRange(None, None)):  #387 (line in Coconut source)
                        if _coconut_match_iterators_2 and not TYPE_CHECKING:  #385 (line in Coconut source)
                            _coconut_match_iterators_2.finish()  #385 (line in Coconut source)
                        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #385 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([OpenRange(None, None), *rest], done if rest and (rest[0] == _any_digit or rest[0] == OpenRange(None, None)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)
                        # any number and then a digit is a digit and then any number
                        try:  #390 (line in Coconut source)
                            _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #390 (line in Coconut source)
                        except _coconut.NameError:  #390 (line in Coconut source)
                            _coconut_tre_check_0 = False  #390 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #390 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #390 (line in Coconut source)
                            continue  #390 (line in Coconut source)
                        else:  #390 (line in Coconut source)
                            return _coconut_tail_call_of(_optimized)([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #390 (line in Coconut source)

                    else:  #387 (line in Coconut source)
                        _coconut_match_check_10 = False  #385 (line in Coconut source)

            if not _coconut_match_check_10:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #391 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut.list(_coconut_match_iterators_2.take(_coconut_match_args[0]))  #391 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #391 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_106) >= 2:  #391 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_temp_106[0]  #391 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut_match_temp_106[1]  #391 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_107  #391 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_108, AnyNonPathSeparator)) and (_coconut.isinstance(_coconut_match_temp_109, AnyNonPathSeparator)):  #391 (line in Coconut source)
                                _coconut_match_temp_110 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_108) == 0 else _coconut_match_data_fields(_coconut_match_temp_108, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #391 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_109) == 0 else _coconut_match_data_fields(_coconut_match_temp_109, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #391 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut_match_temp_106[2:]  #391 (line in Coconut source)
                                if (_coconut_match_temp_110 is not None) and (_coconut_match_temp_111 is not None):  #391 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_112  #391 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                        _coconut_match_check_10 = True  #391 (line in Coconut source)
                if _coconut_match_check_10:  #391 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #391 (line in Coconut source)
                    done = _coconut_match_set_name_done  #391 (line in Coconut source)
                    if _coconut_match_iterators_2 and not TYPE_CHECKING:  #391 (line in Coconut source)
                        _coconut_match_iterators_2.finish()  #391 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #391 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([AnyNonPathSeparator(), AnyNonPathSeparator(), *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                    try:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #392 (line in Coconut source)
                    except _coconut.NameError:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = False  #392 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #392 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyNonPathSeparator(), *rest], done)  #392 (line in Coconut source)
                        continue  #392 (line in Coconut source)
                    else:  #392 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyNonPathSeparator(), *rest], done)  #392 (line in Coconut source)


            if not _coconut_match_check_10:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #393 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut.list(_coconut_match_iterators_2.take(_coconut_match_args[0]))  #393 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #393 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_113) >= 2:  #393 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_113[0]  #393 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_temp_113[1]  #393 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_114  #393 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_115, AnyDirectory)) and (_coconut.isinstance(_coconut_match_temp_116, AnyDirectory)):  #393 (line in Coconut source)
                                _coconut_match_temp_117 = _coconut_match_temp_115 if _coconut_type(_coconut_match_temp_115) is AnyDirectory and _coconut.len(_coconut_match_temp_115) == 0 else _coconut_match_data_fields(_coconut_match_temp_115, AnyDirectory, 'AnyDirectory', 0)  #393 (line in Coconut source)
                                _coconut_match_temp_118 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is AnyDirectory and _coconut.len(_coconut_match_temp_116) == 0 else _coconut_match_data_fields(_coconut_match_temp_116, AnyDirectory, 'AnyDirectory', 0)  #393 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut_match_temp_113[2:]  #393 (line in Coconut source)
                                if (_coconut_match_temp_117 is not None) and (_coconut_match_temp_118 is not None):  #393 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_119  #393 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                        _coconut_match_check_10 = True  #393 (line in Coconut source)
                if _coconut_match_check_10:  #393 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #393 (line in Coconut source)
                    done = _coconut_match_set_name_done  #393 (line in Coconut source)
                    if _coconut_match_iterators_2 and not TYPE_CHECKING:  #393 (line in Coconut source)
                        _coconut_match_iterators_2.finish()  #393 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #393 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([AnyDirectory(), AnyDirectory(), *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)

                    try:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #396 (line in Coconut source)
                    except _coconut.NameError:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = False  #396 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #396 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyDirectory(), *rest], done)  #393 (line in Coconut source)
                        continue  #393 (line in Coconut source)
                    else:  #396 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyDirectory(), *rest], done)  #396 (line in Coconut source)


            if not _coconut_match_check_10:  #397 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #397 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #397 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.list(_coconut_match_iterators_2.take(_coconut_match_args[0]))  #397 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #397 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_120) >= 1:  #397 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_120[0]  #397 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_121  #397 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_temp_120[1:]  #397 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_122  #397 (line in Coconut source)
                            if not _coconut_match_kwargs:  #397 (line in Coconut source)
                                _coconut_match_check_10 = True  #397 (line in Coconut source)
                if _coconut_match_check_10:  #397 (line in Coconut source)
                    token = _coconut_match_set_name_token  #397 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #397 (line in Coconut source)
                    done = _coconut_match_set_name_done  #397 (line in Coconut source)
                    if _coconut_match_iterators_2 and not TYPE_CHECKING:  #397 (line in Coconut source)
                        _coconut_match_iterators_2.finish()  #397 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #397 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([token, *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #397 (line in Coconut source)

                    try:  #397 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #397 (line in Coconut source)
                    except _coconut.NameError:  #397 (line in Coconut source)
                        _coconut_tre_check_0 = False  #397 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #397 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, token))  #397 (line in Coconut source)
                        continue  #397 (line in Coconut source)
                    else:  #397 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, token))  #397 (line in Coconut source)




            if _coconut_match_check_10 is False:  #379 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _optimized', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)
            return None  #379 (line in Coconut source)

    _coconut_recursive_func_4 = _optimized  #379 (line in Coconut source)



def _optimized_range(included: bool, ranges: _coconut.typing.Sequence[CharOrRange], at_start: bool) -> Token:  #400 (line in Coconut source)
    bounds = sorted(  #401 (line in Coconut source)
        ((low, high)  #402 (line in Coconut source)
        for low, high in ((r, r) if (isinstance)(r, str) else r for r in ranges)  #403 (line in Coconut source)
        if low <= high))  #404 (line in Coconut source)
    simple: T.List[CharOrRange] = [  #406 (line in Coconut source)
        r for low, high in _joined(bounds[1:], bounds[:1])  #407 (line in Coconut source)
        for r in (  #408 (line in Coconut source)
            [low,]  #409 (line in Coconut source)
            if low == high  #410 (line in Coconut source)
            else [low, high]  #411 (line in Coconut source)
            if ord(high) == ord(low) + 1  #412 (line in Coconut source)
            else [(low, high),])]  #413 (line in Coconut source)
    _coconut_case_match_to_0 = [r for r in simple if not included or not isPathSeparator(r[0]) and not (at_start and r == ".")]  #416 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #417 (line in Coconut source)
    if TYPE_CHECKING:  #417 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #417 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #417 (line in Coconut source)
        _coconut_case_match_check_0 = True  #417 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #417 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #417 (line in Coconut source)
        return Unmatchable() if included else NonPathSeparator()  #418 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #419 (line in Coconut source)
        if TYPE_CHECKING:  #419 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #419 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #419 (line in Coconut source)
            c = _coconut_sentinel  #419 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #419 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_case_match_to_0[0]  #419 (line in Coconut source)
            _coconut_case_match_check_0 = True  #419 (line in Coconut source)
        if _coconut_case_match_check_0:  #419 (line in Coconut source)
            c = _coconut_match_set_name_c  #419 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included and (isinstance)(c, str)):  #419 (line in Coconut source)
            _coconut_case_match_check_0 = False  #419 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #419 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [c] if included and c `isinstance` str:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #419 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                assert included and (isinstance)(c, str)  #419 (line in Coconut source)
            return Literal(c)  #420 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #421 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #421 (line in Coconut source)
            _coconut_match_temp_123 = _coconut_case_match_to_0[0]  #421 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list) or _coconut.isinstance(_coconut_match_temp_123, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_123) == 2) and (_coconut_match_temp_123[0] == "\0") and (_coconut_match_temp_123[1] == "\U0010FFFF"):  #421 (line in Coconut source)
                _coconut_case_match_check_0 = True  #421 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included):  #421 (line in Coconut source)
            _coconut_case_match_check_0 = False  #421 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_123, _coconut.str_like_types)):  #421 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [("\\0", "\\U0010FFFF")] if included:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #421 (line in Coconut source)
            if TYPE_CHECKING:  #421 (line in Coconut source)
                assert included  #421 (line in Coconut source)
            return NonPathSeparator()  #422 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #423 (line in Coconut source)
        matching = _coconut_case_match_to_0  #423 (line in Coconut source)
        return CharRange(included, tuple(matching))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimized_range)  #400 (line in Coconut source)


if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _joined(todo: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #427 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #427 (line in Coconut source)

        _coconut_case_item_33 = todo  #430 (line in Coconut source)
        _coconut_case_item_34 = done  #430 (line in Coconut source)
        if _coconut.bool():  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_33, (_coconut.str, _coconut.bytes))  #430 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_33) >= 1  #430 (line in Coconut source)
            _coconut_case_item_35 = _coconut_case_item_33[0]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_35, (_coconut.str, _coconut.bytes))  #430 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_35) == 2  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_34, (_coconut.str, _coconut.bytes))  #430 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_34) >= 1  #430 (line in Coconut source)
            _coconut_case_item_36 = _coconut_case_item_34[-1]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_36, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_36, (_coconut.str, _coconut.bytes))  #430 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_36) == 2  #430 (line in Coconut source)
            low = _coconut_case_item_35[0]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            high = _coconut_case_item_35[1]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            _coconut_case_rest_17 = _coconut.list(_coconut_case_item_33)[1:]  #430 (line in Coconut source)
            start = _coconut_case_item_36[0]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            end = _coconut_case_item_36[1]  # pyright: ignore[reportGeneralTypeIssues]  #430 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_34)[0:-1]  #430 (line in Coconut source)
            if ord(low) <= ord(end) + 1:  #430 (line in Coconut source)
                return _joined(_coconut_case_rest_17, [*before, (start, max(high, end))])  #431 (line in Coconut source)
        _coconut_case_item_37 = todo  #432 (line in Coconut source)
        if _coconut.bool():  #432 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_37, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_37, (_coconut.str, _coconut.bytes))  #432 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_37) >= 1  #432 (line in Coconut source)
            bounds = _coconut_case_item_37[0]  # pyright: ignore[reportGeneralTypeIssues]  #432 (line in Coconut source)
            _coconut_case_rest_18 = _coconut.list(_coconut_case_item_37)[1:]  #432 (line in Coconut source)
            return _joined(_coconut_case_rest_18, [*done, bounds])  #432 (line in Coconut source)
        return done  #433 (line in Coconut source)


# Matching:


else:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #427 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #427 (line in Coconut source)
        def _coconut_mock_5(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #427 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #427 (line in Coconut source)
        while True:  #427 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #427 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

            _coconut_match_iterators_3 = _coconut_match_iterators()  #427 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #427 (line in Coconut source)
            if not _coconut_match_check_11:  #430 (line in Coconut source)
                if _coconut_match_args_len == 2:  #430 (line in Coconut source)
                    if ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable))):  #430 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut.list(_coconut_match_iterators_3.take(_coconut_match_args[0]))  #430 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.list(_coconut_match_iterators_3.take(_coconut_match_args[1]))  #430 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_124) >= 1) and (_coconut.len(_coconut_match_temp_125) >= 1):  #430 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_match_temp_124[0]  #430 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut_match_temp_125[-1]  #430 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list) or _coconut.isinstance(_coconut_match_temp_126, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_126) == 2) and ((_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list) or _coconut.isinstance(_coconut_match_temp_127, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_127) == 2):  #430 (line in Coconut source)
                                _coconut_match_set_name_low = _coconut_match_temp_126[0]  #430 (line in Coconut source)
                                _coconut_match_set_name_high = _coconut_match_temp_126[1]  #430 (line in Coconut source)
                                _coconut_match_temp_128 = _coconut_match_temp_124[1:]  #430 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_127[0]  #430 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_127[1]  #430 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut_match_temp_125[:-1]  #430 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_128  #430 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_129  #430 (line in Coconut source)
                                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                                    _coconut_match_check_11 = True  #430 (line in Coconut source)
                if _coconut_match_check_11:  #430 (line in Coconut source)
                    low = _coconut_match_set_name_low  #430 (line in Coconut source)
                    high = _coconut_match_set_name_high  #430 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #430 (line in Coconut source)
                    start = _coconut_match_set_name_start  #430 (line in Coconut source)
                    end = _coconut_match_set_name_end  #430 (line in Coconut source)
                    before = _coconut_match_set_name_before  #430 (line in Coconut source)
                    if ord(low) <= ord(end) + 1:  #430 (line in Coconut source)
                        if _coconut_match_iterators_3 and not TYPE_CHECKING:  #430 (line in Coconut source)
                            _coconut_match_iterators_3.finish()  #430 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_126, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_127, _coconut.str_like_types)):  #430 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(low, high), *rest], [*before, (start, end)] if ord(low) <= ord(end) + 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #430 (line in Coconut source)

                        try:  #431 (line in Coconut source)
                            _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #431 (line in Coconut source)
                        except _coconut.NameError:  #431 (line in Coconut source)
                            _coconut_tre_check_0 = False  #431 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #431 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*before, (start, max(high, end))])  #431 (line in Coconut source)
                            continue  #431 (line in Coconut source)
                        else:  #431 (line in Coconut source)
                            return _coconut_tail_call_of(_joined)(rest, [*before, (start, max(high, end))])  #431 (line in Coconut source)

                    else:  #430 (line in Coconut source)
                        _coconut_match_check_11 = False  #430 (line in Coconut source)

            if not _coconut_match_check_11:  #432 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #432 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #432 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #432 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut.list(_coconut_match_iterators_3.take(_coconut_match_args[0]))  #432 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #432 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_130) >= 1:  #432 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_130[0]  #432 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_131  #432 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut_match_temp_130[1:]  #432 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_132  #432 (line in Coconut source)
                            if not _coconut_match_kwargs:  #432 (line in Coconut source)
                                _coconut_match_check_11 = True  #432 (line in Coconut source)
                if _coconut_match_check_11:  #432 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #432 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #432 (line in Coconut source)
                    done = _coconut_match_set_name_done  #432 (line in Coconut source)
                    if _coconut_match_iterators_3 and not TYPE_CHECKING:  #432 (line in Coconut source)
                        done, = _coconut_match_iterators_3.finish(done)  #432 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #432 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([bounds, *rest], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #432 (line in Coconut source)

                    try:  #432 (line in Coconut source)
                        _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #432 (line in Coconut source)
                    except _coconut.NameError:  #432 (line in Coconut source)
                        _coconut_tre_check_0 = False  #432 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #432 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*done, bounds])  #432 (line in Coconut source)
                        continue  #432 (line in Coconut source)
                    else:  #432 (line in Coconut source)
                        return _coconut_tail_call_of(_joined)(rest, [*done, bounds])  #432 (line in Coconut source)


            if not _coconut_match_check_11:  #433 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #433 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #433 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_133  #433 (line in Coconut source)
                    if not _coconut_match_kwargs:  #433 (line in Coconut source)
                        _coconut_match_check_11 = True  #433 (line in Coconut source)
                if _coconut_match_check_11:  #433 (line in Coconut source)
                    done = _coconut_match_set_name_done  #433 (line in Coconut source)
                    if _coconut_match_iterators_3 and not TYPE_CHECKING:  #433 (line in Coconut source)
                        done, = _coconut_match_iterators_3.finish(done)  #433 (line in Coconut source)

                    return done  #433 (line in Coconut source)






            if _coconut_match_check_11 is False:  #427 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
            return None  #427 (line in Coconut source)

    _coconut_recursive_func_5 = _joined  #427 (line in Coconut source)



class MatchOptions(_coconut.NamedTuple("MatchOptions", [("matchDotsImplicitly", 'bool'), ("ignoreCase", 'bool'), ("ignoreDotSlash", 'bool')])):  #439 (line in Coconut source)
    """
    data MatchOptions = MatchOptions
        { matchDotsImplicitly :: Bool  -- *, ?, and **/ match a . at the beginning of a name
        , ignoreCase          :: Bool
        , ignoreDotSlash      :: Bool  -- a ./ at the beginning doesn't matter
        }
    """  #450 (line in Coconut source)


    #: matchPosix :: MatchOptions
    __slots__ = ()  #439 (line in Coconut source)
    _coconut_is_data = True  #439 (line in Coconut source)
    __match_args__ = ('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash')  #439 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #439 (line in Coconut source)
    def __eq__(self, other):  #439 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #439 (line in Coconut source)
    def __hash__(self):  #439 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        matchDotsImplicitly: bool  #439 (line in Coconut source)
        ignoreCase: bool  #439 (line in Coconut source)
        ignoreDotSlash: bool  #439 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #439 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #439 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #439 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #439 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #439 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchDotsImplicitly, ignoreCase, ignoreDotSlash,) = _coconut.data_field_getters(3)  #439 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #439 (line in Coconut source)
    def __new__(cls,  #439 (line in Coconut source)
        matchDotsImplicitly: bool=False,  #440 (line in Coconut source)
        ignoreCase: bool=False,  #441 (line in Coconut source)
        ignoreDotSlash: bool=True):  #442 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchDotsImplicitly, ignoreCase, ignoreDotSlash))  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #439 (line in Coconut source)
        _field_defaults = {"matchDotsImplicitly": __new__.__defaults__[0], "ignoreCase": __new__.__defaults__[1], "ignoreDotSlash": __new__.__defaults__[2]}  #439 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash'))  #439 (line in Coconut source)

matchPosix = MatchOptions()  #454 (line in Coconut source)

#: matchDefault :: MatchOptions
matchDefault = matchPosix  #457 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def match(pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #460 (line in Coconut source)
    """
    match :: Pattern -> FilePath -> Bool
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(matchWith)(matchDefault, pattern, path)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def matchWith(opts: MatchOptions, pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #467 (line in Coconut source)
    """
    matchWith :: MatchOptions -> Pattern -> FilePath -> Bool
    """  #470 (line in Coconut source)
    _coconut_where_tokens_0 = tuple(_compiled(pattern).unPattern)  #475 (line in Coconut source)


    if opts.ignoreCase:  #472 (line in Coconut source)
        return _coconut_tail_call_of(_matcher)(opts, tuple(map(_token_lower, _coconut_where_tokens_0)), path.lower())  #472 (line in Coconut source)
    return _coconut_tail_call_of(_matcher)(opts, _coconut_where_tokens_0, path)  #472 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchWith)  #467 (line in Coconut source)


if TYPE_CHECKING:  #478 (line in Coconut source)
    def _token_lower(token: Token) -> Token:  #478 (line in Coconut source)

        if _coconut.isinstance(token, Literal):  #480 (line in Coconut source)
            text = token.text  #480 (line in Coconut source)
            return Literal(text.lower())  #480 (line in Coconut source)
        return token  #481 (line in Coconut source)


else:  #478 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'Token', "return": 'Token'})  #478 (line in Coconut source)
    def _token_lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #478 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
        if not _coconut_match_check_12:  #480 (line in Coconut source)
            if _coconut_match_args_len == 1:  #480 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #480 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, Literal):  #480 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Literal and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Literal, 'Literal', 1)  #480 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #480 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_135[0]  #480 (line in Coconut source)
                        if not _coconut_match_kwargs:  #480 (line in Coconut source)
                            _coconut_match_check_12 = True  #480 (line in Coconut source)
            if _coconut_match_check_12:  #480 (line in Coconut source)
                text = _coconut_match_set_name_text  #480 (line in Coconut source)

                return Literal(text.lower())  #480 (line in Coconut source)

        if not _coconut_match_check_12:  #481 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #481 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_136  #481 (line in Coconut source)
                if not _coconut_match_kwargs:  #481 (line in Coconut source)
                    _coconut_match_check_12 = True  #481 (line in Coconut source)
            if _coconut_match_check_12:  #481 (line in Coconut source)
                token = _coconut_match_set_name_token  #481 (line in Coconut source)

                return token  #481 (line in Coconut source)



        if _coconut_match_check_12 is False:  #478 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_lower', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)




@_coconut_tco  #484 (line in Coconut source)
def _matcher(opts: MatchOptions, tokens: T.Tuple[Token, ...], path: str) -> bool:  #484 (line in Coconut source)
    # `rest(i, at)` is whether the tokens from i match the path from at. Remembering that
    #  keeps the time that patterns with many wildcards take polynomial.
    size = len(path)  #487 (line in Coconut source)

    def separators_from(at: int) -> int:  #489 (line in Coconut source)
        return next(  #489 (line in Coconut source)
            (i for i in range(at, size) if not isPathSeparator(path[i])), size)  #490 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(separators_from, None, lambda: {"int": lambda: int})  #489 (line in Coconut source)


    @memoize(None)  #493 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def rest(i: int, at: int) -> bool:  #494 (line in Coconut source)
        if i == len(tokens):  #495 (line in Coconut source)
            return at == size  #496 (line in Coconut source)
        if at == size:  #497 (line in Coconut source)
            return tokens[i:] == (AnyNonPathSeparator(),)  #498 (line in Coconut source)
        _coconut_case_match_to_1 = tokens[i]  #499 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #500 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #500 (line in Coconut source)
            text = _coconut_sentinel  #500 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Literal):  #500 (line in Coconut source)
            _coconut_match_temp_137 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Literal and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Literal, 'Literal', 1)  #500 (line in Coconut source)
            if _coconut_match_temp_137 is not None:  #500 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_137[0]  #500 (line in Coconut source)
                _coconut_case_match_check_1 = True  #500 (line in Coconut source)
        if _coconut_case_match_check_1:  #500 (line in Coconut source)
            text = _coconut_match_set_name_text  #500 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                return path.startswith(text, at) and rest(i + 1, at + len(text))  #501 (line in Coconut source)
            else:  #501 (line in Coconut source)
                _coconut_tail_operand_0 = path.startswith(text, at)  #501 (line in Coconut source)
                if not _coconut_tail_operand_0:  #501 (line in Coconut source)
                    return _coconut_tail_operand_0  #501 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + len(text))  #501 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #502 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator):  #502 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NonPathSeparator, 'NonPathSeparator', 0)  #502 (line in Coconut source)
                if _coconut_match_temp_138 is not None:  #502 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #502 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #502 (line in Coconut source)
                if isPathSeparator(path[at]):  #503 (line in Coconut source)
                    return False  #503 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + 1)  #503 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #504 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, PathSeparator):  #504 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is PathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, PathSeparator, 'PathSeparator', 0)  #504 (line in Coconut source)
                if _coconut_match_temp_139 is not None:  #504 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #504 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #504 (line in Coconut source)
                if TYPE_CHECKING:  #505 (line in Coconut source)
                    return isPathSeparator(path[at]) and at_start(  #505 (line in Coconut source)
                        after_separators(i), separators_from(at))  #506 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    _coconut_tail_operand_0 = isPathSeparator(path[at])  #505 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #505 (line in Coconut source)
                        return _coconut_tail_operand_0  #505 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(  #505 (line in Coconut source)
                        after_separators(i), separators_from(at))  #506 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #508 (line in Coconut source)
                _coconut_match_set_name_included = _coconut_sentinel  #508 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_sentinel  #508 (line in Coconut source)
                included = _coconut_sentinel  #508 (line in Coconut source)
                ranges = _coconut_sentinel  #508 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, CharRange):  #508 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CharRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, CharRange, 'CharRange', 2)  #508 (line in Coconut source)
                if _coconut_match_temp_140 is not None:  #508 (line in Coconut source)
                    _coconut_match_set_name_included = _coconut_match_temp_140[0]  #508 (line in Coconut source)
                    _coconut_match_set_name_ranges = _coconut_match_temp_140[1]  #508 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #508 (line in Coconut source)
            if _coconut_case_match_check_1:  #508 (line in Coconut source)
                included = _coconut_match_set_name_included  #508 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #508 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #508 (line in Coconut source)
                if TYPE_CHECKING:  #509 (line in Coconut source)
                    return (not isPathSeparator(path[at])  #510 (line in Coconut source)
                        and _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #511 (line in Coconut source)
                        and rest(i + 1, at + 1))  #512 (line in Coconut source)
                else:  #510 (line in Coconut source)
                    if isPathSeparator(path[at]):  #510 (line in Coconut source)
                        return False  #510 (line in Coconut source)
                    _coconut_tail_operand_0 = _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #511 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #512 (line in Coconut source)
                        return _coconut_tail_operand_0  #512 (line in Coconut source)
                    return _coconut_tail_call_of(rest)(i + 1, at + 1)  #512 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #514 (line in Coconut source)
            if TYPE_CHECKING:  #514 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #514 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_sentinel  #514 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_sentinel  #514 (line in Coconut source)
                low = _coconut_sentinel  #514 (line in Coconut source)
                high = _coconut_sentinel  #514 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, OpenRange):  #514 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is OpenRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, OpenRange, 'OpenRange', 2)  #514 (line in Coconut source)
                if _coconut_match_temp_141 is not None:  #514 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_141[0]  #514 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_141[1]  #514 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #514 (line in Coconut source)
            if _coconut_case_match_check_1:  #514 (line in Coconut source)
                low = _coconut_match_set_name_low  #514 (line in Coconut source)
                high = _coconut_match_set_name_high  #514 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #514 (line in Coconut source)
                return any(  #515 (line in Coconut source)
                    (rest(i + 1, at + n) for n in _number_lengths(low, high, path[at:])))  #516 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #518 (line in Coconut source)
            if TYPE_CHECKING:  #518 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #518 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator):  #518 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyNonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #518 (line in Coconut source)
                if _coconut_match_temp_142 is not None:  #518 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #518 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #518 (line in Coconut source)
                end = next(  #519 (line in Coconut source)
                    (k for k in range(at, size) if isPathSeparator(path[k])), size)  #520 (line in Coconut source)
                return any((rest(i + 1, k) for k in range(at, end + 1)))  #522 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #523 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory):  #523 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyDirectory and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyDirectory, 'AnyDirectory', 0)  #523 (line in Coconut source)
                if _coconut_match_temp_143 is not None:  #523 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #523 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #523 (line in Coconut source)
                return any(  #524 (line in Coconut source)
                    (rest(i + 1, k)  #525 (line in Coconut source)
                    for k in _name_starts(  #526 (line in Coconut source)
                        opts.matchDotsImplicitly, path, separators_from(at))))  #527 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #530 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #530 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Unmatchable and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Unmatchable, 'Unmatchable', 0)  #530 (line in Coconut source)
                if _coconut_match_temp_144 is not None:  #530 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #530 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #530 (line in Coconut source)
                return False  #531 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Literal) or _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, PathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, CharRange) or _coconut.isinstance(_coconut_case_match_to_1, OpenRange) or _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory) or _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #499 (line in Coconut source)
                    _coconut.match_already_handled()  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #499 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #499 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #493 (line in Coconut source)


    def after_separators(i: int) -> int:  #533 (line in Coconut source)
        return next(  #534 (line in Coconut source)
            (k for k in range(i, len(tokens)) if tokens[k] != PathSeparator()),  #535 (line in Coconut source)
            len(tokens))  #536 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_separators, None, lambda: {"int": lambda: int})  #533 (line in Coconut source)


    @_coconut_tco  #539 (line in Coconut source)
    def at_start(i: int, at: int) -> bool:  #539 (line in Coconut source)
        """rest, at the beginning of a name."""  #540 (line in Coconut source)
        while True:  #539 (line in Coconut source)
            after = tokens[i:i + 3]  #541 (line in Coconut source)
            dot_slash = path.startswith(".", at) and separators_from(at + 1) > at + 1  #542 (line in Coconut source)
            if after[:2] == (Literal("."), AnyDirectory()) and path.startswith("..", at):  #543 (line in Coconut source)
                return False  #544 (line in Coconut source)
            if after[:2] == (Literal("."), PathSeparator()) and opts.ignoreDotSlash:  #545 (line in Coconut source)
                try:  #546 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #546 (line in Coconut source)
                except _coconut.NameError:  #546 (line in Coconut source)
                    _coconut_tre_check_0 = False  #546 (line in Coconut source)
                if _coconut_tre_check_0:  #546 (line in Coconut source)
                    (i, at,) = (  #546 (line in Coconut source)
                        after_separators(i + 1), separators_from(at + 1) if dot_slash else at,)  #547 (line in Coconut source)
                    continue  #546 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(  #546 (line in Coconut source)
                        after_separators(i + 1), separators_from(at + 1) if dot_slash else at)  #547 (line in Coconut source)

            if dot_slash and after == (Literal("."), AnyNonPathSeparator(), PathSeparator()):  #549 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 3, at + 2)  #550 (line in Coconut source)
            if dot_slash and opts.ignoreDotSlash:  #551 (line in Coconut source)
                try:  #552 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #552 (line in Coconut source)
                except _coconut.NameError:  #552 (line in Coconut source)
                    _coconut_tre_check_0 = False  #552 (line in Coconut source)
                if _coconut_tre_check_0:  #552 (line in Coconut source)
                    (i, at,) = (i, separators_from(at + 1),)  #552 (line in Coconut source)
                    continue  #552 (line in Coconut source)
                else:  #552 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(i, separators_from(at + 1))  #552 (line in Coconut source)

            if (  #553 (line in Coconut source)
                path.startswith(".", at)  #554 (line in Coconut source)
                and not opts.matchDotsImplicitly  #555 (line in Coconut source)
                and not isLiteral(Pattern(after[:1]))):  #556 (line in Coconut source)
                return False  #558 (line in Coconut source)
            return _coconut_tail_call_of(rest)(i, at)  #559 (line in Coconut source)
            return None  #539 (line in Coconut source)

    _coconut_recursive_func_6 = at_start  #539 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at_start, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #539 (line in Coconut source)


    return _coconut_tail_call_of(at_start)(0, 0)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #484 (line in Coconut source)


def _in_ranges(ignore_case: bool, ranges: _coconut.typing.Sequence[CharOrRange], c: str) -> bool:  #564 (line in Coconut source)
    return any(  #565 (line in Coconut source)
        (c == r or ignore_case and c.upper() == r if (isinstance)(r, str)  #566 (line in Coconut source)
        else r[0] <= c <= r[1] or ignore_case and r[0] <= c.upper() <= r[1]  #567 (line in Coconut source)
        for r in ranges))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_ranges)  #564 (line in Coconut source)


def _number_lengths(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], s: str) -> _coconut.typing.Iterable[int]:  #572 (line in Coconut source)
    """How long the numbers in a range that s starts with are."""  #573 (line in Coconut source)
    digits = "".join(takewhile("0123456789".__contains__, s))  #574 (line in Coconut source)
    return (  #575 (line in Coconut source)
        n  #576 (line in Coconut source)
        for n in range(1, len(digits) + 1)  #577 (line in Coconut source)
        if _in_bounds(low, high, digits[:n].lstrip("0") or "0"))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_lengths)  #572 (line in Coconut source)


def _in_bounds(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], number: str) -> bool:  #582 (line in Coconut source)
    """Compares numbers without converting them, since they can be of any length."""  #583 (line in Coconut source)
    return (low is None or (len(low), low) <= (len(number), number)) and (  #584 (line in Coconut source)
        high is None or (len(number), number) <= (len(high), high))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_bounds)  #582 (line in Coconut source)


def _name_starts(dots: bool, path: str, start: int) -> _coconut.typing.Sequence[int]:  #589 (line in Coconut source)
    """Where the names in a path from start on begin, without going through directories that start with a dot."""  #590 (line in Coconut source)
    ends = [i for i in range(start, len(path)) if isPathSeparator(path[i])]  #591 (line in Coconut source)
    starts = [  #592 (line in Coconut source)
        start,  #593 (line in Coconut source)
        *(i + 1 for i in ends if i + 1 == len(path) or not isPathSeparator(path[i + 1]))]  #594 (line in Coconut source)
    hidden = [k for k, at in enumerate(starts) if path[at:at + 1] == "."]  #596 (line in Coconut source)
    return starts if dots or not hidden else starts[:hidden[0] + 1]  #597 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_starts)  #589 (line in Coconut source)


class GlobOptions(_coconut.NamedTuple("GlobOptions", [("matchOptions", 'MatchOptions'), ("includeUnmatched", 'bool')])):  #603 (line in Coconut source)
    """
    data GlobOptions = GlobOptions
        { matchOptions     :: MatchOptions
        , includeUnmatched :: Bool  -- also find the files that no pattern matches
        }
    """  #612 (line in Coconut source)


    #: globDefault :: GlobOptions
    __slots__ = ()  #603 (line in Coconut source)
    _coconut_is_data = True  #603 (line in Coconut source)
    __match_args__ = ('matchOptions', 'includeUnmatched')  #603 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #603 (line in Coconut source)
    def __eq__(self, other):  #603 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #603 (line in Coconut source)
    def __hash__(self):  #603 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        matchOptions: MatchOptions  #603 (line in Coconut source)
        includeUnmatched: bool  #603 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #603 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #603 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #603 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #603 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #603 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchOptions, includeUnmatched,) = _coconut.data_field_getters(2)  #603 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #603 (line in Coconut source)
    def __new__(cls,  #603 (line in Coconut source)
        matchOptions: MatchOptions=matchDefault,  #604 (line in Coconut source)
        includeUnmatched: bool=False):  #605 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchOptions, includeUnmatched))  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #603 (line in Coconut source)
        _field_defaults = {"matchOptions": __new__.__defaults__[0], "includeUnmatched": __new__.__defaults__[1]}  #603 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchOptions', 'includeUnmatched'))  #603 (line in Coconut source)

globDefault = GlobOptions()  #616 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def glob(pattern: _coconut.typing.Union[Pattern, str]) -> IO[T.List[str]]:  #619 (line in Coconut source)
    """
    glob :: String -> IO [FilePath]
    -- the files and directories that match a pattern, from the current directory
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(globDir1)(pattern, "")  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glob)  #619 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def globDir1(pattern: _coconut.typing.Union[Pattern, str], path: str) -> IO[T.List[str]]:  #627 (line in Coconut source)
    """
    globDir1 :: Pattern -> FilePath -> IO [FilePath]
    -- in a directory, whose path is at the beginning of each of the results
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: found[0], globDir([pattern,], path))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir1)  #627 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def globDir(patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])], path: str) -> IO[T.List[T.List[str]]]:  #635 (line in Coconut source)
    """
    globDir :: [Pattern] -> FilePath -> IO [[FilePath]]
    -- what matches each of some patterns
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), globDirWith(globDefault, patterns, path))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir)  #635 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def globDirWith(  #643 (line in Coconut source)
    opts: GlobOptions,  #644 (line in Coconut source)
    patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])],  #645 (line in Coconut source)
    path: str  #646 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])]:  #647 (line in Coconut source)
    """
    globDirWith :: GlobOptions -> [Pattern] -> FilePath -> IO ([[FilePath]], Maybe [FilePath])
    -- with includeUnmatched, also what doesn't match any of them
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _glob_all(opts, list(map(_compiled, patterns)), path))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDirWith)  #643 (line in Coconut source)


if TYPE_CHECKING:  #655 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[str], T.List[str]])')  # type: _coconut.typing.TypeAlias  #655 (line in Coconut source)
else:  #655 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[str], T.List[str]])', _coconut.globals())  #655 (line in Coconut source)



if TYPE_CHECKING:  #658 (line in Coconut source)
    def _glob_all(opts: GlobOptions, patterns: T.List[Pattern], path: str) -> (_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]]):  #658 (line in Coconut source)

        _coconut_case_item_38 = patterns  #664 (line in Coconut source)
        if _coconut.bool():  #664 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_38, _coconut.abc.Sequence)  #664 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_38) == 1  #664 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut_case_item_38[0]  # pyright: ignore[reportGeneralTypeIssues]  #664 (line in Coconut source)
            if not opts.includeUnmatched:  #664 (line in Coconut source)
                # (without listing the directories that the pattern names)
                prefix, rest = commonDirectory(_coconut_case_pattern_1)  #666 (line in Coconut source)
                return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #667 (line in Coconut source)
        _coconut_case_item_39 = patterns  #668 (line in Coconut source)
        if _coconut.bool():  #668 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_39, _coconut.abc.Sequence)  #668 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_39) == 0  #668 (line in Coconut source)
            if opts.includeUnmatched:  #668 (line in Coconut source)
                return ([], Just(_contents(path or _getcwd())))  #669 (line in Coconut source)
        found = [_glob_one(opts, pattern, path) for pattern in patterns]  #672 (line in Coconut source)
        matched = {name for names, _ in found for name in names}  #673 (line in Coconut source)
        others = list(  #674 (line in Coconut source)
            nub((name for _, names in found for name in names if name not in matched)))  #675 (line in Coconut source)
        return (  #677 (line in Coconut source)
            [names for names, _ in found],  #678 (line in Coconut source)
            Just(others) if opts.includeUnmatched else nothing)  #679 (line in Coconut source)


else:  #658 (line in Coconut source)
    @_coconut_match_params('0 opts, patterns, path', {"opts": 'GlobOptions', "patterns": 'T.List[Pattern]', "path": 'str', "return": '(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])'})  #658 (line in Coconut source)
    def _glob_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #658 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #658 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #658 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #658 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #658 (line in Coconut source)
        if not _coconut_match_check_13:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #664 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #664 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[1]  #664 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #664 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list) or _coconut.isinstance(_coconut_match_temp_145, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_145) == 1):  #664 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_match_temp_145[0]  #664 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_146  #664 (line in Coconut source)
                    if not _coconut_match_kwargs:  #664 (line in Coconut source)
                        _coconut_match_check_13 = True  #664 (line in Coconut source)
            if _coconut_match_check_13:  #664 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #664 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #664 (line in Coconut source)
                path = _coconut_match_set_name_path  #664 (line in Coconut source)
                if not opts.includeUnmatched:  #664 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_145, _coconut.str_like_types)):  #664 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, [pattern], path if not opts.includeUnmatched)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)

                    prefix, rest = commonDirectory(pattern)  #666 (line in Coconut source)
                    return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #667 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_check_13 = False  #664 (line in Coconut source)

        if not _coconut_match_check_13:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #668 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1]  #668 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #668 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 0):  #668 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_148  #668 (line in Coconut source)
                    if not _coconut_match_kwargs:  #668 (line in Coconut source)
                        _coconut_match_check_13 = True  #668 (line in Coconut source)
            if _coconut_match_check_13:  #668 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #668 (line in Coconut source)
                path = _coconut_match_set_name_path  #668 (line in Coconut source)
                if opts.includeUnmatched:  #668 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #668 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, [], path if opts.includeUnmatched)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #668 (line in Coconut source)

                    return ([], Just(_contents(path or _getcwd())))  #669 (line in Coconut source)
                else:  #668 (line in Coconut source)
                    _coconut_match_check_13 = False  #668 (line in Coconut source)

        if not _coconut_match_check_13:  #671 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #671 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("patterns" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #671 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #671 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("patterns")  #671 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #671 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_149  #671 (line in Coconut source)
                _coconut_match_set_name_patterns = _coconut_match_temp_150  #671 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_151  #671 (line in Coconut source)
                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                    _coconut_match_check_13 = True  #671 (line in Coconut source)
            if _coconut_match_check_13:  #671 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #671 (line in Coconut source)
                patterns = _coconut_match_set_name_patterns  #671 (line in Coconut source)
                path = _coconut_match_set_name_path  #671 (line in Coconut source)

                found = [_glob_one(opts, pattern, path) for pattern in patterns]  #672 (line in Coconut source)
                matched = {name for names, _ in found for name in names}  #673 (line in Coconut source)
                others = list(  #674 (line in Coconut source)
                    nub((name for _, names in found for name in names if name not in matched)))  #675 (line in Coconut source)
                return ([names for names, _ in found],  #678 (line in Coconut source)
                    Just(others) if opts.includeUnmatched else nothing)  #679 (line in Coconut source)



        if _coconut_match_check_13 is False:  #658 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_all', _coconut_match_args, _coconut_match_kwargs)  #658 (line in Coconut source)




@_coconut_tco  #683 (line in Coconut source)
def _glob_one(opts: GlobOptions, pattern: Pattern, path: str) -> _Found:  #683 (line in Coconut source)
    drive, rest = _split_drive(pattern)  #684 (line in Coconut source)
    start = (  #685 (line in Coconut source)
        takeDrive(_getcwd())  #686 (line in Coconut source)
        if drive == ""  #687 (line in Coconut source)
        else drive  #688 (line in Coconut source)
        if drive is not None  #689 (line in Coconut source)
        else path or _getcwd())  #690 (line in Coconut source)
    return _coconut_tail_call_of(_glob_in)(opts, _separate(rest), start)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_one)  #683 (line in Coconut source)


def _is_real_directory(path: str) -> bool:  #695 (line in Coconut source)
    return _isdir(path) and (  #695 (line in Coconut source)
        isDrive(path) or not _islink(path.rstrip(_sep)))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_real_directory)  #695 (line in Coconut source)


def _names_in(path: str) -> T.List[str]:  #700 (line in Coconut source)
    """What's in a directory, with . and .. first, or nothing if it can't be read."""  #701 (line in Coconut source)
    try:  #702 (line in Coconut source)
        return [_curdir, _pardir, *sorted(_listdir(path))]  #703 (line in Coconut source)
    except OSError:  #704 (line in Coconut source)
        return []  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #700 (line in Coconut source)


def _contents(path: str) -> T.List[str]:  #708 (line in Coconut source)
    """A directory, and everything in it."""  #709 (line in Coconut source)
    paths = [_join(path, name) for name in _names_in(path)[2:]]  #710 (line in Coconut source)
    directories = list(filter(_is_real_directory, paths))  #711 (line in Coconut source)
    return [  #712 (line in Coconut source)
        path,  #713 (line in Coconut source)
        *(p for p in paths if p not in directories),  #714 (line in Coconut source)
        *flatten(map(_contents, directories))]  #715 (line in Coconut source)


# A pattern is split at its separators into the name of a directory (Dir), a **/ with what's
#  in front of it (AnyDir), or the name of a file (Any), with how many separators there are.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #708 (line in Coconut source)


class _coconut_union__Part(_coconut.union_base):  #723 (line in Coconut source)
    __slots__ = ()  #723 (line in Coconut source)
    if TYPE_CHECKING:  #723 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Any], _coconut.typing.Type[_Dir], _coconut.typing.Type[_AnyDir]], ...]]'  #723 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Part]]'  #723 (line in Coconut source)
    else:  #723 (line in Coconut source)
        _coconut_union_variants = ('_Any', '_Dir', '_AnyDir')  #723 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Part = _coconut.class_named(_coconut_py_str('_Part'))(_coconut_union__Part)  #723 (line in Coconut source)
class _Any(_coconut_union__Part, _coconut.NamedTuple("_Any", [("pattern", 'Pattern')]), _coconut.union_variant):  #724 (line in Coconut source)
    __slots__ = ()  #724 (line in Coconut source)
    _coconut_is_data = True  #724 (line in Coconut source)
    __match_args__ = ('pattern',)  #724 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #724 (line in Coconut source)
    def __eq__(self, other):  #724 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #724 (line in Coconut source)
    def __hash__(self):  #724 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #724 (line in Coconut source)
    if not TYPE_CHECKING:  #724 (line in Coconut source)
        pattern: Pattern  #724 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #724 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #724 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #724 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #724 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #724 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #724 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #724 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #724 (line in Coconut source)
class _Dir(_coconut_union__Part, _coconut.NamedTuple("_Dir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #725 (line in Coconut source)
    __slots__ = ()  #725 (line in Coconut source)
    _coconut_is_data = True  #725 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #725 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #725 (line in Coconut source)
    def __eq__(self, other):  #725 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #725 (line in Coconut source)
    def __hash__(self):  #725 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #725 (line in Coconut source)
    if not TYPE_CHECKING:  #725 (line in Coconut source)
        slashes: int  #725 (line in Coconut source)
        pattern: Pattern  #725 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #725 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #725 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #725 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #725 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #725 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #725 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #725 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #725 (line in Coconut source)
class _AnyDir(_coconut_union__Part, _coconut.NamedTuple("_AnyDir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #726 (line in Coconut source)
    __slots__ = ()  #726 (line in Coconut source)
    _coconut_is_data = True  #726 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #726 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #726 (line in Coconut source)
    def __eq__(self, other):  #726 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #726 (line in Coconut source)
    def __hash__(self):  #726 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #726 (line in Coconut source)
    if not TYPE_CHECKING:  #726 (line in Coconut source)
        slashes: int  #726 (line in Coconut source)
        pattern: Pattern  #726 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #726 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #726 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #726 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #726 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #726 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #726 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #726 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #726 (line in Coconut source)


if TYPE_CHECKING:  #723 (line in Coconut source)
    _Part = _Any | _Dir | _AnyDir  #723 (line in Coconut source)
else:  #723 (line in Coconut source)
    _coconut_union__Part.__union_variants__ = (_Any, _Dir, _AnyDir)  #723 (line in Coconut source)
    _coconut_union__Part.__union__ = _coconut_union__Part  #723 (line in Coconut source)
    _Part = _coconut_union__Part  #723 (line in Coconut source)

@_coconut_tco  #729 (line in Coconut source)
def _separate(pattern: Pattern) -> _coconut.typing.Sequence[_Part]:  #729 (line in Coconut source)
    return _coconut_tail_call_of(_parts)(pattern.unPattern, (), ())  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separate)  #729 (line in Coconut source)


if TYPE_CHECKING:  #732 (line in Coconut source)
    @_coconut_tco  #732 (line in Coconut source)
    def _parts(todo: _coconut.typing.Sequence[Token], name: _coconut.typing.Sequence[Token], done: _coconut.typing.Sequence[_Part]) -> _coconut.typing.Sequence[_Part]:  #732 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #734 (line in Coconut source)
            return (*done, _Any(Pattern(name))) if name else done  #734 (line in Coconut source)
        _coconut_case_item_40 = todo  #735 (line in Coconut source)
        if _coconut.bool():  #735 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_40, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_40, (_coconut.str, _coconut.bytes))  #735 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_40) >= 1  #735 (line in Coconut source)
            _coconut_case_item_41 = _coconut_case_item_40[0]  # pyright: ignore[reportGeneralTypeIssues]  #735 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_41, PathSeparator) or _coconut.isinstance(_coconut_case_item_41, AnyDirectory))  #735 (line in Coconut source)
            _coconut_case_token_0 = _coconut_case_item_41  #735 (line in Coconut source)
            _coconut_case_rest_19 = _coconut.list(_coconut_case_item_40)[1:]  #735 (line in Coconut source)
            after = _dropwhile_slash(_coconut_case_rest_19)  #736 (line in Coconut source)
            make = _AnyDir if (isinstance)(_coconut_case_token_0, AnyDirectory) else _Dir  #737 (line in Coconut source)
            return _parts(  #738 (line in Coconut source)
                after, (), (*done, make(1 + len(_coconut_case_rest_19) - len(after), Pattern(name))))  #739 (line in Coconut source)
        _coconut_case_item_42 = todo  #741 (line in Coconut source)
        if _coconut.bool():  #741 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #741 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_42, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_42, (_coconut.str, _coconut.bytes))  #741 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_42) >= 1  #741 (line in Coconut source)
            _coconut_case_rest_20 = _coconut.list(_coconut_case_item_42)[1:]  #741 (line in Coconut source)
            return _parts(_coconut_case_rest_20, (*name, _coconut_case_token_1), done)  #741 (line in Coconut source)


        raise _coconut.NotImplementedError  #732 (line in Coconut source)
else:  #732 (line in Coconut source)
    @_coconut_tco  #732 (line in Coconut source)
    @_coconut_match_params('1 todo, name, done', {"todo": '_coconut.typing.Sequence[Token]', "name": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[_Part]', "return": '_coconut.typing.Sequence[_Part]'})  #732 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #732 (line in Coconut source)

        def _coconut_mock_6(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #732 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #732 (line in Coconut source)
        while True:  #732 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #732 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #732 (line in Coconut source)

            _coconut_match_iterators_4 = _coconut_match_iterators()  #732 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #732 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #732 (line in Coconut source)
            if not _coconut_match_check_14:  #734 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #734 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[0]  #734 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #734 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #734 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 0):  #734 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_153  #734 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_154  #734 (line in Coconut source)
                        if not _coconut_match_kwargs:  #734 (line in Coconut source)
                            _coconut_match_check_14 = True  #734 (line in Coconut source)
                if _coconut_match_check_14:  #734 (line in Coconut source)
                    name = _coconut_match_set_name_name  #734 (line in Coconut source)
                    done = _coconut_match_set_name_done  #734 (line in Coconut source)
                    if _coconut_match_iterators_4 and not TYPE_CHECKING:  #734 (line in Coconut source)
                        _coconut_match_iterators_4.finish()  #734 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #734 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], name, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #734 (line in Coconut source)

                    return (*done, _Any(Pattern(name))) if name else done  #734 (line in Coconut source)

            if not _coconut_match_check_14:  #735 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #735 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #735 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #735 (line in Coconut source)
                        _coconut_match_temp_155 = _coconut.list(_coconut_match_iterators_4.take(_coconut_match_args[0]))  #735 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #735 (line in Coconut source)
                        _coconut_match_temp_157 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #735 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_155) >= 1:  #735 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_155[0]  #735 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut_match_temp_155[0]  #735 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_156  #735 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_157  #735 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut_match_temp_155[1:]  #735 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159  #735 (line in Coconut source)
                            if not _coconut_match_kwargs:  #735 (line in Coconut source)
                                _coconut_match_check_14 = True  #735 (line in Coconut source)
                if _coconut_match_check_14:  #735 (line in Coconut source)
                    _coconut_match_check_14 = False  #735 (line in Coconut source)
                    if not _coconut_match_check_14:  #735 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_158, PathSeparator):  #735 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut_match_temp_158 if _coconut_type(_coconut_match_temp_158) is PathSeparator and _coconut.len(_coconut_match_temp_158) == 0 else _coconut_match_data_fields(_coconut_match_temp_158, PathSeparator, 'PathSeparator', 0)  #735 (line in Coconut source)
                            if _coconut_match_temp_160 is not None:  #735 (line in Coconut source)
                                _coconut_match_check_14 = True  #735 (line in Coconut source)

                    if not _coconut_match_check_14:  #735 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_match_temp_158  #735 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_161, AnyDirectory):  #735 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut_match_temp_161 if _coconut_type(_coconut_match_temp_161) is AnyDirectory and _coconut.len(_coconut_match_temp_161) == 0 else _coconut_match_data_fields(_coconut_match_temp_161, AnyDirectory, 'AnyDirectory', 0)  #735 (line in Coconut source)
                            if _coconut_match_temp_162 is not None:  #735 (line in Coconut source)
                                _coconut_match_check_14 = True  #735 (line in Coconut source)

                if _coconut_match_check_14:  #735 (line in Coconut source)
                    token = _coconut_match_set_name_token  #735 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #735 (line in Coconut source)
                    name = _coconut_match_set_name_name  #735 (line in Coconut source)
                    done = _coconut_match_set_name_done  #735 (line in Coconut source)
                    if _coconut_match_iterators_4 and not TYPE_CHECKING:  #735 (line in Coconut source)
                        _coconut_match_iterators_4.finish()  #735 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #735 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(PathSeparator() or AnyDirectory()) as token, *rest], name, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #735 (line in Coconut source)

                    after = _dropwhile_slash(rest)  #736 (line in Coconut source)
                    make = _AnyDir if (isinstance)(token, AnyDirectory) else _Dir  #737 (line in Coconut source)
                    try:  #738 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #738 (line in Coconut source)
                    except _coconut.NameError:  #738 (line in Coconut source)
                        _coconut_tre_check_0 = False  #738 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #738 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(  #738 (line in Coconut source)
                            after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #739 (line in Coconut source)
                        continue  #738 (line in Coconut source)
                    else:  #738 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(  #738 (line in Coconut source)
                            after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #739 (line in Coconut source)


            if not _coconut_match_check_14:  #741 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #741 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #741 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #741 (line in Coconut source)
                        _coconut_match_temp_163 = _coconut.list(_coconut_match_iterators_4.take(_coconut_match_args[0]))  #741 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #741 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #741 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_163) >= 1:  #741 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_163[0]  #741 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_164  #741 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_165  #741 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_163[1:]  #741 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_166  #741 (line in Coconut source)
                            if not _coconut_match_kwargs:  #741 (line in Coconut source)
                                _coconut_match_check_14 = True  #741 (line in Coconut source)
                if _coconut_match_check_14:  #741 (line in Coconut source)
                    token = _coconut_match_set_name_token  #741 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #741 (line in Coconut source)
                    name = _coconut_match_set_name_name  #741 (line in Coconut source)
                    done = _coconut_match_set_name_done  #741 (line in Coconut source)
                    if _coconut_match_iterators_4 and not TYPE_CHECKING:  #741 (line in Coconut source)
                        _coconut_match_iterators_4.finish()  #741 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #741 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([token, *rest], name, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #741 (line in Coconut source)

                    try:  #741 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #741 (line in Coconut source)
                    except _coconut.NameError:  #741 (line in Coconut source)
                        _coconut_tre_check_0 = False  #741 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #741 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(rest, (*name, token), done)  #741 (line in Coconut source)
                        continue  #741 (line in Coconut source)
                    else:  #741 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(rest, (*name, token), done)  #741 (line in Coconut source)




            if _coconut_match_check_14 is False:  #732 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #732 (line in Coconut source)
            return None  #732 (line in Coconut source)

    _coconut_recursive_func_7 = _parts  #732 (line in Coconut source)



def _unseparate(parts: _coconut.typing.Sequence[_Part]) -> Pattern:  #744 (line in Coconut source)
    return Pattern(  #744 (line in Coconut source)
        tuple(flatten(map(_part_tokens, parts))))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseparate)  #744 (line in Coconut source)


if TYPE_CHECKING:  #749 (line in Coconut source)
    def _part_tokens(part: _Part) -> _coconut.typing.Sequence[Token]:  #749 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #749 (line in Coconut source)
            if _coconut.isinstance(part, _Any) or _coconut.isinstance(part, _Dir) or _coconut.isinstance(part, _AnyDir):  #749 (line in Coconut source)
                pass  #749 (line in Coconut source)
            else:  #749 (line in Coconut source)
                _coconut.match_must_be_total(part)  #749 (line in Coconut source)
        if _coconut.isinstance(part, _Any):  #751 (line in Coconut source)
            _coconut_case_pattern_2 = part.pattern  #751 (line in Coconut source)
            return _coconut_case_pattern_2.unPattern  #751 (line in Coconut source)
        if _coconut.isinstance(part, _Dir):  #752 (line in Coconut source)
            _coconut_case_slashes_0 = part.slashes  #752 (line in Coconut source)
            _coconut_case_pattern_3 = part.pattern  #752 (line in Coconut source)
            return [*_coconut_case_pattern_3.unPattern, *[PathSeparator(),] * _coconut_case_slashes_0]  #752 (line in Coconut source)
        if _coconut.isinstance(part, _AnyDir):  #753 (line in Coconut source)
            _coconut_case_slashes_1 = part.slashes  #754 (line in Coconut source)
            _coconut_case_pattern_4 = part.pattern  #754 (line in Coconut source)
            return [*_coconut_case_pattern_4.unPattern, AnyDirectory(), *[PathSeparator(),] * (_coconut_case_slashes_1 - 1)]  #754 (line in Coconut source)


        raise _coconut.NotImplementedError  #749 (line in Coconut source)
else:  #749 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": '_Part', "return": '_coconut.typing.Sequence[Token]'})  #749 (line in Coconut source)
    def _part_tokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #749 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #749 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #749 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #749 (line in Coconut source)
        if not _coconut_match_check_15:  #751 (line in Coconut source)
            if _coconut_match_args_len == 1:  #751 (line in Coconut source)
                _coconut_match_temp_167 = _coconut_match_args[0]  #751 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_167, _Any):  #751 (line in Coconut source)
                    _coconut_match_temp_168 = _coconut_match_temp_167 if _coconut_type(_coconut_match_temp_167) is _Any and _coconut.len(_coconut_match_temp_167) == 1 else _coconut_match_data_fields(_coconut_match_temp_167, _Any, '_Any', 1)  #751 (line in Coconut source)
                    if _coconut_match_temp_168 is not None:  #751 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_168[0]  #751 (line in Coconut source)
                        if not _coconut_match_kwargs:  #751 (line in Coconut source)
                            _coconut_match_check_15 = True  #751 (line in Coconut source)
            if _coconut_match_check_15:  #751 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #751 (line in Coconut source)

                return pattern.unPattern  #751 (line in Coconut source)

        if not _coconut_match_check_15:  #752 (line in Coconut source)
            if _coconut_match_args_len == 1:  #752 (line in Coconut source)
                _coconut_match_temp_169 = _coconut_match_args[0]  #752 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_169, _Dir):  #752 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_match_temp_169 if _coconut_type(_coconut_match_temp_169) is _Dir and _coconut.len(_coconut_match_temp_169) == 2 else _coconut_match_data_fields(_coconut_match_temp_169, _Dir, '_Dir', 2)  #752 (line in Coconut source)
                    if _coconut_match_temp_170 is not None:  #752 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_170[0]  #752 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_170[1]  #752 (line in Coconut source)
                        if not _coconut_match_kwargs:  #752 (line in Coconut source)
                            _coconut_match_check_15 = True  #752 (line in Coconut source)
            if _coconut_match_check_15:  #752 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #752 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #752 (line in Coconut source)

                return [*pattern.unPattern, *[PathSeparator(),] * slashes]  #752 (line in Coconut source)

        if not _coconut_match_check_15:  #753 (line in Coconut source)
            if _coconut_match_args_len == 1:  #753 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_match_args[0]  #753 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_171, _AnyDir):  #753 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_match_temp_171 if _coconut_type(_coconut_match_temp_171) is _AnyDir and _coconut.len(_coconut_match_temp_171) == 2 else _coconut_match_data_fields(_coconut_match_temp_171, _AnyDir, '_AnyDir', 2)  #753 (line in Coconut source)
                    if _coconut_match_temp_172 is not None:  #753 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_172[0]  #753 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_172[1]  #753 (line in Coconut source)
                        if not _coconut_match_kwargs:  #753 (line in Coconut source)
                            _coconut_match_check_15 = True  #753 (line in Coconut source)
            if _coconut_match_check_15:  #753 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #753 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #753 (line in Coconut source)

                return [*pattern.unPattern, AnyDirectory(), *[PathSeparator(),] * (slashes - 1)]  #754 (line in Coconut source)



        if _coconut_match_check_15 is False:  #749 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_tokens', _coconut_match_args, _coconut_match_kwargs)  #749 (line in Coconut source)




def _literal_text(tokens: _coconut.typing.Sequence[Token]) -> str:  #758 (line in Coconut source)
    return "".join((token.text if (isinstance)(token, Literal) else _sep for token in tokens))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal_text)  #758 (line in Coconut source)


def _split_drive(pattern: Pattern) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], Pattern]):  #762 (line in Coconut source)
    """The drive that a pattern begins with, which is "" for the current one."""  #763 (line in Coconut source)
    literal, rest = span((_coconut_complex_partial(isinstance, {1: (Literal, PathSeparator)}, 2, ())), pattern.unPattern)  #764 (line in Coconut source)
    drive, path = splitDrive(_literal_text(list(literal)))  #765 (line in Coconut source)
    return (  #766 (line in Coconut source)
        (drive, (_joined_pattern)(Pattern((*map(_plain, path), *rest)))) if drive  #767 (line in Coconut source)
        else ("", pattern) if path and isPathSeparator(path[0])  #768 (line in Coconut source)
        else (None, pattern))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_drive)  #762 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def _joined_pattern(pattern: Pattern) -> Pattern:  #773 (line in Coconut source)
    return _coconut_tail_call_of(_optimize)(pattern.unPattern)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_pattern)  #773 (line in Coconut source)


def commonDirectory(pattern: _coconut.typing.Union[Pattern, str]) -> (_coconut.typing.Tuple[str, Pattern]):  #776 (line in Coconut source)
    """
    commonDirectory :: Pattern -> (FilePath, Pattern)
    -- the directory that everything that matches is in, and the rest of the pattern
    """  #780 (line in Coconut source)
    _coconut_where_parts_0 = _separate(_compiled(pattern))  #785 (line in Coconut source)
    _coconut_where_literal_0 = list(  #786 (line in Coconut source)
        takewhile(lambda part: (isinstance)(part, _Dir) and isLiteral(part.pattern), _coconut_where_parts_0))  #787 (line in Coconut source)
    _coconut_where_rest_0 = _coconut_where_parts_0[len(_coconut_where_literal_0):]  #789 (line in Coconut source)


    return (  #781 (line in Coconut source)
        _join("", *(_literal_text(_part_tokens(part)) for part in _coconut_where_literal_0)),  #782 (line in Coconut source)
        _unseparate(_coconut_where_rest_0))  #783 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonDirectory)  #776 (line in Coconut source)


if TYPE_CHECKING:  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    def _glob_in(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], path: str) -> _Found:  #792 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #792 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #795 (line in Coconut source)
            return ([path + _sep,], [])  #795 (line in Coconut source)
        return _together(  #797 (line in Coconut source)
            (_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #798 (line in Coconut source)


else:  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    @_coconut_match_params('0 opts, parts, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "path": 'str', "return": '_Found'})  #792 (line in Coconut source)
    def _glob_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #792 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #792 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #792 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #792 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #792 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #792 (line in Coconut source)
        if not _coconut_match_check_16:  #795 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #795 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #795 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_args[1]  #795 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #795 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list) or _coconut.isinstance(_coconut_match_temp_173, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_173) == 0):  #795 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_174  #795 (line in Coconut source)
                    if not _coconut_match_kwargs:  #795 (line in Coconut source)
                        _coconut_match_check_16 = True  #795 (line in Coconut source)
            if _coconut_match_check_16:  #795 (line in Coconut source)
                path = _coconut_match_set_name_path  #795 (line in Coconut source)
                if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_173, _coconut.str_like_types)):  #795 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #795 (line in Coconut source)

                return ([path + _sep,], [])  #795 (line in Coconut source)

        if not _coconut_match_check_16:  #796 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #796 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #796 (line in Coconut source)
                _coconut_match_temp_175 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #796 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #796 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #796 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_175  #796 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_176  #796 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_177  #796 (line in Coconut source)
                if not _coconut_match_kwargs:  #796 (line in Coconut source)
                    _coconut_match_check_16 = True  #796 (line in Coconut source)
            if _coconut_match_check_16:  #796 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #796 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #796 (line in Coconut source)
                path = _coconut_match_set_name_path  #796 (line in Coconut source)

                return _coconut_tail_call_of(_together)(  #797 (line in Coconut source)
                    (_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #798 (line in Coconut source)



        if _coconut_match_check_16 is False:  #792 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_in', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)




def _together(found: _coconut.typing.Iterable[_Found]) -> _Found:  #802 (line in Coconut source)
    _coconut_where_kept_0 = list(found)  #805 (line in Coconut source)
    _coconut_where_matched_0, _coconut_where_others_0 = map(_coconut.operator.itemgetter((0)), _coconut_where_kept_0), map(_coconut.operator.itemgetter((1)), _coconut_where_kept_0)  #806 (line in Coconut source)


    return (list(flatten(_coconut_where_matched_0)), list(flatten(_coconut_where_others_0)))  #803 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #802 (line in Coconut source)


if TYPE_CHECKING:  #809 (line in Coconut source)
    @_coconut_tco  #809 (line in Coconut source)
    def _glob_name(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], name: str, path: str) -> _Found:  #809 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1 and _coconut.bool():  #811 (line in Coconut source)
            _coconut_case_item_43 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #811 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_43, _Any)  #811 (line in Coconut source)
            _coconut_case_pattern_5 = _coconut_case_item_43.pattern  #811 (line in Coconut source)
            return (  #812 (line in Coconut source)
                ([path,], [])  #813 (line in Coconut source)
                if matchWith(opts.matchOptions, _coconut_case_pattern_5, name)  #814 (line in Coconut source)
                else _not_matched(opts, name, path))  #815 (line in Coconut source)
        _coconut_case_item_44 = parts  #817 (line in Coconut source)
        if _coconut.bool():  #817 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_44, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_44, (_coconut.str, _coconut.bytes))  #817 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_44) >= 1  #817 (line in Coconut source)
            _coconut_case_item_45 = _coconut_case_item_44[0]  # pyright: ignore[reportGeneralTypeIssues]  #817 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_45, _Dir)  #817 (line in Coconut source)
            _coconut_case_slashes_2 = _coconut_case_item_45.slashes  #818 (line in Coconut source)
            _coconut_case_pattern_6 = _coconut_case_item_45.pattern  #818 (line in Coconut source)
            _coconut_case_rest_21 = _coconut.list(_coconut_case_item_44)[1:]  #818 (line in Coconut source)
            return (_glob_in(opts, _coconut_case_rest_21, path + _sep * (_coconut_case_slashes_2 if _coconut_case_rest_21 else _coconut_case_slashes_2 - 1))  #818 (line in Coconut source)
                if _is_real_directory(path) and matchWith(opts.matchOptions, _coconut_case_pattern_6, name)  #819 (line in Coconut source)
                else _not_matched(opts, name, path))  #820 (line in Coconut source)
        _coconut_case_item_46 = parts  #822 (line in Coconut source)
        if _coconut.bool():  #822 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_46, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_46, (_coconut.str, _coconut.bytes))  #822 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_46) >= 1  #822 (line in Coconut source)
            _coconut_case_item_47 = _coconut_case_item_46[0]  # pyright: ignore[reportGeneralTypeIssues]  #822 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_47, _AnyDir)  #824 (line in Coconut source)
            _coconut_case_slashes_3 = _coconut_case_item_47.slashes  #824 (line in Coconut source)
            _coconut_case_pattern_7 = _coconut_case_item_47.pattern  #824 (line in Coconut source)
            _coconut_case_rest_22 = _coconut.list(_coconut_case_item_46)[1:]  #826 (line in Coconut source)
            if name not in (_curdir, _pardir):  #826 (line in Coconut source)
                matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(_coconut_case_rest_22))  #828 (line in Coconut source)
                starts = (  #829 (line in Coconut source)
                    not _coconut_case_pattern_7.unPattern and (  #830 (line in Coconut source)
                        opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #831 (line in Coconut source)
                    or matchWith(  #833 (line in Coconut source)
                        opts.matchOptions,  #834 (line in Coconut source)
                        Pattern((*_coconut_case_pattern_7.unPattern, AnyNonPathSeparator())),  #835 (line in Coconut source)
                        name))  #836 (line in Coconut source)
                return (  #839 (line in Coconut source)
                    _not_matched(opts, name, path) if not starts  #840 (line in Coconut source)
                    else _glob_under(  #841 (line in Coconut source)
                        opts, _coconut_case_slashes_3, _coconut_case_rest_22, matches, name, path  #842 (line in Coconut source)
                    ) if _is_real_directory(path)  #843 (line in Coconut source)
                    else ([takeDirectory(path) + _sep * _coconut_case_slashes_3 + name,], []) if matches(name)  #844 (line in Coconut source)
                    else _not_matched(opts, name, path))  #845 (line in Coconut source)
        return _not_matched(opts, name, path)  #847 (line in Coconut source)


else:  #809 (line in Coconut source)
    @_coconut_tco  #809 (line in Coconut source)
    @_coconut_match_params('2 opts, parts, name, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "name": 'str', "path": 'str', "return": '_Found'})  #809 (line in Coconut source)
    def _glob_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #809 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #809 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #809 (line in Coconut source)

        _coconut_match_iterators_5 = _coconut_match_iterators()  #809 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #809 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #809 (line in Coconut source)
        if not _coconut_match_check_17:  #811 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #811 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #811 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #811 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_args[1]  #811 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #811 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #811 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list) or _coconut.isinstance(_coconut_match_temp_178, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_178) == 1):  #811 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_temp_178[0]  #811 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_179  #811 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_180  #811 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_181, _Any):  #811 (line in Coconut source)
                        _coconut_match_temp_182 = _coconut_match_temp_181 if _coconut_type(_coconut_match_temp_181) is _Any and _coconut.len(_coconut_match_temp_181) == 1 else _coconut_match_data_fields(_coconut_match_temp_181, _Any, '_Any', 1)  #811 (line in Coconut source)
                        if _coconut_match_temp_182 is not None:  #811 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_182[0]  #811 (line in Coconut source)
                            if not _coconut_match_kwargs:  #811 (line in Coconut source)
                                _coconut_match_check_17 = True  #811 (line in Coconut source)
            if _coconut_match_check_17:  #811 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #811 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #811 (line in Coconut source)
                name = _coconut_match_set_name_name  #811 (line in Coconut source)
                path = _coconut_match_set_name_path  #811 (line in Coconut source)
                if _coconut_match_iterators_5 and not TYPE_CHECKING:  #811 (line in Coconut source)
                    _coconut_match_iterators_5.finish()  #811 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_178, _coconut.str_like_types)):  #811 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, [_Any(pattern)], name, path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #811 (line in Coconut source)

                if matchWith(opts.matchOptions, pattern, name):  #814 (line in Coconut source)
                    return ([path,], [])  #814 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #815 (line in Coconut source)

        if not _coconut_match_check_17:  #817 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #817 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #817 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #817 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #817 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut.list(_coconut_match_iterators_5.take(_coconut_match_args[1]))  #817 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #817 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #817 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_183) >= 1:  #817 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_match_temp_183[0]  #817 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_184  #817 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_185  #817 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_186, _Dir):  #817 (line in Coconut source)
                            _coconut_match_temp_187 = _coconut_match_temp_186 if _coconut_type(_coconut_match_temp_186) is _Dir and _coconut.len(_coconut_match_temp_186) == 2 else _coconut_match_data_fields(_coconut_match_temp_186, _Dir, '_Dir', 2)  #817 (line in Coconut source)
                            _coconut_match_temp_188 = _coconut_match_temp_183[1:]  #817 (line in Coconut source)
                            if _coconut_match_temp_187 is not None:  #817 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_187[0]  #817 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_187[1]  #817 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_188  #817 (line in Coconut source)
                                if not _coconut_match_kwargs:  #817 (line in Coconut source)
                                    _coconut_match_check_17 = True  #817 (line in Coconut source)
            if _coconut_match_check_17:  #817 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #817 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #817 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #817 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #817 (line in Coconut source)
                name = _coconut_match_set_name_name  #817 (line in Coconut source)
                path = _coconut_match_set_name_path  #817 (line in Coconut source)
                if _coconut_match_iterators_5 and not TYPE_CHECKING:  #817 (line in Coconut source)
                    _coconut_match_iterators_5.finish()  #817 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #817 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, [_Dir(slashes, pattern), *rest], name, path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #817 (line in Coconut source)

                if _is_real_directory(path) and matchWith(opts.matchOptions, pattern, name):  #819 (line in Coconut source)
                    return _coconut_tail_call_of(_glob_in)(opts, rest, path + _sep * (slashes if rest else slashes - 1))  #818 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #820 (line in Coconut source)

        if not _coconut_match_check_17:  #822 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #822 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #822 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #822 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #822 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut.list(_coconut_match_iterators_5.take(_coconut_match_args[1]))  #822 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #822 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #822 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_189) >= 1:  #822 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_temp_189[0]  #822 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_190  #822 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_191  #822 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_192, _AnyDir):  #822 (line in Coconut source)
                            _coconut_match_temp_193 = _coconut_match_temp_192 if _coconut_type(_coconut_match_temp_192) is _AnyDir and _coconut.len(_coconut_match_temp_192) == 2 else _coconut_match_data_fields(_coconut_match_temp_192, _AnyDir, '_AnyDir', 2)  #822 (line in Coconut source)
                            _coconut_match_temp_194 = _coconut_match_temp_189[1:]  #822 (line in Coconut source)
                            if _coconut_match_temp_193 is not None:  #822 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_193[0]  #822 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_193[1]  #822 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_194  #822 (line in Coconut source)
                                if not _coconut_match_kwargs:  #822 (line in Coconut source)
                                    _coconut_match_check_17 = True  #822 (line in Coconut source)
            if _coconut_match_check_17:  #822 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #822 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #822 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #822 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #822 (line in Coconut source)
                name = _coconut_match_set_name_name  #822 (line in Coconut source)
                path = _coconut_match_set_name_path  #822 (line in Coconut source)
                if name not in (_curdir, _pardir):  #826 (line in Coconut source)
                    if _coconut_match_iterators_5 and not TYPE_CHECKING:  #822 (line in Coconut source)
                        _coconut_match_iterators_5.finish()  #822 (line in Coconut source)
                    if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #822 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, [_AnyDir(slashes, pattern), *rest], name, path if name not in (_curdir, _pardir))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #822 (line in Coconut source)

                    matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(rest))  #828 (line in Coconut source)
                    starts = (  #829 (line in Coconut source)
                        not pattern.unPattern and (  #830 (line in Coconut source)
                            opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #831 (line in Coconut source)
                        or matchWith(  #833 (line in Coconut source)
                            opts.matchOptions,  #834 (line in Coconut source)
                            Pattern((*pattern.unPattern, AnyNonPathSeparator())),  #835 (line in Coconut source)
                            name))  #836 (line in Coconut source)
                    if not starts:  #840 (line in Coconut source)
                        return _coconut_tail_call_of(_not_matched)(opts, name, path)  #840 (line in Coconut source)
                    if _is_real_directory(path):  #843 (line in Coconut source)
                        return _coconut_tail_call_of(_glob_under)(  #841 (line in Coconut source)
                                opts, slashes, rest, matches, name, path)  #842 (line in Coconut source)
                    if matches(name):  #844 (line in Coconut source)
                        return ([takeDirectory(path) + _sep * slashes + name,], [])  #844 (line in Coconut source)
                    return _coconut_tail_call_of(_not_matched)(opts, name, path)  #844 (line in Coconut source)
                else:  #826 (line in Coconut source)
                    _coconut_match_check_17 = False  #822 (line in Coconut source)

        if not _coconut_match_check_17:  #847 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #847 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #847 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #847 (line in Coconut source)
                _coconut_match_temp_195 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #847 (line in Coconut source)
                _coconut_match_temp_196 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #847 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_195  #847 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_196  #847 (line in Coconut source)
                if not _coconut_match_kwargs:  #847 (line in Coconut source)
                    _coconut_match_check_17 = True  #847 (line in Coconut source)
            if _coconut_match_check_17:  #847 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #847 (line in Coconut source)
                name = _coconut_match_set_name_name  #847 (line in Coconut source)
                path = _coconut_match_set_name_path  #847 (line in Coconut source)
                if _coconut_match_iterators_5 and not TYPE_CHECKING:  #847 (line in Coconut source)
                    _coconut_match_iterators_5.finish()  #847 (line in Coconut source)

                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #847 (line in Coconut source)



        if _coconut_match_check_17 is False:  #809 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_name', _coconut_match_args, _coconut_match_kwargs)  #809 (line in Coconut source)




def _glob_under(  #850 (line in Coconut source)
    opts: GlobOptions,  #851 (line in Coconut source)
    slashes: int,  #852 (line in Coconut source)
    rest: _coconut.typing.Sequence[_Part],  #853 (line in Coconut source)
    matches: _coconut.typing.Callable[[str], bool],  #854 (line in Coconut source)
    name: str,  #855 (line in Coconut source)
    path: str  #856 (line in Coconut source)
    ) -> _Found:  #857 (line in Coconut source)
    """What a **/ finds in a directory."""  #858 (line in Coconut source)
    contents = _contents(path)  #859 (line in Coconut source)
    if not rest:  #860 (line in Coconut source)
        return ([path + _sep * slashes,], contents[1:])  #861 (line in Coconut source)
    before = len(path) - len(name)  #862 (line in Coconut source)

    def suffix_at(found: str) -> _coconut.typing.Optional[int]:  #864 (line in Coconut source)
        """Where what's after the **/ begins."""  #865 (line in Coconut source)
        return next((  #866 (line in Coconut source)
            at  #867 (line in Coconut source)
            for at in _name_starts(opts.matchOptions.matchDotsImplicitly, found, before)  #868 (line in Coconut source)
            if matches(found[at:]))  #869 (line in Coconut source)
            , None)  #870 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffix_at, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #864 (line in Coconut source)


    places = [(found, suffix_at(found)) for found in contents]  #872 (line in Coconut source)
    return ([  #873 (line in Coconut source)
            found[:at] + _sep * (slashes - 1) + found[at:]  #875 (line in Coconut source)
            for found, at in places  #876 (line in Coconut source)
            if at is not None],  #877 (line in Coconut source)
        [found for found, at in places if at is None])  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_under)  #850 (line in Coconut source)


def _not_matched(opts: GlobOptions, name: str, path: str) -> _Found:  #883 (line in Coconut source)
    return ([], [] if not opts.includeUnmatched or name in (_curdir, _pardir)  #885 (line in Coconut source)
        else _contents(path) if _is_real_directory(path)  #886 (line in Coconut source)
        else [path,])  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_matched)  #883 (line in Coconut source)


__all__ = [  #891 (line in Coconut source)
    "Token",  #892 (line in Coconut source)
    "Pattern",  #893 (line in Coconut source)
    "CompOptions",  #894 (line in Coconut source)
    "compDefault",  #895 (line in Coconut source)
    "compPosix",  #896 (line in Coconut source)
    "tryCompileWith",  #897 (line in Coconut source)
    "compileWith",  #898 (line in Coconut source)
    "compile",  #899 (line in Coconut source)
    "decompile",  #900 (line in Coconut source)
    "isLiteral",  #901 (line in Coconut source)
    "simplify",  #902 (line in Coconut source)
    "MatchOptions",  #903 (line in Coconut source)
    "matchPosix",  #904 (line in Coconut source)
    "matchDefault",  #905 (line in Coconut source)
    "match",  #906 (line in Coconut source)
    "matchWith",  #907 (line in Coconut source)
    "GlobOptions",  #908 (line in Coconut source)
    "globDefault",  #909 (line in Coconut source)
    "glob",  #910 (line in Coconut source)
    "globDir1",  #911 (line in Coconut source)
    "globDir",  #912 (line in Coconut source)
    "globDirWith",  #913 (line in Coconut source)
    "commonDirectory",  #914 (line in Coconut source)
    "CharOrRange",  #915 (line in Coconut source)
    "Literal",  #916 (line in Coconut source)
    "PathSeparator",  #917 (line in Coconut source)
    "NonPathSeparator",  #918 (line in Coconut source)
    "CharRange",  #919 (line in Coconut source)
    "OpenRange",  #920 (line in Coconut source)
    "AnyNonPathSeparator",  #921 (line in Coconut source)
    "AnyDirectory",  #922 (line in Coconut source)
    "Unmatchable"]  #923 (line in Coconut source)
