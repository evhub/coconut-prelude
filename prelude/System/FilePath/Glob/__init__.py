#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x505e9b36

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
_coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #57 (line in Coconut source)
class Literal(_coconut_union_Token, _coconut.typing.NamedTuple("Literal", [("text", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('text',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # ?  #61 (line in Coconut source)
    def __hash__(self):  # ?  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # ?  #61 (line in Coconut source)
    if not TYPE_CHECKING:  # ?  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ?  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ?  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ?  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ?  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ?  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ?  #61 (line in Coconut source)

class CharRange(_coconut_union_Token, _coconut.typing.NamedTuple("CharRange", [("included", 'bool'), ("ranges", '_coconut.typing.Sequence[CharOrRange]')]), _coconut.union_variant):  # []  #62 (line in Coconut source)
    __slots__ = ()  # []  #62 (line in Coconut source)
    _coconut_is_data = True  # []  #62 (line in Coconut source)
    __match_args__ = ('included', 'ranges')  # []  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # []  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # []  #62 (line in Coconut source)
    def __eq__(self, other):  # []  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # []  #62 (line in Coconut source)
    def __hash__(self):  # []  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # []  #62 (line in Coconut source)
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
class OpenRange(_coconut_union_Token, _coconut.typing.NamedTuple("OpenRange", [("low", '_coconut.typing.Optional[str]'), ("high", '_coconut.typing.Optional[str]')]), _coconut.union_variant):  # <>  #63 (line in Coconut source)
    __slots__ = ()  # <>  #63 (line in Coconut source)
    _coconut_is_data = True  # <>  #63 (line in Coconut source)
    __match_args__ = ('low', 'high')  # <>  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # <>  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # <>  #63 (line in Coconut source)
    def __eq__(self, other):  # <>  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # <>  #63 (line in Coconut source)
    def __hash__(self):  # <>  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # <>  #63 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # *  #64 (line in Coconut source)
    def __hash__(self):  # *  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # *  #64 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # **/  #65 (line in Coconut source)
    def __hash__(self):  # **/  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # **/  #65 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
    def __hash__(self):  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # [/], or [.] at the beginning of a name  #66 (line in Coconut source)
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

class Pattern(_coconut.typing.NamedTuple("Pattern", [("unPattern", '_coconut.typing.Sequence[Token]')])):  #69 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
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

class CompOptions(_coconut.typing.NamedTuple("CompOptions", [("characterClasses", 'bool'), ("characterRanges", 'bool'), ("numberRanges", 'bool'), ("wildcards", 'bool'), ("recursiveWildcards", 'bool'), ("pathSepInRanges", 'bool'), ("errorRecovery", 'bool')])):  #86 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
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
    @_coconut_match_params('0 pattern', {"pattern": '_coconut.typing.Union[Pattern, str]', "return": 'Pattern'})  #145 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _compiled:', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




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
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #160 (line in Coconut source)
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
# ^ and ! can't come first, and nor can - after a ^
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
            raise _coconut_FunctionMatchError('case def _show_token:', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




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
    @_coconut_match_params('0 tokens', {"tokens": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #202 (line in Coconut source)
    def _after_dot_slash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #201 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #201 (line in Coconut source)
        while True:  #201 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #201 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
            if not _coconut_match_check_2:  #203 (line in Coconut source)
                if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #203 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.list(_coconut_match_args[0])  #203 (line in Coconut source)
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
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #203 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after_dot_slash:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                    try:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = _after_dot_slash is _coconut_recursive_func_0  #203 (line in Coconut source)
                    except _coconut.NameError:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = False  #203 (line in Coconut source)
                    if _coconut_tre_check_0:  #203 (line in Coconut source)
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

                    return tokens  #206 (line in Coconut source)



            if _coconut_match_check_2 is False:  #201 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after_dot_slash:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)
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
            token = _coconut_sentinel  #222 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #222 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) >= 1  #222 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_10)[1:]  #222 (line in Coconut source)
            return _simplified(_coconut_case_rest_2, (*done, token))  #222 (line in Coconut source)
        return done  #223 (line in Coconut source)


# Compiling: each of these adds what it reads to what's done, and goes on with the rest.


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #215 (line in Coconut source)
    def _simplified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #214 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #214 (line in Coconut source)
        while True:  #214 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
            if not _coconut_match_check_3:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #216 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_args[0])  #216 (line in Coconut source)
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
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #216 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                    try:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #217 (line in Coconut source)
                    except _coconut.NameError:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = False  #217 (line in Coconut source)
                    if _coconut_tre_check_0:  #217 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #217 (line in Coconut source)
                        continue  #217 (line in Coconut source)
                    else:  #217 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #217 (line in Coconut source)


            if not _coconut_match_check_3:  #218 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #218 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.list(_coconut_match_args[0])  #218 (line in Coconut source)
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
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #218 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)

                    try:  #221 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #221 (line in Coconut source)
                    except _coconut.NameError:  #221 (line in Coconut source)
                        _coconut_tre_check_0 = False  #221 (line in Coconut source)
                    if _coconut_tre_check_0:  #221 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([PathSeparator(), *rest], done)  #218 (line in Coconut source)
                        continue  #218 (line in Coconut source)
                    else:  #221 (line in Coconut source)
                        return _coconut_tail_call_of(_simplified)([PathSeparator(), *rest], done)  #221 (line in Coconut source)


            if not _coconut_match_check_3:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #222 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.list(_coconut_match_args[0])  #222 (line in Coconut source)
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
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #222 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplified:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)

                    try:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #222 (line in Coconut source)
                    except _coconut.NameError:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = False  #222 (line in Coconut source)
                    if _coconut_tre_check_0:  #222 (line in Coconut source)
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

                    return done  #223 (line in Coconut source)






            if _coconut_match_check_3 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _simplified:', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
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
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #233 (line in Coconut source)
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
                        if _coconut_tre_check_0:  #235 (line in Coconut source)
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
                        if _coconut_tre_check_0:  #240 (line in Coconut source)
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
                        if _coconut_tre_check_0:  #241 (line in Coconut source)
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
                    if _coconut_tre_check_0:  #248 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(opts, s[1:], (*done, _plain(s[0])))  #248 (line in Coconut source)
                        continue  #248 (line in Coconut source)
                    else:  #248 (line in Coconut source)
                        return _coconut_tail_call_of(_tokenize)(opts, s[1:], (*done, _plain(s[0])))  #248 (line in Coconut source)




            if _coconut_match_check_4 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _tokenize:', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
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
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #256 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Right)(found)[0]  #256 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #256 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #256 (line in Coconut source)
            token = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
            rest = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
            return _tokenize(opts, rest, (*done, token))  #256 (line in Coconut source)
        if opts.errorRecovery:  #257 (line in Coconut source)
            return _tokenize(opts, after, (*done, Literal(start)))  #258 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #259 (line in Coconut source)
            err = _coconut.fields_of(Left)(found)[0]  #259 (line in Coconut source)
            return Left(err)  #259 (line in Coconut source)


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('4 opts, start, after, found, done', {"opts": 'CompOptions', "start": 'str', "after": 'str', "found": 'Either[str, (_coconut.typing.Tuple[Token, str])]', "done": '_coconut.typing.Sequence[Token]', "return": 'Either[str, _coconut.typing.Sequence[Token]]'})  #252 (line in Coconut source)
    def _tokenize_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """What comes after a [ or <, given what it turned out to be, with the rest of the pattern."""  #251 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_5:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #256 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3]  #256 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Right):  #256 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_61  #256 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #256 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #256 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 2):  #256 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_63[0]  #256 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_63[1]  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_5 = True  #256 (line in Coconut source)
            if _coconut_match_check_5:  #256 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #256 (line in Coconut source)
                token = _coconut_match_set_name_token  #256 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #256 (line in Coconut source)
                done = _coconut_match_set_name_done  #256 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #256 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _tokenize_range:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)

                return _coconut_tail_call_of(_tokenize)(opts, rest, (*done, token))  #256 (line in Coconut source)

        if not _coconut_match_check_5:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("opts" not in _coconut_match_kwargs) and ("start" not in _coconut_match_kwargs) and ("after" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #257 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_args[2]  #257 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #257 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_5 = True  #257 (line in Coconut source)
            if _coconut_match_check_5:  #257 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #257 (line in Coconut source)
                start = _coconut_match_set_name_start  #257 (line in Coconut source)
                after = _coconut_match_set_name_after  #257 (line in Coconut source)
                done = _coconut_match_set_name_done  #257 (line in Coconut source)
                if opts.errorRecovery:  #257 (line in Coconut source)

                    return _coconut_tail_call_of(_tokenize)(opts, after, (*done, Literal(start)))  #258 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut_match_check_5 = False  #257 (line in Coconut source)

        if not _coconut_match_check_5:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 5:  #259 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Left):  #259 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Left, 'Left', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_66[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_5 = True  #259 (line in Coconut source)
            if _coconut_match_check_5:  #259 (line in Coconut source)
                err = _coconut_match_set_name_err  #259 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #259 (line in Coconut source)



        if _coconut_match_check_5 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize_range:', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _open_range(s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #262 (line in Coconut source)
    inside, closed, rest = s.partition(">")  #263 (line in Coconut source)
    if not closed:  #264 (line in Coconut source)
        return _coconut_tail_call_of(Left)("compile :: unclosed <> in pattern")  #265 (line in Coconut source)
    bounds = _re.fullmatch("([0-9]*)-([0-9]*)", inside)  #266 (line in Coconut source)
    if bounds is None:  #267 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"compile :: bad <>, expected numbers around a -, got {inside}")  #268 (line in Coconut source)
    low, high = (n.lstrip("0") or "0" if n else None for n in bounds.groups())  #269 (line in Coconut source)
    return _coconut_tail_call_of(Right)((OpenRange(low, high), rest))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_range)  #262 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    _Ranges = _coconut.TypeAliasType("_Ranges", '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])')  # type: _coconut.typing.TypeAlias  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    _Ranges = _coconut_type_alias('_Ranges', '(_coconut.typing.Tuple[_coconut.typing.Sequence[CharOrRange], str])', _coconut.globals())  #273 (line in Coconut source)



if TYPE_CHECKING:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def _char_range(opts: CompOptions, s: str) -> Either[str, (_coconut.typing.Tuple[Token, str])]:  #276 (line in Coconut source)

        _coconut_case_item_17 = s  #278 (line in Coconut source)
        if _coconut.bool():  #278 (line in Coconut source)
            _coconut_case_rest_8 = _coconut_sentinel  #278 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_8))  #278 (line in Coconut source)
        _coconut_case_item_18 = s  #279 (line in Coconut source)
        if _coconut.bool():  #279 (line in Coconut source)
            _coconut_case_rest_9 = _coconut_sentinel  #279 (line in Coconut source)
            return Right((CharRange(False, ("-",)), _coconut_case_rest_9))  #279 (line in Coconut source)
        if s[:1] in ("^", "!") and s[1:2] != "-":  #280 (line in Coconut source)
            return (fmap)(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #281 (line in Coconut source)
        return (fmap)(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #282 (line in Coconut source)


else:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, (_coconut.typing.Tuple[Token, str])]'})  #277 (line in Coconut source)
    def _char_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #276 (line in Coconut source)
        if not _coconut_match_check_6:  #278 (line in Coconut source)
            if _coconut_match_args_len == 2:  #278 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("^-]")):  #278 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][3:]  #278 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_6 = True  #278 (line in Coconut source)
            if _coconut_match_check_6:  #278 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #278 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #278 (line in Coconut source)

        if not _coconut_match_check_6:  #279 (line in Coconut source)
            if _coconut_match_args_len == 2:  #279 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("!-]")):  #279 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1][3:]  #279 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_68  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_6 = True  #279 (line in Coconut source)
            if _coconut_match_check_6:  #279 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #279 (line in Coconut source)

                return _coconut_tail_call_of(Right)((CharRange(False, ("-",)), rest))  #279 (line in Coconut source)

        if not _coconut_match_check_6:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #280 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #280 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_69  #280 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_70  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_6 = True  #280 (line in Coconut source)
            if _coconut_match_check_6:  #280 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #280 (line in Coconut source)
                s = _coconut_match_set_name_s  #280 (line in Coconut source)
                if s[:1] in ("^", "!") and s[1:2] != "-":  #280 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, False), _first_in_range(opts, s[1:]))  #281 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_6 = False  #280 (line in Coconut source)

        if not _coconut_match_check_6:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #282 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #282 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_71  #282 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_72  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_6 = True  #282 (line in Coconut source)
            if _coconut_match_check_6:  #282 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #282 (line in Coconut source)
                s = _coconut_match_set_name_s  #282 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_ranged, True), _first_in_range(opts, s))  #282 (line in Coconut source)



        if _coconut_match_check_6 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _char_range:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




def _ranged(included: bool, found: _Ranges) -> (_coconut.typing.Tuple[Token, str]):  #285 (line in Coconut source)
    return (CharRange(included, found[0]), found[1])  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ranged)  #285 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def _first_in_range(opts: CompOptions, s: str) -> Either[str, _Ranges]:  #288 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #288 (line in Coconut source)

        if s[:1] in ("]", "-"):  #291 (line in Coconut source)
            return _in_range_from(opts, s[0], s[1:], ())  #291 (line in Coconut source)
        return _in_range(opts, s, ())  #292 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 opts, s', {"opts": 'CompOptions', "s": 'str', "return": 'Either[str, _Ranges]'})  #289 (line in Coconut source)
    def _first_in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """A ] or - at the beginning stands for itself."""  #288 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #288 (line in Coconut source)
        if not _coconut_match_check_7:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #291 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #291 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_73  #291 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_74  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_7 = True  #291 (line in Coconut source)
            if _coconut_match_check_7:  #291 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #291 (line in Coconut source)
                s = _coconut_match_set_name_s  #291 (line in Coconut source)
                if s[:1] in ("]", "-"):  #291 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], ())  #291 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    _coconut_match_check_7 = False  #291 (line in Coconut source)

        if not _coconut_match_check_7:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #292 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #292 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_75  #292 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_76  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_7 = True  #292 (line in Coconut source)
            if _coconut_match_check_7:  #292 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #292 (line in Coconut source)
                s = _coconut_match_set_name_s  #292 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, ())  #292 (line in Coconut source)



        if _coconut_match_check_7 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_in_range:', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




if TYPE_CHECKING:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    def _in_range(opts: CompOptions, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #295 (line in Coconut source)

        if s == "":  #297 (line in Coconut source)
            return Left("compile :: unclosed [] in pattern")  #297 (line in Coconut source)
        _coconut_case_item_19 = s  #298 (line in Coconut source)
        if _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_rest_10 = _coconut_sentinel  #298 (line in Coconut source)
            return Right((done, _coconut_case_rest_10))  #298 (line in Coconut source)
        _coconut_case_item_20 = s  #299 (line in Coconut source)
        if _coconut.bool():  #299 (line in Coconut source)
            _coconut_case_rest_11 = _coconut_sentinel  #299 (line in Coconut source)
            if opts.characterClasses:  #299 (line in Coconut source)
                name, end = span(str.isalpha, _coconut_case_rest_11)  #300 (line in Coconut source)
                return (  #301 (line in Coconut source)
                    _in_range(opts, _coconut_case_rest_11, (*done, "[", ":")) if not "".join(end).startswith(":]")  #302 (line in Coconut source)
                    else Left(  #303 (line in Coconut source)
                        f"compile :: unknown character class '{''.join(name)}'"  #304 (line in Coconut source)
                    ) if "".join(name) not in _classes  #305 (line in Coconut source)
                    else _in_range(opts, "".join(end)[2:], (*done, *_classes["".join(name)])))  #306 (line in Coconut source)
        if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #308 (line in Coconut source)
            return Left("compile :: path separator within []")  #309 (line in Coconut source)
        return _in_range_from(opts, s[0], s[1:], done)  #310 (line in Coconut source)


else:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    @_coconut_match_params('0 opts, s, done', {"opts": 'CompOptions', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #296 (line in Coconut source)
    def _in_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)

        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #295 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #295 (line in Coconut source)
        while True:  #295 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #295 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #295 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #295 (line in Coconut source)
            if not _coconut_match_check_8:  #297 (line in Coconut source)
                if _coconut_match_args_len == 3:  #297 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_8 = True  #297 (line in Coconut source)
                if _coconut_match_check_8:  #297 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("compile :: unclosed [] in pattern")  #297 (line in Coconut source)

            if not _coconut_match_check_8:  #298 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("]")):  #298 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #298 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_args[1][1:]  #298 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_77  #298 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_78  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_8 = True  #298 (line in Coconut source)
                if _coconut_match_check_8:  #298 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #298 (line in Coconut source)
                    done = _coconut_match_set_name_done  #298 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((done, rest))  #298 (line in Coconut source)

            if not _coconut_match_check_8:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("[:")):  #299 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_args[0]  #299 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #299 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_args[1][2:]  #299 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_79  #299 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_80  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_8 = True  #299 (line in Coconut source)
                if _coconut_match_check_8:  #299 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #299 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #299 (line in Coconut source)
                    done = _coconut_match_set_name_done  #299 (line in Coconut source)
                    if opts.characterClasses:  #299 (line in Coconut source)

                        name, end = span(str.isalpha, rest)  #300 (line in Coconut source)
                        if not "".join(end).startswith(":]"):  #302 (line in Coconut source)
                            try:  #302 (line in Coconut source)
                                _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #302 (line in Coconut source)
                            except _coconut.NameError:  #302 (line in Coconut source)
                                _coconut_tre_check_0 = False  #302 (line in Coconut source)
                            if _coconut_tre_check_0:  #302 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, rest, (*done, "[", ":"))  #301 (line in Coconut source)
                                continue  #301 (line in Coconut source)
                            else:  #302 (line in Coconut source)
                                return _coconut_tail_call_of(_in_range)(opts, rest, (*done, "[", ":"))  #302 (line in Coconut source)
                        if "".join(name) not in _classes:  #305 (line in Coconut source)
                            return _coconut_tail_call_of(Left)(  #303 (line in Coconut source)
                                    f"compile :: unknown character class '{''.join(name)}'")  #304 (line in Coconut source)
                        try:  #306 (line in Coconut source)
                            _coconut_tre_check_0 = _in_range is _coconut_recursive_func_3  #306 (line in Coconut source)
                        except _coconut.NameError:  #306 (line in Coconut source)
                            _coconut_tre_check_0 = False  #306 (line in Coconut source)
                        if _coconut_tre_check_0:  #306 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #301 (line in Coconut source)
                            continue  #301 (line in Coconut source)
                        else:  #306 (line in Coconut source)
                            return _coconut_tail_call_of(_in_range)(opts, "".join(end)[2:], (*done, *_classes["".join(name)]))  #306 (line in Coconut source)

                    else:  #299 (line in Coconut source)
                        _coconut_match_check_8 = False  #299 (line in Coconut source)

            if not _coconut_match_check_8:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #308 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_8 = True  #308 (line in Coconut source)
                if _coconut_match_check_8:  #308 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #308 (line in Coconut source)
                    s = _coconut_match_set_name_s  #308 (line in Coconut source)
                    if isPathSeparator(s[0]) and not opts.pathSepInRanges:  #308 (line in Coconut source)

                        return _coconut_tail_call_of(Left)("compile :: path separator within []")  #309 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        _coconut_match_check_8 = False  #308 (line in Coconut source)

            if not _coconut_match_check_8:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #310 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #310 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #310 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_81  #310 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_82  #310 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_83  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_8 = True  #310 (line in Coconut source)
                if _coconut_match_check_8:  #310 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #310 (line in Coconut source)
                    s = _coconut_match_set_name_s  #310 (line in Coconut source)
                    done = _coconut_match_set_name_done  #310 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range_from)(opts, s[0], s[1:], done)  #310 (line in Coconut source)



            if _coconut_match_check_8 is False:  #295 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _in_range:', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
            return None  #295 (line in Coconut source)

    _coconut_recursive_func_3 = _in_range  #295 (line in Coconut source)



if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def _in_range_from(opts: CompOptions, c: str, s: str, done: _coconut.typing.Sequence[CharOrRange]) -> Either[str, _Ranges]:  #313 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #313 (line in Coconut source)

        _coconut_case_item_21 = s  #316 (line in Coconut source)
        if _coconut.bool():  #316 (line in Coconut source)
            rest = _coconut_sentinel  #316 (line in Coconut source)
            return Right(((*done, c, "-"), rest))  #316 (line in Coconut source)
        if s[:1] == "-" and len(s) > 1:  #321 (line in Coconut source)
            return _in_range(opts, s[2:], (*done, (c, s[1])))  #322 (line in Coconut source)
        return _in_range(opts, s, (*done, c))  #323 (line in Coconut source)


else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('0 opts, c, s, done', {"opts": 'CompOptions', "c": 'str', "s": 'str', "done": '_coconut.typing.Sequence[CharOrRange]', "return": 'Either[str, _Ranges]'})  #314 (line in Coconut source)
    def _in_range_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """What a character, which might be the first of a range, is followed by."""  #313 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_9:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("c" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[2], _coconut.str)) and (_coconut.len(_coconut_match_args[2]) >= 2) and (_coconut_match_args[2].startswith("-]")):  #316 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[1]  #316 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #316 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2][2:]  #316 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_84  #316 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_85  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_9 = True  #316 (line in Coconut source)
            if _coconut_match_check_9:  #316 (line in Coconut source)
                c = _coconut_match_set_name_c  #316 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #316 (line in Coconut source)
                done = _coconut_match_set_name_done  #316 (line in Coconut source)

                return _coconut_tail_call_of(Right)(((*done, c, "-"), rest))  #316 (line in Coconut source)

        if not _coconut_match_check_9:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #317 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #317 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #317 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #317 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_86  #317 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_87  #317 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_88  #317 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_89  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_9 = True  #317 (line in Coconut source)
            if _coconut_match_check_9:  #317 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #317 (line in Coconut source)
                c = _coconut_match_set_name_c  #317 (line in Coconut source)
                s = _coconut_match_set_name_s  #317 (line in Coconut source)
                done = _coconut_match_set_name_done  #317 (line in Coconut source)
                if s[:1] == "-" and len(s) > 1:  #321 (line in Coconut source)

                    return _coconut_tail_call_of(_in_range)(opts, s[2:], (*done, (c, s[1])))  #322 (line in Coconut source)
                else:  #321 (line in Coconut source)
                    _coconut_match_check_9 = False  #317 (line in Coconut source)

        if not _coconut_match_check_9:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #323 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #323 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #323 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #323 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_90  #323 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_91  #323 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_92  #323 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_93  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_9 = True  #323 (line in Coconut source)
            if _coconut_match_check_9:  #323 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #323 (line in Coconut source)
                c = _coconut_match_set_name_c  #323 (line in Coconut source)
                s = _coconut_match_set_name_s  #323 (line in Coconut source)
                done = _coconut_match_set_name_done  #323 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(opts, s, (*done, c))  #323 (line in Coconut source)



        if _coconut_match_check_9 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_range_from:', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




_digit, _upper, _lower = ("0", "9"), ("A", "Z"), ("a", "z")  #326 (line in Coconut source)

_classes: T.Dict[str, _coconut.typing.Sequence[CharOrRange]] = {  #328 (line in Coconut source)
    "alnum": [_digit, _upper, _lower],  #329 (line in Coconut source)
    "alpha": [_upper, _lower],  #330 (line in Coconut source)
    "blank": ["\t", " "],  #331 (line in Coconut source)
    "cntrl": [("\0", "\x1f"), "\x7f"],  #332 (line in Coconut source)
    "digit": [_digit,],  #333 (line in Coconut source)
    "graph": [("!", "~"),],  #334 (line in Coconut source)
    "lower": [_lower,],  #335 (line in Coconut source)
    "print": [(" ", "~"),],  #336 (line in Coconut source)
    "punct": [("!", "/"), (":", "@"), ("[", "`"), ("{", "~")],  #337 (line in Coconut source)
    "space": [("\t", "\r"), " "],  #338 (line in Coconut source)
    "upper": [_upper,],  #339 (line in Coconut source)
    "xdigit": [_digit, ("A", "F"), ("a", "f")]}  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)


# Optimizing, which also finds what can't match:


_any_digit = CharRange(True, (_digit,))  #347 (line in Coconut source)


def _optimize(tokens: _coconut.typing.Sequence[Token]) -> Pattern:  #350 (line in Coconut source)
    done = _optimized(tokens, ())  #351 (line in Coconut source)
    if (  #352 (line in Coconut source)
        Unmatchable() in done  #353 (line in Coconut source)
        or done[:1] == (Literal("."),)  #354 (line in Coconut source)
        and tokens[0] != Literal(".")):  #355 (line in Coconut source)
# (a . that was a [.] can't be at the beginning)
        return Pattern((Unmatchable(),))  #358 (line in Coconut source)
    groups = groupBy(lambda a, b: (isinstance)(a, Literal) and (isinstance)(b, Literal), done)  #359 (line in Coconut source)
    return Pattern(tuple(map(_joined_literals, groups)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimize)  #350 (line in Coconut source)


def _joined_literals(tokens: _coconut.typing.Sequence[Token]) -> Token:  #363 (line in Coconut source)
    return (  #364 (line in Coconut source)
        tokens[0]  #365 (line in Coconut source)
        if len(tokens) == 1  #366 (line in Coconut source)
        else Literal(  #367 (line in Coconut source)
            "".join((token.text for token in tokens if (isinstance)(token, Literal)))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_literals)  #363 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _optimized(todo: _coconut.typing.Sequence[T.Any], done: _coconut.typing.Sequence[Token]) -> _coconut.typing.Sequence[Token]:  #373 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #375 (line in Coconut source)
            return done  #375 (line in Coconut source)
        _coconut_case_item_22 = todo  #376 (line in Coconut source)
        if _coconut.bool():  #376 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #376 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) >= 1  #376 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[0]  # pyright: ignore[reportGeneralTypeIssues]  #376 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, CharRange)  #376 (line in Coconut source)
            included = _coconut_case_item_23.included  #376 (line in Coconut source)
            ranges = _coconut_case_item_23.ranges  #376 (line in Coconut source)
            _coconut_case_rest_12 = _coconut.list(_coconut_case_item_22)[1:]  #376 (line in Coconut source)
            at_start = bool(done) and done[-1] == PathSeparator()  #377 (line in Coconut source)
            return _optimized(_coconut_case_rest_12, (*done, _optimized_range(included, ranges, at_start)))  #378 (line in Coconut source)
        _coconut_case_item_24 = todo  #379 (line in Coconut source)
        if _coconut.bool():  #379 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #379 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) >= 1  #379 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #379 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, OpenRange)  #381 (line in Coconut source)
            assert _coconut_case_item_25.low is None  #381 (line in Coconut source)
            assert _coconut_case_item_25.high is None  #381 (line in Coconut source)
            _coconut_case_rest_13 = _coconut.list(_coconut_case_item_24)[1:]  #381 (line in Coconut source)
            if _coconut_case_rest_13 and (_coconut_case_rest_13[0] == _any_digit or _coconut_case_rest_13[0] == OpenRange(None, None)):  #381 (line in Coconut source)
                return _optimized([OpenRange(None, None), *_coconut_case_rest_13[1:]], (*done, _any_digit))  #384 (line in Coconut source)
        _coconut_case_item_26 = todo  #385 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_26, (_coconut.str, _coconut.bytes))  #385 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) >= 2  #385 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, AnyNonPathSeparator)  #385 (line in Coconut source)
            _coconut_case_item_28 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, AnyNonPathSeparator)  #385 (line in Coconut source)
            _coconut_case_rest_14 = _coconut.list(_coconut_case_item_26)[2:]  #385 (line in Coconut source)
            return _optimized([AnyNonPathSeparator(), *_coconut_case_rest_14], done)  #386 (line in Coconut source)
        _coconut_case_item_29 = todo  #387 (line in Coconut source)
        if _coconut.bool():  #387 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_29, (_coconut.str, _coconut.bytes))  #387 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_29) >= 2  #387 (line in Coconut source)
            _coconut_case_item_30 = _coconut_case_item_29[0]  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, AnyDirectory)  #387 (line in Coconut source)
            _coconut_case_item_31 = _coconut_case_item_29[1]  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, AnyDirectory)  #390 (line in Coconut source)
            _coconut_case_rest_15 = _coconut.list(_coconut_case_item_29)[2:]  #390 (line in Coconut source)
            return _optimized([AnyDirectory(), *_coconut_case_rest_15], done)  #390 (line in Coconut source)
        _coconut_case_item_32 = todo  #391 (line in Coconut source)
        if _coconut.bool():  #391 (line in Coconut source)
            token = _coconut_sentinel  #391 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_32, (_coconut.str, _coconut.bytes))  #391 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_32) >= 1  #391 (line in Coconut source)
            _coconut_case_rest_16 = _coconut.list(_coconut_case_item_32)[1:]  #391 (line in Coconut source)
            return _optimized(_coconut_case_rest_16, (*done, token))  #391 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[T.Any]', "done": '_coconut.typing.Sequence[Token]', "return": '_coconut.typing.Sequence[Token]'})  #374 (line in Coconut source)
    def _optimized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        def _coconut_mock_4(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #373 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #373 (line in Coconut source)
        while True:  #373 (line in Coconut source)
            _coconut_match_check_10 = False  # type: _coconut.bool  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #373 (line in Coconut source)
            if not _coconut_match_check_10:  #375 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0]  #375 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #375 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list) or _coconut.isinstance(_coconut_match_temp_94, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_94) == 0):  #375 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_95  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_10 = True  #375 (line in Coconut source)
                if _coconut_match_check_10:  #375 (line in Coconut source)
                    done = _coconut_match_set_name_done  #375 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_94, _coconut.str_like_types)):  #375 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)

                    return done  #375 (line in Coconut source)

            if not _coconut_match_check_10:  #376 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #376 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #376 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut.list(_coconut_match_args[0])  #376 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #376 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_96) >= 1:  #376 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_temp_96[0]  #376 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_97  #376 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_98, CharRange):  #376 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is CharRange and _coconut.len(_coconut_match_temp_98) == 2 else _coconut_match_data_fields(_coconut_match_temp_98, CharRange, 'CharRange', 2)  #376 (line in Coconut source)
                                _coconut_match_temp_100 = _coconut_match_temp_96[1:]  #376 (line in Coconut source)
                                if _coconut_match_temp_99 is not None:  #376 (line in Coconut source)
                                    _coconut_match_set_name_included = _coconut_match_temp_99[0]  #376 (line in Coconut source)
                                    _coconut_match_set_name_ranges = _coconut_match_temp_99[1]  #376 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_100  #376 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                        _coconut_match_check_10 = True  #376 (line in Coconut source)
                if _coconut_match_check_10:  #376 (line in Coconut source)
                    included = _coconut_match_set_name_included  #376 (line in Coconut source)
                    ranges = _coconut_match_set_name_ranges  #376 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #376 (line in Coconut source)
                    done = _coconut_match_set_name_done  #376 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #376 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)

                    at_start = bool(done) and done[-1] == PathSeparator()  #377 (line in Coconut source)
                    try:  #378 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #378 (line in Coconut source)
                    except _coconut.NameError:  #378 (line in Coconut source)
                        _coconut_tre_check_0 = False  #378 (line in Coconut source)
                    if _coconut_tre_check_0:  #378 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, _optimized_range(included, ranges, at_start)))  #378 (line in Coconut source)
                        continue  #378 (line in Coconut source)
                    else:  #378 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, _optimized_range(included, ranges, at_start)))  #378 (line in Coconut source)


            if not _coconut_match_check_10:  #379 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #379 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut.list(_coconut_match_args[0])  #379 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #379 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) >= 1:  #379 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut_match_temp_101[0]  #379 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_102  #379 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_103, OpenRange):  #379 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is OpenRange and _coconut.len(_coconut_match_temp_103) == 2 else _coconut_match_data_fields(_coconut_match_temp_103, OpenRange, 'OpenRange', 2)  #379 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut_match_temp_101[1:]  #379 (line in Coconut source)
                                if (_coconut_match_temp_104 is not None) and (_coconut_match_temp_104[0] is None) and (_coconut_match_temp_104[1] is None):  #379 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_105  #379 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                                        _coconut_match_check_10 = True  #379 (line in Coconut source)
                if _coconut_match_check_10:  #379 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #379 (line in Coconut source)
                    done = _coconut_match_set_name_done  #379 (line in Coconut source)
                    if rest and (rest[0] == _any_digit or rest[0] == OpenRange(None, None)):  #381 (line in Coconut source)
                        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #379 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #379 (line in Coconut source)
# any number and then a digit is a digit and then any number
                        try:  #384 (line in Coconut source)
                            _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #384 (line in Coconut source)
                        except _coconut.NameError:  #384 (line in Coconut source)
                            _coconut_tre_check_0 = False  #384 (line in Coconut source)
                        if _coconut_tre_check_0:  #384 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #384 (line in Coconut source)
                            continue  #384 (line in Coconut source)
                        else:  #384 (line in Coconut source)
                            return _coconut_tail_call_of(_optimized)([OpenRange(None, None), *rest[1:]], (*done, _any_digit))  #384 (line in Coconut source)

                    else:  #381 (line in Coconut source)
                        _coconut_match_check_10 = False  #379 (line in Coconut source)

            if not _coconut_match_check_10:  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #385 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut.list(_coconut_match_args[0])  #385 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #385 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_106) >= 2:  #385 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_temp_106[0]  #385 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut_match_temp_106[1]  #385 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_107  #385 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_108, AnyNonPathSeparator)) and (_coconut.isinstance(_coconut_match_temp_109, AnyNonPathSeparator)):  #385 (line in Coconut source)
                                _coconut_match_temp_110 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_108) == 0 else _coconut_match_data_fields(_coconut_match_temp_108, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #385 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is AnyNonPathSeparator and _coconut.len(_coconut_match_temp_109) == 0 else _coconut_match_data_fields(_coconut_match_temp_109, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #385 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut_match_temp_106[2:]  #385 (line in Coconut source)
                                if (_coconut_match_temp_110 is not None) and (_coconut_match_temp_111 is not None):  #385 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_112  #385 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                                        _coconut_match_check_10 = True  #385 (line in Coconut source)
                if _coconut_match_check_10:  #385 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #385 (line in Coconut source)
                    done = _coconut_match_set_name_done  #385 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #385 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)

                    try:  #386 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #386 (line in Coconut source)
                    except _coconut.NameError:  #386 (line in Coconut source)
                        _coconut_tre_check_0 = False  #386 (line in Coconut source)
                    if _coconut_tre_check_0:  #386 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyNonPathSeparator(), *rest], done)  #386 (line in Coconut source)
                        continue  #386 (line in Coconut source)
                    else:  #386 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyNonPathSeparator(), *rest], done)  #386 (line in Coconut source)


            if not _coconut_match_check_10:  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #387 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut.list(_coconut_match_args[0])  #387 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #387 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_113) >= 2:  #387 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_113[0]  #387 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_temp_113[1]  #387 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_114  #387 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_115, AnyDirectory)) and (_coconut.isinstance(_coconut_match_temp_116, AnyDirectory)):  #387 (line in Coconut source)
                                _coconut_match_temp_117 = _coconut_match_temp_115 if _coconut_type(_coconut_match_temp_115) is AnyDirectory and _coconut.len(_coconut_match_temp_115) == 0 else _coconut_match_data_fields(_coconut_match_temp_115, AnyDirectory, 'AnyDirectory', 0)  #387 (line in Coconut source)
                                _coconut_match_temp_118 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is AnyDirectory and _coconut.len(_coconut_match_temp_116) == 0 else _coconut_match_data_fields(_coconut_match_temp_116, AnyDirectory, 'AnyDirectory', 0)  #387 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut_match_temp_113[2:]  #387 (line in Coconut source)
                                if (_coconut_match_temp_117 is not None) and (_coconut_match_temp_118 is not None):  #387 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_119  #387 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                                        _coconut_match_check_10 = True  #387 (line in Coconut source)
                if _coconut_match_check_10:  #387 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #387 (line in Coconut source)
                    done = _coconut_match_set_name_done  #387 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #387 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)

                    try:  #390 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #390 (line in Coconut source)
                    except _coconut.NameError:  #390 (line in Coconut source)
                        _coconut_tre_check_0 = False  #390 (line in Coconut source)
                    if _coconut_tre_check_0:  #390 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4([AnyDirectory(), *rest], done)  #387 (line in Coconut source)
                        continue  #387 (line in Coconut source)
                    else:  #390 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)([AnyDirectory(), *rest], done)  #390 (line in Coconut source)


            if not _coconut_match_check_10:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #391 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.list(_coconut_match_args[0])  #391 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #391 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_120) >= 1:  #391 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_120[0]  #391 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_121  #391 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_temp_120[1:]  #391 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_122  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_10 = True  #391 (line in Coconut source)
                if _coconut_match_check_10:  #391 (line in Coconut source)
                    token = _coconut_match_set_name_token  #391 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #391 (line in Coconut source)
                    done = _coconut_match_set_name_done  #391 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #391 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimized:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                    try:  #391 (line in Coconut source)
                        _coconut_tre_check_0 = _optimized is _coconut_recursive_func_4  #391 (line in Coconut source)
                    except _coconut.NameError:  #391 (line in Coconut source)
                        _coconut_tre_check_0 = False  #391 (line in Coconut source)
                    if _coconut_tre_check_0:  #391 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(rest, (*done, token))  #391 (line in Coconut source)
                        continue  #391 (line in Coconut source)
                    else:  #391 (line in Coconut source)
                        return _coconut_tail_call_of(_optimized)(rest, (*done, token))  #391 (line in Coconut source)




            if _coconut_match_check_10 is False:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _optimized:', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            return None  #373 (line in Coconut source)

    _coconut_recursive_func_4 = _optimized  #373 (line in Coconut source)



def _optimized_range(included: bool, ranges: _coconut.typing.Sequence[CharOrRange], at_start: bool) -> Token:  #394 (line in Coconut source)
    bounds = sorted(  #395 (line in Coconut source)
        ((low, high)  #396 (line in Coconut source)
        for low, high in ((r, r) if (isinstance)(r, str) else r for r in ranges)  #397 (line in Coconut source)
        if low <= high))  #398 (line in Coconut source)
    simple: T.List[CharOrRange] = [  #400 (line in Coconut source)
        r for low, high in _joined(bounds[1:], bounds[:1])  #401 (line in Coconut source)
        for r in (  #402 (line in Coconut source)
            [low,]  #403 (line in Coconut source)
            if low == high  #404 (line in Coconut source)
            else [low, high]  #405 (line in Coconut source)
            if ord(high) == ord(low) + 1  #406 (line in Coconut source)
            else [(low, high),])]  #407 (line in Coconut source)
    _coconut_case_match_to_0 = [r for r in simple if not included or not isPathSeparator(r[0]) and not (at_start and r == ".")]  #410 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #411 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #411 (line in Coconut source)
        _coconut_case_match_check_0 = True  #411 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #411 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #411 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #411 (line in Coconut source)
        return Unmatchable() if included else NonPathSeparator()  #412 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #413 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #413 (line in Coconut source)
            c = _coconut_sentinel  #413 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #413 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_case_match_to_0[0]  #413 (line in Coconut source)
            _coconut_case_match_check_0 = True  #413 (line in Coconut source)
        if _coconut_case_match_check_0:  #413 (line in Coconut source)
            c = _coconut_match_set_name_c  #413 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included and (isinstance)(c, str)):  #413 (line in Coconut source)
            _coconut_case_match_check_0 = False  #413 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #413 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [c] if included and c `isinstance` str:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #413 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                assert included and (isinstance)(c, str)  #413 (line in Coconut source)
            return Literal(c)  #414 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #415 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #415 (line in Coconut source)
            _coconut_match_temp_123 = _coconut_case_match_to_0[0]  #415 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list) or _coconut.isinstance(_coconut_match_temp_123, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_123) == 2) and (_coconut_match_temp_123[0] == "\0") and (_coconut_match_temp_123[1] == "\U0010FFFF"):  #415 (line in Coconut source)
                _coconut_case_match_check_0 = True  #415 (line in Coconut source)
        if _coconut_case_match_check_0 and not (included):  #415 (line in Coconut source)
            _coconut_case_match_check_0 = False  #415 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_123, _coconut.str_like_types)):  #415 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [("\\0", "\\U0010FFFF")] if included:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #415 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                assert included  #415 (line in Coconut source)
            return NonPathSeparator()  #416 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #417 (line in Coconut source)
        if TYPE_CHECKING:  #417 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #417 (line in Coconut source)
        matching = _coconut_case_match_to_0  #417 (line in Coconut source)
        return CharRange(included, tuple(matching))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimized_range)  #394 (line in Coconut source)


if TYPE_CHECKING:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def _joined(todo: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #421 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #421 (line in Coconut source)

        _coconut_case_item_33 = todo  #424 (line in Coconut source)
        _coconut_case_item_34 = done  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_33, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_33) >= 1  #424 (line in Coconut source)
            _coconut_case_item_35 = _coconut_case_item_33[0]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_35, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_35) == 2  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_34, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_34) >= 1  #424 (line in Coconut source)
            _coconut_case_item_36 = _coconut_case_item_34[-1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_36, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_36, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_36) == 2  #424 (line in Coconut source)
            low = _coconut_case_item_35[0]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            high = _coconut_case_item_35[1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            _coconut_case_rest_17 = _coconut.list(_coconut_case_item_33)[1:]  #424 (line in Coconut source)
            start = _coconut_case_item_36[0]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            end = _coconut_case_item_36[1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_34)[0:-1]  #424 (line in Coconut source)
            if ord(low) <= ord(end) + 1:  #424 (line in Coconut source)
                return _joined(_coconut_case_rest_17, [*before, (start, max(high, end))])  #425 (line in Coconut source)
        _coconut_case_item_37 = todo  #426 (line in Coconut source)
        if _coconut.bool():  #426 (line in Coconut source)
            bounds = _coconut_sentinel  #426 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_37, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_37, (_coconut.str, _coconut.bytes))  #426 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_37) >= 1  #426 (line in Coconut source)
            _coconut_case_rest_18 = _coconut.list(_coconut_case_item_37)[1:]  #426 (line in Coconut source)
            return _joined(_coconut_case_rest_18, [*done, bounds])  #426 (line in Coconut source)
        return done  #427 (line in Coconut source)


# Matching:


else:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    @_coconut_match_params('1 todo, done', {"todo": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #422 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """Ranges, in order, with those that overlap or touch made into one."""  #421 (line in Coconut source)
        def _coconut_mock_5(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #421 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #421 (line in Coconut source)
        while True:  #421 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #421 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #421 (line in Coconut source)
            if not _coconut_match_check_11:  #424 (line in Coconut source)
                if _coconut_match_args_len == 2:  #424 (line in Coconut source)
                    if ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable))):  #424 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut.list(_coconut_match_args[0])  #424 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.list(_coconut_match_args[1])  #424 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_124) >= 1) and (_coconut.len(_coconut_match_temp_125) >= 1):  #424 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_match_temp_124[0]  #424 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut_match_temp_125[-1]  #424 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list) or _coconut.isinstance(_coconut_match_temp_126, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_126) == 2) and ((_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list) or _coconut.isinstance(_coconut_match_temp_127, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_127) == 2):  #424 (line in Coconut source)
                                _coconut_match_set_name_low = _coconut_match_temp_126[0]  #424 (line in Coconut source)
                                _coconut_match_set_name_high = _coconut_match_temp_126[1]  #424 (line in Coconut source)
                                _coconut_match_temp_128 = _coconut_match_temp_124[1:]  #424 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_127[0]  #424 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_127[1]  #424 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut_match_temp_125[:-1]  #424 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_128  #424 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_129  #424 (line in Coconut source)
                                if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                    _coconut_match_check_11 = True  #424 (line in Coconut source)
                if _coconut_match_check_11:  #424 (line in Coconut source)
                    low = _coconut_match_set_name_low  #424 (line in Coconut source)
                    high = _coconut_match_set_name_high  #424 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #424 (line in Coconut source)
                    start = _coconut_match_set_name_start  #424 (line in Coconut source)
                    end = _coconut_match_set_name_end  #424 (line in Coconut source)
                    before = _coconut_match_set_name_before  #424 (line in Coconut source)
                    if ord(low) <= ord(end) + 1:  #424 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_126, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_126, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_127, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_127, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_127, _coconut.str_like_types)):  #424 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joined:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

                        try:  #425 (line in Coconut source)
                            _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #425 (line in Coconut source)
                        except _coconut.NameError:  #425 (line in Coconut source)
                            _coconut_tre_check_0 = False  #425 (line in Coconut source)
                        if _coconut_tre_check_0:  #425 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*before, (start, max(high, end))])  #425 (line in Coconut source)
                            continue  #425 (line in Coconut source)
                        else:  #425 (line in Coconut source)
                            return _coconut_tail_call_of(_joined)(rest, [*before, (start, max(high, end))])  #425 (line in Coconut source)

                    else:  #424 (line in Coconut source)
                        _coconut_match_check_11 = False  #424 (line in Coconut source)

            if not _coconut_match_check_11:  #426 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #426 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut.list(_coconut_match_args[0])  #426 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #426 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_130) >= 1:  #426 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_130[0]  #426 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_131  #426 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut_match_temp_130[1:]  #426 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_132  #426 (line in Coconut source)
                            if not _coconut_match_kwargs:  #426 (line in Coconut source)
                                _coconut_match_check_11 = True  #426 (line in Coconut source)
                if _coconut_match_check_11:  #426 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #426 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #426 (line in Coconut source)
                    done = _coconut_match_set_name_done  #426 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #426 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joined:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)

                    try:  #426 (line in Coconut source)
                        _coconut_tre_check_0 = _joined is _coconut_recursive_func_5  #426 (line in Coconut source)
                    except _coconut.NameError:  #426 (line in Coconut source)
                        _coconut_tre_check_0 = False  #426 (line in Coconut source)
                    if _coconut_tre_check_0:  #426 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(rest, [*done, bounds])  #426 (line in Coconut source)
                        continue  #426 (line in Coconut source)
                    else:  #426 (line in Coconut source)
                        return _coconut_tail_call_of(_joined)(rest, [*done, bounds])  #426 (line in Coconut source)


            if not _coconut_match_check_11:  #427 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #427 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_133  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_11 = True  #427 (line in Coconut source)
                if _coconut_match_check_11:  #427 (line in Coconut source)
                    done = _coconut_match_set_name_done  #427 (line in Coconut source)

                    return done  #427 (line in Coconut source)






            if _coconut_match_check_11 is False:  #421 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _joined:', _coconut_match_args, _coconut_match_kwargs)  #421 (line in Coconut source)
            return None  #421 (line in Coconut source)

    _coconut_recursive_func_5 = _joined  #421 (line in Coconut source)



class MatchOptions(_coconut.typing.NamedTuple("MatchOptions", [("matchDotsImplicitly", 'bool'), ("ignoreCase", 'bool'), ("ignoreDotSlash", 'bool')])):  #433 (line in Coconut source)
    """
    data MatchOptions = MatchOptions
        { matchDotsImplicitly :: Bool  -- *, ?, and **/ match a . at the beginning of a name
        , ignoreCase          :: Bool
        , ignoreDotSlash      :: Bool  -- a ./ at the beginning doesn't matter
        }
    """  #444 (line in Coconut source)


#: matchPosix :: MatchOptions
    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash')  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        matchDotsImplicitly: bool  #433 (line in Coconut source)
        ignoreCase: bool  #433 (line in Coconut source)
        ignoreDotSlash: bool  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchDotsImplicitly, ignoreCase, ignoreDotSlash,) = _coconut.data_field_getters(3)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)
    def __new__(cls,  #433 (line in Coconut source)
        matchDotsImplicitly: bool=False,  #434 (line in Coconut source)
        ignoreCase: bool=False,  #435 (line in Coconut source)
        ignoreDotSlash: bool=True):  #436 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchDotsImplicitly, ignoreCase, ignoreDotSlash))  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #433 (line in Coconut source)
        _field_defaults = {"matchDotsImplicitly": __new__.__defaults__[0], "ignoreCase": __new__.__defaults__[1], "ignoreDotSlash": __new__.__defaults__[2]}  #433 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchDotsImplicitly', 'ignoreCase', 'ignoreDotSlash'))  #433 (line in Coconut source)

matchPosix = MatchOptions()  #448 (line in Coconut source)

#: matchDefault :: MatchOptions
matchDefault = matchPosix  #451 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def match(pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #454 (line in Coconut source)
    """
    match :: Pattern -> FilePath -> Bool
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(matchWith)(matchDefault, pattern, path)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #454 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def matchWith(opts: MatchOptions, pattern: _coconut.typing.Union[Pattern, str], path: str) -> bool:  #461 (line in Coconut source)
    """
    matchWith :: MatchOptions -> Pattern -> FilePath -> Bool
    """  #464 (line in Coconut source)
    _coconut_where_tokens_0 = tuple(_compiled(pattern).unPattern)  #469 (line in Coconut source)


    if opts.ignoreCase:  #466 (line in Coconut source)
        return _coconut_tail_call_of(_matcher)(opts, tuple(map(_token_lower, _coconut_where_tokens_0)), path.lower())  #466 (line in Coconut source)
    return _coconut_tail_call_of(_matcher)(opts, _coconut_where_tokens_0, path)  #466 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchWith)  #461 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    def _token_lower(token: Token) -> Token:  #472 (line in Coconut source)

        if _coconut.isinstance(token, Literal):  #474 (line in Coconut source)
            text = token.text  #474 (line in Coconut source)
            return Literal(text.lower())  #474 (line in Coconut source)
        return token  #475 (line in Coconut source)


else:  #472 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'Token', "return": 'Token'})  #472 (line in Coconut source)
    def _token_lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not _coconut_match_check_12:  #474 (line in Coconut source)
            if _coconut_match_args_len == 1:  #474 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, Literal):  #474 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Literal and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Literal, 'Literal', 1)  #474 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_135[0]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_12 = True  #474 (line in Coconut source)
            if _coconut_match_check_12:  #474 (line in Coconut source)
                text = _coconut_match_set_name_text  #474 (line in Coconut source)

                return Literal(text.lower())  #474 (line in Coconut source)

        if not _coconut_match_check_12:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #475 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_136  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_12 = True  #475 (line in Coconut source)
            if _coconut_match_check_12:  #475 (line in Coconut source)
                token = _coconut_match_set_name_token  #475 (line in Coconut source)

                return token  #475 (line in Coconut source)



        if _coconut_match_check_12 is False:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_lower:', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)




@_coconut_tco  #478 (line in Coconut source)
def _matcher(opts: MatchOptions, tokens: T.Tuple[Token, ...], path: str) -> bool:  #478 (line in Coconut source)
# `rest(i, at)` is whether the tokens from i match the path from at. Remembering that
#  keeps the time that patterns with many wildcards take polynomial.
    size = len(path)  #481 (line in Coconut source)

    def separators_from(at: int) -> int:  #483 (line in Coconut source)
        return next(  #483 (line in Coconut source)
            (i for i in range(at, size) if not isPathSeparator(path[i])), size)  #484 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(separators_from, None, lambda: {"int": lambda: int})  #483 (line in Coconut source)


    @memoize(None)  #487 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    def rest(i: int, at: int) -> bool:  #488 (line in Coconut source)
        if i == len(tokens):  #489 (line in Coconut source)
            return at == size  #490 (line in Coconut source)
        if at == size:  #491 (line in Coconut source)
            return tokens[i:] == (AnyNonPathSeparator(),)  #492 (line in Coconut source)
        _coconut_case_match_to_1 = tokens[i]  #493 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #494 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #494 (line in Coconut source)
            text = _coconut_sentinel  #494 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Literal):  #494 (line in Coconut source)
            _coconut_match_temp_137 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Literal and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Literal, 'Literal', 1)  #494 (line in Coconut source)
            if _coconut_match_temp_137 is not None:  #494 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_137[0]  #494 (line in Coconut source)
                _coconut_case_match_check_1 = True  #494 (line in Coconut source)
        if _coconut_case_match_check_1:  #494 (line in Coconut source)
            text = _coconut_match_set_name_text  #494 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #494 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                return path.startswith(text, at) and rest(i + 1, at + len(text))  #495 (line in Coconut source)
            else:  #495 (line in Coconut source)
                _coconut_tail_operand_0 = path.startswith(text, at)  #495 (line in Coconut source)
                if not _coconut_tail_operand_0:  #495 (line in Coconut source)
                    return _coconut_tail_operand_0  #495 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + len(text))  #495 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator):  #496 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NonPathSeparator, 'NonPathSeparator', 0)  #496 (line in Coconut source)
                if _coconut_match_temp_138 is not None:  #496 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #496 (line in Coconut source)
                if isPathSeparator(path[at]):  #497 (line in Coconut source)
                    return False  #497 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 1, at + 1)  #497 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #498 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, PathSeparator):  #498 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is PathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, PathSeparator, 'PathSeparator', 0)  #498 (line in Coconut source)
                if _coconut_match_temp_139 is not None:  #498 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #498 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #498 (line in Coconut source)
                if TYPE_CHECKING:  #499 (line in Coconut source)
                    return isPathSeparator(path[at]) and at_start(  #499 (line in Coconut source)
                        after_separators(i), separators_from(at))  #500 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_tail_operand_0 = isPathSeparator(path[at])  #499 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #499 (line in Coconut source)
                        return _coconut_tail_operand_0  #499 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(  #499 (line in Coconut source)
                        after_separators(i), separators_from(at))  #500 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #502 (line in Coconut source)
                _coconut_match_set_name_included = _coconut_sentinel  #502 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_sentinel  #502 (line in Coconut source)
                included = _coconut_sentinel  #502 (line in Coconut source)
                ranges = _coconut_sentinel  #502 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, CharRange):  #502 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CharRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, CharRange, 'CharRange', 2)  #502 (line in Coconut source)
                if _coconut_match_temp_140 is not None:  #502 (line in Coconut source)
                    _coconut_match_set_name_included = _coconut_match_temp_140[0]  #502 (line in Coconut source)
                    _coconut_match_set_name_ranges = _coconut_match_temp_140[1]  #502 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #502 (line in Coconut source)
            if _coconut_case_match_check_1:  #502 (line in Coconut source)
                included = _coconut_match_set_name_included  #502 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #502 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #502 (line in Coconut source)
                if TYPE_CHECKING:  #503 (line in Coconut source)
                    return (not isPathSeparator(path[at])  #504 (line in Coconut source)
                        and _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #505 (line in Coconut source)
                        and rest(i + 1, at + 1))  #506 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    if isPathSeparator(path[at]):  #504 (line in Coconut source)
                        return False  #504 (line in Coconut source)
                    _coconut_tail_operand_0 = _in_ranges(opts.ignoreCase, ranges, path[at]) == included  #505 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #506 (line in Coconut source)
                        return _coconut_tail_operand_0  #506 (line in Coconut source)
                    return _coconut_tail_call_of(rest)(i + 1, at + 1)  #506 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #508 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_sentinel  #508 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_sentinel  #508 (line in Coconut source)
                low = _coconut_sentinel  #508 (line in Coconut source)
                high = _coconut_sentinel  #508 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, OpenRange):  #508 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is OpenRange and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, OpenRange, 'OpenRange', 2)  #508 (line in Coconut source)
                if _coconut_match_temp_141 is not None:  #508 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_141[0]  #508 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_141[1]  #508 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #508 (line in Coconut source)
            if _coconut_case_match_check_1:  #508 (line in Coconut source)
                low = _coconut_match_set_name_low  #508 (line in Coconut source)
                high = _coconut_match_set_name_high  #508 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #508 (line in Coconut source)
                return any(  #509 (line in Coconut source)
                    (rest(i + 1, at + n) for n in _number_lengths(low, high, path[at:])))  #510 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #512 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator):  #512 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyNonPathSeparator and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyNonPathSeparator, 'AnyNonPathSeparator', 0)  #512 (line in Coconut source)
                if _coconut_match_temp_142 is not None:  #512 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #512 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #512 (line in Coconut source)
                end = next(  #513 (line in Coconut source)
                    (k for k in range(at, size) if isPathSeparator(path[k])), size)  #514 (line in Coconut source)
                return any((rest(i + 1, k) for k in range(at, end + 1)))  #516 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #517 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory):  #517 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AnyDirectory and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AnyDirectory, 'AnyDirectory', 0)  #517 (line in Coconut source)
                if _coconut_match_temp_143 is not None:  #517 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #517 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #517 (line in Coconut source)
                return any(  #518 (line in Coconut source)
                    (rest(i + 1, k)  #519 (line in Coconut source)
                    for k in _name_starts(  #520 (line in Coconut source)
                        opts.matchDotsImplicitly, path, separators_from(at))))  #521 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #524 (line in Coconut source)
            if TYPE_CHECKING:  #524 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #524 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #524 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Unmatchable and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Unmatchable, 'Unmatchable', 0)  #524 (line in Coconut source)
                if _coconut_match_temp_144 is not None:  #524 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #524 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #524 (line in Coconut source)
                return False  #525 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Literal) or _coconut.isinstance(_coconut_case_match_to_1, NonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, PathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, CharRange) or _coconut.isinstance(_coconut_case_match_to_1, OpenRange) or _coconut.isinstance(_coconut_case_match_to_1, AnyNonPathSeparator) or _coconut.isinstance(_coconut_case_match_to_1, AnyDirectory) or _coconut.isinstance(_coconut_case_match_to_1, Unmatchable):  #493 (line in Coconut source)
                    _coconut.match_already_handled()  #493 (line in Coconut source)
                else:  #493 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #493 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #493 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #487 (line in Coconut source)


    def after_separators(i: int) -> int:  #527 (line in Coconut source)
        return next(  #528 (line in Coconut source)
            (k for k in range(i, len(tokens)) if tokens[k] != PathSeparator()),  #529 (line in Coconut source)
            len(tokens))  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_separators, None, lambda: {"int": lambda: int})  #527 (line in Coconut source)


    @_coconut_tco  #533 (line in Coconut source)
    def at_start(i: int, at: int) -> bool:  #533 (line in Coconut source)
        """rest, at the beginning of a name."""  #534 (line in Coconut source)
        while True:  #533 (line in Coconut source)
            after = tokens[i:i + 3]  #535 (line in Coconut source)
            dot_slash = path.startswith(".", at) and separators_from(at + 1) > at + 1  #536 (line in Coconut source)
            if after[:2] == (Literal("."), AnyDirectory()) and path.startswith("..", at):  #537 (line in Coconut source)
                return False  #538 (line in Coconut source)
            if after[:2] == (Literal("."), PathSeparator()) and opts.ignoreDotSlash:  #539 (line in Coconut source)
                try:  #540 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #540 (line in Coconut source)
                except _coconut.NameError:  #540 (line in Coconut source)
                    _coconut_tre_check_0 = False  #540 (line in Coconut source)
                if _coconut_tre_check_0:  #540 (line in Coconut source)
                    (i, at,) = (  #540 (line in Coconut source)
                        after_separators(i + 1), separators_from(at + 1) if dot_slash else at,)  #541 (line in Coconut source)
                    continue  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(  #540 (line in Coconut source)
                        after_separators(i + 1), separators_from(at + 1) if dot_slash else at)  #541 (line in Coconut source)

            if dot_slash and after == (Literal("."), AnyNonPathSeparator(), PathSeparator()):  #543 (line in Coconut source)
                return _coconut_tail_call_of(rest)(i + 3, at + 2)  #544 (line in Coconut source)
            if dot_slash and opts.ignoreDotSlash:  #545 (line in Coconut source)
                try:  #546 (line in Coconut source)
                    _coconut_tre_check_0 = at_start is _coconut_recursive_func_6  #546 (line in Coconut source)
                except _coconut.NameError:  #546 (line in Coconut source)
                    _coconut_tre_check_0 = False  #546 (line in Coconut source)
                if _coconut_tre_check_0:  #546 (line in Coconut source)
                    (i, at,) = (i, separators_from(at + 1),)  #546 (line in Coconut source)
                    continue  #546 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    return _coconut_tail_call_of(at_start)(i, separators_from(at + 1))  #546 (line in Coconut source)

            if (  #547 (line in Coconut source)
                path.startswith(".", at)  #548 (line in Coconut source)
                and not opts.matchDotsImplicitly  #549 (line in Coconut source)
                and not isLiteral(Pattern(after[:1]))):  #550 (line in Coconut source)
                return False  #552 (line in Coconut source)
            return _coconut_tail_call_of(rest)(i, at)  #553 (line in Coconut source)
            return None  #533 (line in Coconut source)

    _coconut_recursive_func_6 = at_start  #533 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at_start, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #533 (line in Coconut source)


    return _coconut_tail_call_of(at_start)(0, 0)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #478 (line in Coconut source)


def _in_ranges(ignore_case: bool, ranges: _coconut.typing.Sequence[CharOrRange], c: str) -> bool:  #558 (line in Coconut source)
    return any(  #559 (line in Coconut source)
        (c == r or ignore_case and c.upper() == r if (isinstance)(r, str)  #560 (line in Coconut source)
        else r[0] <= c <= r[1] or ignore_case and r[0] <= c.upper() <= r[1]  #561 (line in Coconut source)
        for r in ranges))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_ranges)  #558 (line in Coconut source)


def _number_lengths(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], s: str) -> _coconut.typing.Iterable[int]:  #566 (line in Coconut source)
    """How long the numbers in a range that s starts with are."""  #567 (line in Coconut source)
    digits = "".join(takewhile("0123456789".__contains__, s))  #568 (line in Coconut source)
    return (  #569 (line in Coconut source)
        n  #570 (line in Coconut source)
        for n in range(1, len(digits) + 1)  #571 (line in Coconut source)
        if _in_bounds(low, high, digits[:n].lstrip("0") or "0"))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_lengths)  #566 (line in Coconut source)


def _in_bounds(low: _coconut.typing.Optional[str], high: _coconut.typing.Optional[str], number: str) -> bool:  #576 (line in Coconut source)
    """Compares numbers without converting them, since they can be of any length."""  #577 (line in Coconut source)
    return (low is None or (len(low), low) <= (len(number), number)) and (  #578 (line in Coconut source)
        high is None or (len(number), number) <= (len(high), high))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_bounds)  #576 (line in Coconut source)


def _name_starts(dots: bool, path: str, start: int) -> _coconut.typing.Sequence[int]:  #583 (line in Coconut source)
    """Where the names in a path from start on begin, without going through directories that start with a dot."""  #584 (line in Coconut source)
    ends = [i for i in range(start, len(path)) if isPathSeparator(path[i])]  #585 (line in Coconut source)
    starts = [  #586 (line in Coconut source)
        start,  #587 (line in Coconut source)
        *(i + 1 for i in ends if i + 1 == len(path) or not isPathSeparator(path[i + 1]))]  #588 (line in Coconut source)
    hidden = [k for k, at in enumerate(starts) if path[at:at + 1] == "."]  #590 (line in Coconut source)
    return starts if dots or not hidden else starts[:hidden[0] + 1]  #591 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_starts)  #583 (line in Coconut source)


class GlobOptions(_coconut.typing.NamedTuple("GlobOptions", [("matchOptions", 'MatchOptions'), ("includeUnmatched", 'bool')])):  #597 (line in Coconut source)
    """
    data GlobOptions = GlobOptions
        { matchOptions     :: MatchOptions
        , includeUnmatched :: Bool  -- also find the files that no pattern matches
        }
    """  #606 (line in Coconut source)


#: globDefault :: GlobOptions
    __slots__ = ()  #597 (line in Coconut source)
    _coconut_is_data = True  #597 (line in Coconut source)
    __match_args__ = ('matchOptions', 'includeUnmatched')  #597 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #597 (line in Coconut source)
    def __eq__(self, other):  #597 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #597 (line in Coconut source)
    def __hash__(self):  #597 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #597 (line in Coconut source)
    if not TYPE_CHECKING:  #597 (line in Coconut source)
        matchOptions: MatchOptions  #597 (line in Coconut source)
        includeUnmatched: bool  #597 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #597 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #597 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #597 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #597 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #597 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchOptions, includeUnmatched,) = _coconut.data_field_getters(2)  #597 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #597 (line in Coconut source)
    def __new__(cls,  #597 (line in Coconut source)
        matchOptions: MatchOptions=matchDefault,  #598 (line in Coconut source)
        includeUnmatched: bool=False):  #599 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchOptions, includeUnmatched))  #597 (line in Coconut source)
    if not TYPE_CHECKING:  #597 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #597 (line in Coconut source)
        _field_defaults = {"matchOptions": __new__.__defaults__[0], "includeUnmatched": __new__.__defaults__[1]}  #597 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchOptions', 'includeUnmatched'))  #597 (line in Coconut source)

globDefault = GlobOptions()  #610 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def glob(pattern: _coconut.typing.Union[Pattern, str]) -> IO[T.List[str]]:  #613 (line in Coconut source)
    """
    glob :: String -> IO [FilePath]
    -- the files and directories that match a pattern, from the current directory
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(globDir1)(pattern, "")  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glob)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def globDir1(pattern: _coconut.typing.Union[Pattern, str], path: str) -> IO[T.List[str]]:  #621 (line in Coconut source)
    """
    globDir1 :: Pattern -> FilePath -> IO [FilePath]
    -- in a directory, whose path is at the beginning of each of the results
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: found[0], globDir([pattern,], path))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir1)  #621 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def globDir(patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])], path: str) -> IO[T.List[T.List[str]]]:  #629 (line in Coconut source)
    """
    globDir :: [Pattern] -> FilePath -> IO [[FilePath]]
    -- what matches each of some patterns
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), globDirWith(globDefault, patterns, path))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDir)  #629 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def globDirWith(  #637 (line in Coconut source)
    opts: GlobOptions, patterns: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern, str])], path: str  #638 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])]:  #639 (line in Coconut source)
    """
    globDirWith :: GlobOptions -> [Pattern] -> FilePath -> IO ([[FilePath]], Maybe [FilePath])
    -- with includeUnmatched, also what doesn't match any of them
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _glob_all(opts, list(map(_compiled, patterns)), path))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globDirWith)  #637 (line in Coconut source)


if TYPE_CHECKING:  #647 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[str], T.List[str]])')  # type: _coconut.typing.TypeAlias  #647 (line in Coconut source)
else:  #647 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[str], T.List[str]])', _coconut.globals())  #647 (line in Coconut source)



if TYPE_CHECKING:  #650 (line in Coconut source)
    def _glob_all(opts: GlobOptions, patterns: T.List[Pattern], path: str) -> (_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]]):  #650 (line in Coconut source)

        _coconut_case_item_38 = patterns  #654 (line in Coconut source)
        if _coconut.bool():  #654 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_38, _coconut.abc.Sequence)  #654 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_38) == 1  #654 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut_case_item_38[0]  # pyright: ignore[reportGeneralTypeIssues]  #654 (line in Coconut source)
            if not opts.includeUnmatched:  #654 (line in Coconut source)
                prefix, rest = commonDirectory(_coconut_case_pattern_1)  #656 (line in Coconut source)
                return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #657 (line in Coconut source)
        _coconut_case_item_39 = patterns  #658 (line in Coconut source)
        if _coconut.bool():  #658 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_39, _coconut.abc.Sequence)  #658 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_39) == 0  #658 (line in Coconut source)
            if opts.includeUnmatched:  #658 (line in Coconut source)
                return ([], Just(_contents(path or _getcwd())))  #659 (line in Coconut source)
        found = [_glob_one(opts, pattern, path) for pattern in patterns]  #662 (line in Coconut source)
        matched = {name for names, _ in found for name in names}  #663 (line in Coconut source)
        others = list(  #664 (line in Coconut source)
            nub((name for _, names in found for name in names if name not in matched)))  #665 (line in Coconut source)
        return (  #667 (line in Coconut source)
            [names for names, _ in found],  #668 (line in Coconut source)
            Just(others) if opts.includeUnmatched else nothing)  #669 (line in Coconut source)


else:  #650 (line in Coconut source)
    @_coconut_match_params('0 opts, patterns, path', {"opts": 'GlobOptions', "patterns": 'T.List[Pattern]', "path": 'str', "return": '(_coconut.typing.Tuple[T.List[T.List[str]], Maybe[T.List[str]]])'})  #650 (line in Coconut source)
    def _glob_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #650 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #650 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #650 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #650 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #650 (line in Coconut source)
        if not _coconut_match_check_13:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #654 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #654 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[1]  #654 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #654 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list) or _coconut.isinstance(_coconut_match_temp_145, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_145) == 1):  #654 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_match_temp_145[0]  #654 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_146  #654 (line in Coconut source)
                    if not _coconut_match_kwargs:  #654 (line in Coconut source)
                        _coconut_match_check_13 = True  #654 (line in Coconut source)
            if _coconut_match_check_13:  #654 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #654 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #654 (line in Coconut source)
                path = _coconut_match_set_name_path  #654 (line in Coconut source)
                if not opts.includeUnmatched:  #654 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_145, _coconut.str_like_types)):  #654 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #654 (line in Coconut source)
# (without listing the directories that the pattern names)
                    prefix, rest = commonDirectory(pattern)  #656 (line in Coconut source)
                    return ([_glob_one(opts, rest, _join(path, prefix))[0],], nothing)  #657 (line in Coconut source)
                else:  #654 (line in Coconut source)
                    _coconut_match_check_13 = False  #654 (line in Coconut source)

        if not _coconut_match_check_13:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #658 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #658 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #658 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1]  #658 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #658 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 0):  #658 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_148  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_13 = True  #658 (line in Coconut source)
            if _coconut_match_check_13:  #658 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #658 (line in Coconut source)
                path = _coconut_match_set_name_path  #658 (line in Coconut source)
                if opts.includeUnmatched:  #658 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #658 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #658 (line in Coconut source)

                    return ([], Just(_contents(path or _getcwd())))  #659 (line in Coconut source)
                else:  #658 (line in Coconut source)
                    _coconut_match_check_13 = False  #658 (line in Coconut source)

        if not _coconut_match_check_13:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #661 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("patterns" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #661 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("patterns")  #661 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #661 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_149  #661 (line in Coconut source)
                _coconut_match_set_name_patterns = _coconut_match_temp_150  #661 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_151  #661 (line in Coconut source)
                if not _coconut_match_kwargs:  #661 (line in Coconut source)
                    _coconut_match_check_13 = True  #661 (line in Coconut source)
            if _coconut_match_check_13:  #661 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #661 (line in Coconut source)
                patterns = _coconut_match_set_name_patterns  #661 (line in Coconut source)
                path = _coconut_match_set_name_path  #661 (line in Coconut source)

                found = [_glob_one(opts, pattern, path) for pattern in patterns]  #662 (line in Coconut source)
                matched = {name for names, _ in found for name in names}  #663 (line in Coconut source)
                others = list(  #664 (line in Coconut source)
                    nub((name for _, names in found for name in names if name not in matched)))  #665 (line in Coconut source)
                return ([names for names, _ in found],  #668 (line in Coconut source)
                    Just(others) if opts.includeUnmatched else nothing)  #669 (line in Coconut source)



        if _coconut_match_check_13 is False:  #650 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_all:', _coconut_match_args, _coconut_match_kwargs)  #650 (line in Coconut source)




@_coconut_tco  #673 (line in Coconut source)
def _glob_one(opts: GlobOptions, pattern: Pattern, path: str) -> _Found:  #673 (line in Coconut source)
    drive, rest = _split_drive(pattern)  #674 (line in Coconut source)
    start = (  #675 (line in Coconut source)
        takeDrive(_getcwd())  #676 (line in Coconut source)
        if drive == ""  #677 (line in Coconut source)
        else drive  #678 (line in Coconut source)
        if drive is not None  #679 (line in Coconut source)
        else path or _getcwd())  #680 (line in Coconut source)
    return _coconut_tail_call_of(_glob_in)(opts, _separate(rest), start)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_one)  #673 (line in Coconut source)


def _is_real_directory(path: str) -> bool:  #685 (line in Coconut source)
    return _isdir(path) and (  #685 (line in Coconut source)
        isDrive(path) or not _islink(path.rstrip(_sep)))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_real_directory)  #685 (line in Coconut source)


def _names_in(path: str) -> T.List[str]:  #690 (line in Coconut source)
    """What's in a directory, with . and .. first, or nothing if it can't be read."""  #691 (line in Coconut source)
    try:  #692 (line in Coconut source)
        return [_curdir, _pardir, *sorted(_listdir(path))]  #693 (line in Coconut source)
    except OSError:  #694 (line in Coconut source)
        return []  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #690 (line in Coconut source)


def _contents(path: str) -> T.List[str]:  #698 (line in Coconut source)
    """A directory, and everything in it."""  #699 (line in Coconut source)
    paths = [_join(path, name) for name in _names_in(path)[2:]]  #700 (line in Coconut source)
    directories = list(filter(_is_real_directory, paths))  #701 (line in Coconut source)
    return [  #702 (line in Coconut source)
        path,  #703 (line in Coconut source)
        *(p for p in paths if p not in directories),  #704 (line in Coconut source)
        *flatten(map(_contents, directories))]  #705 (line in Coconut source)


# A pattern is split at its separators into the name of a directory (Dir), a **/ with what's
#  in front of it (AnyDir), or the name of a file (Any), with how many separators there are.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #698 (line in Coconut source)


class _coconut_union__Part(_coconut.union_base):  #713 (line in Coconut source)
    __slots__ = ()  #713 (line in Coconut source)
    if TYPE_CHECKING:  #713 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Any], _coconut.typing.Type[_Dir], _coconut.typing.Type[_AnyDir]], ...]]'  #713 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Part]]'  #713 (line in Coconut source)
    else:  #713 (line in Coconut source)
        _coconut_union_variants = ('_Any', '_Dir', '_AnyDir')  #713 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Part'))(_coconut_union__Part)  #713 (line in Coconut source)
class _Any(_coconut_union__Part, _coconut.typing.NamedTuple("_Any", [("pattern", 'Pattern')]), _coconut.union_variant):  #714 (line in Coconut source)
    __slots__ = ()  #714 (line in Coconut source)
    _coconut_is_data = True  #714 (line in Coconut source)
    __match_args__ = ('pattern',)  #714 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #714 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #714 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #714 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #714 (line in Coconut source)
    def __eq__(self, other):  #714 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #714 (line in Coconut source)
    def __hash__(self):  #714 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #714 (line in Coconut source)
    if not TYPE_CHECKING:  #714 (line in Coconut source)
        pattern: Pattern  #714 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #714 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #714 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #714 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #714 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #714 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #714 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #714 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #714 (line in Coconut source)
class _Dir(_coconut_union__Part, _coconut.typing.NamedTuple("_Dir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #715 (line in Coconut source)
    __slots__ = ()  #715 (line in Coconut source)
    _coconut_is_data = True  #715 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #715 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #715 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #715 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #715 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #715 (line in Coconut source)
    def __eq__(self, other):  #715 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #715 (line in Coconut source)
    def __hash__(self):  #715 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #715 (line in Coconut source)
    if not TYPE_CHECKING:  #715 (line in Coconut source)
        slashes: int  #715 (line in Coconut source)
        pattern: Pattern  #715 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #715 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #715 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #715 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #715 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #715 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #715 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #715 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #715 (line in Coconut source)
class _AnyDir(_coconut_union__Part, _coconut.typing.NamedTuple("_AnyDir", [("slashes", 'int'), ("pattern", 'Pattern')]), _coconut.union_variant):  #716 (line in Coconut source)
    __slots__ = ()  #716 (line in Coconut source)
    _coconut_is_data = True  #716 (line in Coconut source)
    __match_args__ = ('slashes', 'pattern')  #716 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #716 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #716 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #716 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #716 (line in Coconut source)
    def __eq__(self, other):  #716 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #716 (line in Coconut source)
    def __hash__(self):  #716 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #716 (line in Coconut source)
    if not TYPE_CHECKING:  #716 (line in Coconut source)
        slashes: int  #716 (line in Coconut source)
        pattern: Pattern  #716 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #716 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #716 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #716 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #716 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #716 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slashes, pattern,) = _coconut.data_field_getters(2)  #716 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #716 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slashes', 'pattern'))  #716 (line in Coconut source)


if TYPE_CHECKING:  #713 (line in Coconut source)
    _Part = _Any | _Dir | _AnyDir  #713 (line in Coconut source)
else:  #713 (line in Coconut source)
    _coconut_union__Part.__union_variants__ = (_Any, _Dir, _AnyDir)  #713 (line in Coconut source)
    _coconut_union__Part.__union__ = _coconut_union__Part  #713 (line in Coconut source)
    _Part = _coconut_union__Part  #713 (line in Coconut source)

@_coconut_tco  #719 (line in Coconut source)
def _separate(pattern: Pattern) -> _coconut.typing.Sequence[_Part]:  #719 (line in Coconut source)
    return _coconut_tail_call_of(_parts)(pattern.unPattern, (), ())  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separate)  #719 (line in Coconut source)


if TYPE_CHECKING:  #722 (line in Coconut source)
    @_coconut_tco  #722 (line in Coconut source)
    def _parts(todo: _coconut.typing.Sequence[Token], name: _coconut.typing.Sequence[Token], done: _coconut.typing.Sequence[_Part]) -> _coconut.typing.Sequence[_Part]:  #722 (line in Coconut source)

        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 0:  #724 (line in Coconut source)
            return (*done, _Any(Pattern(name))) if name else done  #724 (line in Coconut source)
        _coconut_case_item_40 = todo  #725 (line in Coconut source)
        if _coconut.bool():  #725 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_40, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_40, (_coconut.str, _coconut.bytes))  #725 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_40) >= 1  #725 (line in Coconut source)
            _coconut_case_item_41 = _coconut_case_item_40[0]  # pyright: ignore[reportGeneralTypeIssues]  #725 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_41, PathSeparator) or _coconut.isinstance(_coconut_case_item_41, AnyDirectory))  #725 (line in Coconut source)
            _coconut_case_token_0 = _coconut_case_item_41  #725 (line in Coconut source)
            _coconut_case_rest_19 = _coconut.list(_coconut_case_item_40)[1:]  #725 (line in Coconut source)
            after = _dropwhile_slash(_coconut_case_rest_19)  #726 (line in Coconut source)
            make = _AnyDir if (isinstance)(_coconut_case_token_0, AnyDirectory) else _Dir  #727 (line in Coconut source)
            return _parts(  #728 (line in Coconut source)
                after, (), (*done, make(1 + len(_coconut_case_rest_19) - len(after), Pattern(name))))  #729 (line in Coconut source)
        _coconut_case_item_42 = todo  #731 (line in Coconut source)
        if _coconut.bool():  #731 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #731 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_42, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_42, (_coconut.str, _coconut.bytes))  #731 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_42) >= 1  #731 (line in Coconut source)
            _coconut_case_rest_20 = _coconut.list(_coconut_case_item_42)[1:]  #731 (line in Coconut source)
            return _parts(_coconut_case_rest_20, (*name, _coconut_case_token_1), done)  #731 (line in Coconut source)


        raise _coconut.NotImplementedError  #722 (line in Coconut source)
else:  #722 (line in Coconut source)
    @_coconut_tco  #722 (line in Coconut source)
    @_coconut_match_params('1 todo, name, done', {"todo": '_coconut.typing.Sequence[Token]', "name": '_coconut.typing.Sequence[Token]', "done": '_coconut.typing.Sequence[_Part]', "return": '_coconut.typing.Sequence[_Part]'})  #723 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #722 (line in Coconut source)

        def _coconut_mock_6(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #722 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #722 (line in Coconut source)
        while True:  #722 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #722 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #722 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #722 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #722 (line in Coconut source)
            if not _coconut_match_check_14:  #724 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[0]  #724 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #724 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #724 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 0):  #724 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_153  #724 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_154  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_14 = True  #724 (line in Coconut source)
                if _coconut_match_check_14:  #724 (line in Coconut source)
                    name = _coconut_match_set_name_name  #724 (line in Coconut source)
                    done = _coconut_match_set_name_done  #724 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #724 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #724 (line in Coconut source)

                    return (*done, _Any(Pattern(name))) if name else done  #724 (line in Coconut source)

            if not _coconut_match_check_14:  #725 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #725 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #725 (line in Coconut source)
                        _coconut_match_temp_155 = _coconut.list(_coconut_match_args[0])  #725 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #725 (line in Coconut source)
                        _coconut_match_temp_157 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #725 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_155) >= 1:  #725 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_155[0]  #725 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut_match_temp_155[0]  #725 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_156  #725 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_157  #725 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut_match_temp_155[1:]  #725 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159  #725 (line in Coconut source)
                            if not _coconut_match_kwargs:  #725 (line in Coconut source)
                                _coconut_match_check_14 = True  #725 (line in Coconut source)
                if _coconut_match_check_14:  #725 (line in Coconut source)
                    _coconut_match_check_14 = False  #725 (line in Coconut source)
                    if not _coconut_match_check_14:  #725 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_158, PathSeparator):  #725 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut_match_temp_158 if _coconut_type(_coconut_match_temp_158) is PathSeparator and _coconut.len(_coconut_match_temp_158) == 0 else _coconut_match_data_fields(_coconut_match_temp_158, PathSeparator, 'PathSeparator', 0)  #725 (line in Coconut source)
                            if _coconut_match_temp_160 is not None:  #725 (line in Coconut source)
                                _coconut_match_check_14 = True  #725 (line in Coconut source)

                    if not _coconut_match_check_14:  #725 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_match_temp_158  #725 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_161, AnyDirectory):  #725 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut_match_temp_161 if _coconut_type(_coconut_match_temp_161) is AnyDirectory and _coconut.len(_coconut_match_temp_161) == 0 else _coconut_match_data_fields(_coconut_match_temp_161, AnyDirectory, 'AnyDirectory', 0)  #725 (line in Coconut source)
                            if _coconut_match_temp_162 is not None:  #725 (line in Coconut source)
                                _coconut_match_check_14 = True  #725 (line in Coconut source)


                if _coconut_match_check_14:  #725 (line in Coconut source)
                    token = _coconut_match_set_name_token  #725 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #725 (line in Coconut source)
                    name = _coconut_match_set_name_name  #725 (line in Coconut source)
                    done = _coconut_match_set_name_done  #725 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #725 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #725 (line in Coconut source)

                    after = _dropwhile_slash(rest)  #726 (line in Coconut source)
                    make = _AnyDir if (isinstance)(token, AnyDirectory) else _Dir  #727 (line in Coconut source)
                    try:  #728 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #728 (line in Coconut source)
                    except _coconut.NameError:  #728 (line in Coconut source)
                        _coconut_tre_check_0 = False  #728 (line in Coconut source)
                    if _coconut_tre_check_0:  #728 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(  #728 (line in Coconut source)
                            after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #729 (line in Coconut source)
                        continue  #728 (line in Coconut source)
                    else:  #728 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(  #728 (line in Coconut source)
                            after, (), (*done, make(1 + len(rest) - len(after), Pattern(name))))  #729 (line in Coconut source)


            if not _coconut_match_check_14:  #731 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #731 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #731 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #731 (line in Coconut source)
                        _coconut_match_temp_163 = _coconut.list(_coconut_match_args[0])  #731 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #731 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #731 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_163) >= 1:  #731 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_163[0]  #731 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_164  #731 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_165  #731 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_163[1:]  #731 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_166  #731 (line in Coconut source)
                            if not _coconut_match_kwargs:  #731 (line in Coconut source)
                                _coconut_match_check_14 = True  #731 (line in Coconut source)
                if _coconut_match_check_14:  #731 (line in Coconut source)
                    token = _coconut_match_set_name_token  #731 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #731 (line in Coconut source)
                    name = _coconut_match_set_name_name  #731 (line in Coconut source)
                    done = _coconut_match_set_name_done  #731 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #731 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #731 (line in Coconut source)

                    try:  #731 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_7  #731 (line in Coconut source)
                    except _coconut.NameError:  #731 (line in Coconut source)
                        _coconut_tre_check_0 = False  #731 (line in Coconut source)
                    if _coconut_tre_check_0:  #731 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(rest, (*name, token), done)  #731 (line in Coconut source)
                        continue  #731 (line in Coconut source)
                    else:  #731 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(rest, (*name, token), done)  #731 (line in Coconut source)




            if _coconut_match_check_14 is False:  #722 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #722 (line in Coconut source)
            return None  #722 (line in Coconut source)

    _coconut_recursive_func_7 = _parts  #722 (line in Coconut source)



def _unseparate(parts: _coconut.typing.Sequence[_Part]) -> Pattern:  #734 (line in Coconut source)
    return Pattern(  #734 (line in Coconut source)
        tuple(flatten(map(_part_tokens, parts))))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseparate)  #734 (line in Coconut source)


if TYPE_CHECKING:  #739 (line in Coconut source)
    def _part_tokens(part: _Part) -> _coconut.typing.Sequence[Token]:  #739 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #739 (line in Coconut source)
            if _coconut.isinstance(part, _Any) or _coconut.isinstance(part, _Dir) or _coconut.isinstance(part, _AnyDir):  #739 (line in Coconut source)
                pass  #739 (line in Coconut source)
            else:  #739 (line in Coconut source)
                _coconut.match_must_be_total(part)  #739 (line in Coconut source)
        if _coconut.isinstance(part, _Any):  #741 (line in Coconut source)
            _coconut_case_pattern_2 = part.pattern  #741 (line in Coconut source)
            return _coconut_case_pattern_2.unPattern  #741 (line in Coconut source)
        if _coconut.isinstance(part, _Dir):  #742 (line in Coconut source)
            _coconut_case_slashes_0 = part.slashes  #742 (line in Coconut source)
            _coconut_case_pattern_3 = part.pattern  #742 (line in Coconut source)
            return [*_coconut_case_pattern_3.unPattern, *[PathSeparator(),] * _coconut_case_slashes_0]  #742 (line in Coconut source)
        if _coconut.isinstance(part, _AnyDir):  #743 (line in Coconut source)
            _coconut_case_slashes_1 = part.slashes  #744 (line in Coconut source)
            _coconut_case_pattern_4 = part.pattern  #744 (line in Coconut source)
            return [*_coconut_case_pattern_4.unPattern, AnyDirectory(), *[PathSeparator(),] * (_coconut_case_slashes_1 - 1)]  #744 (line in Coconut source)


        raise _coconut.NotImplementedError  #739 (line in Coconut source)
else:  #739 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": '_Part', "return": '_coconut.typing.Sequence[Token]'})  #739 (line in Coconut source)
    def _part_tokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #739 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #739 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #739 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #739 (line in Coconut source)
        if not _coconut_match_check_15:  #741 (line in Coconut source)
            if _coconut_match_args_len == 1:  #741 (line in Coconut source)
                _coconut_match_temp_167 = _coconut_match_args[0]  #741 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_167, _Any):  #741 (line in Coconut source)
                    _coconut_match_temp_168 = _coconut_match_temp_167 if _coconut_type(_coconut_match_temp_167) is _Any and _coconut.len(_coconut_match_temp_167) == 1 else _coconut_match_data_fields(_coconut_match_temp_167, _Any, '_Any', 1)  #741 (line in Coconut source)
                    if _coconut_match_temp_168 is not None:  #741 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_168[0]  #741 (line in Coconut source)
                        if not _coconut_match_kwargs:  #741 (line in Coconut source)
                            _coconut_match_check_15 = True  #741 (line in Coconut source)
            if _coconut_match_check_15:  #741 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #741 (line in Coconut source)

                return pattern.unPattern  #741 (line in Coconut source)

        if not _coconut_match_check_15:  #742 (line in Coconut source)
            if _coconut_match_args_len == 1:  #742 (line in Coconut source)
                _coconut_match_temp_169 = _coconut_match_args[0]  #742 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_169, _Dir):  #742 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_match_temp_169 if _coconut_type(_coconut_match_temp_169) is _Dir and _coconut.len(_coconut_match_temp_169) == 2 else _coconut_match_data_fields(_coconut_match_temp_169, _Dir, '_Dir', 2)  #742 (line in Coconut source)
                    if _coconut_match_temp_170 is not None:  #742 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_170[0]  #742 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_170[1]  #742 (line in Coconut source)
                        if not _coconut_match_kwargs:  #742 (line in Coconut source)
                            _coconut_match_check_15 = True  #742 (line in Coconut source)
            if _coconut_match_check_15:  #742 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #742 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #742 (line in Coconut source)

                return [*pattern.unPattern, *[PathSeparator(),] * slashes]  #742 (line in Coconut source)

        if not _coconut_match_check_15:  #743 (line in Coconut source)
            if _coconut_match_args_len == 1:  #743 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_match_args[0]  #743 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_171, _AnyDir):  #743 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_match_temp_171 if _coconut_type(_coconut_match_temp_171) is _AnyDir and _coconut.len(_coconut_match_temp_171) == 2 else _coconut_match_data_fields(_coconut_match_temp_171, _AnyDir, '_AnyDir', 2)  #743 (line in Coconut source)
                    if _coconut_match_temp_172 is not None:  #743 (line in Coconut source)
                        _coconut_match_set_name_slashes = _coconut_match_temp_172[0]  #743 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_172[1]  #743 (line in Coconut source)
                        if not _coconut_match_kwargs:  #743 (line in Coconut source)
                            _coconut_match_check_15 = True  #743 (line in Coconut source)
            if _coconut_match_check_15:  #743 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #743 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #743 (line in Coconut source)

                return [*pattern.unPattern, AnyDirectory(), *[PathSeparator(),] * (slashes - 1)]  #744 (line in Coconut source)



        if _coconut_match_check_15 is False:  #739 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_tokens:', _coconut_match_args, _coconut_match_kwargs)  #739 (line in Coconut source)




def _literal_text(tokens: _coconut.typing.Sequence[Token]) -> str:  #748 (line in Coconut source)
    return "".join((token.text if (isinstance)(token, Literal) else _sep for token in tokens))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal_text)  #748 (line in Coconut source)


def _split_drive(pattern: Pattern) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], Pattern]):  #752 (line in Coconut source)
    """The drive that a pattern begins with, which is "" for the current one."""  #753 (line in Coconut source)
    literal, rest = span((_coconut_complex_partial(isinstance, {1: (Literal, PathSeparator)}, 2, ())), pattern.unPattern)  #754 (line in Coconut source)
    drive, path = splitDrive(_literal_text(list(literal)))  #755 (line in Coconut source)
    return (  #756 (line in Coconut source)
        (drive, (_joined_pattern)(Pattern((*map(_plain, path), *rest)))) if drive  #757 (line in Coconut source)
        else ("", pattern) if path and isPathSeparator(path[0])  #758 (line in Coconut source)
        else (None, pattern))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_drive)  #752 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def _joined_pattern(pattern: Pattern) -> Pattern:  #763 (line in Coconut source)
    return _coconut_tail_call_of(_optimize)(pattern.unPattern)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_pattern)  #763 (line in Coconut source)


def commonDirectory(pattern: _coconut.typing.Union[Pattern, str]) -> (_coconut.typing.Tuple[str, Pattern]):  #766 (line in Coconut source)
    """
    commonDirectory :: Pattern -> (FilePath, Pattern)
    -- the directory that everything that matches is in, and the rest of the pattern
    """  #770 (line in Coconut source)
    _coconut_where_parts_0 = _separate(_compiled(pattern))  #772 (line in Coconut source)
    _coconut_where_literal_0 = list(  #773 (line in Coconut source)
        takewhile(lambda part: (isinstance)(part, _Dir) and isLiteral(part.pattern), _coconut_where_parts_0))  #774 (line in Coconut source)
    _coconut_where_rest_0 = _coconut_where_parts_0[len(_coconut_where_literal_0):]  #776 (line in Coconut source)


    return (_join("", *(_literal_text(_part_tokens(part)) for part in _coconut_where_literal_0)), _unseparate(_coconut_where_rest_0))  #771 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonDirectory)  #766 (line in Coconut source)


if TYPE_CHECKING:  #779 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    def _glob_in(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], path: str) -> _Found:  #779 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #779 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #782 (line in Coconut source)
            return ([path + _sep,], [])  #782 (line in Coconut source)
        return _together(  #784 (line in Coconut source)
            (_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #785 (line in Coconut source)


else:  #779 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    @_coconut_match_params('0 opts, parts, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "path": 'str', "return": '_Found'})  #780 (line in Coconut source)
    def _glob_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #779 (line in Coconut source)
        """What matches in a directory, and what doesn't."""  #779 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #779 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #779 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #779 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #779 (line in Coconut source)
        if not _coconut_match_check_16:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #782 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_args[1]  #782 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #782 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list) or _coconut.isinstance(_coconut_match_temp_173, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_173) == 0):  #782 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_174  #782 (line in Coconut source)
                    if not _coconut_match_kwargs:  #782 (line in Coconut source)
                        _coconut_match_check_16 = True  #782 (line in Coconut source)
            if _coconut_match_check_16:  #782 (line in Coconut source)
                path = _coconut_match_set_name_path  #782 (line in Coconut source)
                if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_173, _coconut.str_like_types)):  #782 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_in:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #782 (line in Coconut source)

                return ([path + _sep,], [])  #782 (line in Coconut source)

        if not _coconut_match_check_16:  #783 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #783 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #783 (line in Coconut source)
                _coconut_match_temp_175 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #783 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #783 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #783 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_175  #783 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_176  #783 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_177  #783 (line in Coconut source)
                if not _coconut_match_kwargs:  #783 (line in Coconut source)
                    _coconut_match_check_16 = True  #783 (line in Coconut source)
            if _coconut_match_check_16:  #783 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #783 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #783 (line in Coconut source)
                path = _coconut_match_set_name_path  #783 (line in Coconut source)

                return _coconut_tail_call_of(_together)(  #784 (line in Coconut source)
                    (_glob_name(opts, parts, name, _join(path, name)) for name in _names_in(path)))  #785 (line in Coconut source)



        if _coconut_match_check_16 is False:  #779 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_in:', _coconut_match_args, _coconut_match_kwargs)  #779 (line in Coconut source)




def _together(found: _coconut.typing.Iterable[_Found]) -> _Found:  #789 (line in Coconut source)
    _coconut_where_kept_0 = list(found)  #790 (line in Coconut source)
    _coconut_where_matched_0, _coconut_where_others_0 = map(_coconut.operator.itemgetter((0)), _coconut_where_kept_0), map(_coconut.operator.itemgetter((1)), _coconut_where_kept_0)  #791 (line in Coconut source)


    return (list(flatten(_coconut_where_matched_0)), list(flatten(_coconut_where_others_0)))  #789 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #789 (line in Coconut source)


if TYPE_CHECKING:  #794 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    def _glob_name(opts: GlobOptions, parts: _coconut.typing.Sequence[_Part], name: str, path: str) -> _Found:  #794 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1 and _coconut.bool():  #796 (line in Coconut source)
            _coconut_case_item_43 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #796 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_43, _Any)  #796 (line in Coconut source)
            _coconut_case_pattern_5 = _coconut_case_item_43.pattern  #796 (line in Coconut source)
            return (  #797 (line in Coconut source)
                ([path,], [])  #798 (line in Coconut source)
                if matchWith(opts.matchOptions, _coconut_case_pattern_5, name)  #799 (line in Coconut source)
                else _not_matched(opts, name, path))  #800 (line in Coconut source)
        _coconut_case_item_44 = parts  #802 (line in Coconut source)
        if _coconut.bool():  #802 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_44, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_44, (_coconut.str, _coconut.bytes))  #802 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_44) >= 1  #802 (line in Coconut source)
            _coconut_case_item_45 = _coconut_case_item_44[0]  # pyright: ignore[reportGeneralTypeIssues]  #802 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_45, _Dir)  #802 (line in Coconut source)
            _coconut_case_slashes_2 = _coconut_case_item_45.slashes  #803 (line in Coconut source)
            _coconut_case_pattern_6 = _coconut_case_item_45.pattern  #803 (line in Coconut source)
            _coconut_case_rest_21 = _coconut.list(_coconut_case_item_44)[1:]  #803 (line in Coconut source)
            return (_glob_in(opts, _coconut_case_rest_21, path + _sep * (_coconut_case_slashes_2 if _coconut_case_rest_21 else _coconut_case_slashes_2 - 1))  #803 (line in Coconut source)
                if _is_real_directory(path) and matchWith(opts.matchOptions, _coconut_case_pattern_6, name)  #804 (line in Coconut source)
                else _not_matched(opts, name, path))  #805 (line in Coconut source)
        _coconut_case_item_46 = parts  #807 (line in Coconut source)
        if _coconut.bool():  #807 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_46, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_46, (_coconut.str, _coconut.bytes))  #807 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_46) >= 1  #807 (line in Coconut source)
            _coconut_case_item_47 = _coconut_case_item_46[0]  # pyright: ignore[reportGeneralTypeIssues]  #807 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_47, _AnyDir)  #809 (line in Coconut source)
            _coconut_case_slashes_3 = _coconut_case_item_47.slashes  #809 (line in Coconut source)
            _coconut_case_pattern_7 = _coconut_case_item_47.pattern  #809 (line in Coconut source)
            _coconut_case_rest_22 = _coconut.list(_coconut_case_item_46)[1:]  #811 (line in Coconut source)
            if name not in (_curdir, _pardir):  #811 (line in Coconut source)
                matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(_coconut_case_rest_22))  #813 (line in Coconut source)
                starts = (  #814 (line in Coconut source)
                    not _coconut_case_pattern_7.unPattern and (  #815 (line in Coconut source)
                        opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #816 (line in Coconut source)
                    or matchWith(  #818 (line in Coconut source)
                        opts.matchOptions,  #819 (line in Coconut source)
                        Pattern((*_coconut_case_pattern_7.unPattern, AnyNonPathSeparator())),  #820 (line in Coconut source)
                        name))  #821 (line in Coconut source)
                return (  #824 (line in Coconut source)
                    _not_matched(opts, name, path) if not starts  #825 (line in Coconut source)
                    else _glob_under(  #826 (line in Coconut source)
                        opts, _coconut_case_slashes_3, _coconut_case_rest_22, matches, name, path  #827 (line in Coconut source)
                    ) if _is_real_directory(path)  #828 (line in Coconut source)
                    else ([takeDirectory(path) + _sep * _coconut_case_slashes_3 + name,], []) if matches(name)  #829 (line in Coconut source)
                    else _not_matched(opts, name, path))  #830 (line in Coconut source)
        return _not_matched(opts, name, path)  #832 (line in Coconut source)


else:  #794 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    @_coconut_match_params('2 opts, parts, name, path', {"opts": 'GlobOptions', "parts": '_coconut.typing.Sequence[_Part]', "name": 'str', "path": 'str', "return": '_Found'})  #795 (line in Coconut source)
    def _glob_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #794 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #794 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #794 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #794 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #794 (line in Coconut source)
        if not _coconut_match_check_17:  #796 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #796 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #796 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #796 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_args[1]  #796 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #796 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #796 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list) or _coconut.isinstance(_coconut_match_temp_178, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_178) == 1):  #796 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_temp_178[0]  #796 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_179  #796 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_180  #796 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_181, _Any):  #796 (line in Coconut source)
                        _coconut_match_temp_182 = _coconut_match_temp_181 if _coconut_type(_coconut_match_temp_181) is _Any and _coconut.len(_coconut_match_temp_181) == 1 else _coconut_match_data_fields(_coconut_match_temp_181, _Any, '_Any', 1)  #796 (line in Coconut source)
                        if _coconut_match_temp_182 is not None:  #796 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_182[0]  #796 (line in Coconut source)
                            if not _coconut_match_kwargs:  #796 (line in Coconut source)
                                _coconut_match_check_17 = True  #796 (line in Coconut source)
            if _coconut_match_check_17:  #796 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #796 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #796 (line in Coconut source)
                name = _coconut_match_set_name_name  #796 (line in Coconut source)
                path = _coconut_match_set_name_path  #796 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_178, _coconut.str_like_types)):  #796 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #796 (line in Coconut source)

                if matchWith(opts.matchOptions, pattern, name):  #799 (line in Coconut source)
                    return ([path,], [])  #799 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #800 (line in Coconut source)

        if not _coconut_match_check_17:  #802 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #802 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #802 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #802 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #802 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut.list(_coconut_match_args[1])  #802 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #802 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #802 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_183) >= 1:  #802 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_match_temp_183[0]  #802 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_184  #802 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_185  #802 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_186, _Dir):  #802 (line in Coconut source)
                            _coconut_match_temp_187 = _coconut_match_temp_186 if _coconut_type(_coconut_match_temp_186) is _Dir and _coconut.len(_coconut_match_temp_186) == 2 else _coconut_match_data_fields(_coconut_match_temp_186, _Dir, '_Dir', 2)  #802 (line in Coconut source)
                            _coconut_match_temp_188 = _coconut_match_temp_183[1:]  #802 (line in Coconut source)
                            if _coconut_match_temp_187 is not None:  #802 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_187[0]  #802 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_187[1]  #802 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_188  #802 (line in Coconut source)
                                if not _coconut_match_kwargs:  #802 (line in Coconut source)
                                    _coconut_match_check_17 = True  #802 (line in Coconut source)
            if _coconut_match_check_17:  #802 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #802 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #802 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #802 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #802 (line in Coconut source)
                name = _coconut_match_set_name_name  #802 (line in Coconut source)
                path = _coconut_match_set_name_path  #802 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #802 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #802 (line in Coconut source)

                if _is_real_directory(path) and matchWith(opts.matchOptions, pattern, name):  #804 (line in Coconut source)
                    return _coconut_tail_call_of(_glob_in)(opts, rest, path + _sep * (slashes if rest else slashes - 1))  #803 (line in Coconut source)
                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #805 (line in Coconut source)

        if not _coconut_match_check_17:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #807 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #807 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut.list(_coconut_match_args[1])  #807 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #807 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #807 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_189) >= 1:  #807 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_temp_189[0]  #807 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_190  #807 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_191  #807 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_192, _AnyDir):  #807 (line in Coconut source)
                            _coconut_match_temp_193 = _coconut_match_temp_192 if _coconut_type(_coconut_match_temp_192) is _AnyDir and _coconut.len(_coconut_match_temp_192) == 2 else _coconut_match_data_fields(_coconut_match_temp_192, _AnyDir, '_AnyDir', 2)  #807 (line in Coconut source)
                            _coconut_match_temp_194 = _coconut_match_temp_189[1:]  #807 (line in Coconut source)
                            if _coconut_match_temp_193 is not None:  #807 (line in Coconut source)
                                _coconut_match_set_name_slashes = _coconut_match_temp_193[0]  #807 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_193[1]  #807 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_194  #807 (line in Coconut source)
                                if not _coconut_match_kwargs:  #807 (line in Coconut source)
                                    _coconut_match_check_17 = True  #807 (line in Coconut source)
            if _coconut_match_check_17:  #807 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #807 (line in Coconut source)
                slashes = _coconut_match_set_name_slashes  #807 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #807 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #807 (line in Coconut source)
                name = _coconut_match_set_name_name  #807 (line in Coconut source)
                path = _coconut_match_set_name_path  #807 (line in Coconut source)
                if name not in (_curdir, _pardir):  #811 (line in Coconut source)
                    if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #807 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _glob_name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #807 (line in Coconut source)

                    matches = _coconut_partial(matchWith, opts.matchOptions, _unseparate(rest))  #813 (line in Coconut source)
                    starts = (  #814 (line in Coconut source)
                        not pattern.unPattern and (  #815 (line in Coconut source)
                            opts.matchOptions.matchDotsImplicitly or not name.startswith("."))  #816 (line in Coconut source)
                        or matchWith(  #818 (line in Coconut source)
                            opts.matchOptions,  #819 (line in Coconut source)
                            Pattern((*pattern.unPattern, AnyNonPathSeparator())),  #820 (line in Coconut source)
                            name))  #821 (line in Coconut source)
                    if not starts:  #825 (line in Coconut source)
                        return _coconut_tail_call_of(_not_matched)(opts, name, path)  #825 (line in Coconut source)
                    if _is_real_directory(path):  #828 (line in Coconut source)
                        return _coconut_tail_call_of(_glob_under)(  #826 (line in Coconut source)
                                opts, slashes, rest, matches, name, path)  #827 (line in Coconut source)
                    if matches(name):  #829 (line in Coconut source)
                        return ([takeDirectory(path) + _sep * slashes + name,], [])  #829 (line in Coconut source)
                    return _coconut_tail_call_of(_not_matched)(opts, name, path)  #829 (line in Coconut source)
                else:  #811 (line in Coconut source)
                    _coconut_match_check_17 = False  #807 (line in Coconut source)

        if not _coconut_match_check_17:  #832 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #832 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #832 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #832 (line in Coconut source)
                _coconut_match_temp_195 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #832 (line in Coconut source)
                _coconut_match_temp_196 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #832 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_195  #832 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_196  #832 (line in Coconut source)
                if not _coconut_match_kwargs:  #832 (line in Coconut source)
                    _coconut_match_check_17 = True  #832 (line in Coconut source)
            if _coconut_match_check_17:  #832 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #832 (line in Coconut source)
                name = _coconut_match_set_name_name  #832 (line in Coconut source)
                path = _coconut_match_set_name_path  #832 (line in Coconut source)

                return _coconut_tail_call_of(_not_matched)(opts, name, path)  #832 (line in Coconut source)



        if _coconut_match_check_17 is False:  #794 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _glob_name:', _coconut_match_args, _coconut_match_kwargs)  #794 (line in Coconut source)




def _glob_under(  #835 (line in Coconut source)
    opts: GlobOptions,  #836 (line in Coconut source)
    slashes: int,  #837 (line in Coconut source)
    rest: _coconut.typing.Sequence[_Part],  #838 (line in Coconut source)
    matches: _coconut.typing.Callable[[str], bool],  #839 (line in Coconut source)
    name: str,  #840 (line in Coconut source)
    path: str  #841 (line in Coconut source)
    ) -> _Found:  #842 (line in Coconut source)
    """What a **/ finds in a directory."""  #843 (line in Coconut source)
    contents = _contents(path)  #844 (line in Coconut source)
    if not rest:  #845 (line in Coconut source)
        return ([path + _sep * slashes,], contents[1:])  #846 (line in Coconut source)
    before = len(path) - len(name)  #847 (line in Coconut source)

    def suffix_at(found: str) -> _coconut.typing.Optional[int]:  #849 (line in Coconut source)
        """Where what's after the **/ begins."""  #850 (line in Coconut source)
        return next((  #851 (line in Coconut source)
            at  #852 (line in Coconut source)
            for at in _name_starts(opts.matchOptions.matchDotsImplicitly, found, before)  #853 (line in Coconut source)
            if matches(found[at:]))  #854 (line in Coconut source)
            , None)  #855 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffix_at, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #849 (line in Coconut source)


    places = [(found, suffix_at(found)) for found in contents]  #857 (line in Coconut source)
    return ([  #858 (line in Coconut source)
            found[:at] + _sep * (slashes - 1) + found[at:]  #860 (line in Coconut source)
            for found, at in places  #861 (line in Coconut source)
            if at is not None],  #862 (line in Coconut source)
        [found for found, at in places if at is None])  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glob_under)  #835 (line in Coconut source)


def _not_matched(opts: GlobOptions, name: str, path: str) -> _Found:  #868 (line in Coconut source)
    return ([], [] if not opts.includeUnmatched or name in (_curdir, _pardir)  #870 (line in Coconut source)
        else _contents(path) if _is_real_directory(path)  #871 (line in Coconut source)
        else [path,])  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_matched)  #868 (line in Coconut source)


__all__ = [  #876 (line in Coconut source)
    "Token",  #877 (line in Coconut source)
    "Pattern",  #878 (line in Coconut source)
    "CompOptions",  #879 (line in Coconut source)
    "compDefault",  #880 (line in Coconut source)
    "compPosix",  #881 (line in Coconut source)
    "tryCompileWith",  #882 (line in Coconut source)
    "compileWith",  #883 (line in Coconut source)
    "compile",  #884 (line in Coconut source)
    "decompile",  #885 (line in Coconut source)
    "isLiteral",  #886 (line in Coconut source)
    "simplify",  #887 (line in Coconut source)
    "MatchOptions",  #888 (line in Coconut source)
    "matchPosix",  #889 (line in Coconut source)
    "matchDefault",  #890 (line in Coconut source)
    "match",  #891 (line in Coconut source)
    "matchWith",  #892 (line in Coconut source)
    "GlobOptions",  #893 (line in Coconut source)
    "globDefault",  #894 (line in Coconut source)
    "glob",  #895 (line in Coconut source)
    "globDir1",  #896 (line in Coconut source)
    "globDir",  #897 (line in Coconut source)
    "globDirWith",  #898 (line in Coconut source)
    "commonDirectory",  #899 (line in Coconut source)
    "CharOrRange",  #900 (line in Coconut source)
    "Literal",  #901 (line in Coconut source)
    "PathSeparator",  #902 (line in Coconut source)
    "NonPathSeparator",  #903 (line in Coconut source)
    "CharRange",  #904 (line in Coconut source)
    "OpenRange",  #905 (line in Coconut source)
    "AnyNonPathSeparator",  #906 (line in Coconut source)
    "AnyDirectory",  #907 (line in Coconut source)
    "Unmatchable"]  #908 (line in Coconut source)
