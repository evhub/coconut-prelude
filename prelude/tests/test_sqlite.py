#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf8cd92f

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_sqlite.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.SQLite.Simple."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import liftA2  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import alt  #7 (line in Coconut source)
from prelude import fmap  #7 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Monad import mapM_  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Data.Monoid import Sum  #27 (line in Coconut source)
from prelude.Data.Time import Day  #28 (line in Coconut source)
from prelude.Data.Time import UTCTime  #28 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #28 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #28 (line in Coconut source)
from prelude.Database.SQLite.Simple import Connection  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import ConversionFailed  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import FormatError  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import NamedParam  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import Only  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import ResultError  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLBlob  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLData  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLError  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLFloat  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLInteger  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLNull  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLText  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import bindNamed  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import bindParams  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import changes  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import close  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import columnCount  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import columnName  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute_  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import executeMany  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import executeNamed  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import field  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import fold  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import fold_  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import foldNamed  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import lastInsertRowId  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import nextRow  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import open  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import query  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import query_  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import queryNamed  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import queryWith_  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import reset  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import setTrace  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import totalChanges  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withBind  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withExclusiveTransaction  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withImmediateTransaction  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withSavepoint  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withStatement  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple import withTransaction  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Field  #72 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import fromField  #72 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import returnError  #72 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import RowParser  #73 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import numFieldsRemaining  #73 (line in Coconut source)
from prelude.Database.SQLite.Simple.Function import createFunction  #74 (line in Coconut source)
from prelude.Database.SQLite.Simple.Function import deleteFunction  #74 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #75 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import ManyErrors  #75 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #75 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseDay  #76 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseUTCTime  #76 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #77 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToRow import toRow  #78 (line in Coconut source)
from prelude.tests.helpers import raised  #79 (line in Coconut source)


class _coconut_union_Role(_coconut.union_base):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Admin], _coconut.typing.Type[Member]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Role]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('Admin', 'Member')  #82 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Role'))(_coconut_union_Role)  #82 (line in Coconut source)
class Admin(_coconut_union_Role, _coconut.collections.namedtuple("Admin", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class Member(_coconut_union_Role, _coconut.collections.namedtuple("Member", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)



if TYPE_CHECKING:  #82 (line in Coconut source)
    Role = Admin | Member  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_Role.__union_variants__ = (Admin, Member)  #82 (line in Coconut source)
    _coconut_union_Role.__union__ = _coconut_union_Role  #82 (line in Coconut source)
    Role = _coconut_union_Role  #82 (line in Coconut source)

class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]')])):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        name: str  #87 (line in Coconut source)
        age: int  #87 (line in Coconut source)
        email: Maybe[str]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #87 (line in Coconut source)
class Address(_coconut.typing.NamedTuple("Address", [("street", 'str'), ("city", 'str')])):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('street', 'city')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        street: str  #88 (line in Coconut source)
        city: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, city,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'city'))  #88 (line in Coconut source)
class Home(_coconut.typing.NamedTuple("Home", [("user", 'User'), ("address", 'Maybe[Address]')])):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('user', 'address')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        user: User  #89 (line in Coconut source)
        address: Maybe[Address]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, address,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'address'))  #89 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #91 (line in Coconut source)



class Color(_coconut.typing.NamedTuple("Color", [("red", 'int'), ("green", 'int'), ("blue", 'int')])):  #94 (line in Coconut source)
    """Stored as #rrggbb."""  #95 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        red: int  #94 (line in Coconut source)
        green: int  #94 (line in Coconut source)
        blue: int  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __toSQLData__(self) -> SQLData:  #96 (line in Coconut source)
        return _coconut_tail_call_of(SQLText)(  #96 (line in Coconut source)
            f"#{self.red:02x}{self.green:02x}{self.blue:02x}")  #97 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __fromField__(f: Field) -> T.Any:  #101 (line in Coconut source)
        _coconut_case_match_to_0 = f.result  #102 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #103 (line in Coconut source)
            text = _coconut_sentinel  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SQLText):  #103 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SQLText, 'SQLText', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #103 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[0]  #103 (line in Coconut source)
                _coconut_case_match_check_0 = True  #103 (line in Coconut source)
        if _coconut_case_match_check_0:  #103 (line in Coconut source)
            text = _coconut_match_set_name_text  #103 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(text) == 7):  #103 (line in Coconut source)
            _coconut_case_match_check_0 = False  #103 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                assert len(text) == 7  #103 (line in Coconut source)
            return _coconut_tail_call_of(Ok)(Color(*[int(text[i:i + 2], 16) for i in (1, 3, 5)]))  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
            return _coconut_tail_call_of(returnError)(ConversionFailed, f, "not a color", Color)  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #106 (line in Coconut source)

class Backwards(_coconut.typing.NamedTuple("Backwards", [("first", 'str'), ("second", 'str')])):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('first', 'second')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        first: str  #109 (line in Coconut source)
        second: str  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __fromRow__() -> RowParser[T.Any]:  #111 (line in Coconut source)
        def _coconut_lambda_0(b: T.Any, a: T.Any):  #112 (line in Coconut source)
            return Backwards(a, b)  #112 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #111 (line in Coconut source)
            lambda: {"T": lambda: T})  #112 (line in Coconut source)



        return _coconut_tail_call_of(liftA2)((_coconut_lambda_0)  #111 (line in Coconut source)
            , field(str), field(str))  #112 (line in Coconut source)


    def __toRow__(self) -> T.List[SQLData]:  #115 (line in Coconut source)
        return [toField(self.second), toField(self.first)]  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #115 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def with_db(action: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> T.Any:  #118 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #118 (line in Coconut source)
        withConnection(":memory:", action))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_db)  #118 (line in Coconut source)


def one(tp: T.Any, sql: str, *params: T.Any) -> T.Any:  #123 (line in Coconut source)
    """The first row of a query without tables."""  #124 (line in Coconut source)
    return with_db(lambda conn: query(tp, conn, sql, params))[0]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one)  #123 (line in Coconut source)


def test_users() -> None:  #128 (line in Coconut source)
    @do  #129 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #130 (line in Coconut source)
        await execute_(conn, "CREATE TABLE users (name TEXT, age INTEGER, email TEXT)")  #131 (line in Coconut source)
        await execute(  #132 (line in Coconut source)
            conn, "INSERT INTO users VALUES (?, ?, ?)", User("Ada", 36, nothing))  #133 (line in Coconut source)
        await executeMany(  #135 (line in Coconut source)
            conn,  #136 (line in Coconut source)
            "INSERT INTO users VALUES (?, ?, ?)",  #137 (line in Coconut source)
            [User("Bo", 7, Just("bo@x")), ("Cy", 41, None)])  #138 (line in Coconut source)
        adults = await query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))  #140 (line in Coconut source)
        n = await query_(int, conn, "SELECT count(*) FROM users")  #141 (line in Coconut source)
        named = await queryNamed(  #142 (line in Coconut source)
            str, conn, "SELECT name FROM users WHERE age = :age", {":age": 7})  #143 (line in Coconut source)
        await executeNamed(  #145 (line in Coconut source)
            conn, "DELETE FROM users WHERE name = @name", [NamedParam("@name", "Bo"),])  #146 (line in Coconut source)
        return liftA2(  #148 (line in Coconut source)
            lambda *xs: (adults, n, named, *xs), changes(conn), totalChanges(conn))  #149 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #129 (line in Coconut source)


    assert with_db(go) == (  #152 (line in Coconut source)
        [User("Ada", 36, nothing), User("Cy", 41, nothing)], [3,], ["Bo",], 1, 4)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_users)  #128 (line in Coconut source)


def test_fields() -> None:  #157 (line in Coconut source)
    noon = UTCTime(fromGregorian(2020, 1, 2), secondsToDiffTime(12 * 60 * 60))  #158 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #159 (line in Coconut source)
    values: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #159 (line in Coconut source)
        (int, 5),  #160 (line in Coconut source)
        (float, 2.5),  #161 (line in Coconut source)
        (str, "it's"),  #162 (line in Coconut source)
        (bytes, b"\0x"),  #163 (line in Coconut source)
        (bool, True),  #164 (line in Coconut source)
        (Maybe[int], nothing),  #165 (line in Coconut source)
        (Maybe[int], Just(3)),  #166 (line in Coconut source)
        (Day, fromGregorian(1999, 12, 31)),  #167 (line in Coconut source)
        (UTCTime, noon),  #168 (line in Coconut source)
        (Sum[int], Sum(3)),  #169 (line in Coconut source)
        (Role, Admin()),  #170 (line in Coconut source)
        (Color, Color(1, 2, 255)),  #171 (line in Coconut source)
        (Only[str], Only("x")),  #172 (line in Coconut source)
        (SQLData, SQLFloat(1.5)),  #173 (line in Coconut source)
        (SQLData, SQLNull()),  #174 (line in Coconut source)
        (T.Optional[str], None),  #175 (line in Coconut source)
        (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_0], "x")]  #176 (line in Coconut source)
    assert [one(tp, "SELECT ?", x) for tp, x in values] == [x for _, x in values]  #178 (line in Coconut source)
    assert one(T.Any, "SELECT 1, 'a', NULL, x'00', 1.5") == (1, "a", None, b"\0", 1.5)  #179 (line in Coconut source)
    assert one(float, "SELECT 2") == 2.0  #180 (line in Coconut source)
    assert [toField(x) for x in (Just("a"), nothing, True, Color(0, 0, 0), SQLBlob(b""))] == [  #181 (line in Coconut source)
        SQLText("a"), SQLNull(), SQLInteger(1), SQLText("#000000"), SQLBlob(b"")]  #182 (line in Coconut source)
    assert (  #184 (line in Coconut source)
        (isinstance)(raised(lambda: toField([1,])), TypeError) and  #185 (line in Coconut source)
        (isinstance)(raised(lambda: toRow("abc")), TypeError))  #186 (line in Coconut source)
    assert (isinstance)(raised(lambda: fromField(complex)), TypeError)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fields)  #157 (line in Coconut source)


def test_times() -> None:  #191 (line in Coconut source)
    texts = [  #192 (line in Coconut source)
        "2020-01-02 03:04:05",  #193 (line in Coconut source)
        "2020-01-02T03:04:05Z",  #194 (line in Coconut source)
        "2020-01-02 05:04:05+02:00",  #195 (line in Coconut source)
        "2020-01-02 03:04:05.000"]  #196 (line in Coconut source)
    assert len({repr(parseUTCTime(text)) for text in texts}) == 1  #198 (line in Coconut source)
    assert (isinstance)(parseUTCTime("2020-01-02 03:04"), Right)  #199 (line in Coconut source)
    assert (  #200 (line in Coconut source)
        (isinstance)(parseUTCTime("yesterday"), Left) and  #201 (line in Coconut source)
        (isinstance)(parseDay("2020-13-01"), Left))  #202 (line in Coconut source)
# as SQLite's own functions see them
    assert (  #205 (line in Coconut source)
        one(Day, "SELECT date(?, '+1 day')", parseUTCTime(texts[0]).x)  #206 (line in Coconut source)
        == fromGregorian(2020, 1, 3))  #207 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        one(UTCTime, "SELECT datetime('2020-01-02', '+1 hour')")  #210 (line in Coconut source)
        == parseUTCTime("2020-01-02 01:00:00").x)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #191 (line in Coconut source)


def test_rows_of_rows() -> None:  #215 (line in Coconut source)
    sql = "SELECT 'Ada', 36, NULL, 'Main St', 'York' UNION ALL SELECT 'Bo', 7, 'bo@x', NULL, NULL ORDER BY 1"  #216 (line in Coconut source)
    ada, bo = User("Ada", 36, nothing), User("Bo", 7, Just("bo@x"))  #217 (line in Coconut source)
    assert with_db(lambda conn: query_(Home, conn, sql)) == [  #218 (line in Coconut source)
        Home(ada, Just(Address("Main St", "York"))), Home(bo, nothing)]  #219 (line in Coconut source)
    assert one(Pair, "SELECT ?, ?", (1, "a")) == (1, "a")  #221 (line in Coconut source)
    assert toRow((ada, (1, "x"), Just(2))) == [  #222 (line in Coconut source)
        SQLText("Ada"),  #223 (line in Coconut source)
        SQLInteger(36),  #224 (line in Coconut source)
        SQLNull(),  #225 (line in Coconut source)
        SQLInteger(1),  #226 (line in Coconut source)
        SQLText("x"),  #227 (line in Coconut source)
        SQLInteger(2)]  #228 (line in Coconut source)
    assert (  #230 (line in Coconut source)
        one(T.List[int], "SELECT 1, 2, 3") == [1, 2, 3]  #231 (line in Coconut source)
        and one(T.Tuple[int, ...], "SELECT 1, 2") == (1, 2))  #232 (line in Coconut source)
    assert one(Backwards, "SELECT ?, ?", Backwards("a", "b")) == Backwards("a", "b")  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rows_of_rows)  #215 (line in Coconut source)


def test_row_parsers() -> None:  #237 (line in Coconut source)
    either_way = (alt)(fmap(str, field(int)), field(str))  #238 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        with_db(  #240 (line in Coconut source)
            lambda conn: queryWith_(  #241 (line in Coconut source)
                liftA2((_coconut_comma_op), either_way, either_way), conn, "SELECT 1, 'a'"))  #242 (line in Coconut source)
        == [("1", "a"),])  #245 (line in Coconut source)
    counting: RowParser = (bind)(field(str), (lambda name: (bind)(numFieldsRemaining, (lambda n: (  #247 (line in Coconut source)
        fmap(lambda xs: (name, n, xs), field(int)) if n == 1 else pure((name, n, 0)))))))  #248 (line in Coconut source)
    assert with_db(lambda conn: queryWith_(counting, conn, "SELECT 'x', 5")) == [("x", 1, 5),]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_row_parsers)  #237 (line in Coconut source)


def test_conversion_errors() -> None:  #253 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def error(tp: T.Any, sql: str) -> T.Any:  #254 (line in Coconut source)
        return _coconut_tail_call_of(raised)(lambda: one(tp, sql))  #254 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error, None, lambda: {"T": lambda: T, "str": lambda: str})  #254 (line in Coconut source)


    exc = error(int, "SELECT 'x'")  #256 (line in Coconut source)
    assert (isinstance)(exc, ConversionFailed) and (isinstance)(exc, ResultError)  #257 (line in Coconut source)
    assert (exc.errSQLType, exc.errHaskellType, exc.errMessage) == (  #258 (line in Coconut source)
        "TEXT", "int", "need an int")  #259 (line in Coconut source)
    assert "2 values" in str(error(int, "SELECT 1, 2")) and "at least 3 slots" in str(  #261 (line in Coconut source)
        error(User, "SELECT 'a', 1"))  #262 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        "bool must be 0 or 1" in str(error(bool, "SELECT 2"))  #265 (line in Coconut source)
        and "not a color" in str(error(Color, "SELECT 'x'")))  #266 (line in Coconut source)
    assert (isinstance)(error(int, "SELECT NULL"), ConversionFailed)  #268 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, bytes]  #269 (line in Coconut source)
    assert (isinstance)(error(_coconut.Annotated['_coconut.typing.Union[int, bytes]', _coconut_type_expr_1], "SELECT 'x'"), ManyErrors)  #269 (line in Coconut source)
    assert "not a Role: Guest" in str(error(Role, "SELECT 'Guest'"))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conversion_errors)  #253 (line in Coconut source)


def test_ok() -> None:  #273 (line in Coconut source)
    bad: T.Any = Errors([ValueError("a"),])  #274 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        ((alt)(bad, Ok(1))) == Ok(1) == ((alt)(Ok(1), bad))  #276 (line in Coconut source)
        and len(((alt)(bad, bad)).errors) == 2)  #277 (line in Coconut source)
    assert (  #279 (line in Coconut source)
        bad == Errors([]) != Ok(1)  #280 (line in Coconut source)
        and ((bind)(Ok(1), (lambda x: pure(x + 1)))) == Ok(2) == fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Ok(1)))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ok)  #273 (line in Coconut source)


def test_parameters() -> None:  #285 (line in Coconut source)
    def problem(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #286 (line in Coconut source)
        exc = raised(thunk)  #287 (line in Coconut source)
        assert (isinstance)(exc, FormatError)  #288 (line in Coconut source)
        return str(exc)  #289 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #286 (line in Coconut source)


    assert "contains 2 params, but 1 arguments given" in problem(  #291 (line in Coconut source)
        lambda: one(int, "SELECT ? + ?", 1))  #292 (line in Coconut source)
    assert "Only unnamed '?' query parameters are accepted, ':x' given" in problem(  #294 (line in Coconut source)
        lambda: one(int, "SELECT :x", 1))  #295 (line in Coconut source)
    named = lambda sql, params: with_db(lambda conn: queryNamed(int, conn, sql, params))  #297 (line in Coconut source)
    assert "Unknown named parameter ':y'" in problem(lambda: named("SELECT :x", {":y": 1}))  #298 (line in Coconut source)
    assert "contains 1 params, but 2" in problem(  #299 (line in Coconut source)
        lambda: named("SELECT :x + :x", {":x": 1, ":y": 1}))  #300 (line in Coconut source)
    assert named("SELECT :x + :x + $y", {":x": 1, "$y": 5}) == [7,]  #302 (line in Coconut source)
# these aren't parameters
    tricky = (  #304 (line in Coconut source)
        """SELECT '?', "a?", [b?], /* ? */ ? -- ?\n FROM (SELECT 1 AS "a?", 2 AS [b?])""")  #305 (line in Coconut source)
    assert one(T.Any, tricky, "it''s ?") == ("?", 1, 2, "it''s ?")  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parameters)  #285 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def numbers(conn: Connection) -> IO[T.List[int]]:  #310 (line in Coconut source)
    return _coconut_tail_call_of(query_)(  #310 (line in Coconut source)
        int, conn, "SELECT n FROM t ORDER BY n")  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbers)  #310 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def with_table(action: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> T.Any:  #315 (line in Coconut source)
    return _coconut_tail_call_of(with_db)(  #316 (line in Coconut source)
        lambda conn: (seqM)(execute_(conn, "CREATE TABLE t (n INTEGER PRIMARY KEY)"), action(  #317 (line in Coconut source)
            conn)))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_table)  #315 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def insert(conn: Connection, *ns: int) -> IO[Unit]:  #323 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(  #323 (line in Coconut source)
        lambda n: execute(conn, "INSERT INTO t VALUES (?)", (n,)), ns)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #323 (line in Coconut source)


@pytest.mark.parametrize(  #328 (line in Coconut source)
    "transaction",  #329 (line in Coconut source)
    [withTransaction, withImmediateTransaction, withExclusiveTransaction, withSavepoint])  #330 (line in Coconut source)
def test_transactions(transaction: T.Any) -> None:  #332 (line in Coconut source)
    @do  #333 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #334 (line in Coconut source)
        await insert(conn, 1)  #335 (line in Coconut source)
        await transaction(conn, insert(conn, 2, 3))  #336 (line in Coconut source)
        await IO(  #337 (line in Coconut source)
            lambda: raised(  #338 (line in Coconut source)
                lambda: unIO(  #339 (line in Coconut source)
                    transaction(conn, (seqM)(insert(conn, 4), throwIO(KeyError("no")))))))  #340 (line in Coconut source)
        exc: T.Any = await IO(  #344 (line in Coconut source)
            lambda: raised(lambda: unIO(transaction(conn, insert(conn, 5, 1)))))  #345 (line in Coconut source)
        assert (isinstance)(exc, SQLError) and not conn.connectionHandle.in_transaction  #347 (line in Coconut source)
        return numbers(conn)  #348 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #333 (line in Coconut source)


    assert with_table(go) == [1, 2, 3]  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transactions)  #328 (line in Coconut source)


def test_savepoints_nest() -> None:  #353 (line in Coconut source)
    @do  #354 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #355 (line in Coconut source)
        failing = withSavepoint(conn, (seqM)(insert(conn, 2), throwIO(KeyError("no"))))  #356 (line in Coconut source)
        await withTransaction(conn, (  #357 (line in Coconut source)
            (seqM)(  #359 (line in Coconut source)
            (seqM)(  #360 (line in Coconut source)
            insert(conn, 1),  #358 (line in Coconut source)
            IO(lambda: raised(lambda: unIO(failing)))),  #359 (line in Coconut source)
            withSavepoint(conn, insert(conn, 3)))))  #360 (line in Coconut source)
        return numbers(conn)  #362 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #354 (line in Coconut source)


    assert with_table(go) == [1, 3]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_savepoints_nest)  #353 (line in Coconut source)


def test_what_already_rolled_back() -> None:  #367 (line in Coconut source)
# the error that's raised is the one that ended the transaction, and not one about there being none
    exc = raised(lambda: with_table(lambda conn: withTransaction(conn, (  #369 (line in Coconut source)
        (seqM)(insert(conn, 1), execute_(conn, "INSERT OR ROLLBACK INTO t VALUES (1)"))))))  #370 (line in Coconut source)
    assert (isinstance)(exc, SQLError) and "UNIQUE" in str(exc)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_already_rolled_back)  #367 (line in Coconut source)


def test_folds() -> None:  #375 (line in Coconut source)
    @do  #376 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #377 (line in Coconut source)
        await withTransaction(  #378 (line in Coconut source)
            conn,  #379 (line in Coconut source)
            executeMany(conn, "INSERT INTO t VALUES (?)", ((n,) for n in range(5000))))  #380 (line in Coconut source)
        total = await fold_(int, conn, "SELECT n FROM t", 0, lambda acc, n: pure(acc + n))  #382 (line in Coconut source)
        some = await fold(  #383 (line in Coconut source)
            int,  #384 (line in Coconut source)
            conn,  #385 (line in Coconut source)
            "SELECT n FROM t WHERE n < ?",  #386 (line in Coconut source)
            (3,), [],  #387 (line in Coconut source)
            lambda acc, n: pure([*acc, n]))  #389 (line in Coconut source)
        named = await foldNamed(  #391 (line in Coconut source)
            int,  #392 (line in Coconut source)
            conn,  #393 (line in Coconut source)
            "SELECT n FROM t WHERE n < :m",  #394 (line in Coconut source)
            {":m": 3},  #395 (line in Coconut source)
            0,  #396 (line in Coconut source)
            lambda acc, n: pure(acc + n))  #397 (line in Coconut source)
        return pure((total, some, named))  #399 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #376 (line in Coconut source)


    assert with_table(go) == (sum(range(5000)), [0, 1, 2], 3)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #375 (line in Coconut source)


def test_statements() -> None:  #404 (line in Coconut source)
    @do  #405 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #406 (line in Coconut source)
        await insert(conn, 1, 2, 3)  #407 (line in Coconut source)

        @do  #409 (line in Coconut source)
        async def using(stmt) -> IO[T.Any]:  #410 (line in Coconut source)
            await bindParams(stmt, (1,))  #411 (line in Coconut source)
            rows = [  #412 (line in Coconut source)
                await nextRow(int, stmt),  #413 (line in Coconut source)
                await nextRow(int, stmt),  #414 (line in Coconut source)
                await nextRow(int, stmt)]  #415 (line in Coconut source)
            await reset(stmt)  #417 (line in Coconut source)
            again = await nextRow(int, stmt)  #418 (line in Coconut source)
            other = await withBind(stmt, (2,), nextRow(int, stmt))  #419 (line in Coconut source)
            shape = (await columnCount(stmt), await columnName(stmt, 0))  #420 (line in Coconut source)
            return pure((rows, again, other, shape))  #421 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #409 (line in Coconut source)


        first = await withStatement(  #423 (line in Coconut source)
            conn, "SELECT n AS num FROM t WHERE n > ? ORDER BY n", using)  #424 (line in Coconut source)
        named = await withStatement(  #426 (line in Coconut source)
            conn, "SELECT :x", lambda s: (seqM)(bindNamed(s, {":x": 5}), nextRow(int, s)))  #427 (line in Coconut source)
        return pure((first, named))  #429 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #405 (line in Coconut source)


    first, named = with_table(go)  #431 (line in Coconut source)
    assert (  #432 (line in Coconut source)
        first == ([Just(2), Just(3), nothing], Just(2), Just(3), (1, "num"))  #433 (line in Coconut source)
        and named == Just(5))  #434 (line in Coconut source)
    unbound = raised(  #436 (line in Coconut source)
        lambda: with_db(lambda conn: withStatement(conn, "SELECT ?", lambda s: nextRow(int, s))))  #437 (line in Coconut source)
    assert (isinstance)(unbound, FormatError)  #439 (line in Coconut source)
    assert (  #440 (line in Coconut source)
        (isinstance)(  #444 (line in Coconut source)
        raised(  #441 (line in Coconut source)
            lambda: with_db(lambda conn: withStatement(conn, "SELECT 1", lambda s: columnName(s, 1)))),  #442 (line in Coconut source)
        IndexError))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statements)  #404 (line in Coconut source)


def test_functions() -> None:  #448 (line in Coconut source)
    def shout(text: str, times: int) -> str:  #449 (line in Coconut source)
        return text.upper() + "!" * times  #449 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shout, None, lambda: {"str": lambda: str, "int": lambda: int})  #449 (line in Coconut source)


    @_coconut_tco  #450 (line in Coconut source)
    def maybe_next(n: Maybe[int]) -> Maybe[int]:  #450 (line in Coconut source)
        return _coconut_tail_call_of(fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), n)  #450 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_next, None, lambda: {"Maybe": lambda: Maybe, "int": lambda: int})  #450 (line in Coconut source)


    def longest(*texts: str) -> str:  #451 (line in Coconut source)
        return max(texts, key=len)  #451 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(longest, None, lambda: {"str": lambda: str})  #451 (line in Coconut source)


    @do  #453 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #454 (line in Coconut source)
        calls = await newIORef(0)  #455 (line in Coconut source)

        @_coconut_tco  #457 (line in Coconut source)
        def counted(x: int) -> IO[int]:  #457 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(modifyIORef(calls, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(x))  #457 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"int": lambda: int, "IO": lambda: IO})  #457 (line in Coconut source)


        created = [  #459 (line in Coconut source)
            await createFunction(conn, "shout", shout, deterministic=True),  #460 (line in Coconut source)
            await createFunction(conn, "maybe_next", maybe_next),  #461 (line in Coconut source)
            await createFunction(conn, "longest", longest),  #462 (line in Coconut source)
            await createFunction(conn, "counted", counted)]  #463 (line in Coconut source)
        assert created == [Right(()),] * 4  #465 (line in Coconut source)
        found = await query_(T.Any, conn, """
            SELECT shout('hi', 2), maybe_next(1), maybe_next(NULL), longest('a', 'bcd', 'ef'), counted(7), shout(1, 2)
        """)  #468 (line in Coconut source)
        deleted = await deleteFunction(conn, "shout")  #469 (line in Coconut source)
        assert deleted == Right(())  #470 (line in Coconut source)
        exc: T.Any = await IO(  #471 (line in Coconut source)
            lambda: raised(lambda: unIO(query_(T.Any, conn, "SELECT shout('hi', 2)"))))  #472 (line in Coconut source)
        assert (isinstance)(exc, SQLError)  #474 (line in Coconut source)
        return (fmap)(lambda n: (found, n), readIORef(calls))  #475 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #453 (line in Coconut source)


    assert with_db(go) == ([("HI!!", 2, None, "bcd", 7, None),], 1)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #448 (line in Coconut source)


def test_the_rest(tmp_path: T.Any) -> None:  #480 (line in Coconut source)
    path = str(tmp_path / "x.db")  #481 (line in Coconut source)

    @do  #483 (line in Coconut source)
    async def go() -> IO[T.Any]:  #484 (line in Coconut source)
        conn = await open(path)  #485 (line in Coconut source)
        seen = await newIORef([])  #486 (line in Coconut source)
        await setTrace(conn, Just(lambda sql: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [sql,]}, 2, ())))))  #487 (line in Coconut source)
        await execute_(conn, "CREATE TABLE t (n INTEGER PRIMARY KEY)")  #488 (line in Coconut source)
        await setTrace(conn, nothing)  #489 (line in Coconut source)
        await insert(conn, 41, 42)  #490 (line in Coconut source)
        last = await lastInsertRowId(conn)  #491 (line in Coconut source)
        await close(conn)  #492 (line in Coconut source)
        return (fmap)(lambda sqls: (last, sqls), readIORef(seen))  #493 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #483 (line in Coconut source)


    assert unIO(go()) == (42, ["CREATE TABLE t (n INTEGER PRIMARY KEY)",])  #495 (line in Coconut source)
    assert unIO(withConnection(path, numbers)) == [41, 42]  #496 (line in Coconut source)
    assert (isinstance)(raised(lambda: with_db(lambda conn: execute_(conn, "SELEC 1"))), SQLError)  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_rest)  #480 (line in Coconut source)
