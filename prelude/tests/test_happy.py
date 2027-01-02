#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89f88f55

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_happy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Happy, many of which are the tests and examples of Haskell's
happy.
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



import pytest  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Control.Monad.State import State  #11 (line in Coconut source)
from prelude.Control.Monad.State import get  #11 (line in Coconut source)
from prelude.Control.Monad.State import put  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #11 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #12 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #12 (line in Coconut source)
from prelude.Text.Alex import alexError  #13 (line in Coconut source)
from prelude.Text.Alex import alexMonadScan  #13 (line in Coconut source)
from prelude.Text.Alex import alexScanTokens  #13 (line in Coconut source)
from prelude.Text.Alex import lexer  #13 (line in Coconut source)
from prelude.Text.Alex import runAlex  #13 (line in Coconut source)
from prelude.Text.Alex import token  #13 (line in Coconut source)
from prelude.Text.Happy import happy  #21 (line in Coconut source)
from prelude.Text.Happy import left  #21 (line in Coconut source)
from prelude.Text.Happy import monadic  #21 (line in Coconut source)
from prelude.Text.Happy import monadicAgain  #21 (line in Coconut source)
from prelude.Text.Happy import monadicToken  #21 (line in Coconut source)
from prelude.Text.Happy import nonassoc  #21 (line in Coconut source)
from prelude.Text.Happy import right  #21 (line in Coconut source)
from prelude.Text.Happy.GLR import Node  #24 (line in Coconut source)
from prelude.Text.Happy.GLR import ParseEOF  #24 (line in Coconut source)
from prelude.Text.Happy.GLR import ParseError  #24 (line in Coconut source)
from prelude.Text.Happy.GLR import ParseOK  #24 (line in Coconut source)
from prelude.Text.Happy.GLR import glr  #24 (line in Coconut source)
from prelude.Text.Happy.Tables import unused  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)


class Let(_coconut.collections.namedtuple("Let", ('name', 'value', 'body'))):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'value', 'body')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value, body,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class Greater(_coconut.collections.namedtuple("Greater", ('a', 'b'))):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('a', 'b')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Less(_coconut.collections.namedtuple("Less", ('a', 'b'))):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('a', 'b')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Plus(_coconut.collections.namedtuple("Plus", ('a', 'b'))):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('a', 'b')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Minus(_coconut.collections.namedtuple("Minus", ('a', 'b'))):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('a', 'b')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Times(_coconut.collections.namedtuple("Times", ('a', 'b'))):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('a', 'b')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Div(_coconut.collections.namedtuple("Div", ('a', 'b'))):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('a', 'b')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class Uminus(_coconut.collections.namedtuple("Uminus", ('a',))):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('a',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class Brack(_coconut.collections.namedtuple("Brack", ('a',))):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('a',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class Int(_coconut.collections.namedtuple("Int", ('n',))):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('n',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class Var(_coconut.collections.namedtuple("Var", ('name',))):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('name',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)


class TInt(_coconut.collections.namedtuple("TInt", ('n',))):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('n',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class TVar(_coconut.collections.namedtuple("TVar", ('name',))):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('name',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)



_lex = lexer("", [  #45 (line in Coconut source)
    (r"$white+", None),  #46 (line in Coconut source)
    (r"let | in | [\=\>\<\+\-\*\/\(\)\^\,\;]", ident),  #47 (line in Coconut source)
    (r"[0-9]+", _coconut_base_compose(int, (TInt, 0, False))),  #48 (line in Coconut source)
    (r"[a-z]+", TVar)])  #49 (line in Coconut source)

_TOKENS = {"int": TInt, "var": TVar}  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _tokens(s):  #55 (line in Coconut source)
    return _coconut_tail_call_of(alexScanTokens)(_lex, s)  #55 (line in Coconut source)



_exp = [  #58 (line in Coconut source)
    ("'let' var '=' Exp 'in' Exp", Let),  #59 (line in Coconut source)
    ("Exp '>' Exp", Greater),  #60 (line in Coconut source)
    ("Exp '<' Exp", Less),  #61 (line in Coconut source)
    ("Exp '+' Exp", Plus),  #62 (line in Coconut source)
    ("Exp '-' Exp", Minus),  #63 (line in Coconut source)
    ("Exp '*' Exp", Times),  #64 (line in Coconut source)
    ("Exp '/' Exp", Div),  #65 (line in Coconut source)
    ("'-' Exp %prec UMINUS", Uminus),  #66 (line in Coconut source)
    ("'(' Exp ')'", Brack),  #67 (line in Coconut source)
    ("int", Int),  #68 (line in Coconut source)
    ("var", Var)]  #69 (line in Coconut source)

_levels = [  #72 (line in Coconut source)
    nonassoc("in"),  #73 (line in Coconut source)
    nonassoc(">", "<"),  #74 (line in Coconut source)
    left("+", "-"),  #75 (line in Coconut source)
    left("*", "/"),  #76 (line in Coconut source)
    left("UMINUS")]  #77 (line in Coconut source)

_calc = happy(_TOKENS, {"Exp": _exp}, precedence=_levels)  #80 (line in Coconut source)


@pytest.mark.parametrize("text, tree", [(  #83 (line in Coconut source)
        "let x = 1 in let y = 2 in x * y + x / y",  #85 (line in Coconut source)
        Let("x", Int(1), Let("y", Int(2), Plus(  #86 (line in Coconut source)
            Times(Var("x"), Var("y")), Div(Var("x"), Var("y")))))),  #87 (line in Coconut source)
    ("- 1 * - 2 + 3", Plus(Times(Uminus(Int(1)), Uminus(Int(2))), Int(3))), (  #90 (line in Coconut source)
        "- - - 1 + 2 * 3 - 4",  #92 (line in Coconut source)
        Minus(Plus(Uminus(Uminus(Uminus(Int(1)))), Times(Int(2), Int(3))), Int(4))),  #93 (line in Coconut source)
    ("(1 - 2) - 3 - 4", Minus(Minus(Brack(Minus(Int(1), Int(2))), Int(3)), Int(4)))])  #95 (line in Coconut source)
def test_precedence(text, tree):  #97 (line in Coconut source)
    assert _calc(_tokens(text)) == tree  #98 (line in Coconut source)



def test_without_precedence():  #101 (line in Coconut source)
    parse = happy(_TOKENS, {  #102 (line in Coconut source)
        "Exp": [("'let' var '=' Exp 'in' Exp", Let), ("Exp1", ident)],  #103 (line in Coconut source)
        "Exp1": [("Exp1 '+' Term", Plus), ("Exp1 '-' Term", Minus), ("Term", ident)],  #104 (line in Coconut source)
        "Term": [  #105 (line in Coconut source)
            ("Term '*' Factor", Times),  #106 (line in Coconut source)
            ("Term '/' Factor", Div),  #107 (line in Coconut source)
            ("Factor", ident)],  #108 (line in Coconut source)
        "Factor": [("int", Int), ("var", Var), ("'(' Exp ')'", Brack)]})  #110 (line in Coconut source)
    assert parse(_tokens("let x = 1 in (2 + x) * 3 - 4")) == Let("x", Int(1), Minus(  #112 (line in Coconut source)
        Times(Brack(Plus(Int(2), Var("x"))), Int(3)), Int(4)))  #113 (line in Coconut source)



def test_right_and_nonassoc():  #117 (line in Coconut source)
    parse = happy(_TOKENS, {"E": [("E '^' E", (_coconut.operator.pow)), ("E '<' E", (_coconut.operator.lt)), ("int", ident)]},  #118 (line in Coconut source)
        precedence=[nonassoc("<"), right("^")])  #119 (line in Coconut source)
    assert parse(_tokens("2 ^ 3 ^ 2")) == 2**9  #120 (line in Coconut source)
    assert parse(_tokens("2 ^ 3 < 9")) is True  #121 (line in Coconut source)
    assert "at '<', instead of ^" in str(raised(lambda: parse(_tokens("1 < 2 < 3"))))  #122 (line in Coconut source)



def test_long_inputs():  #125 (line in Coconut source)
    parse = happy(_TOKENS, {  #126 (line in Coconut source)
        "L": [("", lambda: 0), ("L int", (_coconut.operator.add))], "R": [("", lambda: 0), ("int R", (_coconut.operator.add))]},  #127 (line in Coconut source)
        start=["L", "R"])  #128 (line in Coconut source)
    numbers = [TInt(1),] * 20000  #129 (line in Coconut source)
    assert parse(numbers) == 20000  #130 (line in Coconut source)
    assert parse.starting("R")(iter(numbers)) == 20000  #131 (line in Coconut source)



@pytest.mark.parametrize("text, message", [  #134 (line in Coconut source)
    ("1 +", "parse error at the end, instead of int or var or let or - or ("),  #135 (line in Coconut source)
    ("1 + )", "parse error at ')', instead of int or var or let or - or ("),  #136 (line in Coconut source)
    ("(1", "parse error at the end, instead of > or < or + or - or * or / or )"),  #137 (line in Coconut source)
    ("let 1", "parse error at TInt(n=1), instead of var")])  #138 (line in Coconut source)
def test_error_messages(text, message):  #140 (line in Coconut source)
    assert str(raised(lambda: _calc(_tokens(text)))) == message  #141 (line in Coconut source)



def test_error_handlers():  #144 (line in Coconut source)
    parse = happy({"S": "s", "Z": "z", "T": "t"}, {  #145 (line in Coconut source)
        "Exp": [("'Z'", lambda: 0), ("'T' 'Z' Exp", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), ("'S' Exp", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))]}  #146 (line in Coconut source)
        , onError=lambda rest, expected: Left((rest, expected)))  #147 (line in Coconut source)
    assert parse("stzz") == 2  #148 (line in Coconut source)
    assert parse("zz") == Left((["z",], []))  #149 (line in Coconut source)
    assert parse(["t", "s"]) == Left((["s",], ["Z",]))  #150 (line in Coconut source)
    assert parse(["t",]) == Left(([], ["Z",]))  #151 (line in Coconut source)



def test_conflicts():  #154 (line in Coconut source)
    message = str(raised(lambda: happy({}, {"E": [("E '+' E", (_coconut.operator.add)), ("'1'", lambda: 1)]})))  #155 (line in Coconut source)
    assert message.startswith(  #156 (line in Coconut source)
        "happy: the grammar has 1 shift/reduce and 0 reduce/reduce conflicts")  #157 (line in Coconut source)
    assert "before '+': E -> E . '+' E or E -> E '+' E" in message, TYPE_CHECKING or _coconut_assert_msg('"before \'+\': E -> E . \'+\' E or E -> E \'+\' E" in message', 'message', message)  #159 (line in Coconut source)
    parse = happy({}, {"E": [("E '-' E", (_coconut_minus)), ("'1'", lambda: 1)]}, expect=1)  #160 (line in Coconut source)
    assert parse("1-1-1") == 1  #161 (line in Coconut source)
    assert "instead of 2 and 0" in str(raised(  #162 (line in Coconut source)
        lambda: happy({}, {"E": [("E '-' E", (_coconut_minus)), ("'1'", lambda: 1)]}, expect=2)))  #163 (line in Coconut source)
    assert "0 shift/reduce and 1 reduce/reduce" in str(raised(  #165 (line in Coconut source)
        lambda: happy({}, {  #166 (line in Coconut source)
                "E": [("A", ident), ("B", ident)],  #169 (line in Coconut source)
                "A": [("'1'", ident),],  #170 (line in Coconut source)
                "B": [("'1'", ident),]})))  #171 (line in Coconut source)



def test_shift():  #177 (line in Coconut source)
    parse = happy({}, {  #178 (line in Coconut source)
        "exp": [  #179 (line in Coconut source)
            ("exp 'A' %shift", (_coconut_complex_partial(_coconut.operator.add, {1: ",A"}, 2, ()))),  #180 (line in Coconut source)
            ("exp 'A' 'A'", (_coconut_complex_partial(_coconut.operator.add, {1: ",2A"}, 2, ()))),  #181 (line in Coconut source)
            ("", lambda: "S")]})  #182 (line in Coconut source)
    assert parse("AAA") == "S,2A,A"  #185 (line in Coconut source)
    dangling = happy({}, {"S": [  #186 (line in Coconut source)
        ("'if' S %shift", lambda s: ("if", s)),  #187 (line in Coconut source)
        ("'if' S 'else' S", lambda a, b: ("if", a, b)),  #188 (line in Coconut source)
        ("'x'", lambda: "x")]})  #189 (line in Coconut source)
    assert dangling("if if x else x".split()) == ("if", ("if", "x", "x"))  #191 (line in Coconut source)



def test_lalr_but_not_slr():  #194 (line in Coconut source)
    parse = happy({}, {  #195 (line in Coconut source)
        "S": [("L '=' R", (_coconut_comma_op)), ("R", ident)],  #196 (line in Coconut source)
        "L": [("'*' R", lambda r: ("*", r)), ("'x'", lambda: "x")],  #197 (line in Coconut source)
        "R": [("L", ident),]})  #198 (line in Coconut source)
    assert parse("*x=x") == (("*", "x"), "x")  #200 (line in Coconut source)
    assert parse("**x") == ("*", ("*", "x"))  #201 (line in Coconut source)



def test_rules_with_parameters():  #204 (line in Coconut source)
    parse = happy(_TOKENS, {  #205 (line in Coconut source)
        "Lists": [("'(' sepBy(Item, ',') ')' many(pair(int, ';'))", (_coconut_comma_op)),],  #206 (line in Coconut source)
        "Item": [("int", ident), ("'(' sepBy(var, ';') ')'", ident)],  #207 (line in Coconut source)
        "sepBy(p, sep)": [("", lambda: []), ("sepBy1(p, sep)", ident)],  #208 (line in Coconut source)
        "sepBy1(p, sep)": [  #209 (line in Coconut source)
            ("p", lambda x: [x,]),  #210 (line in Coconut source)
            ("sepBy1(p, sep) sep p", lambda xs, _, x: [*xs, x])],  #211 (line in Coconut source)
        "many(p)": [("", lambda: []), ("many(p) p", lambda xs, x: [*xs, x])],  #213 (line in Coconut source)
        "pair(a, b)": [("a b", (_coconut_comma_op)),]})  #214 (line in Coconut source)
    assert parse(_tokens("(1, (x; y), 2) 3; 4;")) == (  #216 (line in Coconut source)
        [1, ["x", "y"], 2],  #217 (line in Coconut source)
        [(3, ";"), (4, ";")])  #218 (line in Coconut source)
    assert parse(_tokens("()")) == ([], [])  #220 (line in Coconut source)



def test_mistakes_in_rules():  #223 (line in Coconut source)
    def message(rules):  #224 (line in Coconut source)
        return str(raised(lambda: happy(_TOKENS, rules)))  #224 (line in Coconut source)

    assert message({"A": [("B", ident),]}) == "happy: B isn't a token or a rule, in A"  #225 (line in Coconut source)
    assert message({"A": [("B(int)", ident),]}) == "happy: there isn't a rule B"  #226 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        message({"A": [("B(int)", ident),], "B(x, y)": [("x", ident),]})  #228 (line in Coconut source)
        == "happy: B needs 2 arguments, not 1")  #229 (line in Coconut source)
    assert "can't read the rule 'int ?'" in message({"A": [("int ?", ident),]})  #231 (line in Coconut source)
    assert "can't read" in message({"A": [("A(int", ident),]})  #232 (line in Coconut source)
    assert (  #233 (line in Coconut source)
        message({"A": [("int %prec X", ident),]}) == "happy: X doesn't have a precedence")  #234 (line in Coconut source)



def test_rules_and_tokens_with_the_same_name():  #238 (line in Coconut source)
    parse = happy({}, {"let": [("'let' \"'\" let", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), ("'a b'", lambda: 0)]})  #239 (line in Coconut source)
    assert parse(["let", "'", "let", "'", "a b"]) == 2  #240 (line in Coconut source)



def test_partial():  #243 (line in Coconut source)
    parse = happy(_TOKENS, {"B": [("", lambda: 0), ("B int", (_coconut.operator.add))]}, partial=True)  #244 (line in Coconut source)
    assert parse([TInt(1), TInt(2), "x", TInt(3)]) == 3  #245 (line in Coconut source)
    assert parse([TInt(1),]) == 1  #246 (line in Coconut source)
    assert parse(["x",]) == 0  #247 (line in Coconut source)



def test_some_starts_are_partial():  #250 (line in Coconut source)
    parse = happy(  #251 (line in Coconut source)
        _TOKENS,  #252 (line in Coconut source)
        {"A": [("int", ident),], "B": [("int", ident),]},  #253 (line in Coconut source)
        start=["A", "B"],  #254 (line in Coconut source)
        partial=["B",],  #255 (line in Coconut source)
        onError=lambda rest, _: rest)  #256 (line in Coconut source)
    tokens = [TInt(1), TInt(2)]  #258 (line in Coconut source)
    assert parse.starting("A")(tokens) == [TInt(2),]  #259 (line in Coconut source)
    assert parse.starting("B")(tokens) == 1  #260 (line in Coconut source)



def test_kinds():  #263 (line in Coconut source)
    parse = happy(  #264 (line in Coconut source)
        ["int", "name"],  #265 (line in Coconut source)
        {"E": [("name '=' int", (_coconut_comma_op)),]},  #266 (line in Coconut source)
        kinds=lambda t: ("int", int(t)) if t.isdigit() else ("name", t) if t.isalpha() else (  #267 (line in Coconut source)
            t,  #268 (line in Coconut source)
            t))  #269 (line in Coconut source)
    assert parse(["x", "=", "12"]) == ("x", 12)  #272 (line in Coconut source)
    assert parse.starting("E")(["y", "=", "3"]) == ("y", 3)  #273 (line in Coconut source)



def test_error_token():  #276 (line in Coconut source)
    """As with Haskell's layout rule, where a } can be left out if nothing else fits."""  #277 (line in Coconut source)
    parse = happy(_TOKENS, {  #278 (line in Coconut source)
        "Top": [("Block ';' int", (_coconut_comma_op)),],  #279 (line in Coconut source)
        "Block": [("'(' Items Close", lambda xs, _: xs),],  #280 (line in Coconut source)
        "Close": [("')'", lambda: None), ("error", lambda: None)],  #281 (line in Coconut source)
        "Items": [("int", lambda x: [x,]), ("Items ',' int", lambda xs, x: [*xs, x])]}  #282 (line in Coconut source)
        , onError=lambda rest, _: ("error", list(rest)))  #283 (line in Coconut source)
    assert parse(_tokens("(1, 2); 3")) == ([1, 2], 3)  #284 (line in Coconut source)
    assert parse(_tokens("(1, 2; 3")) == ([1, 2], 3)  #285 (line in Coconut source)
    assert parse(_tokens("(1, ; 3")) == ("error", [";", TInt(3)])  #286 (line in Coconut source)



if TYPE_CHECKING:  #289 (line in Coconut source)
    _coconut_lambda_0 = (lambda rest, _, go_on: (("".join(rest), go_on())))  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    def _coconut_lambda_0(rest, _, go_on):  #294 (line in Coconut source)
        return ("".join(rest), go_on())  #294 (line in Coconut source)

_catching = happy({}, {"Exp": [  #289 (line in Coconut source)
    ("'1'", lambda: "1"),  #290 (line in Coconut source)
    ("catch", lambda: "catch"),  #291 (line in Coconut source)
    ("Exp '+' Exp %shift", lambda x, y: f"{x} + {y}"),  #292 (line in Coconut source)
    ("'(' Exp ')'", lambda x: f"({x})")]},  #293 (line in Coconut source)
    onError=lambda _, _e: "abort", report=(((lambda rest, _, go_on: (("".join(rest), go_on()))) if TYPE_CHECKING else _coconut_lambda_0)))  #294 (line in Coconut source)


@pytest.mark.parametrize("text, found", [  #297 (line in Coconut source)
    ("1+1", "1 + 1"),  #298 (line in Coconut source)
    ("11+1", ("1+1", "catch + 1")),  #299 (line in Coconut source)
    ("(1+;)+1", (";)+1", "(1 + catch) + 1")),  #300 (line in Coconut source)
    (")", (")", "catch")),  #301 (line in Coconut source)
    ("(;)+;", (";)+;", (";", "(catch) + catch")))])  #302 (line in Coconut source)
def test_catch(text, found):  #304 (line in Coconut source)
    assert _catching(text) == found  #305 (line in Coconut source)



def test_cannot_resume():  #308 (line in Coconut source)
    if TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_lambda_1 = (lambda rest, _, go_on: (("".join(rest), go_on())))  #310 (line in Coconut source)
    else:  #310 (line in Coconut source)
        def _coconut_lambda_1(rest, _, go_on):  #310 (line in Coconut source)
            return ("".join(rest), go_on())  #310 (line in Coconut source)

    parse = happy({}, {"E": [("'1' '2'", lambda: "12"), ("'(' catch ')'", lambda: "()")]},  #309 (line in Coconut source)
        onError=lambda _, _e: "abort", report=(((lambda rest, _, go_on: (("".join(rest), go_on()))) if TYPE_CHECKING else _coconut_lambda_1)))  #310 (line in Coconut source)
    assert parse("11") == ("1", "abort")  #311 (line in Coconut source)
    assert parse("(1)") == ("1)", "()")  #312 (line in Coconut source)
    assert parse("(1") == ("1", "abort")  #313 (line in Coconut source)


# With monads:



def test_monadic_actions():  #319 (line in Coconut source)
    parse = happy(_TOKENS, {  #320 (line in Coconut source)
        "input": [("", lambda: ()), ("input line", lambda _, x: x)],  #321 (line in Coconut source)
        "line": [("exp ';'", monadic(lambda x: tell([x,]))),],  #322 (line in Coconut source)
        "exp": [  #323 (line in Coconut source)
            ("int", ident),  #324 (line in Coconut source)
            ("exp '+' exp", (_coconut.operator.add)),  #325 (line in Coconut source)
            ("exp '*' exp", (_coconut.operator.mul)),  #326 (line in Coconut source)
            ("'-' exp %prec NEG", (_coconut_minus))]}  #327 (line in Coconut source)
        , precedence=[left("+"), left("*"), left("NEG")])  #329 (line in Coconut source)
    assert runWriter(parse(_tokens("1 + 2 * 3; - 4 + 1;")))[1] == [7, -3]  #330 (line in Coconut source)



_alex = lexer("", [  #333 (line in Coconut source)
    (r"$white+", None),  #334 (line in Coconut source)
    (r"[\+\;\(\)]", token(lambda before, _: before.take(1))),  #335 (line in Coconut source)
    (r"[0-9]+", token(lambda before, n: TInt(int(before.take(n))))),  #336 (line in Coconut source)
    (r"[a-z]+", token(lambda before, n: TVar(before.take(n))))])  #337 (line in Coconut source)


def test_with_a_lexer():  #341 (line in Coconut source)
    parse = happy(_TOKENS, {  #342 (line in Coconut source)
        "Exp": [("Exp '+' int", (_coconut.operator.add)), ("int", ident), ("'(' Exp ')'", ident)]},  #343 (line in Coconut source)
        lexer=(alexMonadScan, None), onError=lambda rest, expected: alexError(f"{rest}, not {expected}"))  #344 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    def run(text):  #345 (line in Coconut source)
        return _coconut_tail_call_of(runAlex)(_alex, text, parse.action())  #345 (line in Coconut source)

    assert run("(1 + 2) + 3") == Right(6)  #346 (line in Coconut source)
    assert run("1 + +") == Left("['+'], not ['int']")  #347 (line in Coconut source)
    assert run("1 +") == Left("[], not ['int']")  #348 (line in Coconut source)
    assert run("1 + ?") == Left("lexical error at line 1, column 5")  #349 (line in Coconut source)



@do  #352 (line in Coconut source)
@_coconut_lazy_annotated  #353 (line in Coconut source)
async def _pop() -> State:  #353 (line in Coconut source)
    """A lexer whose state is the tokens that are left."""  #354 (line in Coconut source)
    rest = await get  #355 (line in Coconut source)
    await put(rest[1:])  #356 (line in Coconut source)
    return pure(rest[0] if rest else None)  #357 (line in Coconut source)



def test_ends_of_a_lexer():  #360 (line in Coconut source)
    """The last token can be a value, a type, or what tells."""  #361 (line in Coconut source)
    rules = {"E": [("int", ident), ("E '+' int", (_coconut.operator.add))]}  #362 (line in Coconut source)

    def ends(eof):  #364 (line in Coconut source)
        return runState(  #364 (line in Coconut source)
            happy(_TOKENS, rules, lexer=(_pop(), eof)).action(),  #365 (line in Coconut source)
            [TInt(1), "+", TInt(2), TVar("end")]  #366 (line in Coconut source)
            )[0]  #367 (line in Coconut source)


    assert (  #369 (line in Coconut source)
        [ends(eof) for eof in [TVar("end"), TVar, lambda t: () if t == TVar("end") else None]]  #370 (line in Coconut source)
        == [3,] * 3)  #371 (line in Coconut source)



def test_monadic_rules_after_an_error():  #375 (line in Coconut source)
    """As Haskell's layout rule closes a block, in the lexer's state."""  #376 (line in Coconut source)
    closing = (bind)(get, (lambda rest: put([";", *rest])))  #377 (line in Coconut source)
    parse = happy(_TOKENS, {  #378 (line in Coconut source)
        "Top": [("Block ';' int", (_coconut_comma_op)),],  #379 (line in Coconut source)
        "Block": [("'(' int Close", lambda x, _: x),],  #380 (line in Coconut source)
        "Close": [("')'", lambda: None), ("error", monadic(lambda: closing))]}  #381 (line in Coconut source)
        , lexer=(_pop(), None), onError=lambda rest, _: pure(rest))  #382 (line in Coconut source)
    assert runState(parse.action(), ["(", TInt(1), ")", ";", TInt(2)]) == ((1, 2), [])  #383 (line in Coconut source)
    # The token that didn't fit still comes first.
    assert runState(parse.action(), ["(", TInt(1), ";", TInt(2)])[0] == [";",]  #385 (line in Coconut source)



def test_looking_at_the_next_token():  #388 (line in Coconut source)
    parse = happy(_TOKENS, {"E": [("int N", (_coconut_comma_op)),], "N": [("", monadicToken(lambda t: pure(("before", t)))),]},  #389 (line in Coconut source)
        lexer=(_pop(), None))  #390 (line in Coconut source)
    assert runState(parse.action(), [TInt(1),]) == ((1, ("before", None)), [])  #391 (line in Coconut source)



def test_reading_the_next_token_again():  #394 (line in Coconut source)
    """Where what was a name becomes a number, once a rule has said so."""  #395 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def as_number(t):  #396 (line in Coconut source)
        return _coconut_tail_call_of((bind))(get, (lambda rest: put([TInt(len(t.name)), *rest])))  #396 (line in Coconut source)

    parse = happy(_TOKENS, {  #397 (line in Coconut source)
        "E": [("'(' Switch int ')'", lambda _, n: n),],  #398 (line in Coconut source)
        "Switch": [("", monadicAgain(as_number)),]}  #399 (line in Coconut source)
        , lexer=(_pop(), None))  #400 (line in Coconut source)
    assert runState(parse.action(), ["(", TVar("abc"), ")"]) == (3, [])  #401 (line in Coconut source)



def test_catch_with_a_lexer():  #404 (line in Coconut source)
    @do  #405 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State})  #406 (line in Coconut source)
    async def report(rest, _, go_on) -> State:  #406 (line in Coconut source)
        result = await go_on()  #407 (line in Coconut source)
        return pure(("wrong", rest, result))  #408 (line in Coconut source)


    parse = happy({}, {  #410 (line in Coconut source)
        "Es": [("E", lambda x: [x,]), ("Es ';' E", lambda xs, x: [*xs, x])],  #411 (line in Coconut source)
        "E": [("'1'", lambda: 1), ("catch", lambda: None)]}  #412 (line in Coconut source)
        , lexer=(_pop(), None), report=report, onError=lambda _, _e: pure("abort"))  #413 (line in Coconut source)
    assert runState(parse.action(), [*"1;21;1",]) == (("wrong", ["2",], [1, None, 1]), [])  #414 (line in Coconut source)
    assert runState(parse.action(), [*"1;1",]) == ([1, 1], [])  #415 (line in Coconut source)


# What the parsers are:



def test_info():  #421 (line in Coconut source)
    parse = happy(  #422 (line in Coconut source)
        _TOKENS,  #423 (line in Coconut source)
        {"E": [("E '+' E", (_coconut.operator.add)), ("int", ident)], "F": [("var", ident),]},  #424 (line in Coconut source)
        expect=1)  #425 (line in Coconut source)
    text = parse.info()  #427 (line in Coconut source)
    assert "state 4 contains 1 shift/reduce conflicts." in text, TYPE_CHECKING or _coconut_assert_msg('"state 4 contains 1 shift/reduce conflicts." in text', 'text', text)  #428 (line in Coconut source)
    assert "rule 3 is unused\nterminal var is unused" in text, TYPE_CHECKING or _coconut_assert_msg('"rule 3 is unused\\nterminal var is unused" in text', 'text', text)  #429 (line in Coconut source)
    assert "\tE -> E '+' E                                       (1)" in text, TYPE_CHECKING or _coconut_assert_msg('"\\tE -> E \'+\' E                                       (1)" in text', 'text', text)  #430 (line in Coconut source)
    assert "\t'+'            shift, and enter state 3\n\t\t\t(reduce using rule 1)" in text, TYPE_CHECKING or _coconut_assert_msg('"\\t\'+\'            shift, and enter state 3\\n\\t\\t\\t(reduce using rule 1)" in text', 'text', text)  #431 (line in Coconut source)
    assert text.endswith("Number of states: 5\n")  #434 (line in Coconut source)
    assert unused(parse.tables) == ([3,], ["var",])  #435 (line in Coconut source)
    assert repr(parse) == "<Parser with 4 rules and 5 states>"  #436 (line in Coconut source)


# With more than one answer:



def _all(result):  #442 (line in Coconut source)
    _coconut_case_match_to_0 = result  #443 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #444 (line in Coconut source)
    if TYPE_CHECKING:  #444 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #444 (line in Coconut source)
        _coconut_match_set_name_root = _coconut.unmatched  #444 (line in Coconut source)
        _coconut_match_set_name_forest = _coconut.unmatched  #444 (line in Coconut source)
        root = _coconut.unmatched  #444 (line in Coconut source)
        forest = _coconut.unmatched  #444 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ParseOK if TYPE_CHECKING or _coconut_type(ParseOK) is _coconut_type else _coconut_checkable(ParseOK)):  #444 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, ParseOK, 'ParseOK', 2)  # type: _coconut_matched_fields  #444 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #444 (line in Coconut source)
            _coconut_match_set_name_root = _coconut_match_temp_0[0]  #444 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_match_temp_0[1]  #444 (line in Coconut source)
            _coconut_case_match_check_0 = True  #444 (line in Coconut source)
    if _coconut_case_match_check_0:  #444 (line in Coconut source)
        root = _coconut_match_set_name_root  #444 (line in Coconut source)
        forest = _coconut_match_set_name_forest  #444 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #444 (line in Coconut source)
        return sorted(forest.values(root))  #444 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #445 (line in Coconut source)
        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #445 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #445 (line in Coconut source)
            rest = _coconut.unmatched  #445 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ParseError if TYPE_CHECKING or _coconut_type(ParseError) is _coconut_type else _coconut_checkable(ParseError)):  #445 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, ParseError, 'ParseError', 2)  # type: _coconut_matched_fields  #445 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #445 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_1[0]  #445 (line in Coconut source)
                _coconut_case_match_check_0 = True  #445 (line in Coconut source)
        if _coconut_case_match_check_0:  #445 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #445 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #445 (line in Coconut source)
            return ("error", rest)  #445 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #446 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ParseEOF if TYPE_CHECKING or _coconut_type(ParseEOF) is _coconut_type else _coconut_checkable(ParseEOF)):  #446 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, ParseEOF, 'ParseEOF', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #446 (line in Coconut source)
                _coconut_case_match_check_0 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #446 (line in Coconut source)
            return "eof"  #446 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #443 (line in Coconut source)
        if TYPE_CHECKING:  #443 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #443 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ParseOK, 2)[0] or ParseOK) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ParseError, 2)[0] or ParseError) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ParseEOF, 1)[0] or ParseEOF):  #443 (line in Coconut source)
                _coconut.match_already_handled()  #443 (line in Coconut source)
            else:  #443 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #443 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #443 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_0)  #443 (line in Coconut source)


_sums = glr({"int": int}, {"E": [("E '+' E", (_coconut.operator.add)), ("E '*' E", (_coconut.operator.mul)), ("int", ident)]})  #449 (line in Coconut source)


def test_ambiguous_sums():  #452 (line in Coconut source)
    assert _all(_sums([1, "+", 2, "*", 3])) == [7, 9]  #453 (line in Coconut source)
    assert _all(_sums([1, "*", 2, "+", 3, "*", 4])) == [14, 14, 20, 20, 20]  #454 (line in Coconut source)
    assert _all(_sums([1, "+", "*", 3])) == ("error", [["*",], [3,]])  #455 (line in Coconut source)
    assert _all(_sums([1, "+"])) == "eof"  #456 (line in Coconut source)
    assert _all(_sums([])) == "eof"  #457 (line in Coconut source)



def test_how_many_ways():  #460 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    def ways(n):  #461 (line in Coconut source)
        _coconut_case_match_to_1 = _sums([1,] + ["+", 1] * n)  #462 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #463 (line in Coconut source)
        if TYPE_CHECKING:  #463 (line in Coconut source)
            _coconut_match_set_name_root = _coconut.unmatched  #463 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut.unmatched  #463 (line in Coconut source)
            root = _coconut.unmatched  #463 (line in Coconut source)
            forest = _coconut.unmatched  #463 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ParseOK if TYPE_CHECKING or _coconut_type(ParseOK) is _coconut_type else _coconut_checkable(ParseOK)):  #463 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, ParseOK, 'ParseOK', 2)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #463 (line in Coconut source)
                _coconut_match_set_name_root = _coconut_match_temp_3[0]  #463 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_3[1]  #463 (line in Coconut source)
                _coconut_case_match_check_1 = True  #463 (line in Coconut source)
        if _coconut_case_match_check_1:  #463 (line in Coconut source)
            root = _coconut_match_set_name_root  #463 (line in Coconut source)
            forest = _coconut_match_set_name_forest  #463 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #463 (line in Coconut source)
            return _coconut_tail_call_of(forest.ways)(root)  #463 (line in Coconut source)
        return 0  #464 (line in Coconut source)


    assert [ways(n) for n in range(7)] == [1, 1, 2, 5, 14, 42, 132]  #466 (line in Coconut source)
    assert ways(25) == 4861946401452  #467 (line in Coconut source)



def test_precedence_decides():  #470 (line in Coconut source)
    parse = glr({"int": int}, {"E": [("E '-' E", (_coconut_minus)), ("E '*' E", (_coconut.operator.mul)), ("int", ident)]},  #471 (line in Coconut source)
        precedence=[left("-"), left("*")])  #472 (line in Coconut source)
    assert _all(parse([9, "-", 2, "*", 3, "-", 1])) == [2,]  #473 (line in Coconut source)



def test_hidden_left_recursion():  #476 (line in Coconut source)
    """One of the examples of Haskell's happy."""  #477 (line in Coconut source)
    parse = glr({"i": int}, {  #478 (line in Coconut source)
        "R": [("Q", ident),],  #479 (line in Coconut source)
        "Q": [("B Q i", lambda _, q, i: f"({q}{i})"), ("S", ident)],  #480 (line in Coconut source)
        "S": [  #481 (line in Coconut source)
            ("A S i", lambda _, s, i: f"[{s}{i}]"),  #482 (line in Coconut source)
            ("'+'", lambda: "+"),  #483 (line in Coconut source)
            ("Q i", lambda q, i: f"<{q}{i}>")],  #484 (line in Coconut source)
        "A": [("", lambda: None),],  #486 (line in Coconut source)
        "B": [("", lambda: None),]})  #487 (line in Coconut source)
    assert _all(parse(["+", 1])) == ["(+1)", "<+1>", "[+1]"]  #489 (line in Coconut source)
    found = _all(parse(["+", 1, 2]))  #490 (line in Coconut source)
    assert len(found) == len(set(found)) == 8  #491 (line in Coconut source)



def test_cycles():  #494 (line in Coconut source)
    parse = glr({}, {  #495 (line in Coconut source)
            "A": [("B", lambda x: f"A{x}"), ("'x'", lambda: "x")],  #498 (line in Coconut source)
            "B": [("A", lambda x: f"B{x}"), ("'x'", lambda: "y")]})  #499 (line in Coconut source)
    assert _all(parse("x")) == ["Ay", "x"]  #502 (line in Coconut source)



def test_ambiguous_tokens():  #505 (line in Coconut source)
    parse = glr({"noun": str, "verb": bytes}, {  #506 (line in Coconut source)
        "S": [  #507 (line in Coconut source)
            ("noun verb", lambda a, b: f"{a} {b.decode()}s"),  #508 (line in Coconut source)
            ("verb noun", lambda a, b: f"{a.decode()} the {b}!")]})  #509 (line in Coconut source)
    assert _all(parse.ambiguous([["run", b"run"], ["run", b"run"]])) == [  #512 (line in Coconut source)
        "run runs",  #513 (line in Coconut source)
        "run the run!"]  #514 (line in Coconut source)
    _coconut_case_match_to_2 = parse.ambiguous([["run", b"run"], [b"run",]])  #516 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #517 (line in Coconut source)
    if TYPE_CHECKING:  #517 (line in Coconut source)
        _coconut_match_set_name_root = _coconut.unmatched  #517 (line in Coconut source)
        root = _coconut.unmatched  #517 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ParseOK if TYPE_CHECKING or _coconut_type(ParseOK) is _coconut_type else _coconut_checkable(ParseOK)):  #517 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, ParseOK, 'ParseOK', 2)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #517 (line in Coconut source)
            _coconut_match_set_name_root = _coconut_match_temp_4[0]  #517 (line in Coconut source)
            _coconut_case_match_check_2 = True  #517 (line in Coconut source)
    if _coconut_case_match_check_2:  #517 (line in Coconut source)
        root = _coconut_match_set_name_root  #517 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #517 (line in Coconut source)
        assert root == Node(0, 2, "S")  #518 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #519 (line in Coconut source)
        assert False  #520 (line in Coconut source)



def test_long_forests():  #523 (line in Coconut source)
    parse = glr({"int": int}, {"L": [("L int", (_coconut.operator.add)), ("", lambda: 0)]})  #524 (line in Coconut source)
    assert _all(parse([1,] * 1500)) == [1500,]  #525 (line in Coconut source)
