#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x303cf9de

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_apecs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Apecs, most of which are apecs' own properties."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import do  #7 (line in Coconut source)
from prelude import Either  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Apecs")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Apecs import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Experimental.Children")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Apecs.Experimental.Children import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Experimental.Components")  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude.Apecs.Experimental.Components import *  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Experimental.Reactive")  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Apecs.Experimental.Reactive import *  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Experimental.Stores")  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.Apecs.Experimental.Stores import *  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Experimental.Util")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Apecs.Experimental.Util import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Apecs.Stores import destroyReadOnly  #14 (line in Coconut source)
from prelude.Apecs.Stores import setReadOnly  #14 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Apecs.Tags")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Apecs.Tags import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Enum  #16 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #18 (line in Coconut source)
from prelude.Control.Monad.State import modify as modify_state  #18 (line in Coconut source)
from prelude.Control.Monad.State import get as get_state  #18 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Linear import V2  #25 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #26 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #26 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #26 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)


@component(Map)  #30 (line in Coconut source)
class MapInt(_coconut.NamedTuple("MapInt", [("n", 'int')])):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('n',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        n: int  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #31 (line in Coconut source)

@component(_coconut_partial(Cache, 2, Map))  #33 (line in Coconut source)
class CacheInt(_coconut.NamedTuple("CacheInt", [("n", 'int')])):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('n',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        n: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #34 (line in Coconut source)

@component(_coconut_partial(Cache, 3, _coconut_partial(Cache, 2, Map)))  #36 (line in Coconut source)
class CacheCache(_coconut.NamedTuple("CacheCache", [("n", 'int')])):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('n',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        n: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #37 (line in Coconut source)

@component(Map)  #39 (line in Coconut source)
class T1(_coconut.NamedTuple("T1", [("n", 'int')])):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('n',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        n: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #40 (line in Coconut source)

@component(Map)  #42 (line in Coconut source)
class T2(_coconut.NamedTuple("T2", [("n", 'int')])):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('n',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        n: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #43 (line in Coconut source)

@component(Map)  #45 (line in Coconut source)
class T3(_coconut.NamedTuple("T3", [("n", 'int')])):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('n',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        n: int  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #46 (line in Coconut source)

@component(Unique)  #48 (line in Coconut source)
class Player(_coconut.NamedTuple("Player", [("name", 'str')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('name',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        name: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #49 (line in Coconut source)


@component(Global)  #52 (line in Coconut source)
class Time(_coconut.NamedTuple("Time", [("t", 'int')])):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('t',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        t: int  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (t,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __mempty__() -> Time:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Time)(0)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('t',))  #55 (line in Coconut source)

@component(_coconut_partial(ReadOnly, Map))  #58 (line in Coconut source)
class Fixed(_coconut.NamedTuple("Fixed", [("n", 'int')])):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('n',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        n: int  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #59 (line in Coconut source)


@component(_coconut_partial(Reactive, EnumMap, Map))  #62 (line in Coconut source)
@deriving(Enum)  #63 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Light'))  #64 (line in Coconut source)
class _coconut_union_Light(_coconut.union_base):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Off], _coconut.typing.Type[On]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Light]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('Off', 'On')  #64 (line in Coconut source)
class Off(_coconut_union_Light, _coconut.collections.namedtuple("Off", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class On(_coconut_union_Light, _coconut.collections.namedtuple("On", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)



if TYPE_CHECKING:  #64 (line in Coconut source)
    Light: _coconut.typing.TypeAlias = Off | On  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_Light.__union_variants__ = (Off, On)  #64 (line in Coconut source)
    _coconut_union_Light.__union__ = _coconut_union_Light  #64 (line in Coconut source)
    Light = _coconut_union_Light  #64 (line in Coconut source)

@component(_coconut_partial(Reactive, (ComponentCounter, OrdMap, IxMap, Printer), Map))  #69 (line in Coconut source)
class Counted(_coconut.NamedTuple("Counted", [("n", 'int')])):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('n',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        n: int  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #70 (line in Coconut source)

@component(_coconut_partial(Pushdown, Map))  #72 (line in Coconut source)
class Mode(_coconut.NamedTuple("Mode", [("n", 'int')])):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('n',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        n: int  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #73 (line in Coconut source)


initWorld = makeWorld("World", [  #76 (line in Coconut source)
    T1, T2, T3, MapInt, CacheInt, CacheCache, Player, Time, Fixed, Light, Counted, Mode,  #77 (line in Coconut source)
    Child[T2]])  #78 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def in_world(system: System[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #82 (line in Coconut source)
    """What a system gives in a new world."""  #83 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runWith(unIO(initWorld), system))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_world)  #82 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def holds(prop: T.Any) -> bool:  #87 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckResult(prop)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #87 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    Ints = _coconut.TypeAliasType("Ints", '_coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    Ints = _coconut_type_alias('Ints', '_coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #90 (line in Coconut source)



#: how to make a component from an int, and the type to ask for it with
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and (  #94 (line in Coconut source)
    _coconut.typing.Tuple[T1, T2, T3])  #98 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1,  #94 (line in Coconut source)
    Child[T2]])  #102 (line in Coconut source)
KINDS: T.Dict[str, (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[int], T.Any]])] = {  #94 (line in Coconut source)
    "map": (MapInt, MapInt),  #95 (line in Coconut source)
    "cache": (CacheInt, CacheInt),  #96 (line in Coconut source)
    "two caches": (CacheCache, CacheCache),  #97 (line in Coconut source)
    "tuple": (_coconut.Annotated['(_coconut.tuple[T1, T2, T3])', _coconut_type_expr_0], lambda n: (T1(n), T2(n + 1), T3(n + 2))),  #98 (line in Coconut source)
    "reactive": (Light, lambda n: [Off(), On()][n % 2]),  #99 (line in Coconut source)
    "counted": (Counted, Counted),  #100 (line in Coconut source)
    "stack": (Mode, Mode),  #101 (line in Coconut source)
    "child": (_coconut.Annotated['(_coconut.tuple[T1, Child[T2]])', _coconut_type_expr_1], lambda n: (T1(n), Child(global_, T2(n))))}  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


@pytest.mark.parametrize("kind", KINDS)  #106 (line in Coconut source)
@_coconut_lazy_annotated  #107 (line in Coconut source)
def test_what_is_set_is_there(kind: str, capsys: T.Any) -> None:  #107 (line in Coconut source)
    """genericSetSet, which also tells the results of reading once in between."""  #108 (line in Coconut source)
    tp, make = KINDS[kind]  #109 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def prop(steps: T.List[(_coconut.typing.Tuple[int, int, bool])], ety: int, one: int, two: int) -> bool:  #111 (line in Coconut source)
        @do  #112 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "Unit": lambda: not TYPE_CHECKING and Unit})  #113 (line in Coconut source)
        async def noise() -> System[Unit]:  #113 (line in Coconut source)
            """Set and destroy things of other entities."""  #114 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_lambda_0 = (  #117 (line in Coconut source)
                    lambda _coconut_lambda_arg_0: ([((  #116 (line in Coconut source)
                        destroy(tp, Entity(e)) if gone else set(Entity(e), make(n)))) for  #117 (line in Coconut source)
                    [e, n, gone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #116 (line in Coconut source)
            else:  #115 (line in Coconut source)
                @_coconut_tco  #115 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #115 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut.unmatched  #115 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut.unmatched  #115 (line in Coconut source)
                        _coconut_match_set_name_gone = _coconut.unmatched  #115 (line in Coconut source)
                        e = _coconut.unmatched  #115 (line in Coconut source)
                        n = _coconut.unmatched  #115 (line in Coconut source)
                        gone = _coconut.unmatched  #115 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #115 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n, gone))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #115 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n, gone))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_0[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[1]  #115 (line in Coconut source)
                    _coconut_match_set_name_gone = _coconut_match_temp_0[2]  #115 (line in Coconut source)
                    if _coconut_match_kwargs:  #115 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n, gone))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                    e = _coconut_match_set_name_e  #115 (line in Coconut source)
                    n = _coconut_match_set_name_n  #115 (line in Coconut source)
                    gone = _coconut_match_set_name_gone  #115 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, n, gone))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
                    if gone:  #117 (line in Coconut source)
                        return _coconut_tail_call_of(destroy)(tp, Entity(e))  #117 (line in Coconut source)
                    return _coconut_tail_call_of(set)(Entity(e), make(n))  #117 (line in Coconut source)

            await mapM_(  #115 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((  #116 (line in Coconut source)
                    destroy(tp, Entity(e)) if gone else set(Entity(e), make(n)))) for  #117 (line in Coconut source)
                [e, n, gone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #116 (line in Coconut source)
                [step for step in steps if step[0] != ety])  #119 (line in Coconut source)
            return pure(())  #121 (line in Coconut source)


        @do  #123 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "bool": lambda: not TYPE_CHECKING and bool})  #124 (line in Coconut source)
        async def go() -> System[bool]:  #124 (line in Coconut source)
            await set(Entity(ety), make(one))  #125 (line in Coconut source)
            await noise()  #126 (line in Coconut source)
            first = await get(tp, Entity(ety))  #127 (line in Coconut source)
            await set(Entity(ety), make(two))  #128 (line in Coconut source)
            await noise()  #129 (line in Coconut source)
            second = await get(tp, Entity(ety))  #130 (line in Coconut source)
            await destroy(tp, Entity(ety))  #131 (line in Coconut source)
            await destroy(tp, Entity(ety))  #132 (line in Coconut source)
            left = await exists(tp, Entity(ety))  #133 (line in Coconut source)
            return pure((first, second, left) == (make(one), make(two), False))  #134 (line in Coconut source)


        return _coconut_tail_call_of(in_world)(go())  #136 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "bool": lambda: bool})  #111 (line in Coconut source)


    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #138 (line in Coconut source)
        _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[int, int, bool])], int, int, int])  #139 (line in Coconut source)
    assert holds(forAll(  #138 (line in Coconut source)
        arbitrary(_coconut.Annotated['(_coconut.tuple[T.List[(_coconut.tuple[int, int, bool])], int, int, int])', _coconut_type_expr_2]), lambda xs: prop(*xs)))  #139 (line in Coconut source)
    capsys.readouterr()  #141 (line in Coconut source)



@pytest.mark.parametrize("tp", [MapInt, CacheInt, CacheCache], ids=((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__")))  #144 (line in Coconut source)
@_coconut_lazy_annotated  #145 (line in Coconut source)
def test_members_are_there_once(tp: T.Any) -> None:  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def prop(new: _coconut.typing.Sequence[int], gone: _coconut.typing.Sequence[int], old: Ints) -> bool:  #146 (line in Coconut source)
        @do  #147 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "bool": lambda: not TYPE_CHECKING and bool})  #148 (line in Coconut source)
        async def go() -> System[bool]:  #148 (line in Coconut source)
            await mapM_(lambda n: newEntity(tp(n)), new)  #149 (line in Coconut source)
            await mapM_(lambda e: set(Entity(e), Not(tp)), gone)  #150 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(set(Entity(e), tp(n))) for [e, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                @_coconut_tco  #151 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #151 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
                    if TYPE_CHECKING:  #151 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut.unmatched  #151 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut.unmatched  #151 (line in Coconut source)
                        e = _coconut.unmatched  #151 (line in Coconut source)
                        n = _coconut.unmatched  #151 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #151 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #151 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_1[0]  #151 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[1]  #151 (line in Coconut source)
                    if _coconut_match_kwargs:  #151 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, n))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
                    e = _coconut_match_set_name_e  #151 (line in Coconut source)
                    n = _coconut_match_set_name_n  #151 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #151 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
                    return _coconut_tail_call_of(set)(Entity(e), tp(n))  #151 (line in Coconut source)

            await mapM_((((lambda _coconut_lambda_arg_0: ([(set(Entity(e), tp(n))) for [e, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), old)  #151 (line in Coconut source)
            found = await collect(T.cast(T.Any, T.Tuple[tp, Entity]), Just)  #152 (line in Coconut source)
            expected = {  #153 (line in Coconut source)
                **{e: tp(n) for e, n in enumerate(new) if e not in gone},  #154 (line in Coconut source)
                **{e: tp(n) for e, n in old}}  #155 (line in Coconut source)
            return pure(  #157 (line in Coconut source)
                sorted(((e.unEntity, x) for x, e in found)) == sorted(expected.items()))  #158 (line in Coconut source)


        return _coconut_tail_call_of(in_world)(go())  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Ints": lambda: Ints, "bool": lambda: bool})  #146 (line in Coconut source)


    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int], Ints])  #163 (line in Coconut source)
    assert holds(forAll(arbitrary(_coconut.Annotated['(_coconut.tuple[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int], Ints])', _coconut_type_expr_3]), lambda xs: prop(*xs)))  #163 (line in Coconut source)



@_coconut_tco  #166 (line in Coconut source)
def some() -> System[Unit]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(newEntity, [  #166 (line in Coconut source)
        T1(10),  #167 (line in Coconut source)
        (T1(20), T2(21)),  #168 (line in Coconut source)
        (T2(31), T3(32)),  #169 (line in Coconut source)
        (T1(40), T2(41), T3(42))])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #166 (line in Coconut source)


def test_queries() -> None:  #174 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def found(tp: T.Any) -> T.Any:  #175 (line in Coconut source)
        return _coconut_tail_call_of(in_world)(some().__bind__(lambda _: collect(tp, Just)))  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"T": lambda: T})  #175 (line in Coconut source)


    assert found(T1) == [T1(10), T1(20), T1(40)]  #176 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, T2])  #177 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T1, T2])', _coconut_type_expr_4]) == [(T1(20), T2(21)), (T1(40), T2(41))]  #177 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, Not[T2]])  #178 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T1, Not[T2]])', _coconut_type_expr_5]) == [(T1(10), Not(T2)),]  #178 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, Not[(_coconut.typing.Tuple[T2, T3])], Entity])  #179 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T1, Not[(_coconut.tuple[T2, T3])], Entity])', _coconut_type_expr_6]) == [  #179 (line in Coconut source)
        (T1(10), Not(T.Tuple[T2, T3]), Entity(0)),  #180 (line in Coconut source)
        (T1(20), Not(T.Tuple[T2, T3]), Entity(1))]  #181 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T2, Maybe[T3]])  #183 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T2, Maybe[T3]])', _coconut_type_expr_7]) == [  #183 (line in Coconut source)
        (T2(21), nothing), (T2(31), Just(T3(32))), (T2(41), Just(T3(42)))]  #184 (line in Coconut source)
    assert found(Either[T1, T3]) == [  #186 (line in Coconut source)
        Left(T1(10)), Left(T1(20)), Right(T3(32)), Right(T3(42))]  #187 (line in Coconut source)
    assert found(Filter[T3]) == [Filter(T3),] * 2  #189 (line in Coconut source)
    assert found(Identity[T3]) == [Identity(T3(32)), Identity(T3(42))]  #190 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T3, Time])  #191 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T3, Time])', _coconut_type_expr_8]) == [(T3(32), Time(0)), (T3(42), Time(0))]  #191 (line in Coconut source)
    assert found(Head[T2]) == [Head(T2(21)),]  #192 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, (_coconut.typing.Tuple[T2, Entity])])  #193 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T1, (_coconut.tuple[T2, Entity])])', _coconut_type_expr_9]) == [  #193 (line in Coconut source)
        (T1(20), (T2(21), Entity(1))), (T1(40), (T2(41), Entity(3)))]  #194 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, Unit])  #196 (line in Coconut source)
    assert found(_coconut.Annotated['(_coconut.tuple[T1, Unit])', _coconut_type_expr_10]) == [(T1(10), ()), (T1(20), ()), (T1(40), ())]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries)  #174 (line in Coconut source)


def test_what_cannot_be_asked_for() -> None:  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def error_of(system: T.Any) -> str:  #200 (line in Coconut source)
        return _coconut_tail_call_of(str)(raised(lambda: in_world(system)))  #200 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_of, None, lambda: {"T": lambda: T, "str": lambda: str})  #200 (line in Coconut source)


    assert "can't go through the entities of a NotStore" in error_of(  #201 (line in Coconut source)
        collect(Not[T1], Just))  #202 (line in Coconut source)
    assert "World has no int" in error_of(get(int, Entity(0)))  #204 (line in Coconut source)
    assert "World has no store for 3" in error_of(newEntity(3))  #205 (line in Coconut source)
    assert "write Not(Component)" in error_of(newEntity(nothing))  #206 (line in Coconut source)
    assert "non-existent Map component T1 for entity 7" in error_of(get(T1, Entity(7)))  #207 (line in Coconut source)
    assert "non-existent Unique component Player" in error_of(get(Player, Entity(7)))  #208 (line in Coconut source)
    assert "can't write to the Map of Fixed, which is read-only" in error_of(  #209 (line in Coconut source)
        newEntity(Fixed(1)))  #210 (line in Coconut source)
    assert "has no history" in error_of(get(Stack[T1], Entity(0)))  #212 (line in Coconut source)
    assert "Stack([])" in error_of(newEntity(Stack([])))  #213 (line in Coconut source)
    assert "can't put a Cache" in str(raised(lambda: Cache(3, Unique, T1)))  #214 (line in Coconut source)
    assert "int isn't a component" in str(raised(lambda: unIO(makeWorld("W", [int,])))) or (  #215 (line in Coconut source)
        "@component(Map)" in str(raised(lambda: unIO(makeWorld("W", [int,])))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_cannot_be_asked_for)  #199 (line in Coconut source)


def test_cmap() -> None:  #220 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def after(system: T.Any, tp: T.Any) -> T.Any:  #221 (line in Coconut source)
        return _coconut_tail_call_of(in_world)(some().__bind__(lambda _: system).__bind__(lambda _: collect(tp, Just)))  #222 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"T": lambda: T})  #221 (line in Coconut source)


    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, T2])  #224 (line in Coconut source)
    both: T.Any = _coconut.Annotated['(_coconut.tuple[T1, T2])', _coconut_type_expr_11]  #224 (line in Coconut source)
    assert after(cmap(both, lambda xs: T1(xs[1].n)), T1) == [T1(10), T1(21), T1(41)]  #225 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T2, Not[T1]])  #226 (line in Coconut source)
    assert _coconut_iter_getitem(after(cmap(both, lambda xs: (T2(0), Not(T1))), _coconut.Annotated['(_coconut.tuple[T2, Not[T1]])', _coconut_type_expr_12]), 0) == (T2(0), Not(T1))  #226 (line in Coconut source)
    assert after(cmap(T1, lambda x: Just(x) if x.n > 10 else nothing, Maybe[T1]), T1) == [  #230 (line in Coconut source)
        T1(20), T1(40)]  #231 (line in Coconut source)
    assert after(cmap(T1, lambda x: Left(x) if x.n > 10 else Right(T2(1)), Either[T1, T2]), T2) == [  #233 (line in Coconut source)
        T2(1), T2(21), T2(31), T2(41)]  #234 (line in Coconut source)
    assert after(cmap(T1, lambda _: ()), T1) == [T1(10), T1(20), T1(40)]  #236 (line in Coconut source)
    assert after(cmap(T1, lambda x: Identity(Just(T3(x.n)))), T3) == [  #237 (line in Coconut source)
        T3(10),  #238 (line in Coconut source)
        T3(20),  #239 (line in Coconut source)
        T3(32),  #240 (line in Coconut source)
        T3(40)]  #241 (line in Coconut source)
    assert after(cmapIf(T2, lambda x: x.n > 21, T1, lambda x: T1(-x.n)), T1) == [  #243 (line in Coconut source)
        T1(10),  #244 (line in Coconut source)
        T1(20),  #245 (line in Coconut source)
        T1(-40)]  #246 (line in Coconut source)
    assert after(cmapM(T1, lambda x: pure(T1(x.n + 1))), T1) == [T1(11), T1(21), T1(41)]  #248 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, Entity])  #249 (line in Coconut source)
    assert after(cmap(T1, lambda x: Redirect(Entity(9), x)), _coconut.Annotated['(_coconut.tuple[T1, Entity])', _coconut_type_expr_13])[-1] == (  #249 (line in Coconut source)
        T1(40), Entity(9))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cmap)  #220 (line in Coconut source)


def test_actions_in_between() -> None:  #254 (line in Coconut source)
    @do  #255 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #256 (line in Coconut source)
    async def go() -> System[T.Any]:  #256 (line in Coconut source)
        await some()  #257 (line in Coconut source)
        log = await liftIO(newIORef([]))  #258 (line in Coconut source)
        _coconut_type_expr_14 = lambda: not TYPE_CHECKING and (  #259 (line in Coconut source)
            _coconut.typing.Tuple[T1, Entity])  #260 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(liftIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(x.n, e.unEntity),]}, 2, ()))))) for [x, e] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #261 (line in Coconut source)
        else:  #259 (line in Coconut source)
            @_coconut_tco  #259 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #259 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #259 (line in Coconut source)
                    x = _coconut.unmatched  #261 (line in Coconut source)
                    e = _coconut.unmatched  #261 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #259 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, e))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #259 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #259 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, e))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #259 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_2[1]  #259 (line in Coconut source)
                if _coconut_match_kwargs:  #259 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, e))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
                x = _coconut_match_set_name_x  #259 (line in Coconut source)
                e = _coconut_match_set_name_e  #259 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #259 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
                return _coconut_tail_call_of(liftIO)(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(x.n, e.unEntity),]}, 2, ()))))  #261 (line in Coconut source)

        await cmapM_(_coconut.Annotated['(_coconut.tuple[T1, Entity])', _coconut_type_expr_14],  #259 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(liftIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(x.n, e.unEntity),]}, 2, ()))))) for [x, e] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #261 (line in Coconut source)
        await cmapM_(T1, lambda x: modify(Time, global_, lambda t: Time(t.t + x.n)))  #263 (line in Coconut source)
        total = await cfoldM(T1, lambda acc, x: pure(acc + x.n), 0)  #264 (line in Coconut source)
        await cfoldM_(T1, lambda acc, x: pure(acc + x.n), 0)  #265 (line in Coconut source)
        same = await cfold(T1, lambda acc, x: acc + x.n, 0)  #266 (line in Coconut source)
        # (nobody has one)
        await cmapM_(Player, lambda _: liftIO(modifyIORef(log, lambda _: [])))  #268 (line in Coconut source)
        await cmapM(Player, lambda x: pure(x))  #269 (line in Coconut source)
        seen = await liftIO(readIORef(log))  #270 (line in Coconut source)
        time = await get(Time)  #271 (line in Coconut source)
        return pure((seen, total, same, time))  #272 (line in Coconut source)


    assert in_world(go()) == ([(10, 0), (20, 1), (40, 3)], 70, 70, Time(70))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_actions_in_between)  #254 (line in Coconut source)


def test_modify() -> None:  #277 (line in Coconut source)
    @do  #278 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #279 (line in Coconut source)
    async def go() -> System[T.Any]:  #279 (line in Coconut source)
        ety = await newEntity(T1(1))  #280 (line in Coconut source)
        await modify(T1, ety, lambda x: T1(x.n + 1))  #281 (line in Coconut source)
        await modify(T1, ety, lambda x: T2(x.n))  #282 (line in Coconut source)
        await modify(T3, ety, lambda x: T1(100))  #283 (line in Coconut source)
        await modify(T1, ety, lambda _: nothing, Maybe[T1])  #284 (line in Coconut source)
        gone = await get(Maybe[T1], ety)  #285 (line in Coconut source)
        there = await get(T2, ety)  #286 (line in Coconut source)
        await set(ety, nothing, Maybe[T2])  #287 (line in Coconut source)
        return exists(T2, ety).__fmap__(lambda left: (gone, there, left))  #288 (line in Coconut source)


    assert in_world(go()) == (nothing, T2(2), False)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_modify)  #277 (line in Coconut source)


def test_unique_and_global() -> None:  #293 (line in Coconut source)
    @do  #294 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #295 (line in Coconut source)
    async def go() -> System[T.Any]:  #295 (line in Coconut source)
        one = await newEntity((Player("Ada"), Time(3)))  #296 (line in Coconut source)
        two = await newEntity(T1(1))  #297 (line in Coconut source)
        await set(two, Player("Alan"))  #298 (line in Coconut source)
        await destroy(Player, one)  #299 (line in Coconut source)
        first = await exists(Player, one)  #300 (line in Coconut source)
        _coconut_type_expr_15 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[Player, Entity])  #301 (line in Coconut source)
        who = await collect(_coconut.Annotated['(_coconut.tuple[Player, Entity])', _coconut_type_expr_15], Just)  #301 (line in Coconut source)
        await destroy(Player, two)  #302 (line in Coconut source)
        left = await collect(Player, Just)  #303 (line in Coconut source)
        time = await get(Time, two)  #304 (line in Coconut source)
        return pure((first, who, left, time))  #305 (line in Coconut source)


    assert in_world(go()) == (False, [(Player("Alan"), Entity(1)),], [], Time(3))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unique_and_global)  #293 (line in Coconut source)


def test_read_only() -> None:  #310 (line in Coconut source)
    @do  #311 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #312 (line in Coconut source)
    async def go() -> System[T.Any]:  #312 (line in Coconut source)
        await setReadOnly(Entity(4), Fixed(4))  #313 (line in Coconut source)
        await setReadOnly(Entity(5), Fixed(5))  #314 (line in Coconut source)
        await destroyReadOnly(Fixed, Entity(4))  #315 (line in Coconut source)
        return collect(Fixed, Just)  #316 (line in Coconut source)


    assert in_world(go()) == [Fixed(5),]  #318 (line in Coconut source)
    assert (isinstance)(raised(lambda: in_world(setReadOnly(Entity(1), T1(1)))), TypeError)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_only)  #310 (line in Coconut source)


def test_tags() -> None:  #322 (line in Coconut source)
    @do  #323 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #324 (line in Coconut source)
    async def go() -> System[T.Any]:  #324 (line in Coconut source)
        await some()  #325 (line in Coconut source)
        await set(Entity(3), Player("Ada"))  #326 (line in Coconut source)
        tags = await entityTags(Entity(3))  #327 (line in Coconut source)
        counts = await countComponents  #328 (line in Coconut source)
        everyone = await allEntities  #329 (line in Coconut source)
        combinations = await countCombinations(everyone)  #330 (line in Coconut source)
        await destroyAll(Entity(3))  #331 (line in Coconut source)
        left = await entityTags(Entity(3))  #332 (line in Coconut source)
        return pure((tags, counts, everyone, combinations, left))  #333 (line in Coconut source)


    tags, counts, everyone, combinations, left = in_world(go())  #335 (line in Coconut source)
    assert tags == [T1, T2, T3, Player]  #336 (line in Coconut source)
    assert (counts[T1], counts[T2], counts[T3], counts[MapInt]) == (3, 3, 2, 0)  #337 (line in Coconut source)
    assert Time not in counts and EntityCounter not in counts  #338 (line in Coconut source)
    assert everyone == [Entity(n) for n in range(4)]  #339 (line in Coconut source)
    assert combinations == {  #340 (line in Coconut source)
        frozenset({T1}): 1,  #341 (line in Coconut source)
        frozenset({T1, T2}): 1,  #342 (line in Coconut source)
        frozenset({T2, T3}): 1,  #343 (line in Coconut source)
        frozenset({T1, T2, T3, Player}): 1}  #344 (line in Coconut source)
    assert left == []  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tags)  #322 (line in Coconut source)


def test_reactive(capsys: T.Any) -> None:  #349 (line in Coconut source)
    @do  #350 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #351 (line in Coconut source)
    async def go() -> System[T.Any]:  #351 (line in Coconut source)
        await mapM_(newEntity, [On(), Off(), On()])  #352 (line in Coconut source)
        await set(Entity(0), Off())  #353 (line in Coconut source)
        await destroy(Light, Entity(1))  #354 (line in Coconut source)
        on = await withReactive(Light, _coconut_partial(enumLookup, On()))  #355 (line in Coconut source)
        off = await withReactive(Light, _coconut_partial(enumLookup, Off()))  #356 (line in Coconut source)
        await mapM_(newEntity, [Counted(7), Counted(8), Counted(7)])  #357 (line in Coconut source)
        await set(Entity(3), Counted(9))  #358 (line in Coconut source)
        await destroy(Counted, Entity(4))  #359 (line in Coconut source)
        await destroy(Counted, Entity(4))  #360 (line in Coconut source)
        sevens = await withReactive(Counted, lambda reacts: ordLookup(Counted(7), reacts[1]))  #361 (line in Coconut source)
        eights = await withReactive(Counted, lambda reacts: ixLookup(Counted(8), reacts[2]))  #362 (line in Coconut source)
        counted = await withReactive(Counted, lambda reacts: readComponentCount(reacts[0]))  #363 (line in Coconut source)
        return pure((on, off, sevens, eights, counted))  #364 (line in Coconut source)


    assert in_world(go()) == (  #366 (line in Coconut source)
        [Entity(2),], [Entity(0),], [Entity(5),], [], ComponentCount(2, 3))  #367 (line in Coconut source)
    assert capsys.readouterr().out.splitlines() == [  #369 (line in Coconut source)
        "Entity 3: created component Counted 7",  #370 (line in Coconut source)
        "Entity 4: created component Counted 8",  #371 (line in Coconut source)
        "Entity 5: created component Counted 7",  #372 (line in Coconut source)
        "Entity 3: update component Counted 7 to Counted 9",  #373 (line in Coconut source)
        "Entity 4: destroyed component Counted 8"]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reactive)  #349 (line in Coconut source)


def test_pushdown() -> None:  #378 (line in Coconut source)
    @do  #379 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #380 (line in Coconut source)
    async def go() -> System[T.Any]:  #380 (line in Coconut source)
        ety = await newEntity(Mode(1))  #381 (line in Coconut source)
        await set(ety, Mode(2))  #382 (line in Coconut source)
        await set(ety, Mode(3))  #383 (line in Coconut source)
        stack = await get(Stack[Mode], ety)  #384 (line in Coconut source)
        await destroy(Mode, ety)  #385 (line in Coconut source)
        now = await get(Mode, ety)  #386 (line in Coconut source)
        await cmap(Stack[Mode], lambda s: Stack([*s.getStack, Mode(0)]))  #387 (line in Coconut source)
        more = await collect(Stack[Mode], Just)  #388 (line in Coconut source)
        await destroy(Stack[Mode], ety)  #389 (line in Coconut source)
        left = await exists(Mode, ety)  #390 (line in Coconut source)
        return pure((stack, now, more, left))  #391 (line in Coconut source)


    assert in_world(go()) == (  #393 (line in Coconut source)
        Stack([Mode(3), Mode(2), Mode(1)]),  #394 (line in Coconut source)
        Mode(2),  #395 (line in Coconut source)
        [Stack([Mode(2), Mode(1), Mode(0)]),], False)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pushdown)  #378 (line in Coconut source)


def test_children() -> None:  #401 (line in Coconut source)
    @do  #402 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "T": lambda: not TYPE_CHECKING and T})  #403 (line in Coconut source)
    async def go() -> System[T.Any]:  #403 (line in Coconut source)
        parent = await newEntity(T1(1))  #404 (line in Coconut source)
        kids = await mapM(lambda n: newEntity(Child(parent, T2(n))), [0, 1])  #405 (line in Coconut source)
        family = await get(ChildList[T2], parent)  #406 (line in Coconut source)
        first = await get(Child[T2], kids[0])  #407 (line in Coconut source)
        # (the first one gets another parent)
        await modify(ChildValue[T2], kids[0], lambda v: Child(global_, v.component))  #409 (line in Coconut source)
        moved = await get(Child[T2], kids[0])  #410 (line in Coconut source)
        smaller = await get(Maybe[ChildList[T2]], parent)  #411 (line in Coconut source)
        _coconut_type_expr_16 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ChildValue[T2], Entity])  #412 (line in Coconut source)
        values = await collect(_coconut.Annotated['(_coconut.tuple[ChildValue[T2], Entity])', _coconut_type_expr_16], Just)  #412 (line in Coconut source)
        _coconut_type_expr_17 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ChildList[T2], Entity])  #413 (line in Coconut source)
        parents = await collect(_coconut.Annotated['(_coconut.tuple[ChildList[T2], Entity])', _coconut_type_expr_17], _coconut_base_compose(_coconut.operator.itemgetter((1)), (Just, 0, False)))  #413 (line in Coconut source)
        await destroy(ChildList[T2], global_)  #414 (line in Coconut source)
        none = await get(Maybe[ChildList[T2]], global_)  #415 (line in Coconut source)
        left = await collect(Child[T2], Just)  #416 (line in Coconut source)
        return pure((family, first, moved, smaller, values, parents, none, left))  #417 (line in Coconut source)


    family, first, moved, smaller, values, parents, none, left = in_world(go())  #419 (line in Coconut source)
    assert toList(family.children) == [Entity(1), Entity(2)]  #420 (line in Coconut source)
    assert first == Child(Entity(0), T2(0))  #421 (line in Coconut source)
    assert moved == Child(global_, T2(0))  #422 (line in Coconut source)
    assert toList(smaller.x.children) == [Entity(2),]  #423 (line in Coconut source)
    assert values == [(ChildValue(T2(0)), Entity(1)), (ChildValue(T2(1)), Entity(2))]  #424 (line in Coconut source)
    assert parents == [global_, Entity(0)]  #425 (line in Coconut source)
    assert none == nothing, TYPE_CHECKING or _coconut_assert_msg('none == nothing', 'none', none, 'nothing', nothing)  #426 (line in Coconut source)
    assert left == [Child(Entity(0), T2(1)),]  #427 (line in Coconut source)
    assert "for child component of type T2" in str(  #428 (line in Coconut source)
        raised(lambda: in_world(get(ChildList[T2], Entity(8)))))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_children)  #401 (line in Coconut source)


def test_other_monads() -> None:  #433 (line in Coconut source)
    """A system's inner monad can be a transformer over IO."""  #434 (line in Coconut source)

    @do  #436 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SystemT": lambda: not TYPE_CHECKING and SystemT, "T": lambda: not TYPE_CHECKING and T})  #437 (line in Coconut source)
    async def go() -> SystemT[T.Any, T.Any]:  #437 (line in Coconut source)
        await newEntity(T1(5))  #438 (line in Coconut source)
        x = await get(T1, Entity(0))  #439 (line in Coconut source)
        await lift(modify_state((_coconut_complex_partial(_coconut.operator.add, {1: x.n}, 2, ()))))  #440 (line in Coconut source)
        return lift(get_state)  #441 (line in Coconut source)


    assert unIO(evalStateT(runSystem(go(), unIO(initWorld)), 1)) == 6  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #433 (line in Coconut source)


def test_many_entities() -> None:  #446 (line in Coconut source)
    @do  #447 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"System": lambda: not TYPE_CHECKING and System, "int": lambda: not TYPE_CHECKING and int})  #448 (line in Coconut source)
    async def go() -> System[int]:  #448 (line in Coconut source)
        await mapM_(lambda n: newEntity_((T1(n), T2(1))), range(5000))  #449 (line in Coconut source)
        _coconut_type_expr_18 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T1, T2])  #450 (line in Coconut source)
        if TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(pure(T1(a.n + b.n))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #450 (line in Coconut source)
        else:  #450 (line in Coconut source)
            @_coconut_tco  #450 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #450 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)
                if TYPE_CHECKING:  #450 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #450 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #450 (line in Coconut source)
                    a = _coconut.unmatched  #450 (line in Coconut source)
                    b = _coconut.unmatched  #450 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #450 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #450 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #450 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #450 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_3[0]  #450 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[1]  #450 (line in Coconut source)
                if _coconut_match_kwargs:  #450 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
                a = _coconut_match_set_name_a  #450 (line in Coconut source)
                b = _coconut_match_set_name_b  #450 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #450 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)
                return _coconut_tail_call_of(pure)(T1(a.n + b.n))  #450 (line in Coconut source)

        await cmapM(_coconut.Annotated['(_coconut.tuple[T1, T2])', _coconut_type_expr_18], (((lambda _coconut_lambda_arg_0: ([(pure(T1(a.n + b.n))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #450 (line in Coconut source)
        return cfold(T1, lambda acc, x: acc + x.n, 0)  #451 (line in Coconut source)


    assert in_world(go()) == 5000 * 5001 // 2  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_entities)  #446 (line in Coconut source)


def test_worlds_are_their_own() -> None:  #456 (line in Coconut source)
    one, two = unIO(initWorld), unIO(initWorld)  #457 (line in Coconut source)
    unIO(runSystem(newEntity(T1(1)), one))  #458 (line in Coconut source)
    assert len(unIO(runSystem(collect(T1, Just), two))) == 0  #459 (line in Coconut source)
    assert unIO(runSystem(nextEntity, one)) == Entity(1)  #460 (line in Coconut source)
    assert repr(one) == "<World>"  #461 (line in Coconut source)
    assert unIO(runSystem(runGC, one)) == ()  #462 (line in Coconut source)
    def _coconut_lambda_4(world: World):  #463 (line in Coconut source)
        return world.name  #463 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"World": lambda: World})  #463 (line in Coconut source)



    assert unIO(runSystem(asks(_coconut_lambda_4), one)) == "World"  #463 (line in Coconut source)
    assert unIO(runSystem(ask, one)) is one  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_worlds_are_their_own)  #456 (line in Coconut source)


def test_spatial_hashing() -> None:  #467 (line in Coconut source)
    assert quantize(V2(10, 10), V2(25.0, -5.0)) == V2(2, -1)  #468 (line in Coconut source)
    assert inbounds(V2(4, 3), V2(4, 0)) and not inbounds(V2(4, 3), V2(0, -1))  #469 (line in Coconut source)
    assert flatten(V2(4, 3), V2(2, 1)) == Just(6)  #470 (line in Coconut source)
    assert flatten(V2(4, 3), V2(5, 1)) == nothing  #471 (line in Coconut source)
    assert flatten_(V2(4, 3), V2(2, 1)) == 6  #472 (line in Coconut source)
    assert region(V2(0, 1), V2(1, 2)) == [V2(0, 1), V2(0, 2), V2(1, 1), V2(1, 2)]  #473 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spatial_hashing)  #467 (line in Coconut source)
