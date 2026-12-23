#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfadce12f

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)
from os import curdir as _curdir  #26 (line in Coconut source)
from os import getcwd as _getcwd  #26 (line in Coconut source)
from os import listdir as _listdir  #26 (line in Coconut source)
from os import pardir as _pardir  #26 (line in Coconut source)
from os import sep as _sep  #26 (line in Coconut source)
from os.path import isdir as _isdir  #27 (line in Coconut source)
from os.path import islink as _islink  #27 (line in Coconut source)
from os.path import join as _join  #27 (line in Coconut source)

from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.show import ShowS  #31 (line in Coconut source)
from prelude.base.show import show  #31 (line in Coconut source)
from prelude.base.show import showParen  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Data.List import groupBy  #33 (line in Coconut source)
from prelude.Data.List import nub  #33 (line in Coconut source)
from prelude.Data.List import span  #33 (line in Coconut source)
from prelude.System.FilePath import isDrive  #34 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #34 (line in Coconut source)
from prelude.System.FilePath import splitDrive  #34 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #34 (line in Coconut source)
from prelude.System.FilePath import takeDrive  #34 (line in Coconut source)
from prelude.util import readable_function  #35 (line in Coconut source)


# Patterns:


#: -- what a [] matches: a character, or a range of them (Haskell's Either Char (Char, Char))
if TYPE_CHECKING:  #42 (line in Coconut source)
    CharOrRange = _coconut.TypeAliasType("CharOrRange", '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str])]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    CharOrRange = _coconut_type_alias('CharOrRange', '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str])]', _coconut.globals())  #42 (line in Coconut source)



class _coconut_union_Token(_coconut.union_base):  #45 (line in Coconut source)
    """A part of a pattern."""  #46 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Literal], _coconut.typing.Type[PathSeparator], _coconut.typing.Type[NonPathSeparator], _coconut.typing.Type[CharRange], _coconut.typing.Type[OpenRange], _coconut.typing.Type[AnyNonPathSeparator], _coconut.typing.Type[AnyDirectory], _coconut.typing.Type[Unmatchable]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Literal', 'PathSeparator', 'NonPathSeparator', 'CharRange', 'OpenRange', 'AnyNonPathSeparator', 'AnyDirectory', 'Unmatchable')  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #45 (line in Coconut source)
class Literal(_coconut_union_Token, _coconut.typing.NamedTuple("Literal", [("text", 'str')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('text',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        text: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #47 (line in Coconut source)
class PathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("PathSeparator", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class NonPathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("NonPathSeparator", ()), _coconut.union_variant):  # ?  #49 (line in Coconut source)
    __slots__ = ()  # ?  #49 (line in Coconut source)
    _coconut_is_data = True  # ?  #49 (line in Coconut source)
    __match_args__ = ()  # ?  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ?  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ?  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ?  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ?  #49 (line in Coconut source)
    def __eq__(self, other):  # ?  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # ?  #49 (line in Coconut source)
    def __hash__(self):  # ?  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # ?  #49 (line in Coconut source)
    if not TYPE_CHECKING:  # ?  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ?  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ?  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ?  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ?  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ?  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ?  #49 (line in Coconut source)

class CharRange(_coconut_union_Token, _coconut.typing.NamedTuple("CharRange", [("included", 'bool'), ("ranges", '_coconut.typing.Sequence[CharOrRange]')]), _coconut.union_variant):  # []  #50 (line in Coconut source)
    __slots__ = ()  # []  #50 (line in Coconut source)
    _coconut_is_data = True  # []  #50 (line in Coconut source)
    __match_args__ = ('included', 'ranges')  # []  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # []  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # []  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # []  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # []  #50 (line in Coconut source)
    def __eq__(self, other):  # []  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # []  #50 (line in Coconut source)
    def __hash__(self):  # []  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # []  #50 (line in Coconut source)
    if not TYPE_CHECKING:  # []  #50 (line in Coconut source)
        included: bool  # []  #50 (line in Coconut source)
        ranges: _coconut.typing.Sequence[CharOrRange]  # []  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # []  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # []  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # []  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # []  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # []  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (included, ranges,) = _coconut.data_field_getters(2)  # []  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # []  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('included', 'ranges'))  # []  #50 (line in Coconut source)
class OpenRange(_coconut_union_Token, _coconut.typing.NamedTuple("OpenRange", [("low", '_coconut.typing.Optional[str]'), ("high", '_coconut.typing.Optional[str]')]), _coconut.union_variant):  # <>  #51 (line in Coconut source)
    __slots__ = ()  # <>  #51 (line in Coconut source)
    _coconut_is_data = True  # <>  #51 (line in Coconut source)
    __match_args__ = ('low', 'high')  # <>  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # <>  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # <>  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # <>  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # <>  #51 (line in Coconut source)
    def __eq__(self, other):  # <>  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # <>  #51 (line in Coconut source)
    def __hash__(self):  # <>  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # <>  #51 (line in Coconut source)
    if not TYPE_CHECKING:  # <>  #51 (line in Coconut source)
        low: _coconut.typing.Optional[str]  # <>  #51 (line in Coconut source)
        high: _coconut.typing.Optional[str]  # <>  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # <>  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # <>  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # <>  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # <>  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # <>  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  # <>  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # <>  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  # <>  #51 (line in Coconut source)
class AnyNonPathSeparator(_coconut_union_Token, _coconut.collections.namedtuple("AnyNonPathSeparator", ()), _coconut.union_variant):  # *  #52 (line in Coconut source)
    __slots__ = ()  # *  #52 (line in Coconut source)
    _coconut_is_data = True  # *  #52 (line in Coconut source)
    __match_args__ = ()  # *  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # *  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # *  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # *  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # *  #52 (line in Coconut source)
    def __eq__(self, other):  # *  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # *  #52 (line in Coconut source)
    def __hash__(self):  # *  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # *  #52 (line in Coconut source)
    if not TYPE_CHECKING:  # *  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # *  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # *  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # *  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # *  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # *  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # *  #52 (line in Coconut source)

class AnyDirectory(_coconut_union_Token, _coconut.collections.namedtuple("AnyDirectory", ()), _coconut.union_variant):  # **/  #53 (line in Coconut source)
    __slots__ = ()  # **/  #53 (line in Coconut source)
    _coconut_is_data = True  # **/  #53 (line in Coconut source)
    __match_args__ = ()  # **/  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # **/  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # **/  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # **/  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # **/  #53 (line in Coconut source)
    def __eq__(self, other):  # **/  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # **/  #53 (line in Coconut source)
    def __hash__(self):  # **/  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # **/  #53 (line in Coconut source)
    if not TYPE_CHECKING:  # **/  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # **/  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # **/  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # **/  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # **/  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # **/  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # **/  #53 (line in Coconut source)

class Unmatchable(_coconut_union_Token, _coconut.collections.namedtuple("Unmatchable", ()), _coconut.union_variant):  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    __slots__ = ()  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    _coconut_is_data = True  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    __match_args__ = ()  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    def __eq__(self, other):  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    def __hash__(self):  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
    if not TYPE_CHECKING:  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # [/], or [.] at the beginning of a name  #54 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    Token = Literal | PathSeparator | NonPathSeparator | CharRange | OpenRange | AnyNonPathSeparator | AnyDirectory | Unmatchable  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (Literal, PathSeparator, NonPathSeparator, CharRange, OpenRange, AnyNonPathSeparator, AnyDirectory, Unmatchable)  #45 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #45 (line in Coconut source)
    Token = _coconut_union_Token  #45 (line in Coconut source)

class Pattern(_coconut.typing.NamedTuple("Pattern", [("unPattern", '_coconut.typing.Sequence[Token]')])):  #57 (line in Coconut source)
    """
    data Pattern
    -- made with compile, or from other patterns with (<>)
    """  #61 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('unPattern',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        unPattern: _coconut.typing.Sequence[Token]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPattern,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self, other: Pattern) -> Pattern:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_optimize)([*self.unPattern, *other.unPattern])  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __mempty__() -> Pattern:  #66 (line in Coconut source)
        return Pattern(())  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #68 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, lambda rest: f"compile {show(decompile(self))}{rest}")  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPattern',))  #69 (line in Coconut source)

class CompOptions(_coconut.typing.NamedTuple("CompOptions", [("characterClasses", 'bool'), ("characterRanges", 'bool'), ("numberRanges", 'bool'), ("wildcards", 'bool'), ("recursiveWildcards", 'bool'), ("pathSepInRanges", 'bool'), ("errorRecovery", 'bool')])):  #72 (line in Coconut source)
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
    """  #91 (line in Coconut source)


#: compDefault :: CompOptions
#: -- everything there is
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('characterClasses', 'characterRanges', 'numberRanges', 'wildcards', 'recursiveWildcards', 'pathSepInRanges', 'errorRecovery')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        characterClasses: bool  #72 (line in Coconut source)
        characterRanges: bool  #72 (line in Coconut source)
        numberRanges: bool  #72 (line in Coconut source)
        wildcards: bool  #72 (line in Coconut source)
        recursiveWildcards: bool  #72 (line in Coconut source)
        pathSepInRanges: bool  #72 (line in Coconut source)
        errorRecovery: bool  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (characterClasses, characterRanges, numberRanges, wildcards, recursiveWildcards, pathSepInRanges, errorRecovery,) = _coconut.data_field_getters(7)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    def __new__(cls,  #72 (line in Coconut source)
        characterClasses: bool=True,  #73 (line in Coconut source)
        characterRanges: bool=True,  #74 (line in Coconut source)
        numberRanges: bool=True,  #75 (line in Coconut source)
        wildcards: bool=True,  #76 (line in Coconut source)
        recursiveWildcards: bool=True,  #77 (line in Coconut source)
        pathSepInRanges: bool=True,  #78 (line in Coconut source)
        errorRecovery: bool=True):  #79 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (characterClasses, characterRanges, numberRanges, wildcards, recursiveWildcards, pathSepInRanges, errorRecovery))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #72 (line in Coconut source)
        _field_defaults = {"characterClasses": __new__.__defaults__[0], "characterRanges": __new__.__defaults__[1], "numberRanges": __new__.__defaults__[2], "wildcards": __new__.__defaults__[3], "recursiveWildcards": __new__.__defaults__[4], "pathSepInRanges": __new__.__defaults__[5], "errorRecovery": __new__.__defaults__[6]}  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('characterClasses', 'characterRanges', 'numberRanges', 'wildcards', 'recursiveWildcards', 'pathSepInRanges', 'errorRecovery'))  #72 (line in Coconut source)

compDefault = CompOptions()  #96 (line in Coconut source)

#: compPosix :: CompOptions
#: -- what POSIX describes
compPosix = CompOptions(numberRanges=False, recursiveWildcards=False, pathSepInRanges=False)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def tryCompileWith(opts: CompOptions, pattern: str) -> Either[str, Pattern]:  #103 (line in Coconut source)
    """
    tryCompileWith :: CompOptions -> String -> Either String Pattern
    -- it only fails without errorRecovery
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_optimize, _tokenize(opts, pattern, ()))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryCompileWith)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def compileWith(opts: CompOptions, pattern: str) -> Pattern:  #111 (line in Coconut source)
    """
    compileWith :: CompOptions -> String -> Pattern
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, tryCompileWith(opts, pattern))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileWith)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def compile(pattern: str) -> Pattern:  #118 (line in Coconut source)
    """
    compile :: String -> Pattern
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(compileWith)(compDefault, pattern)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #118 (line in Coconut source)


readable_function(compile, 1)  #125 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def _compiled(pattern: _coconut.typing.Union[Pattern, str]) -> Pattern:  #128 (line in Coconut source)
        """A pattern, or a str to make one from."""  #128 (line in Coconut source)

        if _coconut.isinstance(pattern, str):  #131 (line in Coconut source)
            _coconut_case_pattern_0 = pattern  #131 (line in Coconut source)
            return compile(_coconut_case_pattern_0)  #131 (line in Coconut source)
        return pattern  #132 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('0 pattern', {"pattern": '_coconut.typing.Union[Pattern, str]', "return": 'Pattern'})  #129 (line in Coconut source)
    def _compiled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """A pattern, or a str to make one from."""  #128 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, str):  #131 (line in Coconut source)
                    _coconut_match_temp_1 = (_coconut_match_temp_0,) if str is _coconut.str else _coconut_match_fields(_coconut_match_temp_0, str, 'str', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #131 (line in Coconut source)

                return _coconut_tail_call_of(compile)(pattern)  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #132 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_2  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #132 (line in Coconut source)

                return pattern  #132 (line in Coconut source)



        if _coconut_match_check_0 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compiled:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




def decompile(pattern: Pattern) -> str:  #135 (line in Coconut source)
    """
    decompile :: Pattern -> String
    -- a str that makes the same pattern, if it's compiled
    """  #139 (line in Coconut source)
    return "".join(map(_show_token, pattern.unPattern))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompile)  #135 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _show_token(token: Token) -> str:  #143 (line in Coconut source)

        if _coconut.isinstance(token, Literal):  #145 (line in Coconut source)
            text = token.text  #145 (line in Coconut source)
            return _re.sub(r"[*?\[<]", r"[\g<0>]", text)  #145 (line in Coconut source)
        if _coconut.isinstance(token, PathSeparator):  #146 (line in Coconut source)
            return _sep  #146 (line in Coconut source)
        if _coconut.isinstance(token, NonPathSeparator):  #147 (line in Coconut source)
            return "?"  #147 (line in Coconut source)
        if _coconut.isinstance(token, AnyNonPathSeparator):  #148 (line in Coconut source)
            return "*"  #148 (line in Coconut source)
        if _coconut.isinstance(token, AnyDirectory):  #149 (line in Coconut source)
            return "**/"  #149 (line in Coconut source)
        if _coconut.isinstance(token, OpenRange):  #150 (line in Coconut source)
            low = token.low  #150 (line in Coconut source)
            high = token.high  #150 (line in Coconut source)
            return f"<{low or ''}-{high or ''}>"  #150 (line in Coconut source)
        if _coconut.isinstance(token, Unmatchable):  #151 (line in Coconut source)
            return "[.]"  #151 (line in Coconut source)
        if _coconut.isinstance(token, CharRange):  #152 (line in Coconut source)
            included = token.included  #152 (line in Coconut source)
            ranges = token.ranges  #152 (line in Coconut source)
            special = "".join((c for c in "^!" if c in ranges))  #154 (line in Coconut source)
            shown = "".join((r if (isinstance)(r, str) else "-".join(r) for r in ranges if r not in ("^", "!")))  #155 (line in Coconut source)
            first, rest = shown[:1], shown[1:]  #156 (line in Coconut source)
            return (  #157 (line in Coconut source)
                f"[^{rest}{special}{first}]" if not included and first == "-"  #158 (line in Coconut source)
                else f"[^{shown}{special}]" if not included  #159 (line in Coconut source)
                else f"[/{special}]" if not shown and special  #160 (line in Coconut source)
                else f"[{first}{special}{rest}]")  #161 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(token: Token) -> None:  #143 (line in Coconut source)
        if _coconut.isinstance(token, Literal) or _coconut.isinstance(token, PathSeparator) or _coconut.isinstance(token, NonPathSeparator) or _coconut.isinstance(token, AnyNonPathSeparator) or _coconut.isinstance(token, AnyDirectory) or _coconut.isinstance(token, OpenRange) or _coconut.isinstance(token, Unmatchable) or _coconut.isinstance(token, CharRange):  #143 (line in Coconut source)
            pass  #143 (line in Coconut source)
        else:  #143 (line in Coconut source)
            _coconut.match_must_be_total(token)  #143 (line in Coconut source)

else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #144 (line in Coconut source)
    def _show_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Literal):  #145 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Literal and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Literal, 'Literal', 1)  #145 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                text = _coconut_match_set_name_text  #145 (line in Coconut source)

                return _coconut_tail_call_of(_re.sub)(r"[*?\[<]", r"[\g<0>]", text)  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PathSeparator):  #146 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is PathSeparator and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, PathSeparator, 'PathSeparator', 0)  #146 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)

                return _sep  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NonPathSeparator):  #147 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is NonPathSeparator and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, NonPathSeparator, 'NonPathSeparator', 0)  #147 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)

                return "?"  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AnyNonPathSeparator):  #148 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #148 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)

                return "*"  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, AnyDirectory):  #149 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is AnyDirectory and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, AnyDirectory, 'AnyDirectory', 0)  #149 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)

                return "**/"  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OpenRange):  #150 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is OpenRange and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, OpenRange, 'OpenRange', 2)  #150 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_14[0]  #150 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_14[1]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                low = _coconut_match_set_name_low  #150 (line in Coconut source)
                high = _coconut_match_set_name_high  #150 (line in Coconut source)

                return f"<{low or ''}-{high or ''}>"  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Unmatchable):  #151 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Unmatchable and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Unmatchable, 'Unmatchable', 0)  #151 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)

                return "[.]"  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CharRange):  #152 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CharRange and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, CharRange, 'CharRange', 2)  #152 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_included = _coconut_match_temp_18[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_ranges = _coconut_match_temp_18[1]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                included = _coconut_match_set_name_included  #152 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #152 (line in Coconut source)
# ^ and ! can't come first, and nor can - after a ^
                special = "".join((c for c in "^!" if c in ranges))  #154 (line in Coconut source)
                shown = "".join((r if (isinstance)(r, str) else "-".join(r) for r in ranges if r not in ("^", "!")))  #155 (line in Coconut source)
                first, rest = shown[:1], shown[1:]  #156 (line in Coconut source)
                return (f"[^{rest}{special}{first}]" if not included and first == "-"  #158 (line in Coconut source)
                    else f"[^{shown}{special}]" if not included  #159 (line in Coconut source)
                    else f"[/{special}]" if not shown and special  #160 (line in Coconut source)
                    else f"[{first}{special}{rest}]")  #161 (line in Coconut source)



        if _coconut_match_check_1 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_token:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def isLiteral(pattern: Pattern) -> bool:  #165 (line in Coconut source)
    """
    isLiteral :: Pattern -> Bool
    -- is there only one path that it matches?
    """  #169 (line in Coconut source)
    return all(((isinstance)(token, (Literal, PathSeparator)) for token in pattern.unPattern))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLiteral)  #165 (line in Coconut source)


def simplify(pattern: Pattern) -> Pattern:  #173 (line in Coconut source)
    """
    simplify :: Pattern -> Pattern
    -- without a ./ at the beginning, and repeated separators and /./
    """  #177 (line in Coconut source)
    return Pattern(_simplified(_after_dot_slash(pattern.unPattern), ()))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #173 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _after_dot_slash(tokens: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #181 (line in Coconut source)

        _coconut_case_item_0 = tokens  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #183 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #183 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Literal)  #183 (line in Coconut source)
            assert _coconut_case_item_1.text == "."  #183 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, PathSeparator)  #183 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[2:]  #183 (line in Coconut source)
            return _after_dot_slash(_dropwhile_slash(rest))  #183 (line in Coconut source)
        return tokens  #184 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 tokens', {"tokens": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #182 (line in Coconut source)
    def _after_dot_slash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #181 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #181 (line in Coconut source)
        while True:  #181 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #181 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
            if not _coconut_match_check_2:  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #183 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.list(_coconut_match_args[0])  #183 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_19) >= 2:  #183 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #183 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_19[1]  #183 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_20, Literal)) and (_coconut.isinstance(_coconut_match_temp_21, PathSeparator)):  #183 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Literal and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Literal, 'Literal', 1)  #183 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is PathSeparator and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, PathSeparator, 'PathSeparator', 0)  #183 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_temp_19[2:]  #183 (line in Coconut source)
                                if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[0] == ".") and (_coconut_match_temp_23 is not None):  #183 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_24  #183 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                        _coconut_match_check_2 = True  #183 (line in Coconut source)
                if _coconut_match_check_2:  #183 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #183 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #183 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after_dot_slash:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)

                    try:  #183 (line in Coconut source)
                        _coconut_tre_check_0 = _after_dot_slash is _coconut_recursive_func_0  #183 (line in Coconut source)
                    except _coconut.NameError:  #183 (line in Coconut source)
                        _coconut_tre_check_0 = False  #183 (line in Coconut source)
                    if _coconut_tre_check_0:  #183 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_dropwhile_slash(rest))  #183 (line in Coconut source)
                        continue  #183 (line in Coconut source)
                    else:  #183 (line in Coconut source)
                        return _coconut_tail_call_of(_after_dot_slash)(_dropwhile_slash(rest))  #183 (line in Coconut source)


            if not _coconut_match_check_2:  #184 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tokens" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tokens")  #184 (line in Coconut source)
                    _coconut_match_set_name_tokens = _coconut_match_temp_25  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_2 = True  #184 (line in Coconut source)
                if _coconut_match_check_2:  #184 (line in Coconut source)
                    tokens = _coconut_match_set_name_tokens  #184 (line in Coconut source)

                    return tokens  #184 (line in Coconut source)



            if _coconut_match_check_2 is False:  #181 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after_dot_slash:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
            return None  #181 (line in Coconut source)

    _coconut_recursive_func_0 = _after_dot_slash  #181 (line in Coconut source)



def _dropwhile_slash(tokens: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #187 (line in Coconut source)
    return list(dropwhile((_coconut_complex_partial(isinstance, {1: PathSeparator}, 2, ())), tokens))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropwhile_slash)  #187 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _simplified(todo: _coconut.typing.Sequence[Token], done: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #190 (line in Coconut source)

        _coconut_case_item_3 = todo  #192 (line in Coconut source)
        if _coconut.bool():  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #192 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 3  #192 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, PathSeparator)  #192 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Literal)  #192 (line in Coconut source)
            assert _coconut_case_item_5.text == "."  #192 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_3[2]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, PathSeparator)  #192 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_3)[3:]  #192 (line in Coconut source)
            return _simplified([PathSeparator(), *_coconut_case_rest_0], done)  #193 (line in Coconut source)
        _coconut_case_item_7 = todo  #194 (line in Coconut source)
        if _coconut.bool():  #194 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #194 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 2  #194 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #194 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, PathSeparator)  #194 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #194 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, PathSeparator)  #194 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_7)[2:]  #194 (line in Coconut source)
            return _simplified([PathSeparator(), *_coconut_case_rest_1], done)  #194 (line in Coconut source)
        _coconut_case_item_10 = todo  #195 (line in Coconut source)
        if _coconut.bool():  #195 (line in Coconut source)
            token = _coconut_sentinel  #195 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #195 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) >= 1  #195 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_10)[1:]  #195 (line in Coconut source)
            return _simplified(_coconut_case_rest_2, (*done, token))  #195 (line in Coconut source)
        return done  #196 (line in Coconut source)


# Compiling: each of these adds what it reads to what's done, and goes on with the rest.


else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #191 (line in Coconut source)
    def _simplified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #190 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #190 (line in Coconut source)
        while True:  #190 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #190 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
            if not _coconut_match_check_3:  #192 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #192 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_args[0])  #192 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #192 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) >= 3:  #192 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[0]  #192 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_26[1]  #192 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_26[2]  #192 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_27  #192 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_28, PathSeparator)) and (_coconut.isinstance(_coconut_match_temp_29, Literal)) and (_coconut.isinstance(_coconut_match_temp_30, PathSeparator)):  #192 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is PathSeparator and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, PathSeparator, 'PathSeparator', 0)  #192 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Literal and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Literal, 'Literal', 1)  #192 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is PathSeparator and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, PathSeparator, 'PathSeparator', 0)  #192 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_26[3:]  #192 (line in Coconut source)
                                if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None) and (_coconut_match_temp_32[0] == ".") and (_coconut_match_temp_33 is not None):  #192 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_34  #192 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                        _coconut_match_check_3 = True  #192 (line in Coconut source)
                if _coconut_match_check_3:  #192 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #192 (line in Coconut source)
                    done = _coconut_match_set_name_done  #192 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #192 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #192 (line in Coconut source)

                    try:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #193 (line in Coconut source)
                    except _coconut.NameError:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = False  #193 (line in Coconut source)
                    if _coconut_tre_check_0:  #193 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #193 (line in Coconut source)
                        continue  #193 (line in Coconut source)
                    else:  #193 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #193 (line in Coconut source)


            if not _coconut_match_check_3:  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #194 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.list(_coconut_match_args[0])  #194 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #194 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_35) >= 2:  #194 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_35[0]  #194 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_35[1]  #194 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_36  #194 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_37, PathSeparator)) and (_coconut.isinstance(_coconut_match_temp_38, PathSeparator)):  #194 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is PathSeparator and _coconut.len(_coconut_match_temp_37) == 0 else _coconut_match_data_fields(_coconut_match_temp_37, PathSeparator, 'PathSeparator', 0)  #194 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is PathSeparator and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, PathSeparator, 'PathSeparator', 0)  #194 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_35[2:]  #194 (line in Coconut source)
                                if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #194 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_41  #194 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                                        _coconut_match_check_3 = True  #194 (line in Coconut source)
                if _coconut_match_check_3:  #194 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #194 (line in Coconut source)
                    done = _coconut_match_set_name_done  #194 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #194 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)

                    try:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #194 (line in Coconut source)
                    except _coconut.NameError:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = False  #194 (line in Coconut source)
                    if _coconut_tre_check_0:  #194 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #194 (line in Coconut source)
                        continue  #194 (line in Coconut source)
                    else:  #194 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #194 (line in Coconut source)


            if not _coconut_match_check_3:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #195 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.list(_coconut_match_args[0])  #195 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #195 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_42) >= 1:  #195 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_42[0]  #195 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_43  #195 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_42[1:]  #195 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_44  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_3 = True  #195 (line in Coconut source)
                if _coconut_match_check_3:  #195 (line in Coconut source)
                    token = _coconut_match_set_name_token  #195 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #195 (line in Coconut source)
                    done = _coconut_match_set_name_done  #195 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #195 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)

                    try:  #195 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #195 (line in Coconut source)
                    except _coconut.NameError:  #195 (line in Coconut source)
                        _coconut_tre_check_0 = False  #195 (line in Coconut source)
                    if _coconut_tre_check_0:  #195 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(rest, (*done, token))  #195 (line in Coconut source)
                        continue  #195 (line in Coconut source)
                    else:  #195 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)(rest, (*done, token))  #195 (line in Coconut source)


            if not _coconut_match_check_3:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #196 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_45  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_3 = True  #196 (line in Coconut source)
                if _coconut_match_check_3:  #196 (line in Coconut source)
                    done = _coconut_match_set_name_done  #196 (line in Coconut source)

                    return done  #196 (line in Coconut source)






            if _coconut_match_check_3 is False:  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _simplified:', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            return None  #190 (line in Coconut source)

    _coconut_recursive_func_1 = _simplified  #190 (line in Coconut source)



def _plain(c: str) -> Token:  #202 (line in Coconut source)
    return PathSeparator() if isPathSeparator(c) else Literal(c)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #202 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _tokenize(opts: CompOptions, s: str, done: _coconut.typing.Sequence[Token]) -> Either[str, _coconut.typing.Sequence[Token]]:  #205 (line in Coconut source)

        if s == "":  #207 (line in Coconut source)
            return Right(done)  #207 (line in Coconut source)
        _coconut_case_item_11 = s  #208 (line in Coconut source)
        if _coconut.bool():  #208 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #208 (line in Coconut source)
            if opts.wildcards:  #208 (line in Coconut source)
                return _tokenize(opts, _coconut_case_rest_3, (*done, NonPathSeparator()))  #208 (line in Coconut source)
        _coconut_case_item_12 = s  #209 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_sentinel  #209 (line in Coconut source)
            if (opts.wildcards and opts.recursiveWildcards and _coconut_case_rest_4 and isPathSeparator(_coconut_case_rest_4[0])):  #210 (line in Coconut source)
                return _tokenize(opts, _coconut_case_rest_4[1:], (*done, AnyDirectory()))  #211 (line in Coconut source)
        _coconut_case_item_13 = s  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            _coconut_case_rest_5 = _coconut_sentinel  #212 (line in Coconut source)
            if opts.wildcards:  #212 (line in Coconut source)
                return _tokenize(opts, _coconut_case_rest_5, (*done, AnyNonPathSeparator()))  #212 (line in Coconut source)
        _coconut_case_item_14 = s  #213 (line in Coconut source)
        if _coconut.bool():  #213 (line in Coconut source)
            _coconut_case_rest_6 = _coconut_sentinel  #213 (line in Coconut source)
            if opts.characterRanges:  #213 (line in Coconut source)
                return _tokenize_range(opts, "[", _coconut_case_rest_6, _char_range(opts, _coconut_case_rest_6), done)  #214 (line in Coconut source)
        _coconut_case_item_15 = s  #215 (line in Coconut source)
        if _coconut.bool():  #215 (line in Coconut source)
            _coconut_case_rest_7 = _coconut_sentinel  #215 (line in Coconut source)
            if opts.numberRanges:  #215 (line in Coconut source)
                return _tokenize_range(opts, "<", _coconut_case_rest_7, _open_range(_coconut_case_rest_7), done)  #216 (line in Coconut source)
        return _tokenize(opts, s[1:], (*done, _plain(s[0])))  #217 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #206 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #205 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #205 (line in Coconut source)
        while True:  #205 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
            if not _coconut_match_check_4:  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #207 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #207 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_46  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_4 = True  #207 (line in Coconut source)
                if _coconut_match_check_4:  #207 (line in Coconut source)
                    done = _coconut_match_set_name_done  #207 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(done)  #207 (line in Coconut source)

            if not _coconut_match_check_4:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("?")):  #208 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #208 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #208 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[1][1:]  #208 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_47  #208 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_48  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_4 = True  #208 (line in Coconut source)
                if _coconut_match_check_4:  #208 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #208 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #208 (line in Coconut source)
                    done = _coconut_match_set_name_done  #208 (line in Coconut source)
                    if opts.wildcards:  #208 (line in Coconut source)

                        try:  #208 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #208 (line in Coconut source)
                        except _coconut.NameError:  #208 (line in Coconut source)
                            _coconut_tre_check_0 = False  #208 (line in Coconut source)
                        if _coconut_tre_check_0:  #208 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, rest, (*done, NonPathSeparator()))  #208 (line in Coconut source)
                            continue  #208 (line in Coconut source)
                        else:  #208 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(opts, rest, (*done, NonPathSeparator()))  #208 (line in Coconut source)

                    else:  #208 (line in Coconut source)
                        _coconut_match_check_4 = False  #208 (line in Coconut source)

            if not _coconut_match_check_4:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("**")):  #209 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #209 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #209 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[1][2:]  #209 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_49  #209 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_50  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_4 = True  #209 (line in Coconut source)
                if _coconut_match_check_4:  #209 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #209 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                    done = _coconut_match_set_name_done  #209 (line in Coconut source)
                    if (opts.wildcards and opts.recursiveWildcards and rest and isPathSeparator(rest[0])):  #210 (line in Coconut source)

                        try:  #211 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #211 (line in Coconut source)
                        except _coconut.NameError:  #211 (line in Coconut source)
                            _coconut_tre_check_0 = False  #211 (line in Coconut source)
                        if _coconut_tre_check_0:  #211 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, rest[1:], (*done, AnyDirectory()))  #209 (line in Coconut source)
                            continue  #209 (line in Coconut source)
                        else:  #211 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(opts, rest[1:], (*done, AnyDirectory()))  #211 (line in Coconut source)

                    else:  #210 (line in Coconut source)
                        _coconut_match_check_4 = False  #209 (line in Coconut source)

            if not _coconut_match_check_4:  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("*")):  #212 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #212 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #212 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[1][1:]  #212 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_51  #212 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_52  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_4 = True  #212 (line in Coconut source)
                if _coconut_match_check_4:  #212 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #212 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #212 (line in Coconut source)
                    done = _coconut_match_set_name_done  #212 (line in Coconut source)
                    if opts.wildcards:  #212 (line in Coconut source)

                        try:  #212 (line in Coconut source)
                            _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #212 (line in Coconut source)
                        except _coconut.NameError:  #212 (line in Coconut source)
                            _coconut_tre_check_0 = False  #212 (line in Coconut source)
                        if _coconut_tre_check_0:  #212 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, rest, (*done, AnyNonPathSeparator()))  #212 (line in Coconut source)
                            continue  #212 (line in Coconut source)
                        else:  #212 (line in Coconut source)
                            return _coconut_tail_call_of(_tokenize)(opts, rest, (*done, AnyNonPathSeparator()))  #212 (line in Coconut source)

                    else:  #212 (line in Coconut source)
                        _coconut_match_check_4 = False  #212 (line in Coconut source)

            if not _coconut_match_check_4:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("[")):  #213 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #213 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #213 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[1][1:]  #213 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_53  #213 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_54  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_4 = True  #213 (line in Coconut source)
                if _coconut_match_check_4:  #213 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #213 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #213 (line in Coconut source)
                    done = _coconut_match_set_name_done  #213 (line in Coconut source)
                    if opts.characterRanges:  #213 (line in Coconut source)

                        return _coconut_tail_call_of(_tokenize_range)(opts, "[", rest, _char_range(opts, rest), done)  #214 (line in Coconut source)
                    else:  #213 (line in Coconut source)
                        _coconut_match_check_4 = False  #213 (line in Coconut source)

            if not _coconut_match_check_4:  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("<")):  #215 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #215 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #215 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[1][1:]  #215 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_55  #215 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_56  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_4 = True  #215 (line in Coconut source)
                if _coconut_match_check_4:  #215 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #215 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #215 (line in Coconut source)
                    done = _coconut_match_set_name_done  #215 (line in Coconut source)
                    if opts.numberRanges:  #215 (line in Coconut source)

                        return _coconut_tail_call_of(_tokenize_range)(opts, "<", rest, _open_range(rest), done)  #216 (line in Coconut source)
                    else:  #215 (line in Coconut source)
                        _coconut_match_check_4 = False  #215 (line in Coconut source)

            if not _coconut_match_check_4:  #217 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #217 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #217 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #217 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_57  #217 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_58  #217 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_59  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_4 = True  #217 (line in Coconut source)
                if _coconut_match_check_4:  #217 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #217 (line in Coconut source)
                    s = _coconut_match_set_name_s  #217 (line in Coconut source)
                    done = _coconut_match_set_name_done  #217 (line in Coconut source)

                    try:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = _tokenize is _coconut_recursive_func_2  #217 (line in Coconut source)
                    except _coconut.NameError:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = False  #217 (line in Coconut source)
                    if _coconut_tre_check_0:  #217 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, s[1:], (*done, _plain(s[0])))  #217 (line in Coconut source)
                        continue  #217 (line in Coconut source)
                    else:  #217 (line in Coconut source)
                        return _coconut_tail_call_of(_tokenize)(opts, s[1:], (*done, _plain(s[0])))  #217 (line in Coconut source)




            if _coconut_match_check_4 is False:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _tokenize:', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            return None  #205 (line in Coconut source)

    _coconut_recursive_func_2 = _tokenize  #205 (line in Coconut source)



if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _tokenize_range(opts: CompOptions, start: str, after: str, found: Either[str, (_coconut.typing.Tuple[Token, str])], done: _coconut.typing.Sequence[Token],) -> Either[str, _coconut.typing.Sequence[Token]]:  #220 (line in Coconut source)
        """What comes after a [ or <, given what it turned out to be, with the rest of the pattern."""  #220 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #225 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Right)(found)[0]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #225 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #225 (line in Coconut source)
            token = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            rest = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            return _tokenize(opts, rest, (*done, token))  #225 (line in Coconut source)
        if opts.errorRecovery:  #226 (line in Coconut source)
            return _tokenize(opts, after, (*done, Literal(start)))  #227 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #228 (line in Coconut source)
            err = _coconut.fields_of(Left)(found)[0]  #228 (line in Coconut source)
            return Left(err)  #228 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(opts: CompOptions, start: str, after: str, found: Either[str, (_coconut.typing.Tuple[Token, str])], done: _coconut.typing.Sequence[Token],) -> None:  #220 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #220 (line in Coconut source)
            pass  #220 (line in Coconut source)
        elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #220 (line in Coconut source)
            _coconut.match_unhandled(found)  #220 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(found)[0]  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            _coconut.match_must_be_total(found)  #220 (line in Coconut source)

else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('4 opts, start, after, found, done', {"opts": 'CompOptions', "start": 'str', "after": 'str', "found": 'Either[str, (_coconut.typing.Tuple[Token, str])]', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #221 (line in Coconut source)
    def _tokenize_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """What comes after a [ or <, given what it turned out to be, with the rest of the pattern."""  #220 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
        if not _coconut_match_check_5:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3]  #225 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Right):  #225 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_61  #225 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #225 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 2):  #225 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_63[0]  #225 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_63[1]  #225 (line in Coconut source)
                            if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                _coconut_match_check_5 = True  #225 (line in Coconut source)
            if _coconut_match_check_5:  #225 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #225 (line in Coconut source)
                token = _coconut_match_set_name_token  #225 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #225 (line in Coconut source)
                done = _coconut_match_set_name_done  #225 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #225 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _tokenize_range:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)

                return _coconut_tail_call_of(_tokenize)(opts, rest, (*done, token))  #225 (line in Coconut source)

        if not _coconut_match_check_5:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ("start" not in _coconut_match_kwargs) and ("after" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #226 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_args[2]  #226 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #226 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_5 = True  #226 (line in Coconut source)
            if _coconut_match_check_5:  #226 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #226 (line in Coconut source)
                start = _coconut_match_set_name_start  #226 (line in Coconut source)
                after = _coconut_match_set_name_after  #226 (line in Coconut source)
                done = _coconut_match_set_name_done  #226 (line in Coconut source)
                if opts.errorRecovery:  #226 (line in Coconut source)

                    return _coconut_tail_call_of(_tokenize)(opts, after, (*done, Literal(start)))  #227 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_5 = False  #226 (line in Coconut source)

        if not _coconut_match_check_5:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 5:  #228 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Left):  #228 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Left, 'Left', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_66[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_5 = True  #228 (line in Coconut source)
            if _coconut_match_check_5:  #228 (line in Coconut source)
                err = _coconut_match_set_name_err  #228 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #228 (line in Coconut source)



        if _coconut_match_check_5 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize_range:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




@_coconut_tco  #231 (line in Coconut source)
def _open_range(s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #231 (line in Coconut source)
    inside, closed, rest = s.partition(">")  #232 (line in Coconut source)
    if not closed:  #233 (line in Coconut source)
        return _coconut_tail_call_of(Left)("compile :: unclosed <> in pattern")  #234 (line in Coconut source)
    bounds = _re.fullmatch("([0-9]*)-([0-9]*)", inside)  #235 (line in Coconut source)
    if bounds is None:  #236 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"compile :: bad <>, expected numbers around a -, got {inside}")  #237 (line in Coconut source)
    low, high = (n.lstrip("0") or "0" if n else None for n in bounds.groups())  #238 (line in Coconut source)
    return _coconut_tail_call_of(Right)((OpenRange(low, high), rest))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_range)  #231 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    _Ranges = _coconut.TypeAliasType("_Ranges", '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])')  # type: _coconut.typing.TypeAlias  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    _Ranges = _coconut_type_alias('_Ranges', '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])', _coconut.globals())  #242 (line in Coconut source)



if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _char_range(opts: CompOptions, s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #245 (line in Coconut source)

        _coconut_case_item_17 = s  #247 (line in Coconut source)
        if _coconut.bool():  #247 (line in Coconut source)
            _coconut_case_rest_8 = _coconut_sentinel  #247 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_8))  #247 (line in Coconut source)
        _coconut_case_item_18 = s  #248 (line in Coconut source)
        if _coconut.bool():  #248 (line in Coconut source)
            _coconut_case_rest_9 = _coconut_sentinel  #248 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_9))  #248 (line in Coconut source)
        if s[:1] in ("^", "!") and s[1:2] != "-":  #249 (line in Coconut source)
            return (fmap)(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #250 (line in Coconut source)
        return (fmap)(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #251 (line in Coconut source)


else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, (_coconut.typing.Tuple[Token, str])]'})  #246 (line in Coconut source)
    def _char_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_6:  #247 (line in Coconut source)
            if _coconut_match_args_len == 2:  #247 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("^-]")):  #247 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][3:]  #247 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_6 = True  #247 (line in Coconut source)
            if _coconut_match_check_6:  #247 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #247 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #247 (line in Coconut source)

        if not _coconut_match_check_6:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2:  #248 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("!-]")):  #248 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1][3:]  #248 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_68  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_6 = True  #248 (line in Coconut source)
            if _coconut_match_check_6:  #248 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #248 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #248 (line in Coconut source)

        if not _coconut_match_check_6:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #249 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #249 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_69  #249 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_70  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_6 = True  #249 (line in Coconut source)
            if _coconut_match_check_6:  #249 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #249 (line in Coconut source)
                s = _coconut_match_set_name_s  #249 (line in Coconut source)
                if s[:1] in ("^", "!") and s[1:2] != "-":  #249 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #250 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_6 = False  #249 (line in Coconut source)

        if not _coconut_match_check_6:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #251 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #251 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_71  #251 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_72  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_6 = True  #251 (line in Coconut source)
            if _coconut_match_check_6:  #251 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #251 (line in Coconut source)
                s = _coconut_match_set_name_s  #251 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #251 (line in Coconut source)



        if _coconut_match_check_6 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _char_range:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




def _ranged(included: bool, found: _Ranges) -> (_coconut.typing.Tuple[Token, str]):  #254 (line in Coconut source)
    return (CharRange(included, found[0]), found[1])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ranged)  #254 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _first_in_range(opts: CompOptions, s: str) -> Either[str, _Ranges]:  #257 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #257 (line in Coconut source)

        if s[:1] in ("]", "-"):  #260 (line in Coconut source)
            return _in_range_from(opts, s[0], s[1:], ())  #260 (line in Coconut source)
        return _in_range(opts, s, ())  #261 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, _Ranges]'})  #258 (line in Coconut source)
    def _first_in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #257 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_7:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #260 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #260 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_73  #260 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_74  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_7 = True  #260 (line in Coconut source)
            if _coconut_match_check_7:  #260 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #260 (line in Coconut source)
                s = _coconut_match_set_name_s  #260 (line in Coconut source)
                if s[:1] in ("]", "-"):  #260 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], ())  #260 (line in Coconut source)
                else:  #260 (line in Coconut source)
                    _coconut_match_check_7 = False  #260 (line in Coconut source)

        if not _coconut_match_check_7:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #261 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #261 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_75  #261 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_76  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_7 = True  #261 (line in Coconut source)
            if _coconut_match_check_7:  #261 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #261 (line in Coconut source)
                s = _coconut_match_set_name_s  #261 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, ())  #261 (line in Coconut source)



        if _coconut_match_check_7 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_in_range:', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _in_range(opts: CompOptions, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #264 (line in Coconut source)

        if s == "":  #266 (line in Coconut source)
            return Left("compile :: unclosed [] in pattern")  #266 (line in Coconut source)
        _coconut_case_item_19 = s  #267 (line in Coconut source)
        if _coconut.bool():  #267 (line in Coconut source)
            _coconut_case_rest_10 = _coconut_sentinel  #267 (line in Coconut source)
            return Right((done, _coconut_case_rest_10))  #267 (line in Coconut source)
        _coconut_case_item_20 = s  #268 (line in Coconut source)
        if _coconut.bool():  #268 (line in Coconut source)
            _coconut_case_rest_11 = _coconut_sentinel  #268 (line in Coconut source)
            if opts.characterClasses:  #268 (line in Coconut source)
                name, end = span(str.isalpha, _coconut_case_rest_11)  #269 (line in Coconut source)
                return (  #270 (line in Coconut source)
                    _in_range(opts, _coconut_case_rest_11, (*done, "[", ":")) if not "".join(end).startswith(":]")  #271 (line in Coconut source)
                    else Left(f"compile :: unknown character class '{''.join(name)}'") if "".join(name) not in _classes  #272 (line in Coconut source)
                    else _in_range(opts, "".join(end)[2:], (*done, *_classes["".join(name)])))  #273 (line in Coconut source)
        if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #275 (line in Coconut source)
            return Left("compile :: path separator within []")  #276 (line in Coconut source)
        return _in_range_from(opts, s[0], s[1:], done)  #277 (line in Coconut source)


else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #265 (line in Coconut source)
    def _in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #264 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #264 (line in Coconut source)
        while True:  #264 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #264 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #264 (line in Coconut source)
            if not _coconut_match_check_8:  #266 (line in Coconut source)
                if _coconut_match_args_len == 3:  #266 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_8 = True  #266 (line in Coconut source)
                if _coconut_match_check_8:  #266 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("compile :: unclosed [] in pattern")  #266 (line in Coconut source)

            if not _coconut_match_check_8:  #267 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("]")):  #267 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #267 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_args[1][1:]  #267 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_77  #267 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_78  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_8 = True  #267 (line in Coconut source)
                if _coconut_match_check_8:  #267 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #267 (line in Coconut source)
                    done = _coconut_match_set_name_done  #267 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((done, rest))  #267 (line in Coconut source)

            if not _coconut_match_check_8:  #268 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("[:")):  #268 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #268 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #268 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_args[1][2:]  #268 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_79  #268 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_80  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_8 = True  #268 (line in Coconut source)
                if _coconut_match_check_8:  #268 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #268 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #268 (line in Coconut source)
                    done = _coconut_match_set_name_done  #268 (line in Coconut source)
                    if opts.characterClasses:  #268 (line in Coconut source)

                        name, end = span(str.isalpha, rest)  #269 (line in Coconut source)
                        if not "".join(end).startswith(":]"):  #271 (line in Coconut source)
                            try:  #271 (line in Coconut source)
                                _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #271 (line in Coconut source)
                            except _coconut.NameError:  #271 (line in Coconut source)
                                _coconut_tre_check_0 = False  #271 (line in Coconut source)
                            if _coconut_tre_check_0:  #271 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, rest, (*done, "[", ":"))  #270 (line in Coconut source)
                                continue  #270 (line in Coconut source)
                            else:  #271 (line in Coconut source)
                                return _coconut_tail_call_of(_in_range)(opts, rest, (*done, "[", ":"))  #271 (line in Coconut source)
                        if "".join(name) not in _classes:  #272 (line in Coconut source)
                            return _coconut_tail_call_of(Left)(f"compile :: unknown character class '{''.join(name)}'")  #272 (line in Coconut source)
                        try:  #273 (line in Coconut source)
                            _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #273 (line in Coconut source)
                        except _coconut.NameError:  #273 (line in Coconut source)
                            _coconut_tre_check_0 = False  #273 (line in Coconut source)
                        if _coconut_tre_check_0:  #273 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #270 (line in Coconut source)
                            continue  #270 (line in Coconut source)
                        else:  #273 (line in Coconut source)
                            return _coconut_tail_call_of(_in_range)(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #273 (line in Coconut source)

                    else:  #268 (line in Coconut source)
                        _coconut_match_check_8 = False  #268 (line in Coconut source)

            if not _coconut_match_check_8:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #275 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_8 = True  #275 (line in Coconut source)
                if _coconut_match_check_8:  #275 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #275 (line in Coconut source)
                    s = _coconut_match_set_name_s  #275 (line in Coconut source)
                    if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #275 (line in Coconut source)

                        return _coconut_tail_call_of(Left)("compile :: path separator within []")  #276 (line in Coconut source)
                    else:  #275 (line in Coconut source)
                        _coconut_match_check_8 = False  #275 (line in Coconut source)

            if not _coconut_match_check_8:  #277 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #277 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #277 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #277 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_81  #277 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_82  #277 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_83  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_8 = True  #277 (line in Coconut source)
                if _coconut_match_check_8:  #277 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #277 (line in Coconut source)
                    s = _coconut_match_set_name_s  #277 (line in Coconut source)
                    done = _coconut_match_set_name_done  #277 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], done)  #277 (line in Coconut source)



            if _coconut_match_check_8 is False:  #264 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _in_range:', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)
            return None  #264 (line in Coconut source)

    _coconut_recursive_func_3 = _in_range  #264 (line in Coconut source)



if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _in_range_from(opts: CompOptions, c: str, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #280 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #280 (line in Coconut source)

        _coconut_case_item_21 = s  #283 (line in Coconut source)
        if _coconut.bool():  #283 (line in Coconut source)
            rest = _coconut_sentinel  #283 (line in Coconut source)
            return Right(((*done, c, "-"), rest))  #283 (line in Coconut source)
        if s[:1] == "-" and len(s) > 1:  #284 (line in Coconut source)
            return _in_range(opts, s[2:], (*done, (c, s[1])))  #284 (line in Coconut source)
        return _in_range(opts, s, (*done, c))  #285 (line in Coconut source)


else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('0 opts, c, s, done', {"opts": 'CompOptions', "c": 'str', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #281 (line in Coconut source)
    def _in_range_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #280 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #280 (line in Coconut source)
        if not _coconut_match_check_9:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("c" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[2], _coconut.str)) and (_coconut.len(_coconut_match_args[2]) >= 2) and (_coconut_match_args[2].startswith("-]")):  #283 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[1]  #283 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #283 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2][2:]  #283 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_84  #283 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_85  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_9 = True  #283 (line in Coconut source)
            if _coconut_match_check_9:  #283 (line in Coconut source)
                c = _coconut_match_set_name_c  #283 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
                done = _coconut_match_set_name_done  #283 (line in Coconut source)

                return _coconut_tail_call_of(Right)(((*done, c, "-"), rest))  #283 (line in Coconut source)

        if not _coconut_match_check_9:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #284 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #284 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #284 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #284 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_86  #284 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_87  #284 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_88  #284 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_89  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_9 = True  #284 (line in Coconut source)
            if _coconut_match_check_9:  #284 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #284 (line in Coconut source)
                c = _coconut_match_set_name_c  #284 (line in Coconut source)
                s = _coconut_match_set_name_s  #284 (line in Coconut source)
                done = _coconut_match_set_name_done  #284 (line in Coconut source)
                if s[:1] == "-" and len(s) > 1:  #284 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range)(opts, s[2:], (*done, (c, s[1])))  #284 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut_match_check_9 = False  #284 (line in Coconut source)

        if not _coconut_match_check_9:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #285 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #285 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #285 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #285 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_90  #285 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_91  #285 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_92  #285 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_93  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_9 = True  #285 (line in Coconut source)
            if _coconut_match_check_9:  #285 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #285 (line in Coconut source)
                c = _coconut_match_set_name_c  #285 (line in Coconut source)
                s = _coconut_match_set_name_s  #285 (line in Coconut source)
                done = _coconut_match_set_name_done  #285 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, (*done, c))  #285 (line in Coconut source)



        if _coconut_match_check_9 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_range_from:', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




_digit, _upper, _lower = ("0", "9"), ("A", "Z"), ("a", "z")  #288 (line in Coconut source)

_classes: T.Dict[str, _coconut.typing.Sequence[CharOrRange]] = {  #290 (line in Coconut source)
    "alnum": [_digit, _upper, _lower],  #291 (line in Coconut source)
    "alpha": [_upper, _lower],  #292 (line in Coconut source)
    "blank": ["\t", " "],  #293 (line in Coconut source)
    "cntrl": [("\0", "\x1f"), "\x7f"],  #294 (line in Coconut source)
    "digit": [_digit,],  #295 (line in Coconut source)
    "graph": [("!", "~"),],  #296 (line in Coconut source)
    "lower": [_lower,],  #297 (line in Coconut source)
    "print": [(" ", "~"),],  #298 (line in Coconut source)
    "punct": [("!", "/"), (":", "@"), ("[", "`"), ("{", "~")],  #299 (line in Coconut source)
    "space": [("\t", "\r"), " "],  #300 (line in Coconut source)
    "upper": [_upper,],  #301 (line in Coconut source)
    "xdigit": [_digit, ("A", "F"), ("a", "f")]}  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)


# Optimizing, which also finds what can't match:


_any_digit = CharRange(True, (_digit,))  #309 (line in Coconut source)


def _optimize(tokens: _coconut.typing.Sequence[Token]) -> Pattern:  #312 (line in Coconut source)
    done = _optimized(tokens, ())  #313 (line in Coconut source)
    if Unmatchable() in done or done[:1] == (Literal("."),) and tokens[0] != Literal("."):  #314 (line in Coconut source)
# (a . that was a [.] can't be at the beginning)
        return Pattern((Unmatchable(),))  #316 (line in Coconut source)
    groups = groupBy(lambda a, b: (isinstance)(a, Literal) and (isinstance)(b, Literal), done)  #317 (line in Coconut source)
    return Pattern(tuple(map(_joined_literals, groups)))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimize)  #312 (line in Coconut source)


def _joined_literals(tokens: _coconut.typing.Sequence[Token]) -> Token:  #321 (line in Coconut source)
    return tokens[0] if len(tokens) == 1 else Literal("".join((token.text for token in tokens if (isinstance)(token, Literal))))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_literals)  #321 (line in Coconut source)


if TYPE_CHECKING:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def _optimized(todo: _coconut.typing.Sequence[T.Any], done: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #325 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #327 (line in Coconut source)
            return done  #327 (line in Coconut source)
        _coconut_case_item_22 = todo  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #328 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) >= 1  #328 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[0]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, CharRange)  #328 (line in Coconut source)
            included = _coconut_case_item_23.included  #328 (line in Coconut source)
            ranges = _coconut_case_item_23.ranges  #328 (line in Coconut source)
            _coconut_case_rest_12 = _coconut.list(_coconut_case_item_22)[1:]  #328 (line in Coconut source)
            at_start = bool(done) and done[-1] == PathSeparator()  #329 (line in Coconut source)
            return _optimized(_coconut_case_rest_12, (*done, _optimized_range(included, ranges, at_start)))  #330 (line in Coconut source)
        _coconut_case_item_24 = todo  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #331 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) >= 1  #331 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, OpenRange)  #332 (line in Coconut source)
            assert _coconut_case_item_25.low is None  #332 (line in Coconut source)
            assert _coconut_case_item_25.high is None  #332 (line in Coconut source)
            _coconut_case_rest_13 = _coconut.list(_coconut_case_item_24)[1:]  #332 (line in Coconut source)
            if _coconut_case_rest_13 and (_coconut_case_rest_13[0] == _any_digit or _coconut_case_rest_13[0] == OpenRange(None, None)):  #332 (line in Coconut source)
                return _optimized([OpenRange(None, None), *_coconut_case_rest_13[1:]], (*done, _any_digit))  #335 (line in Coconut source)
        _coconut_case_item_26 = todo  #336 (line in Coconut source)
        if _coconut.bool():  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_26, (_coconut.str, _coconut.bytes))  #336 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) >= 2  #336 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, AnyNonPathSeparator)  #336 (line in Coconut source)
            _coconut_case_item_28 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, AnyNonPathSeparator)  #336 (line in Coconut source)
            _coconut_case_rest_14 = _coconut.list(_coconut_case_item_26)[2:]  #336 (line in Coconut source)
            return _optimized([AnyNonPathSeparator(), *_coconut_case_rest_14], done)  #337 (line in Coconut source)
        _coconut_case_item_29 = todo  #338 (line in Coconut source)
        if _coconut.bool():  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_29, (_coconut.str, _coconut.bytes))  #338 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_29) >= 2  #338 (line in Coconut source)
            _coconut_case_item_30 = _coconut_case_item_29[0]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, AnyDirectory)  #338 (line in Coconut source)
            _coconut_case_item_31 = _coconut_case_item_29[1]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, AnyDirectory)  #338 (line in Coconut source)
            _coconut_case_rest_15 = _coconut.list(_coconut_case_item_29)[2:]  #338 (line in Coconut source)
            return _optimized([AnyDirectory(), *_coconut_case_rest_15], done)  #338 (line in Coconut source)
        _coconut_case_item_32 = todo  #339 (line in Coconut source)
        if _coconut.bool():  #339 (line in Coconut source)
            token = _coconut_sentinel  #339 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_32, (_coconut.str, _coconut.bytes))  #339 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_32) >= 1  #339 (line in Coconut source)
            _coconut_case_rest_16 = _coconut.list(_coconut_case_item_32)[1:]  #339 (line in Coconut source)
            return _optimized(_coconut_case_rest_16, (*done, token))  #339 (line in Coconut source)


        raise _coconut.NotImplementedError  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[T.Any]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #326 (line in Coconut source)
    def _optimized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)

        def _coconut_mock_4(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #325 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #325 (line in Coconut source)
        while True:  #325 (line in Coconut source)
            _coconut_match_check_10 = False  # type: _coconut.bool  #325 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #325 (line in Coconut source)
            if not _coconut_match_check_10:  #327 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0]  #327 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #327 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list) or _coconut.isinstance(_coconut_match_temp_94, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_94) == 0):  #327 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_95  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_10 = True  #327 (line in Coconut source)
                if _coconut_match_check_10:  #327 (line in Coconut source)
                    done = _coconut_match_set_name_done  #327 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_94, _coconut.str_like_types)):  #327 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

                    return done  #327 (line in Coconut source)

            if not _coconut_match_check_10:  #328 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #328 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #328 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut.list(_coconut_match_args[0])  #328 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #328 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_96) >= 1:  #328 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_temp_96[0]  #328 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_97  #328 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_98, CharRange):  #328 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is CharRange and _coconut.len(_coconut_match_temp_98) == 2 else _coconut_match_data_fields(_coconut_match_temp_98, CharRange, 'CharRange', 2)  #328 (line in Coconut source)
                                _coconut_match_temp_100 = _coconut_match_temp_96[1:]  #328 (line in Coconut source)
                                if _coconut_match_temp_99 is not None:  #328 (line in Coconut source)
                                    _coconut_match_set_name_included = _coconut_match_temp_99[0]  #328 (line in Coconut source)
                                    _coconut_match_set_name_ranges = _coconut_match_temp_99[1]  #328 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_100  #328 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                        _coconut_match_check_10 = True  #328 (line in Coconut source)
                if _coconut_match_check_10:  #328 (line in Coconut source)
                    included = _coconut_match_set_name_included  #328 (line in Coconut source)
                    ranges = _coconut_match_set_name_ranges  #328 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #328 (line in Coconut source)
                    done = _coconut_match_set_name_done  #328 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    at_start = bool(done) and done[-1] == PathSeparator()  #329 (line in Coconut source)
                    try:  #330 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #330 (line in Coconut source)
                    except _coconut.NameError:  #330 (line in Coconut source)
                        _coconut_tre_check_0 = False  #330 (line in Coconut source)
                    if _coconut_tre_check_0:  #330 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, _optimized_range(included, ranges, at_start)))  #330 (line in Coconut source)
                        continue  #330 (line in Coconut source)
                    else:  #330 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, _optimized_range(included, ranges, at_start)))  #330 (line in Coconut source)


            if not _coconut_match_check_10:  #331 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #331 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut.list(_coconut_match_args[0])  #331 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #331 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) >= 1:  #331 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut_match_temp_101[0]  #331 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_102  #331 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_103, OpenRange):  #331 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is OpenRange and _coconut.len(_coconut_match_temp_103) == 2 else _coconut_match_data_fields(_coconut_match_temp_103, OpenRange, 'OpenRange', 2)  #331 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut_match_temp_101[1:]  #331 (line in Coconut source)
                                if (_coconut_match_temp_104 is not None) and (_coconut_match_temp_104[0] is None) and (_coconut_match_temp_104[1] is None):  #331 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_105  #331 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                                        _coconut_match_check_10 = True  #331 (line in Coconut source)
                if _coconut_match_check_10:  #331 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #331 (line in Coconut source)
                    done = _coconut_match_set_name_done  #331 (line in Coconut source)
                    if rest and (rest[0] == _any_digit or rest[0] == OpenRange(None, None)):  #332 (line in Coconut source)
                        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #331 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #331 (line in Coconut source)
# any number and then a digit is a digit and then any number
                        try:  #335 (line in Coconut source)
                            _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #335 (line in Coconut source)
                        except _coconut.NameError:  #335 (line in Coconut source)
                            _coconut_tre_check_0 = False  #335 (line in Coconut source)
                        if _coconut_tre_check_0:  #335 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #335 (line in Coconut source)
                            continue  #335 (line in Coconut source)
                        else:  #335 (line in Coconut source)
                            return _coconut_tail_call_of(_optimized)([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #335 (line in Coconut source)

                    else:  #332 (line in Coconut source)
                        _coconut_match_check_10 = False  #331 (line in Coconut source)

            if not _coconut_match_check_10:  #336 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #336 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut.list(_coconut_match_args[0])  #336 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #336 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_106) >= 2:  #336 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_temp_106[0]  #336 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut_match_temp_106[1]  #336 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_107  #336 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_108, AnyNonPathSeparator)) and (_coconut.isinstance(_coconut_match_temp_109, AnyNonPathSeparator)):  #336 (line in Coconut source)
                                _coconut_match_temp_110 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_108) == 0 else _coconut_match_data_fields(_coconut_match_temp_108, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #336 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_109) == 0 else _coconut_match_data_fields(_coconut_match_temp_109, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #336 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut_match_temp_106[2:]  #336 (line in Coconut source)
                                if (_coconut_match_temp_110 is not None) and (_coconut_match_temp_111 is not None):  #336 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_112  #336 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                        _coconut_match_check_10 = True  #336 (line in Coconut source)
                if _coconut_match_check_10:  #336 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #336 (line in Coconut source)
                    done = _coconut_match_set_name_done  #336 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #336 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)

                    try:  #337 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #337 (line in Coconut source)
                    except _coconut.NameError:  #337 (line in Coconut source)
                        _coconut_tre_check_0 = False  #337 (line in Coconut source)
                    if _coconut_tre_check_0:  #337 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyNonPathSeparator(), *rest], done)  #337 (line in Coconut source)
                        continue  #337 (line in Coconut source)
                    else:  #337 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyNonPathSeparator(), *rest], done)  #337 (line in Coconut source)


            if not _coconut_match_check_10:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #338 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut.list(_coconut_match_args[0])  #338 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #338 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_113) >= 2:  #338 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_113[0]  #338 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_temp_113[1]  #338 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_114  #338 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_115, AnyDirectory)) and (_coconut.isinstance(_coconut_match_temp_116, AnyDirectory)):  #338 (line in Coconut source)
                                _coconut_match_temp_117 = _coconut_match_temp_115 if _coconut_type(_coconut_match_temp_115) is AnyDirectory and _coconut.len(_coconut_match_temp_115) == 0 else _coconut_match_data_fields(_coconut_match_temp_115, AnyDirectory, 'AnyDirectory', 0)  #338 (line in Coconut source)
                                _coconut_match_temp_118 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is AnyDirectory and _coconut.len(_coconut_match_temp_116) == 0 else _coconut_match_data_fields(_coconut_match_temp_116, AnyDirectory, 'AnyDirectory', 0)  #338 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut_match_temp_113[2:]  #338 (line in Coconut source)
                                if (_coconut_match_temp_117 is not None) and (_coconut_match_temp_118 is not None):  #338 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_119  #338 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                        _coconut_match_check_10 = True  #338 (line in Coconut source)
                if _coconut_match_check_10:  #338 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #338 (line in Coconut source)
                    done = _coconut_match_set_name_done  #338 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #338 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)

                    try:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #338 (line in Coconut source)
                    except _coconut.NameError:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = False  #338 (line in Coconut source)
                    if _coconut_tre_check_0:  #338 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyDirectory(), *rest], done)  #338 (line in Coconut source)
                        continue  #338 (line in Coconut source)
                    else:  #338 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyDirectory(), *rest], done)  #338 (line in Coconut source)


            if not _coconut_match_check_10:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #339 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.list(_coconut_match_args[0])  #339 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #339 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_120) >= 1:  #339 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_120[0]  #339 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_121  #339 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_temp_120[1:]  #339 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_122  #339 (line in Coconut source)
                            if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                _coconut_match_check_10 = True  #339 (line in Coconut source)
                if _coconut_match_check_10:  #339 (line in Coconut source)
                    token = _coconut_match_set_name_token  #339 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #339 (line in Coconut source)
                    done = _coconut_match_set_name_done  #339 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #339 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)

                    try:  #339 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #339 (line in Coconut source)
                    except _coconut.NameError:  #339 (line in Coconut source)
                        _coconut_tre_check_0 = False  #339 (line in Coconut source)
                    if _coconut_tre_check_0:  #339 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, token))  #339 (line in Coconut source)
                        continue  #339 (line in Coconut source)
                    else:  #339 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, token))  #339 (line in Coconut source)




            if _coconut_match_check_10 is False:  #325 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _optimized:', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)
            return None  #325 (line in Coconut source)

    _coconut_recursive_func_4 = _optimized  #325 (line in Coconut source)



def _optimized_range(included: bool, ranges: _coconut.typing.Sequence[CharOrRange], at_start: bool) -> Token:  #342 (line in Coconut source)
    bounds = sorted(((low, high) for low, high in ((r, r) if (isinstance)(r, str) else r for r in ranges) if low <= high))  #343 (line in Coconut source)
    simple: T.List[CharOrRange] = [  #344 (line in Coconut source)
        r for low, high in _joined(bounds[1:], bounds[:1])  #345 (line in Coconut source)
        for r in ([low,] if low == high else [low, high] if ord(high) == ord(low) + 1 else [(low, high),])]  #346 (line in Coconut source)
    _coconut_case_match_to_0 = [r for r in simple if not included or not isPathSeparator(r[0]) and not (at_start and r == ".")]  #348 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #349 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #349 (line in Coconut source)
        _coconut_case_match_check_0 = True  #349 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #349 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #349 (line in Coconut source)
        return Unmatchable() if included else NonPathSeparator()  #350 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #351 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #351 (line in Coconut source)
            c = _coconut_sentinel  #351 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #351 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_case_match_to_0[0]  #351 (line in Coconut source)
            _coconut_case_match_check_0 = True  #351 (line in Coconut source)
        if _coconut_case_match_check_0:  #351 (line in Coconut source)
            c = _coconut_match_set_name_c  #351 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included and (isinstance)(c, str)):  #351 (line in Coconut source)
            _coconut_case_match_check_0 = False  #351 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #351 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [c] if included and c `isinstance` str:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                assert included and (isinstance)(c, str)  #351 (line in Coconut source)
            return Literal(c)  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #353 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #353 (line in Coconut source)
            _coconut_match_temp_123 = _coconut_case_match_to_0[0]  #353 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list) or _coconut.isinstance(_coconut_match_temp_123, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_123) == 2) and (_coconut_match_temp_123[0] == "\0") and (_coconut_match_temp_123[1] == "\U0010FFFF"):  #353 (line in Coconut source)
                _coconut_case_match_check_0 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included):  #353 (line in Coconut source)
            _coconut_case_match_check_0 = False  #353 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_123, _coconut.str_like_types)):  #353 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [("\\0", "\\U0010FFFF")] if included:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                assert included  #353 (line in Coconut source)
            return NonPathSeparator()  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
        matching = _coconut_case_match_to_0  #355 (line in Coconut source)
        return CharRange(included, tuple(matching))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimized_range)  #342 (line in Coconut source)


if TYPE_CHECKING:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    def _joined(todo: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #359 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #359 (line in Coconut source)

        _coconut_case_item_33 = todo  #362 (line in Coconut source)
        _coconut_case_item_34 = done  #362 (line in Coconut source)
        if _coconut.bool():  #362 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_33, (_coconut.str, _coconut.bytes))  #362 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_33) >= 1  #362 (line in Coconut source)
            _coconut_case_item_35 = _coconut_case_item_33[0]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_35, (_coconut.str, _coconut.bytes))  #362 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_35) == 2  #362 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_34, (_coconut.str, _coconut.bytes))  #362 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_34) >= 1  #362 (line in Coconut source)
            _coconut_case_item_36 = _coconut_case_item_34[-1]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_36, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_36, (_coconut.str, _coconut.bytes))  #362 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_36) == 2  #362 (line in Coconut source)
            low = _coconut_case_item_35[0]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            high = _coconut_case_item_35[1]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            _coconut_case_rest_17 = _coconut.list(_coconut_case_item_33)[1:]  #362 (line in Coconut source)
            start = _coconut_case_item_36[0]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            end = _coconut_case_item_36[1]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_34)[0:-1]  #362 (line in Coconut source)
            if ord(low) <= ord(end) + 1:  #362 (line in Coconut source)
                return _joined(_coconut_case_rest_17, [*before, (start, max(high, end))])  #363 (line in Coconut source)
        _coconut_case_item_37 = todo  #364 (line in Coconut source)
        if _coconut.bool():  #364 (line in Coconut source)
            bounds = _coconut_sentinel  #364 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_37, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_37, (_coconut.str, _coconut.bytes))  #364 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_37) >= 1  #364 (line in Coconut source)
            _coconut_case_rest_18 = _coconut.list(_coconut_case_item_37)[1:]  #364 (line in Coconut source)
            return _joined(_coconut_case_rest_18, [*done, bounds])  #364 (line in Coconut source)
        return done  #365 (line in Coconut source)


# Matching:


else:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #360 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #359 (line in Coconut source)
        def _coconut_mock_5(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #359 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #359 (line in Coconut source)
        while True:  #359 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #359 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #359 (line in Coconut source)
            if not _coconut_match_check_11:  #362 (line in Coconut source)
                if _coconut_match_args_len == 2:  #362 (line in Coconut source)
                    if ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable))):  #362 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut.list(_coconut_match_args[0])  #362 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.list(_coconut_match_args[1])  #362 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_124) >= 1) and (_coconut.len(_coconut_match_temp_125) >= 1):  #362 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_match_temp_124[0]  #362 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut_match_temp_125[-1]  #362 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list) or _coconut.isinstance(_coconut_match_temp_126, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_126) == 2) and ((_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list) or _coconut.isinstance(_coconut_match_temp_127, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_127) == 2):  #362 (line in Coconut source)
                                _coconut_match_set_name_low = _coconut_match_temp_126[0]  #362 (line in Coconut source)
                                _coconut_match_set_name_high = _coconut_match_temp_126[1]  #362 (line in Coconut source)
                                _coconut_match_temp_128 = _coconut_match_temp_124[1:]  #362 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_127[0]  #362 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_127[1]  #362 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut_match_temp_125[:-1]  #362 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_128  #362 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_129  #362 (line in Coconut source)
                                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                    _coconut_match_check_11 = True  #362 (line in Coconut source)
                if _coconut_match_check_11:  #362 (line in Coconut source)
                    low = _coconut_match_set_name_low  #362 (line in Coconut source)
                    high = _coconut_match_set_name_high  #362 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #362 (line in Coconut source)
                    start = _coconut_match_set_name_start  #362 (line in Coconut source)
                    end = _coconut_match_set_name_end  #362 (line in Coconut source)
                    before = _coconut_match_set_name_before  #362 (line in Coconut source)
                    if ord(low) <= ord(end) + 1:  #362 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_126, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_127, _coconut.str_like_types)):  #362 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joined:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)

                        try:  #363 (line in Coconut source)
                            _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #363 (line in Coconut source)
                        except _coconut.NameError:  #363 (line in Coconut source)
                            _coconut_tre_check_0 = False  #363 (line in Coconut source)
                        if _coconut_tre_check_0:  #363 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*before, (start, max(high, end))])  #363 (line in Coconut source)
                            continue  #363 (line in Coconut source)
                        else:  #363 (line in Coconut source)
                            return _coconut_tail_call_of(_joined)(rest, [*before, (start, max(high, end))])  #363 (line in Coconut source)

                    else:  #362 (line in Coconut source)
                        _coconut_match_check_11 = False  #362 (line in Coconut source)

            if not _coconut_match_check_11:  #364 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #364 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut.list(_coconut_match_args[0])  #364 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #364 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_130) >= 1:  #364 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_130[0]  #364 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_131  #364 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut_match_temp_130[1:]  #364 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_132  #364 (line in Coconut source)
                            if not _coconut_match_kwargs:  #364 (line in Coconut source)
                                _coconut_match_check_11 = True  #364 (line in Coconut source)
                if _coconut_match_check_11:  #364 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #364 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #364 (line in Coconut source)
                    done = _coconut_match_set_name_done  #364 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #364 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joined:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)

                    try:  #364 (line in Coconut source)
                        _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #364 (line in Coconut source)
                    except _coconut.NameError:  #364 (line in Coconut source)
                        _coconut_tre_check_0 = False  #364 (line in Coconut source)
                    if _coconut_tre_check_0:  #364 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*done, bounds])  #364 (line in Coconut source)
                        continue  #364 (line in Coconut source)
                    else:  #364 (line in Coconut source)
                        return _coconut_tail_call_of(_joined)(rest, [*done, bounds])  #364 (line in Coconut source)


            if not _coconut_match_check_11:  #365 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #365 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_133  #365 (line in Coconut source)
                    if not _coconut_match_kwargs:  #365 (line in Coconut source)
                        _coconut_match_check_11 = True  #365 (line in Coconut source)
                if _coconut_match_check_11:  #365 (line in Coconut source)
                    done = _coconut_match_set_name_done  #365 (line in Coconut source)

                    return done  #365 (line in Coconut source)






            if _coconut_match_check_11 is False:  #359 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _joined:', _coconut_match_args, _coconut_match_kwargs)  #359 (line in Coconut source)
            return None  #359 (line in Coconut source)

    _coconut_recursive_func_5 = _joined  #359 (line in Coconut source)



class MatchOptions(_coconut.typing.NamedTuple("MatchOptions", [("matchDotsImplicitly", 'bool'), ("ignoreCase", 'bool'), ("ignoreDotSlash", 'bool')])):  #371 (line in Coconut source)
    """
    data MatchOptions = MatchOptions
        { matchDotsImplicitly :: Bool  -- *, ?, and **/ match a . at the beginning of a name
        , ignoreCase          :: Bool
        , ignoreDotSlash      :: Bool  -- a ./ at the beginning doesn't matter
        }
    """  #382 (line in Coconut source)


#: matchPosix :: MatchOptions
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash')  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        matchDotsImplicitly: bool  #371 (line in Coconut source)
        ignoreCase: bool  #371 (line in Coconut source)
        ignoreDotSlash: bool  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchDotsImplicitly, ignoreCase, ignoreDotSlash,) = _coconut.data_field_getters(3)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    def __new__(cls,  #371 (line in Coconut source)
        matchDotsImplicitly: bool=False,  #372 (line in Coconut source)
        ignoreCase: bool=False,  #373 (line in Coconut source)
        ignoreDotSlash: bool=True):  #374 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchDotsImplicitly, ignoreCase, ignoreDotSlash))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #371 (line in Coconut source)
        _field_defaults = {"matchDotsImplicitly": __new__.__defaults__[0], "ignoreCase": __new__.__defaults__[1], "ignoreDotSlash": __new__.__defaults__[2]}  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash'))  #371 (line in Coconut source)

matchPosix = MatchOptions()  #386 (line in Coconut source)

#: matchDefault :: MatchOptions
matchDefault = matchPosix  #389 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def match(pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #392 (line in Coconut source)
    """
    match :: Pattern -> FilePath -> Bool
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(matchWith)(matchDefault, pattern, path)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #392 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def matchWith(opts: MatchOptions, pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #399 (line in Coconut source)
    """
    matchWith :: MatchOptions -> Pattern -> FilePath -> Bool
    """  #402 (line in Coconut source)
    _coconut_where_tokens_0 = tuple(_compiled(pattern).unPattern)  #407 (line in Coconut source)


    if opts.ignoreCase:  #404 (line in Coconut source)
        return _coconut_tail_call_of(_matcher)(opts, tuple(map(_token_lower, _coconut_where_tokens_0)), path.lower())  #404 (line in Coconut source)
    return _coconut_tail_call_of(_matcher)(opts, _coconut_where_tokens_0, path)  #404 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchWith)  #399 (line in Coconut source)


if TYPE_CHECKING:  #410 (line in Coconut source)
    def _token_lower(token: Token) -> Token:  #410 (line in Coconut source)

        if _coconut.isinstance(token, Literal):  #412 (line in Coconut source)
            text = token.text  #412 (line in Coconut source)
            return Literal(text.lower())  #412 (line in Coconut source)
        return token  #413 (line in Coconut source)


else:  #410 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'Token', "return": 'Token'})  #410 (line in Coconut source)
    def _token_lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #410 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
        if not _coconut_match_check_12:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, Literal):  #412 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Literal and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Literal, 'Literal', 1)  #412 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_135[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_12 = True  #412 (line in Coconut source)
            if _coconut_match_check_12:  #412 (line in Coconut source)
                text = _coconut_match_set_name_text  #412 (line in Coconut source)

                return Literal(text.lower())  #412 (line in Coconut source)

        if not _coconut_match_check_12:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #413 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_136  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_12 = True  #413 (line in Coconut source)
            if _coconut_match_check_12:  #413 (line in Coconut source)
                token = _coconut_match_set_name_token  #413 (line in Coconut source)

                return token  #413 (line in Coconut source)



        if _coconut_match_check_12 is False:  #410 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_lower:', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)




@_coconut_tco  #416 (line in Coconut source)
def _matcher(opts: MatchOptions, tokens: T.Tuple[Token, ...], path: str) -> bool:  #416 (line in Coconut source)
# `rest(i, at)` is whether the tokens from i match the path from at. Remembering that
#  keeps the time that patterns with many wildcards take polynomial.
    size = len(path)  #419 (line in Coconut source)

    def separators_from(at: int) -> int:  #421 (line in Coconut source)
        return next((i for i in range(at, size) if not isPathSeparator(path[i])), size)  #421 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(separators_from, None, lambda: {"int": lambda: int})  #421 (line in Coconut source)


    @memoize(None)  #423 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def rest(i: int, at: int) -> bool:  #424 (line in Coconut source)
        if i == len(tokens):  #425 (line in Coconut source)
            return at == size  #426 (line in Coconut source)
        if at == size:  #427 (line in Coconut source)
            return tokens[i:] == (AnyNonPathSeparator(),)  #428 (line in Coconut source)
        _coconut_case_match_to_1 = tokens[i]  #429 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #430 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #430 (line in Coconut source)
            text = _coconut_sentinel  #430 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Literal):  #430 (line in Coconut source)
            _coconut_match_temp_137 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Literal and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Literal, 'Literal', 1)  #430 (line in Coconut source)
            if _coconut_match_temp_137 is not None:  #430 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_137[0]  #430 (line in Coconut source)
                _coconut_case_match_check_1 = True  #430 (line in Coconut source)
        if _coconut_case_match_check_1:  #430 (line in Coconut source)
            text = _coconut_match_set_name_text  #430 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #430 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                return path.startswith(text, at) and rest(i + 1, at + len(text))  #431 (line in Coconut source)
            else:  #431 (line in Coconut source)
                _coconut_tail_operand_0 = path.startswith(text, at)  #431 (line in Coconut source)
                if not _coconut_tail_operand_0:  #431 (line in Coconut source)
                    return _coconut_tail_operand_0  #431 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + len(text))  #431 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #432 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator):  #432 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NonPathSeparator, 'NonPathSeparator', 0)  #432 (line in Coconut source)
                if _coconut_match_temp_138 is not None:  #432 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #432 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #432 (line in Coconut source)
                if isPathSeparator(path[at]):  #433 (line in Coconut source)
                    return False  #433 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + 1)  #433 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #434 (line in Coconut source)
            if TYPE_CHECKING:  #434 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #434 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, PathSeparator):  #434 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is PathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, PathSeparator, 'PathSeparator', 0)  #434 (line in Coconut source)
                if _coconut_match_temp_139 is not None:  #434 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #434 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #434 (line in Coconut source)
                if TYPE_CHECKING:  #435 (line in Coconut source)
                    return isPathSeparator(path[at]) and at_start(after_separators(i), separators_from(at))  #435 (line in Coconut source)
                else:  #435 (line in Coconut source)
                    _coconut_tail_operand_0 = isPathSeparator(path[at])  #435 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #435 (line in Coconut source)
                        return _coconut_tail_operand_0  #435 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(after_separators(i), separators_from(at))  #435 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #436 (line in Coconut source)
                _coconut_match_set_name_included = _coconut_sentinel  #436 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_sentinel  #436 (line in Coconut source)
                included = _coconut_sentinel  #436 (line in Coconut source)
                ranges = _coconut_sentinel  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, CharRange):  #436 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CharRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, CharRange, 'CharRange', 2)  #436 (line in Coconut source)
                if _coconut_match_temp_140 is not None:  #436 (line in Coconut source)
                    _coconut_match_set_name_included = _coconut_match_temp_140[0]  #436 (line in Coconut source)
                    _coconut_match_set_name_ranges = _coconut_match_temp_140[1]  #436 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #436 (line in Coconut source)
            if _coconut_case_match_check_1:  #436 (line in Coconut source)
                included = _coconut_match_set_name_included  #436 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #436 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #436 (line in Coconut source)
                if TYPE_CHECKING:  #437 (line in Coconut source)
                    return (not isPathSeparator(path[at])  #438 (line in Coconut source)
                        and _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #439 (line in Coconut source)
                        and rest(i + 1, at + 1))  #440 (line in Coconut source)
                else:  #438 (line in Coconut source)
                    if isPathSeparator(path[at]):  #438 (line in Coconut source)
                        return False  #438 (line in Coconut source)
                    _coconut_tail_operand_0 = _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #439 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #440 (line in Coconut source)
                        return _coconut_tail_operand_0  #440 (line in Coconut source)
                    return _coconut_tail_call_of(rest)(i + 1, at + 1)  #440 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #442 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_sentinel  #442 (line in Coconut source)
                low = _coconut_sentinel  #442 (line in Coconut source)
                high = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, OpenRange):  #442 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is OpenRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, OpenRange, 'OpenRange', 2)  #442 (line in Coconut source)
                if _coconut_match_temp_141 is not None:  #442 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_141[0]  #442 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_141[1]  #442 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #442 (line in Coconut source)
            if _coconut_case_match_check_1:  #442 (line in Coconut source)
                low = _coconut_match_set_name_low  #442 (line in Coconut source)
                high = _coconut_match_set_name_high  #442 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #442 (line in Coconut source)
                return any((rest(i + 1, at + n) for n in _number_lengths(low, high, path[at:])))  #443 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #444 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator):  #444 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyNonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #444 (line in Coconut source)
                if _coconut_match_temp_142 is not None:  #444 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #444 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #444 (line in Coconut source)
                end = next((k for k in range(at, size) if isPathSeparator(path[k])), size)  #445 (line in Coconut source)
                return any((rest(i + 1, k) for k in range(at, end + 1)))  #446 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #447 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory):  #447 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyDirectory and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyDirectory, 'AnyDirectory', 0)  #447 (line in Coconut source)
                if _coconut_match_temp_143 is not None:  #447 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #447 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #447 (line in Coconut source)
                return any(  #448 (line in Coconut source)
                    (rest(i + 1, k) for k in _name_starts(opts.matchDotsImplicitly, path, separators_from(at))))  #449 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #451 (line in Coconut source)
            if TYPE_CHECKING:  #451 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #451 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #451 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Unmatchable and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Unmatchable, 'Unmatchable', 0)  #451 (line in Coconut source)
                if _coconut_match_temp_144 is not None:  #451 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #451 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #451 (line in Coconut source)
                return False  #452 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Literal) or _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, PathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, CharRange) or _coconut.isinstance(_coconut_case_match_to_1, OpenRange) or _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory) or _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #429 (line in Coconut source)
                    _coconut.match_already_handled()  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #429 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #429 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #423 (line in Coconut source)


    def after_separators(i: int) -> int:  #454 (line in Coconut source)
        return next((k for k in range(i, len(tokens)) if tokens[k] != PathSeparator()), len(tokens))  #455 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_separators, None, lambda: {"int": lambda: int})  #454 (line in Coconut source)


    @_coconut_tco  #457 (line in Coconut source)
    def at_start(i: int, at: int) -> bool:  #457 (line in Coconut source)
        """rest, at the beginning of a name."""  #458 (line in Coconut source)
        while True:  #457 (line in Coconut source)
            after = tokens[i:i + 3]  #459 (line in Coconut source)
            dot_slash = path.startswith(".", at) and separators_from(at + 1) > at + 1  #460 (line in Coconut source)
            if after[:2] == (Literal("."), AnyDirectory()) and path.startswith("..", at):  #461 (line in Coconut source)
                return False  #462 (line in Coconut source)
            if after[:2] == (Literal("."), PathSeparator()) and opts.ignoreDotSlash:  #463 (line in Coconut source)
                try:  #464 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #464 (line in Coconut source)
                except _coconut.NameError:  #464 (line in Coconut source)
                    _coconut_tre_check_0 = False  #464 (line in Coconut source)
                if _coconut_tre_check_0:  #464 (line in Coconut source)
                    (i, at,) = (after_separators(i + 1), separators_from(at + 1) if dot_slash else at,)  #464 (line in Coconut source)
                    continue  #464 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(after_separators(i + 1), separators_from(at + 1) if dot_slash else at)  #464 (line in Coconut source)

            if dot_slash and after == (Literal("."), AnyNonPathSeparator(), PathSeparator()):  #465 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 3, at + 2)  #466 (line in Coconut source)
            if dot_slash and opts.ignoreDotSlash:  #467 (line in Coconut source)
                try:  #468 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #468 (line in Coconut source)
                except _coconut.NameError:  #468 (line in Coconut source)
                    _coconut_tre_check_0 = False  #468 (line in Coconut source)
                if _coconut_tre_check_0:  #468 (line in Coconut source)
                    (i, at,) = (i, separators_from(at + 1),)  #468 (line in Coconut source)
                    continue  #468 (line in Coconut source)
                else:  #468 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(i, separators_from(at + 1))  #468 (line in Coconut source)

            if path.startswith(".", at) and not opts.matchDotsImplicitly and not isLiteral(Pattern(after[:1])):  #469 (line in Coconut source)
                return False  #470 (line in Coconut source)
            return _coconut_tail_call_of(rest)(i, at)  #471 (line in Coconut source)
            return None  #457 (line in Coconut source)

    _coconut_recursive_func_6 = at_start  #457 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at_start, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #457 (line in Coconut source)


    return _coconut_tail_call_of(at_start)(0, 0)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #416 (line in Coconut source)


def _in_ranges(ignore_case: bool, ranges: _coconut.typing.Sequence[CharOrRange], c: str) -> bool:  #476 (line in Coconut source)
    return any(  #477 (line in Coconut source)
        (c == r or ignore_case and c.upper() == r if (isinstance)(r, str)  #478 (line in Coconut source)
        else r[0] <= c <= r[1] or ignore_case and r[0] <= c.upper() <= r[1]  #479 (line in Coconut source)
        for r in ranges))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_ranges)  #476 (line in Coconut source)


def _number_lengths(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], s: str) -> _coconut.typing.Iterable[int]:  #484 (line in Coconut source)
    """How long the numbers in a range that s starts with are."""  #485 (line in Coconut source)
    digits = "".join(takewhile("0123456789".__contains__, s))  #486 (line in Coconut source)
    return (n for n in range(1, len(digits) + 1) if _in_bounds(low, high, digits[:n].lstrip("0") or "0"))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_lengths)  #484 (line in Coconut source)


def _in_bounds(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], number: str) -> bool:  #490 (line in Coconut source)
    """Compares numbers without converting them, since they can be of any length."""  #491 (line in Coconut source)
    return (low is None or (len(low), low) <= (len(number), number)) and (  #492 (line in Coconut source)
        high is None or (len(number), number) <= (len(high), high))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_bounds)  #490 (line in Coconut source)


def _name_starts(dots: bool, path: str, start: int) -> _coconut.typing.Sequence[int]:  #497 (line in Coconut source)
    """Where the names in a path from start on begin, without going through directories that start with a dot."""  #498 (line in Coconut source)
    ends = [i for i in range(start, len(path)) if isPathSeparator(path[i])]  #499 (line in Coconut source)
    starts = [start, *(i + 1 for i in ends if i + 1 == len(path) or not isPathSeparator(path[i + 1]))]  #500 (line in Coconut source)
    hidden = [k for k, at in enumerate(starts) if path[at:at + 1] == "."]  #501 (line in Coconut source)
    return starts if dots or not hidden else starts[:hidden[0] + 1]  #502 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_starts)  #497 (line in Coconut source)


class GlobOptions(_coconut.typing.NamedTuple("GlobOptions", [("matchOptions", 'MatchOptions'), ("includeUnmatched", 'bool')])):  #508 (line in Coconut source)
    """
    data GlobOptions = GlobOptions
        { matchOptions     :: MatchOptions
        , includeUnmatched :: Bool  -- also find the files that no pattern matches
        }
    """  #514 (line in Coconut source)


#: globDefault :: GlobOptions
    __slots__ = ()  #508 (line in Coconut source)
    _coconut_is_data = True  #508 (line in Coconut source)
    __match_args__ = ('matchOptions', 'includeUnmatched')  #508 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #508 (line in Coconut source)
    def __eq__(self, other):  #508 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #508 (line in Coconut source)
    def __hash__(self):  #508 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        matchOptions: MatchOptions  #508 (line in Coconut source)
        includeUnmatched: bool  #508 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #508 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #508 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #508 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #508 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #508 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchOptions, includeUnmatched,) = _coconut.data_field_getters(2)  #508 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #508 (line in Coconut source)
    def __new__(cls, matchOptions: MatchOptions=matchDefault, includeUnmatched: bool=False):  #508 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchOptions, includeUnmatched))  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #508 (line in Coconut source)
        _field_defaults = {"matchOptions": __new__.__defaults__[0], "includeUnmatched": __new__.__defaults__[1]}  #508 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchOptions', 'includeUnmatched'))  #508 (line in Coconut source)

globDefault = GlobOptions()  #518 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def glob(pattern: _coconut.typing.Union[Pattern, str]) -> IO[T.List[str]]:  #521 (line in Coconut source)
    """
    glob :: String -> IO [FilePath]
    -- the files and directories that match a pattern, from the current directory
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(globDir1)(pattern, "")  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glob)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def globDir1(pattern: _coconut.typing.Union[Pattern, str], path: str) -> IO[T.List[str]]:  #529 (line in Coconut source)
    """
    globDir1 :: Pattern -> FilePath -> IO [FilePath]
    -- in a directory, whose path is at the beginning of each of the results
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: found[0], globDir([pattern,], path))  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir1)  #529 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def globDir(patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])], path: str) -> IO[T.List[T.List[str]]]:  #537 (line in Coconut source)
    """
    globDir :: [Pattern] -> FilePath -> IO [[FilePath]]
    -- what matches each of some patterns
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), globDirWith(globDefault, patterns, path))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir)  #537 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def globDirWith(  #545 (line in Coconut source)
    opts: GlobOptions, patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])], path: str,  #546 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])]:  #547 (line in Coconut source)
    """
    globDirWith :: GlobOptions -> [Pattern] -> FilePath -> IO ([[FilePath]], Maybe [FilePath])
    -- with includeUnmatched, also what doesn't match any of them
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _glob_all(opts, list(map(_compiled, patterns)), path))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDirWith)  #545 (line in Coconut source)


if TYPE_CHECKING:  #555 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[str], T.List[str]])')  # type: _coconut.typing.TypeAlias  #555 (line in Coconut source)
else:  #555 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[str], T.List[str]])', _coconut.globals())  #555 (line in Coconut source)



if TYPE_CHECKING:  #558 (line in Coconut source)
    def _glob_all(opts: GlobOptions, patterns: T.List[Pattern], path: str,) -> (_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]]):  #558 (line in Coconut source)

        _coconut_case_item_38 = patterns  #562 (line in Coconut source)
        if _coconut.bool():  #562 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_38, _coconut.abc.Sequence)  #562 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_38) == 1  #562 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut_case_item_38[0]  # pyright: ignore[reportGeneralTypeIssues]  #562 (line in Coconut source)
            if not opts.includeUnmatched:  #562 (line in Coconut source)
                prefix, rest = commonDirectory(_coconut_case_pattern_1)  #564 (line in Coconut source)
                return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #565 (line in Coconut source)
        _coconut_case_item_39 = patterns  #566 (line in Coconut source)
        if _coconut.bool():  #566 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_39, _coconut.abc.Sequence)  #566 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_39) == 0  #566 (line in Coconut source)
            if opts.includeUnmatched:  #566 (line in Coconut source)
                return ([], Just(_contents(path or _getcwd())))  #566 (line in Coconut source)
        found = [_glob_one(opts, pattern, path) for pattern in patterns]  #568 (line in Coconut source)
        matched = {name for names, _ in found for name in names}  #569 (line in Coconut source)
        others = list(nub((name for _, names in found for name in names if name not in matched)))  #570 (line in Coconut source)
        return ([names for names, _ in found], Just(others) if opts.includeUnmatched else nothing)  #571 (line in Coconut source)


else:  #558 (line in Coconut source)
    @_coconut_match_params('0 opts, patterns, path', {"opts": 'GlobOptions', "patterns": 'T.List[Pattern]', "path": 'str', "return": '(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])'})  #558 (line in Coconut source)
    def _glob_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #558 (line in Coconut source)
        if not _coconut_match_check_13:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #562 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #562 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #562 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[1]  #562 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #562 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list) or _coconut.isinstance(_coconut_match_temp_145, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_145) == 1):  #562 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_match_temp_145[0]  #562 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_146  #562 (line in Coconut source)
                    if not _coconut_match_kwargs:  #562 (line in Coconut source)
                        _coconut_match_check_13 = True  #562 (line in Coconut source)
            if _coconut_match_check_13:  #562 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #562 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #562 (line in Coconut source)
                path = _coconut_match_set_name_path  #562 (line in Coconut source)
                if not opts.includeUnmatched:  #562 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_145, _coconut.str_like_types)):  #562 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #562 (line in Coconut source)
# (without listing the directories that the pattern names)
                    prefix, rest = commonDirectory(pattern)  #564 (line in Coconut source)
                    return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #565 (line in Coconut source)
                else:  #562 (line in Coconut source)
                    _coconut_match_check_13 = False  #562 (line in Coconut source)

        if not _coconut_match_check_13:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #566 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1]  #566 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #566 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 0):  #566 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_148  #566 (line in Coconut source)
                    if not _coconut_match_kwargs:  #566 (line in Coconut source)
                        _coconut_match_check_13 = True  #566 (line in Coconut source)
            if _coconut_match_check_13:  #566 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #566 (line in Coconut source)
                path = _coconut_match_set_name_path  #566 (line in Coconut source)
                if opts.includeUnmatched:  #566 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #566 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #566 (line in Coconut source)

                    return ([], Just(_contents(path or _getcwd())))  #566 (line in Coconut source)
                else:  #566 (line in Coconut source)
                    _coconut_match_check_13 = False  #566 (line in Coconut source)

        if not _coconut_match_check_13:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #567 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("patterns" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #567 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("patterns")  #567 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #567 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_149  #567 (line in Coconut source)
                _coconut_match_set_name_patterns = _coconut_match_temp_150  #567 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_151  #567 (line in Coconut source)
                if not _coconut_match_kwargs:  #567 (line in Coconut source)
                    _coconut_match_check_13 = True  #567 (line in Coconut source)
            if _coconut_match_check_13:  #567 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #567 (line in Coconut source)
                patterns = _coconut_match_set_name_patterns  #567 (line in Coconut source)
                path = _coconut_match_set_name_path  #567 (line in Coconut source)

                found = [_glob_one(opts, pattern, path) for pattern in patterns]  #568 (line in Coconut source)
                matched = {name for names, _ in found for name in names}  #569 (line in Coconut source)
                others = list(nub((name for _, names in found for name in names if name not in matched)))  #570 (line in Coconut source)
                return ([names for names, _ in found], Just(others) if opts.includeUnmatched else nothing)  #571 (line in Coconut source)



        if _coconut_match_check_13 is False:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_all:', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)




@_coconut_tco  #574 (line in Coconut source)
def _glob_one(opts: GlobOptions, pattern: Pattern, path: str) -> _Found:  #574 (line in Coconut source)
    drive, rest = _split_drive(pattern)  #575 (line in Coconut source)
    start = takeDrive(_getcwd()) if drive == "" else drive if drive is not None else path or _getcwd()  #576 (line in Coconut source)
    return _coconut_tail_call_of(_glob_in)(opts, _separate(rest), start)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_one)  #574 (line in Coconut source)


def _is_real_directory(path: str) -> bool:  #580 (line in Coconut source)
    return _isdir(path) and (isDrive(path) or not _islink(path.rstrip(_sep)))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_real_directory)  #580 (line in Coconut source)


def _names_in(path: str) -> T.List[str]:  #583 (line in Coconut source)
    """What's in a directory, with . and .. first, or nothing if it can't be read."""  #584 (line in Coconut source)
    try:  #585 (line in Coconut source)
        return [_curdir, _pardir, *sorted(_listdir(path))]  #586 (line in Coconut source)
    except OSError:  #587 (line in Coconut source)
        return []  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #583 (line in Coconut source)


def _contents(path: str) -> T.List[str]:  #591 (line in Coconut source)
    """A directory, and everything in it."""  #592 (line in Coconut source)
    paths = [_join(path, name) for name in _names_in(path)[2:]]  #593 (line in Coconut source)
    directories = list(filter(_is_real_directory, paths))  #594 (line in Coconut source)
    return [path, *(p for p in paths if p not in directories), *flatten(map(_contents, directories))]  #595 (line in Coconut source)


# A pattern is split at its separators into the name of a directory (Dir), a **/ with what's
#  in front of it (AnyDir), or the name of a file (Any), with how many separators there are.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #591 (line in Coconut source)


class _coconut_union__Part(_coconut.union_base):  #602 (line in Coconut source)
    __slots__ = ()  #602 (line in Coconut source)
    if TYPE_CHECKING:  #602 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Any], _coconut.typing.Type[_Dir], _coconut.typing.Type[_AnyDir]], ...]]'  #602 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Part]]'  #602 (line in Coconut source)
    else:  #602 (line in Coconut source)
        _coconut_union_variants = ('_Any', '_Dir', '_AnyDir')  #602 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Part'))(_coconut_union__Part)  #602 (line in Coconut source)
class _Any(_coconut_union__Part, _coconut.typing.NamedTuple("_Any", [("pattern", 'Pattern')]), _coconut.union_variant):  #603 (line in Coconut source)
    __slots__ = ()  #603 (line in Coconut source)
    _coconut_is_data = True  #603 (line in Coconut source)
    __match_args__ = ('pattern',)  #603 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #603 (line in Coconut source)
    def __eq__(self, other):  #603 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #603 (line in Coconut source)
    def __hash__(self):  #603 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        pattern: Pattern  #603 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #603 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #603 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #603 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #603 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #603 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #603 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #603 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #603 (line in Coconut source)
class _Dir(_coconut_union__Part, _coconut.typing.NamedTuple("_Dir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #604 (line in Coconut source)
    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        slashes: int  #604 (line in Coconut source)
        pattern: Pattern  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #604 (line in Coconut source)
class _AnyDir(_coconut_union__Part, _coconut.typing.NamedTuple("_AnyDir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #605 (line in Coconut source)
    __slots__ = ()  #605 (line in Coconut source)
    _coconut_is_data = True  #605 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #605 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #605 (line in Coconut source)
    def __eq__(self, other):  #605 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #605 (line in Coconut source)
    def __hash__(self):  #605 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        slashes: int  #605 (line in Coconut source)
        pattern: Pattern  #605 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #605 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #605 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #605 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #605 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #605 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #605 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #605 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #605 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    _Part = _Any | _Dir | _AnyDir  #602 (line in Coconut source)
else:  #602 (line in Coconut source)
    _coconut_union__Part.__union_variants__ = (_Any, _Dir, _AnyDir)  #602 (line in Coconut source)
    _coconut_union__Part.__union__ = _coconut_union__Part  #602 (line in Coconut source)
    _Part = _coconut_union__Part  #602 (line in Coconut source)

@_coconut_tco  #608 (line in Coconut source)
def _separate(pattern: Pattern) -> _coconut.typing.Sequence[_Part]:  #608 (line in Coconut source)
    return _coconut_tail_call_of(_parts)(pattern.unPattern, (), ())  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separate)  #608 (line in Coconut source)


if TYPE_CHECKING:  #611 (line in Coconut source)
    @_coconut_tco  #611 (line in Coconut source)
    def _parts(todo: _coconut.typing.Sequence[Token], name: _coconut.typing.Sequence[Token], done: _coconut.typing.Sequence[_Part]) -> _coconut.typing.Sequence[_Part]:  #611 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #613 (line in Coconut source)
            return (*done, _Any(Pattern(name))) if name else done  #613 (line in Coconut source)
        _coconut_case_item_40 = todo  #614 (line in Coconut source)
        if _coconut.bool():  #614 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_40, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_40, (_coconut.str, _coconut.bytes))  #614 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_40) >= 1  #614 (line in Coconut source)
            _coconut_case_item_41 = _coconut_case_item_40[0]  # pyright: ignore[reportGeneralTypeIssues]  #614 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_41, PathSeparator) or _coconut.isinstance(_coconut_case_item_41, AnyDirectory))  #614 (line in Coconut source)
            _coconut_case_token_0 = _coconut_case_item_41  #614 (line in Coconut source)
            _coconut_case_rest_19 = _coconut.list(_coconut_case_item_40)[1:]  #614 (line in Coconut source)
            after = _dropwhile_slash(_coconut_case_rest_19)  #615 (line in Coconut source)
            make = _AnyDir if (isinstance)(_coconut_case_token_0, AnyDirectory) else _Dir  #616 (line in Coconut source)
            return _parts(after, (), (*done, make(1 + len(_coconut_case_rest_19) - len(after), Pattern(name))))  #617 (line in Coconut source)
        _coconut_case_item_42 = todo  #618 (line in Coconut source)
        if _coconut.bool():  #618 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #618 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_42, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_42, (_coconut.str, _coconut.bytes))  #618 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_42) >= 1  #618 (line in Coconut source)
            _coconut_case_rest_20 = _coconut.list(_coconut_case_item_42)[1:]  #618 (line in Coconut source)
            return _parts(_coconut_case_rest_20, (*name, _coconut_case_token_1), done)  #618 (line in Coconut source)


        raise _coconut.NotImplementedError  #611 (line in Coconut source)
else:  #611 (line in Coconut source)
    @_coconut_tco  #611 (line in Coconut source)
    @_coconut_match_params('1 todo, name, done', {"todo": '_coconut.typing.Sequence[Token]', "name": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[_Part]', "return": '_coconut.typing.Sequence[_Part]'})  #612 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #611 (line in Coconut source)

        def _coconut_mock_6(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #611 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #611 (line in Coconut source)
        while True:  #611 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #611 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #611 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #611 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #611 (line in Coconut source)
            if not _coconut_match_check_14:  #613 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #613 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[0]  #613 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #613 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #613 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 0):  #613 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_153  #613 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_154  #613 (line in Coconut source)
                        if not _coconut_match_kwargs:  #613 (line in Coconut source)
                            _coconut_match_check_14 = True  #613 (line in Coconut source)
                if _coconut_match_check_14:  #613 (line in Coconut source)
                    name = _coconut_match_set_name_name  #613 (line in Coconut source)
                    done = _coconut_match_set_name_done  #613 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #613 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #613 (line in Coconut source)

                    return (*done, _Any(Pattern(name))) if name else done  #613 (line in Coconut source)

            if not _coconut_match_check_14:  #614 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #614 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #614 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #614 (line in Coconut source)
                        _coconut_match_temp_155 = _coconut.list(_coconut_match_args[0])  #614 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #614 (line in Coconut source)
                        _coconut_match_temp_157 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #614 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_155) >= 1:  #614 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_155[0]  #614 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut_match_temp_155[0]  #614 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_156  #614 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_157  #614 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut_match_temp_155[1:]  #614 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159  #614 (line in Coconut source)
                            if not _coconut_match_kwargs:  #614 (line in Coconut source)
                                _coconut_match_check_14 = True  #614 (line in Coconut source)
                if _coconut_match_check_14:  #614 (line in Coconut source)
                    _coconut_match_check_14 = False  #614 (line in Coconut source)
                    if not _coconut_match_check_14:  #614 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_158, PathSeparator):  #614 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut_match_temp_158 if _coconut_type(_coconut_match_temp_158) is PathSeparator and _coconut.len(_coconut_match_temp_158) == 0 else _coconut_match_data_fields(_coconut_match_temp_158, PathSeparator, 'PathSeparator', 0)  #614 (line in Coconut source)
                            if _coconut_match_temp_160 is not None:  #614 (line in Coconut source)
                                _coconut_match_check_14 = True  #614 (line in Coconut source)

                    if not _coconut_match_check_14:  #614 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_match_temp_158  #614 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_161, AnyDirectory):  #614 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut_match_temp_161 if _coconut_type(_coconut_match_temp_161) is AnyDirectory and _coconut.len(_coconut_match_temp_161) == 0 else _coconut_match_data_fields(_coconut_match_temp_161, AnyDirectory, 'AnyDirectory', 0)  #614 (line in Coconut source)
                            if _coconut_match_temp_162 is not None:  #614 (line in Coconut source)
                                _coconut_match_check_14 = True  #614 (line in Coconut source)


                if _coconut_match_check_14:  #614 (line in Coconut source)
                    token = _coconut_match_set_name_token  #614 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #614 (line in Coconut source)
                    name = _coconut_match_set_name_name  #614 (line in Coconut source)
                    done = _coconut_match_set_name_done  #614 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #614 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #614 (line in Coconut source)

                    after = _dropwhile_slash(rest)  #615 (line in Coconut source)
                    make = _AnyDir if (isinstance)(token, AnyDirectory) else _Dir  #616 (line in Coconut source)
                    try:  #617 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #617 (line in Coconut source)
                    except _coconut.NameError:  #617 (line in Coconut source)
                        _coconut_tre_check_0 = False  #617 (line in Coconut source)
                    if _coconut_tre_check_0:  #617 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #617 (line in Coconut source)
                        continue  #617 (line in Coconut source)
                    else:  #617 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #617 (line in Coconut source)


            if not _coconut_match_check_14:  #618 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #618 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #618 (line in Coconut source)
                        _coconut_match_temp_163 = _coconut.list(_coconut_match_args[0])  #618 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #618 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #618 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_163) >= 1:  #618 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_163[0]  #618 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_164  #618 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_165  #618 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_163[1:]  #618 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_166  #618 (line in Coconut source)
                            if not _coconut_match_kwargs:  #618 (line in Coconut source)
                                _coconut_match_check_14 = True  #618 (line in Coconut source)
                if _coconut_match_check_14:  #618 (line in Coconut source)
                    token = _coconut_match_set_name_token  #618 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #618 (line in Coconut source)
                    name = _coconut_match_set_name_name  #618 (line in Coconut source)
                    done = _coconut_match_set_name_done  #618 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #618 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)

                    try:  #618 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #618 (line in Coconut source)
                    except _coconut.NameError:  #618 (line in Coconut source)
                        _coconut_tre_check_0 = False  #618 (line in Coconut source)
                    if _coconut_tre_check_0:  #618 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(rest, (*name, token), done)  #618 (line in Coconut source)
                        continue  #618 (line in Coconut source)
                    else:  #618 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(rest, (*name, token), done)  #618 (line in Coconut source)




            if _coconut_match_check_14 is False:  #611 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #611 (line in Coconut source)
            return None  #611 (line in Coconut source)

    _coconut_recursive_func_7 = _parts  #611 (line in Coconut source)



def _unseparate(parts: _coconut.typing.Sequence[_Part]) -> Pattern:  #621 (line in Coconut source)
    return Pattern(tuple(flatten(map(_part_tokens, parts))))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseparate)  #621 (line in Coconut source)


if TYPE_CHECKING:  #624 (line in Coconut source)
    def _part_tokens(part: _Part) -> _coconut.typing.Sequence[Token]:  #624 (line in Coconut source)

        if _coconut.isinstance(part, _Any):  #626 (line in Coconut source)
            _coconut_case_pattern_2 = part.pattern  #626 (line in Coconut source)
            return _coconut_case_pattern_2.unPattern  #626 (line in Coconut source)
        if _coconut.isinstance(part, _Dir):  #627 (line in Coconut source)
            _coconut_case_slashes_0 = part.slashes  #627 (line in Coconut source)
            _coconut_case_pattern_3 = part.pattern  #627 (line in Coconut source)
            return [*_coconut_case_pattern_3.unPattern, *[PathSeparator(),] * _coconut_case_slashes_0]  #627 (line in Coconut source)
        if _coconut.isinstance(part, _AnyDir):  #628 (line in Coconut source)
            _coconut_case_slashes_1 = part.slashes  #628 (line in Coconut source)
            _coconut_case_pattern_4 = part.pattern  #628 (line in Coconut source)
            return [*_coconut_case_pattern_4.unPattern, AnyDirectory(), *[PathSeparator(),] * (_coconut_case_slashes_1 - 1)]  #628 (line in Coconut source)


        raise _coconut.NotImplementedError  #624 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(part: _Part) -> None:  #624 (line in Coconut source)
        if _coconut.isinstance(part, _Any) or _coconut.isinstance(part, _Dir) or _coconut.isinstance(part, _AnyDir):  #624 (line in Coconut source)
            pass  #624 (line in Coconut source)
        else:  #624 (line in Coconut source)
            _coconut.match_must_be_total(part)  #624 (line in Coconut source)

else:  #624 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": '_Part', "return": '_coconut.typing.Sequence[Token]'})  #624 (line in Coconut source)
    def _part_tokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #624 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #624 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #624 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #624 (line in Coconut source)
        if not _coconut_match_check_15:  #626 (line in Coconut source)
            if _coconut_match_args_len == 1:  #626 (line in Coconut source)
                _coconut_match_temp_167 = _coconut_match_args[0]  #626 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_167, _Any):  #626 (line in Coconut source)
                    _coconut_match_temp_168 = _coconut_match_temp_167 if _coconut_type(_coconut_match_temp_167) is _Any and _coconut.len(_coconut_match_temp_167) == 1 else _coconut_match_data_fields(_coconut_match_temp_167, _Any, '_Any', 1)  #626 (line in Coconut source)
                    if _coconut_match_temp_168 is not None:  #626 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_168[0]  #626 (line in Coconut source)
                        if not _coconut_match_kwargs:  #626 (line in Coconut source)
                            _coconut_match_check_15 = True  #626 (line in Coconut source)
            if _coconut_match_check_15:  #626 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #626 (line in Coconut source)

                return pattern.unPattern  #626 (line in Coconut source)

        if not _coconut_match_check_15:  #627 (line in Coconut source)
            if _coconut_match_args_len == 1:  #627 (line in Coconut source)
                _coconut_match_temp_169 = _coconut_match_args[0]  #627 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_169, _Dir):  #627 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_match_temp_169 if _coconut_type(_coconut_match_temp_169) is _Dir and _coconut.len(_coconut_match_temp_169) == 2 else _coconut_match_data_fields(_coconut_match_temp_169, _Dir, '_Dir', 2)  #627 (line in Coconut source)
                    if _coconut_match_temp_170 is not None:  #627 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_170[0]  #627 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_170[1]  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_15 = True  #627 (line in Coconut source)
            if _coconut_match_check_15:  #627 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #627 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #627 (line in Coconut source)

                return [*pattern.unPattern, *[PathSeparator(),] * slashes]  #627 (line in Coconut source)

        if not _coconut_match_check_15:  #628 (line in Coconut source)
            if _coconut_match_args_len == 1:  #628 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_match_args[0]  #628 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_171, _AnyDir):  #628 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_match_temp_171 if _coconut_type(_coconut_match_temp_171) is _AnyDir and _coconut.len(_coconut_match_temp_171) == 2 else _coconut_match_data_fields(_coconut_match_temp_171, _AnyDir, '_AnyDir', 2)  #628 (line in Coconut source)
                    if _coconut_match_temp_172 is not None:  #628 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_172[0]  #628 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_172[1]  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_15 = True  #628 (line in Coconut source)
            if _coconut_match_check_15:  #628 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #628 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #628 (line in Coconut source)

                return [*pattern.unPattern, AnyDirectory(), *[PathSeparator(),] * (slashes - 1)]  #628 (line in Coconut source)



        if _coconut_match_check_15 is False:  #624 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_tokens:', _coconut_match_args, _coconut_match_kwargs)  #624 (line in Coconut source)




def _literal_text(tokens: _coconut.typing.Sequence[Token]) -> str:  #631 (line in Coconut source)
    return "".join((token.text if (isinstance)(token, Literal) else _sep for token in tokens))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal_text)  #631 (line in Coconut source)


def _split_drive(pattern: Pattern) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], Pattern]):  #635 (line in Coconut source)
    """The drive that a pattern begins with, which is "" for the current one."""  #636 (line in Coconut source)
    literal, rest = span((_coconut_complex_partial(isinstance, {1: (Literal, PathSeparator)}, 2, ())), pattern.unPattern)  #637 (line in Coconut source)
    drive, path = splitDrive(_literal_text(list(literal)))  #638 (line in Coconut source)
    return (  #639 (line in Coconut source)
        (drive, (_joined_pattern)(Pattern((*map(_plain, path), *rest)))) if drive  #640 (line in Coconut source)
        else ("", pattern) if path and isPathSeparator(path[0])  #641 (line in Coconut source)
        else (None, pattern))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_drive)  #635 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _joined_pattern(pattern: Pattern) -> Pattern:  #646 (line in Coconut source)
    return _coconut_tail_call_of(_optimize)(pattern.unPattern)  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_pattern)  #646 (line in Coconut source)


def commonDirectory(pattern: _coconut.typing.Union[Pattern, str]) -> (_coconut.typing.Tuple[str, Pattern]):  #649 (line in Coconut source)
    """
    commonDirectory :: Pattern -> (FilePath, Pattern)
    -- the directory that everything that matches is in, and the rest of the pattern
    """  #653 (line in Coconut source)
    _coconut_where_parts_0 = _separate(_compiled(pattern))  #655 (line in Coconut source)
    _coconut_where_literal_0 = list(takewhile(lambda part: (isinstance)(part, _Dir) and isLiteral(part.pattern), _coconut_where_parts_0))  #656 (line in Coconut source)
    _coconut_where_rest_0 = _coconut_where_parts_0[len(_coconut_where_literal_0):]  #657 (line in Coconut source)


    return (_join("", *(_literal_text(_part_tokens(part)) for part in _coconut_where_literal_0)), _unseparate(_coconut_where_rest_0))  #654 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonDirectory)  #649 (line in Coconut source)


if TYPE_CHECKING:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def _glob_in(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], path: str) -> _Found:  #660 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #660 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #663 (line in Coconut source)
            return ([path + _sep,], [])  #663 (line in Coconut source)
        return _together((_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #665 (line in Coconut source)


else:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    @_coconut_match_params('0 opts, parts, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "path": 'str', "return": '_Found'})  #661 (line in Coconut source)
    def _glob_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #660 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #660 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #660 (line in Coconut source)
        if not _coconut_match_check_16:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #663 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_args[1]  #663 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #663 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list) or _coconut.isinstance(_coconut_match_temp_173, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_173) == 0):  #663 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_174  #663 (line in Coconut source)
                    if not _coconut_match_kwargs:  #663 (line in Coconut source)
                        _coconut_match_check_16 = True  #663 (line in Coconut source)
            if _coconut_match_check_16:  #663 (line in Coconut source)
                path = _coconut_match_set_name_path  #663 (line in Coconut source)
                if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_173, _coconut.str_like_types)):  #663 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_in:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)

                return ([path + _sep,], [])  #663 (line in Coconut source)

        if not _coconut_match_check_16:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #664 (line in Coconut source)
                _coconut_match_temp_175 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #664 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #664 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #664 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_175  #664 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_176  #664 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_177  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_16 = True  #664 (line in Coconut source)
            if _coconut_match_check_16:  #664 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #664 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #664 (line in Coconut source)
                path = _coconut_match_set_name_path  #664 (line in Coconut source)

                return _coconut_tail_call_of(_together)((_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #665 (line in Coconut source)



        if _coconut_match_check_16 is False:  #660 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_in:', _coconut_match_args, _coconut_match_kwargs)  #660 (line in Coconut source)




def _together(found: _coconut.typing.Iterable[_Found]) -> _Found:  #668 (line in Coconut source)
    _coconut_where_kept_0 = list(found)  #669 (line in Coconut source)
    _coconut_where_matched_0, _coconut_where_others_0 = map(_coconut.operator.itemgetter((0)), _coconut_where_kept_0), map(_coconut.operator.itemgetter((1)), _coconut_where_kept_0)  #670 (line in Coconut source)


    return (list(flatten(_coconut_where_matched_0)), list(flatten(_coconut_where_others_0)))  #668 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #668 (line in Coconut source)


if TYPE_CHECKING:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def _glob_name(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], name: str, path: str) -> _Found:  #673 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1 and _coconut.bool():  #675 (line in Coconut source)
            _coconut_case_item_43 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #675 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_43, _Any)  #675 (line in Coconut source)
            _coconut_case_pattern_5 = _coconut_case_item_43.pattern  #675 (line in Coconut source)
            return ([path,], []) if matchWith(opts.matchOptions, _coconut_case_pattern_5, name) else _not_matched(opts, name, path)  #676 (line in Coconut source)
        _coconut_case_item_44 = parts  #677 (line in Coconut source)
        if _coconut.bool():  #677 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_44, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_44, (_coconut.str, _coconut.bytes))  #677 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_44) >= 1  #677 (line in Coconut source)
            _coconut_case_item_45 = _coconut_case_item_44[0]  # pyright: ignore[reportGeneralTypeIssues]  #677 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_45, _Dir)  #677 (line in Coconut source)
            _coconut_case_slashes_2 = _coconut_case_item_45.slashes  #678 (line in Coconut source)
            _coconut_case_pattern_6 = _coconut_case_item_45.pattern  #678 (line in Coconut source)
            _coconut_case_rest_21 = _coconut.list(_coconut_case_item_44)[1:]  #678 (line in Coconut source)
            return (_glob_in(opts, _coconut_case_rest_21, path + _sep * (_coconut_case_slashes_2 if _coconut_case_rest_21 else _coconut_case_slashes_2 - 1))  #678 (line in Coconut source)
                if _is_real_directory(path) and matchWith(opts.matchOptions, _coconut_case_pattern_6, name)  #679 (line in Coconut source)
                else _not_matched(opts, name, path))  #680 (line in Coconut source)
        _coconut_case_item_46 = parts  #682 (line in Coconut source)
        if _coconut.bool():  #682 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_46, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_46, (_coconut.str, _coconut.bytes))  #682 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_46) >= 1  #682 (line in Coconut source)
            _coconut_case_item_47 = _coconut_case_item_46[0]  # pyright: ignore[reportGeneralTypeIssues]  #682 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_47, _AnyDir)  #682 (line in Coconut source)
            _coconut_case_slashes_3 = _coconut_case_item_47.slashes  #682 (line in Coconut source)
            _coconut_case_pattern_7 = _coconut_case_item_47.pattern  #682 (line in Coconut source)
            _coconut_case_rest_22 = _coconut.list(_coconut_case_item_46)[1:]  #682 (line in Coconut source)
            if name not in (_curdir, _pardir):  #682 (line in Coconut source)
                matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(_coconut_case_rest_22))  #683 (line in Coconut source)
                starts = (  #684 (line in Coconut source)
                    not _coconut_case_pattern_7.unPattern and (opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #685 (line in Coconut source)
                    or matchWith(opts.matchOptions, Pattern((*_coconut_case_pattern_7.unPattern, AnyNonPathSeparator())), name))  #686 (line in Coconut source)
                return (  #688 (line in Coconut source)
                    _not_matched(opts, name, path) if not starts  #689 (line in Coconut source)
                    else _glob_under(opts, _coconut_case_slashes_3, _coconut_case_rest_22, matches, name, path) if _is_real_directory(path)  #690 (line in Coconut source)
                    else ([takeDirectory(path) + _sep * _coconut_case_slashes_3 + name,], []) if matches(name)  #691 (line in Coconut source)
                    else _not_matched(opts, name, path))  #692 (line in Coconut source)
        return _not_matched(opts, name, path)  #694 (line in Coconut source)


else:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    @_coconut_match_params('2 opts, parts, name, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "name": 'str', "path": 'str', "return": '_Found'})  #674 (line in Coconut source)
    def _glob_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #673 (line in Coconut source)
        if not _coconut_match_check_17:  #675 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #675 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #675 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #675 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_args[1]  #675 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #675 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #675 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list) or _coconut.isinstance(_coconut_match_temp_178, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_178) == 1):  #675 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_temp_178[0]  #675 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_179  #675 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_180  #675 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_181, _Any):  #675 (line in Coconut source)
                        _coconut_match_temp_182 = _coconut_match_temp_181 if _coconut_type(_coconut_match_temp_181) is _Any and _coconut.len(_coconut_match_temp_181) == 1 else _coconut_match_data_fields(_coconut_match_temp_181, _Any, '_Any', 1)  #675 (line in Coconut source)
                        if _coconut_match_temp_182 is not None:  #675 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_182[0]  #675 (line in Coconut source)
                            if not _coconut_match_kwargs:  #675 (line in Coconut source)
                                _coconut_match_check_17 = True  #675 (line in Coconut source)
            if _coconut_match_check_17:  #675 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #675 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #675 (line in Coconut source)
                name = _coconut_match_set_name_name  #675 (line in Coconut source)
                path = _coconut_match_set_name_path  #675 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_178, _coconut.str_like_types)):  #675 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #675 (line in Coconut source)

                if matchWith(opts.matchOptions, pattern, name):  #676 (line in Coconut source)
                    return ([path,], [])  #676 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #676 (line in Coconut source)

        if not _coconut_match_check_17:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #677 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #677 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut.list(_coconut_match_args[1])  #677 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #677 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #677 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_183) >= 1:  #677 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_match_temp_183[0]  #677 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_184  #677 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_185  #677 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_186, _Dir):  #677 (line in Coconut source)
                            _coconut_match_temp_187 = _coconut_match_temp_186 if _coconut_type(_coconut_match_temp_186) is _Dir and _coconut.len(_coconut_match_temp_186) == 2 else _coconut_match_data_fields(_coconut_match_temp_186, _Dir, '_Dir', 2)  #677 (line in Coconut source)
                            _coconut_match_temp_188 = _coconut_match_temp_183[1:]  #677 (line in Coconut source)
                            if _coconut_match_temp_187 is not None:  #677 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_187[0]  #677 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_187[1]  #677 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_188  #677 (line in Coconut source)
                                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                                    _coconut_match_check_17 = True  #677 (line in Coconut source)
            if _coconut_match_check_17:  #677 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #677 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #677 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #677 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #677 (line in Coconut source)
                name = _coconut_match_set_name_name  #677 (line in Coconut source)
                path = _coconut_match_set_name_path  #677 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #677 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #677 (line in Coconut source)

                if _is_real_directory(path) and matchWith(opts.matchOptions, pattern, name):  #679 (line in Coconut source)
                    return _coconut_tail_call_of(_glob_in)(opts, rest, path + _sep * (slashes if rest else slashes - 1))  #678 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #680 (line in Coconut source)

        if not _coconut_match_check_17:  #682 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #682 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #682 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #682 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #682 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut.list(_coconut_match_args[1])  #682 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #682 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #682 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_189) >= 1:  #682 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_temp_189[0]  #682 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_190  #682 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_191  #682 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_192, _AnyDir):  #682 (line in Coconut source)
                            _coconut_match_temp_193 = _coconut_match_temp_192 if _coconut_type(_coconut_match_temp_192) is _AnyDir and _coconut.len(_coconut_match_temp_192) == 2 else _coconut_match_data_fields(_coconut_match_temp_192, _AnyDir, '_AnyDir', 2)  #682 (line in Coconut source)
                            _coconut_match_temp_194 = _coconut_match_temp_189[1:]  #682 (line in Coconut source)
                            if _coconut_match_temp_193 is not None:  #682 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_193[0]  #682 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_193[1]  #682 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_194  #682 (line in Coconut source)
                                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                                    _coconut_match_check_17 = True  #682 (line in Coconut source)
            if _coconut_match_check_17:  #682 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #682 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #682 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #682 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #682 (line in Coconut source)
                name = _coconut_match_set_name_name  #682 (line in Coconut source)
                path = _coconut_match_set_name_path  #682 (line in Coconut source)
                if name not in (_curdir, _pardir):  #682 (line in Coconut source)
                    if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #682 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #682 (line in Coconut source)

                    matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(rest))  #683 (line in Coconut source)
                    starts = (  #684 (line in Coconut source)
                        not pattern.unPattern and (opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #685 (line in Coconut source)
                        or matchWith(opts.matchOptions, Pattern((*pattern.unPattern, AnyNonPathSeparator())), name))  #686 (line in Coconut source)
                    if not starts:  #689 (line in Coconut source)
                        return _coconut_tail_call_of(_not_matched)(opts, name, path)  #689 (line in Coconut source)
                    if _is_real_directory(path):  #690 (line in Coconut source)
                        return _coconut_tail_call_of(_glob_under)(opts, slashes, rest, matches, name, path)  #690 (line in Coconut source)
                    if matches(name):  #691 (line in Coconut source)
                        return ([takeDirectory(path) + _sep * slashes + name,], [])  #691 (line in Coconut source)
                    return _coconut_tail_call_of(_not_matched)(opts, name, path)  #691 (line in Coconut source)
                else:  #682 (line in Coconut source)
                    _coconut_match_check_17 = False  #682 (line in Coconut source)

        if not _coconut_match_check_17:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #694 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #694 (line in Coconut source)
                _coconut_match_temp_195 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #694 (line in Coconut source)
                _coconut_match_temp_196 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #694 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_195  #694 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_196  #694 (line in Coconut source)
                if not _coconut_match_kwargs:  #694 (line in Coconut source)
                    _coconut_match_check_17 = True  #694 (line in Coconut source)
            if _coconut_match_check_17:  #694 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #694 (line in Coconut source)
                name = _coconut_match_set_name_name  #694 (line in Coconut source)
                path = _coconut_match_set_name_path  #694 (line in Coconut source)

                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #694 (line in Coconut source)



        if _coconut_match_check_17 is False:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_name:', _coconut_match_args, _coconut_match_kwargs)  #673 (line in Coconut source)




def _glob_under(  #697 (line in Coconut source)
    opts: GlobOptions, slashes: int, rest: _coconut.typing.Sequence[_Part], matches: _coconut.typing.Callable[[str], bool], name: str, path: str,  #698 (line in Coconut source)
    ) -> _Found:  #699 (line in Coconut source)
    """What a **/ finds in a directory."""  #700 (line in Coconut source)
    contents = _contents(path)  #701 (line in Coconut source)
    if not rest:  #702 (line in Coconut source)
        return ([path + _sep * slashes,], contents[1:])  #703 (line in Coconut source)
    before = len(path) - len(name)  #704 (line in Coconut source)

    def suffix_at(found: str) -> _coconut.typing.Optional[int]:  #706 (line in Coconut source)
        """Where what's after the **/ begins."""  #707 (line in Coconut source)
        return next((  #708 (line in Coconut source)
            at for at in _name_starts(opts.matchOptions.matchDotsImplicitly, found, before) if matches(found[at:]))  #709 (line in Coconut source)
            , None)  #710 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffix_at, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #706 (line in Coconut source)


    places = [(found, suffix_at(found)) for found in contents]  #712 (line in Coconut source)
    return (  #713 (line in Coconut source)
        [found[:at] + _sep * (slashes - 1) + found[at:] for found, at in places if at is not None],  #714 (line in Coconut source)
        [found for found, at in places if at is None])  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_under)  #697 (line in Coconut source)


def _not_matched(opts: GlobOptions, name: str, path: str) -> _Found:  #719 (line in Coconut source)
    return ([], [] if not opts.includeUnmatched or name in (_curdir, _pardir)  #721 (line in Coconut source)
        else _contents(path) if _is_real_directory(path)  #722 (line in Coconut source)
        else [path,])  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_matched)  #719 (line in Coconut source)


__all__ = [  #727 (line in Coconut source)
    "Token",  #728 (line in Coconut source)
    "Pattern",  #729 (line in Coconut source)
    "CompOptions",  #730 (line in Coconut source)
    "compDefault",  #731 (line in Coconut source)
    "compPosix",  #732 (line in Coconut source)
    "tryCompileWith",  #733 (line in Coconut source)
    "compileWith",  #734 (line in Coconut source)
    "compile",  #735 (line in Coconut source)
    "decompile",  #736 (line in Coconut source)
    "isLiteral",  #737 (line in Coconut source)
    "simplify",  #738 (line in Coconut source)
    "MatchOptions",  #739 (line in Coconut source)
    "matchPosix",  #740 (line in Coconut source)
    "matchDefault",  #741 (line in Coconut source)
    "match",  #742 (line in Coconut source)
    "matchWith",  #743 (line in Coconut source)
    "GlobOptions",  #744 (line in Coconut source)
    "globDefault",  #745 (line in Coconut source)
    "glob",  #746 (line in Coconut source)
    "globDir1",  #747 (line in Coconut source)
    "globDir",  #748 (line in Coconut source)
    "globDirWith",  #749 (line in Coconut source)
    "commonDirectory",  #750 (line in Coconut source)
    "CharOrRange",  #751 (line in Coconut source)
    "Literal",  #752 (line in Coconut source)
    "PathSeparator",  #753 (line in Coconut source)
    "NonPathSeparator",  #754 (line in Coconut source)
    "CharRange",  #755 (line in Coconut source)
    "OpenRange",  #756 (line in Coconut source)
    "AnyNonPathSeparator",  #757 (line in Coconut source)
    "AnyDirectory",  #758 (line in Coconut source)
    "Unmatchable"]  #759 (line in Coconut source)
