#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49679487

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Prefs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.Prefs: how a user likes to edit lines, which is
read from the file ~/.haskeline, or haskeline/haskeline in the XDG
configuration directory:

    editMode: Vi
    completionType: MenuCompletion
    maxHistorySize: Just 500
    bind: ctrl-o up return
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.Control.Exception import handle  #18 (line in Coconut source)
from prelude.System.Directory import XdgConfig  #19 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #19 (line in Coconut source)
from prelude.System.Directory import getHomeDirectory  #19 (line in Coconut source)
from prelude.System.Directory import getXdgDirectory  #19 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Key  #20 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import parseKey  #20 (line in Coconut source)
from prelude.Text.Read import readMaybe  #21 (line in Coconut source)
from prelude.util import deriving  #22 (line in Coconut source)


class _coconut_union_CompletionType(_coconut.union_base):  #25 (line in Coconut source)
    """
    data CompletionType = ListCompletion | MenuCompletion deriving (Read, Show)
    -- does tab list the completions, or go through them?
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListCompletion], _coconut.typing.Type[MenuCompletion]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompletionType]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('ListCompletion', 'MenuCompletion')  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CompletionType'))(_coconut_union_CompletionType)  #25 (line in Coconut source)
class ListCompletion(_coconut_union_CompletionType, _coconut.collections.namedtuple("ListCompletion", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class MenuCompletion(_coconut_union_CompletionType, _coconut.collections.namedtuple("MenuCompletion", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #25 (line in Coconut source)
    CompletionType = ListCompletion | MenuCompletion  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_CompletionType.__union_variants__ = (ListCompletion, MenuCompletion)  #25 (line in Coconut source)
    _coconut_union_CompletionType.__union__ = _coconut_union_CompletionType  #25 (line in Coconut source)
    CompletionType = _coconut_union_CompletionType  #25 (line in Coconut source)

deriving("Read")(CompletionType)  #34 (line in Coconut source)


class _coconut_union_BellStyle(_coconut.union_base):  #37 (line in Coconut source)
    """
    data BellStyle = NoBell | VisualBell | AudibleBell deriving (Show, Read)
    """  #40 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoBell], _coconut.typing.Type[VisualBell], _coconut.typing.Type[AudibleBell]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BellStyle]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('NoBell', 'VisualBell', 'AudibleBell')  #37 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BellStyle'))(_coconut_union_BellStyle)  #37 (line in Coconut source)
class NoBell(_coconut_union_BellStyle, _coconut.collections.namedtuple("NoBell", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class VisualBell(_coconut_union_BellStyle, _coconut.collections.namedtuple("VisualBell", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class AudibleBell(_coconut_union_BellStyle, _coconut.collections.namedtuple("AudibleBell", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)



if TYPE_CHECKING:  #37 (line in Coconut source)
    BellStyle = NoBell | VisualBell | AudibleBell  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_BellStyle.__union_variants__ = (NoBell, VisualBell, AudibleBell)  #37 (line in Coconut source)
    _coconut_union_BellStyle.__union__ = _coconut_union_BellStyle  #37 (line in Coconut source)
    BellStyle = _coconut_union_BellStyle  #37 (line in Coconut source)

deriving("Read")(BellStyle)  #46 (line in Coconut source)


class _coconut_union_EditMode(_coconut.union_base):  #49 (line in Coconut source)
    """
    data EditMode = Vi | Emacs deriving (Show, Read)
    """  #52 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Vi], _coconut.typing.Type[Emacs]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EditMode]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('Vi', 'Emacs')  #49 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EditMode'))(_coconut_union_EditMode)  #49 (line in Coconut source)
class Vi(_coconut_union_EditMode, _coconut.collections.namedtuple("Vi", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Emacs(_coconut_union_EditMode, _coconut.collections.namedtuple("Emacs", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    EditMode = Vi | Emacs  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_EditMode.__union_variants__ = (Vi, Emacs)  #49 (line in Coconut source)
    _coconut_union_EditMode.__union__ = _coconut_union_EditMode  #49 (line in Coconut source)
    EditMode = _coconut_union_EditMode  #49 (line in Coconut source)

deriving("Read")(EditMode)  #57 (line in Coconut source)


class _coconut_union_HistoryDuplicates(_coconut.union_base):  #60 (line in Coconut source)
    """
    data HistoryDuplicates = AlwaysAdd | IgnoreConsecutive | IgnoreAll deriving (Show, Read)
    """  #63 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlwaysAdd], _coconut.typing.Type[IgnoreConsecutive], _coconut.typing.Type[IgnoreAll]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HistoryDuplicates]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('AlwaysAdd', 'IgnoreConsecutive', 'IgnoreAll')  #60 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HistoryDuplicates'))(_coconut_union_HistoryDuplicates)  #60 (line in Coconut source)
class AlwaysAdd(_coconut_union_HistoryDuplicates, _coconut.collections.namedtuple("AlwaysAdd", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class IgnoreConsecutive(_coconut_union_HistoryDuplicates, _coconut.collections.namedtuple("IgnoreConsecutive", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class IgnoreAll(_coconut_union_HistoryDuplicates, _coconut.collections.namedtuple("IgnoreAll", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)



if TYPE_CHECKING:  #60 (line in Coconut source)
    HistoryDuplicates = AlwaysAdd | IgnoreConsecutive | IgnoreAll  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_HistoryDuplicates.__union_variants__ = (AlwaysAdd, IgnoreConsecutive, IgnoreAll)  #60 (line in Coconut source)
    _coconut_union_HistoryDuplicates.__union__ = _coconut_union_HistoryDuplicates  #60 (line in Coconut source)
    HistoryDuplicates = _coconut_union_HistoryDuplicates  #60 (line in Coconut source)

deriving("Read")(HistoryDuplicates)  #69 (line in Coconut source)


class Prefs(_coconut.typing.NamedTuple("Prefs", [("bellStyle", 'BellStyle'), ("editMode", 'EditMode'), ("maxHistorySize", 'Maybe[int]'), ("historyDuplicates", 'HistoryDuplicates'), ("completionType", 'CompletionType'), ("completionPaging", 'bool'), ("completionPromptLimit", 'Maybe[int]'), ("listCompletionsImmediately", 'bool'), ("customBindings", 'T.Mapping[Key, T.Tuple[Key, ...]]'), ("customKeySequences", 'T.Tuple[(_coconut.typing.Tuple[Maybe[str], str, Key]), ...]'), ("keyseqTimeoutMs", 'int')])):  #72 (line in Coconut source)
    """
    data Prefs = Prefs { ... } deriving Show
    -- - completionPaging: show the completions a screen at a time?
    --  - completionPromptLimit: ask before showing more than this many
    --  - listCompletionsImmediately: or only if tab is pressed twice?
    --  - customBindings: the keys that a key stands for
    --  - customKeySequences: what a terminal (or, for Nothing, any one)
    --     sends for a key
    --  - keyseqTimeoutMs: how long to wait for the rest of an escape
    --     sequence, after which "\\x1b" is the escape key
    """  #95 (line in Coconut source)


#: defaultPrefs :: Prefs
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('bellStyle', 'editMode', 'maxHistorySize', 'historyDuplicates', 'completionType', 'completionPaging', 'completionPromptLimit', 'listCompletionsImmediately', 'customBindings', 'customKeySequences', 'keyseqTimeoutMs')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        bellStyle: BellStyle  #72 (line in Coconut source)
        editMode: EditMode  #72 (line in Coconut source)
        maxHistorySize: Maybe[int]  #72 (line in Coconut source)
        historyDuplicates: HistoryDuplicates  #72 (line in Coconut source)
        completionType: CompletionType  #72 (line in Coconut source)
        completionPaging: bool  #72 (line in Coconut source)
        completionPromptLimit: Maybe[int]  #72 (line in Coconut source)
        listCompletionsImmediately: bool  #72 (line in Coconut source)
        customBindings: T.Mapping[Key, T.Tuple[Key, ...]]  #72 (line in Coconut source)
        customKeySequences: T.Tuple[(_coconut.typing.Tuple[Maybe[str], str, Key]), ...]  #72 (line in Coconut source)
        keyseqTimeoutMs: int  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bellStyle, editMode, maxHistorySize, historyDuplicates, completionType, completionPaging, completionPromptLimit, listCompletionsImmediately, customBindings, customKeySequences, keyseqTimeoutMs,) = _coconut.data_field_getters(11)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    def __new__(cls,  #72 (line in Coconut source)
        bellStyle: BellStyle=AudibleBell(),  #73 (line in Coconut source)
        editMode: EditMode=Emacs(),  #74 (line in Coconut source)
        maxHistorySize: Maybe[int]=Just(100),  #75 (line in Coconut source)
        historyDuplicates: HistoryDuplicates=AlwaysAdd(),  #76 (line in Coconut source)
        completionType: CompletionType=ListCompletion(),  #77 (line in Coconut source)
        completionPaging: bool=True,  #78 (line in Coconut source)
        completionPromptLimit: Maybe[int]=Just(100),  #79 (line in Coconut source)
        listCompletionsImmediately: bool=True,  #80 (line in Coconut source)
        customBindings: T.Mapping[Key, T.Tuple[Key, ...]]=frozendict(),  #81 (line in Coconut source)
        customKeySequences: T.Tuple[(_coconut.typing.Tuple[Maybe[str], str, Key]), ...]=(),  #82 (line in Coconut source)
        keyseqTimeoutMs: int=50):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (bellStyle, editMode, maxHistorySize, historyDuplicates, completionType, completionPaging, completionPromptLimit, listCompletionsImmediately, customBindings, customKeySequences, keyseqTimeoutMs))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #72 (line in Coconut source)
        _field_defaults = {"bellStyle": __new__.__defaults__[0], "editMode": __new__.__defaults__[1], "maxHistorySize": __new__.__defaults__[2], "historyDuplicates": __new__.__defaults__[3], "completionType": __new__.__defaults__[4], "completionPaging": __new__.__defaults__[5], "completionPromptLimit": __new__.__defaults__[6], "listCompletionsImmediately": __new__.__defaults__[7], "customBindings": __new__.__defaults__[8], "customKeySequences": __new__.__defaults__[9], "keyseqTimeoutMs": __new__.__defaults__[10]}  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bellStyle', 'editMode', 'maxHistorySize', 'historyDuplicates', 'completionType', 'completionPaging', 'completionPromptLimit', 'listCompletionsImmediately', 'customBindings', 'customKeySequences', 'keyseqTimeoutMs'))  #72 (line in Coconut source)

defaultPrefs = Prefs()  #99 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    _MaybeInt = _coconut.TypeAliasType("_MaybeInt", 'Maybe[int]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _MaybeInt = _coconut_type_alias('_MaybeInt', 'Maybe[int]', _coconut.globals())  #101 (line in Coconut source)


_field_types = {  #103 (line in Coconut source)
    "bellstyle": ("bellStyle", BellStyle),  #104 (line in Coconut source)
    "editmode": ("editMode", EditMode),  #105 (line in Coconut source)
    "maxhistorysize": ("maxHistorySize", _MaybeInt),  #106 (line in Coconut source)
    "completiontype": ("completionType", CompletionType),  #107 (line in Coconut source)
    "completionpaging": ("completionPaging", bool),  #108 (line in Coconut source)
    "completionpromptlimit": ("completionPromptLimit", _MaybeInt),  #109 (line in Coconut source)
    "listcompletionsimmediately": ("listCompletionsImmediately", bool),  #110 (line in Coconut source)
    "historyduplicates": ("historyDuplicates", HistoryDuplicates),  #111 (line in Coconut source)
    "keyseqtimeoutms": ("keyseqTimeoutMs", int)}  #112 (line in Coconut source)


def _all_keys(names: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[Key]:  #116 (line in Coconut source)
    return [parsed.x for parsed in map(parseKey, names) if (isinstance)(parsed, Just)]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_keys)  #116 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _key_sequence(term: Maybe[str], shown: str, name: str, prefs: Prefs) -> Prefs:  #120 (line in Coconut source)
    _coconut_case_match_to_0 = (readMaybe(shown, str), parseKey(name))  #121 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_match_set_name_sequence = _coconut_sentinel  #122 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #122 (line in Coconut source)
        sequence = _coconut_sentinel  #122 (line in Coconut source)
        key = _coconut_sentinel  #122 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #122 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #122 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #122 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #122 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #122 (line in Coconut source)
                _coconut_match_set_name_sequence = _coconut_match_temp_2[0]  #122 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_3[0]  #122 (line in Coconut source)
                _coconut_case_match_check_0 = True  #122 (line in Coconut source)
    if _coconut_case_match_check_0:  #122 (line in Coconut source)
        sequence = _coconut_match_set_name_sequence  #122 (line in Coconut source)
        key = _coconut_match_set_name_key  #122 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #122 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(sequence), Just(key)) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
        return _coconut_tail_call_of(prefs._replace)(customKeySequences=((term, sequence, key), *prefs.customKeySequences))  #123 (line in Coconut source)
    return prefs  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_sequence)  #120 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _set_field(name: str, value: str, prefs: Prefs) -> Prefs:  #127 (line in Coconut source)

        if name in _field_types:  #129 (line in Coconut source)
            field, tp = _field_types[name]  #130 (line in Coconut source)
            return maybe(prefs, lambda x: prefs._replace(**{field: x}), readMaybe(value, tp))  #131 (line in Coconut source)
        if name == "bind":  #132 (line in Coconut source)
            names = value.split()  #133 (line in Coconut source)
            keys = _all_keys(names)  #134 (line in Coconut source)
            return prefs if len(keys) < len(names) or len(keys) < 2 else prefs._replace(  #135 (line in Coconut source)
                customBindings=frozendict({**prefs.customBindings, keys[0]: tuple(keys[1:])}))  #136 (line in Coconut source)
        if name == "keyseq":  #138 (line in Coconut source)
            _coconut_case_match_to_1 = value.split()  #139 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #140 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #140 (line in Coconut source)
                shown = _coconut_sentinel  #140 (line in Coconut source)
                key = _coconut_sentinel  #140 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #140 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_case_match_to_1[0]  #140 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_case_match_to_1[1]  #140 (line in Coconut source)
                _coconut_case_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_1:  #140 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #140 (line in Coconut source)
                key = _coconut_match_set_name_key  #140 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #140 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [shown, key] = _key_sequence(Nothing(), shown, key, prefs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
                return _key_sequence(Nothing(), shown, key, prefs)  #140 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #141 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_sentinel  #141 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_sentinel  #141 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #141 (line in Coconut source)
                    term = _coconut_sentinel  #141 (line in Coconut source)
                    shown = _coconut_sentinel  #141 (line in Coconut source)
                    key = _coconut_sentinel  #141 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #141 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_case_match_to_1[0]  #141 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_case_match_to_1[1]  #141 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_case_match_to_1[2]  #141 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_1:  #141 (line in Coconut source)
                    term = _coconut_match_set_name_term  #141 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #141 (line in Coconut source)
                    key = _coconut_match_set_name_key  #141 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #141 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [term, shown, key] = _key_sequence(Just(term), shown, key, prefs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #141 (line in Coconut source)
                    return _key_sequence(Just(term), shown, key, prefs)  #141 (line in Coconut source)
            return prefs  #142 (line in Coconut source)
        return prefs  #143 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 name, value, prefs', {"name": 'str', "value": 'str', "prefs": 'Prefs', "return": 'Prefs'})  #128 (line in Coconut source)
    def _set_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prefs" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #129 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #129 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prefs")  #129 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4  #129 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_5  #129 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_temp_6  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                name = _coconut_match_set_name_name  #129 (line in Coconut source)
                value = _coconut_match_set_name_value  #129 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #129 (line in Coconut source)
                if name in _field_types:  #129 (line in Coconut source)

                    field, tp = _field_types[name]  #130 (line in Coconut source)
                    return _coconut_tail_call_of(maybe)(prefs, lambda x: prefs._replace(**{field: x}), readMaybe(value, tp))  #131 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prefs" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                if _coconut_match_args[0] == "bind":  #132 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #132 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prefs")  #132 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_7  #132 (line in Coconut source)
                    _coconut_match_set_name_prefs = _coconut_match_temp_8  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                value = _coconut_match_set_name_value  #132 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #132 (line in Coconut source)

                names = value.split()  #133 (line in Coconut source)
                keys = _all_keys(names)  #134 (line in Coconut source)
                if len(keys) < len(names) or len(keys) < 2:  #135 (line in Coconut source)
                    return prefs  #135 (line in Coconut source)
                return _coconut_tail_call_of(prefs._replace)(  #135 (line in Coconut source)
                    customBindings=frozendict({**prefs.customBindings, keys[0]: tuple(keys[1:])}))  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prefs" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                if _coconut_match_args[0] == "keyseq":  #138 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #138 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prefs")  #138 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_9  #138 (line in Coconut source)
                    _coconut_match_set_name_prefs = _coconut_match_temp_10  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                value = _coconut_match_set_name_value  #138 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #138 (line in Coconut source)

                _coconut_case_match_to_1 = value.split()  #139 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #140 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_sentinel  #140 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #140 (line in Coconut source)
                    shown = _coconut_sentinel  #140 (line in Coconut source)
                    key = _coconut_sentinel  #140 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #140 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_case_match_to_1[0]  #140 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_case_match_to_1[1]  #140 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #140 (line in Coconut source)
                if _coconut_case_match_check_1:  #140 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #140 (line in Coconut source)
                    key = _coconut_match_set_name_key  #140 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #140 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [shown, key] = _key_sequence(Nothing(), shown, key, prefs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
                    return _coconut_tail_call_of(_key_sequence)(Nothing(), shown, key, prefs)  #140 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #141 (line in Coconut source)
                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #141 (line in Coconut source)
                        _coconut_match_set_name_term = _coconut_sentinel  #141 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_sentinel  #141 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_sentinel  #141 (line in Coconut source)
                        term = _coconut_sentinel  #141 (line in Coconut source)
                        shown = _coconut_sentinel  #141 (line in Coconut source)
                        key = _coconut_sentinel  #141 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #141 (line in Coconut source)
                        _coconut_match_set_name_term = _coconut_case_match_to_1[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_case_match_to_1[1]  #141 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_case_match_to_1[2]  #141 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #141 (line in Coconut source)
                    if _coconut_case_match_check_1:  #141 (line in Coconut source)
                        term = _coconut_match_set_name_term  #141 (line in Coconut source)
                        shown = _coconut_match_set_name_shown  #141 (line in Coconut source)
                        key = _coconut_match_set_name_key  #141 (line in Coconut source)
                    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #141 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [term, shown, key] = _key_sequence(Just(term), shown, key, prefs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #141 (line in Coconut source)
                        return _coconut_tail_call_of(_key_sequence)(Just(term), shown, key, prefs)  #141 (line in Coconut source)
                return prefs  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("prefs" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prefs")  #143 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_temp_11  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #143 (line in Coconut source)

                return prefs  #143 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_field:', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




def _parse_prefs(contents: str) -> Prefs:  #146 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_lambda_0 = (lambda prefs, _coconut_lambda_arg_1: ([(_set_field(name.strip().lower(), value, prefs)) for [name, _coconut_wildcard, value] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
    else:  #147 (line in Coconut source)
        @_coconut_tco  #147 (line in Coconut source)
        @_coconut_match_params('2 prefs, _coconut_match_arg_1')  #147 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
            _coconut_match_check_1 = False  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #147 (line in Coconut source)
                prefs = _coconut_sentinel  #147 (line in Coconut source)
                name = _coconut_sentinel  #147 (line in Coconut source)
                value = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #147 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 3):  #147 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_12[0]  #147 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_12[2]  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #147 (line in Coconut source)
                name = _coconut_match_set_name_name  #147 (line in Coconut source)
                value = _coconut_match_set_name_value  #147 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (prefs, (name, _, value)) => _set_field(name.strip().lower(), value, prefs)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
            if _coconut_match_check_1 is False:  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (prefs, (name, _, value)) => _set_field(name.strip().lower(), value, prefs)),', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            return _coconut_tail_call_of(_set_field)(name.strip().lower(), value, prefs)  #148 (line in Coconut source)

    return reduce(  #147 (line in Coconut source)
        (((lambda prefs, _coconut_lambda_arg_1: ([(_set_field(name.strip().lower(), value, prefs)) for [name, _coconut_wildcard, value] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #148 (line in Coconut source)
        map(((lambda _coconut_obj: _coconut_obj.partition(":")) if TYPE_CHECKING else _coconut.operator.methodcaller("partition", ":")), contents.splitlines()),  #149 (line in Coconut source)
        defaultPrefs)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_prefs)  #146 (line in Coconut source)


def _read(path: str) -> str:  #154 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #155 (line in Coconut source)
        return file.read()  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #154 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def readPrefs(path: str) -> IO[Prefs]:  #159 (line in Coconut source)
    """
    readPrefs :: FilePath -> IO Prefs
    -- lines that don't make sense are ignored, and so is a file that
    --  can't be read
    """  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _coconut_lambda_1(_: OSError):  #165 (line in Coconut source)
        return _coconut_tail_call_of(pure)(defaultPrefs)  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"OSError": lambda: OSError})  #165 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_1), IO(lambda: _parse_prefs(_read(path))))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPrefs)  #159 (line in Coconut source)


@do  #168 (line in Coconut source)
async def _read_user_prefs() -> IO[Prefs]:  #169 (line in Coconut source)
    xdg = await getXdgDirectory(XdgConfig(), "haskeline/haskeline")  #170 (line in Coconut source)
    exists = await doesFileExist(xdg)  #171 (line in Coconut source)
    home = await getHomeDirectory  #172 (line in Coconut source)
    return readPrefs(xdg if exists else f"{home}/.haskeline")  #173 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_user_prefs)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _coconut_lambda_2(_: OSError):  #176 (line in Coconut source)
    return _coconut_tail_call_of(pure)(defaultPrefs)  #176 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #176 (line in Coconut source)



readUserPrefs = handle((_coconut_lambda_2), _read_user_prefs())  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def lookupKeyBinding(key: Key, prefs: Prefs) -> T.Tuple[Key, ...]:  #179 (line in Coconut source)
    """
    lookupKeyBinding :: Key -> Prefs -> [Key]
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(prefs.customBindings.get)(key, (key,))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupKeyBinding)  #179 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "CompletionType",  #187 (line in Coconut source)
    "BellStyle",  #188 (line in Coconut source)
    "EditMode",  #189 (line in Coconut source)
    "HistoryDuplicates",  #190 (line in Coconut source)
    "Prefs",  #191 (line in Coconut source)
    "defaultPrefs",  #192 (line in Coconut source)
    "readPrefs",  #193 (line in Coconut source)
    "readUserPrefs",  #194 (line in Coconut source)
    "lookupKeyBinding",  #195 (line in Coconut source)
    "ListCompletion",  #196 (line in Coconut source)
    "MenuCompletion",  #197 (line in Coconut source)
    "NoBell",  #198 (line in Coconut source)
    "VisualBell",  #199 (line in Coconut source)
    "AudibleBell",  #200 (line in Coconut source)
    "Vi",  #201 (line in Coconut source)
    "Emacs",  #202 (line in Coconut source)
    "AlwaysAdd",  #203 (line in Coconut source)
    "IgnoreConsecutive",  #204 (line in Coconut source)
    "IgnoreAll"]  #205 (line in Coconut source)
