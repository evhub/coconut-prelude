#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x836b3809

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_sqlite.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.SQLite.Simple."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.Control.Exception import throwIO  #8 (line in Coconut source)
from prelude.Control.Monad import mapM_  #9 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Data.Monoid import Sum  #11 (line in Coconut source)
from prelude.Data.Time import Day  #12 (line in Coconut source)
from prelude.Data.Time import UTCTime  #12 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #12 (line in Coconut source)
from prelude.Database.SQLite.Simple import Connection  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import ConversionFailed  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import FormatError  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import NamedParam  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import Only  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import ResultError  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLBlob  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLData  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLError  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLFloat  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLInteger  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLNull  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import SQLText  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import bindNamed  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import bindParams  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import changes  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import close  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import columnCount  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import columnName  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute_  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import executeMany  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import executeNamed  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import field  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import fold  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import fold_  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import foldNamed  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import lastInsertRowId  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import nextRow  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import open  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import query  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import query_  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import queryNamed  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import queryWith_  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import reset  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import setTrace  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import totalChanges  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withBind  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withExclusiveTransaction  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withImmediateTransaction  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withSavepoint  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withStatement  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple import withTransaction  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Field  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import fromField  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import returnError  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import RowParser  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import numFieldsRemaining  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple.Function import createFunction  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Function import deleteFunction  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #23 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import ManyErrors  #23 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #23 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseDay  #24 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseUTCTime  #24 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #25 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToRow import toRow  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)


class _coconut_union_Role(_coconut.union_base):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Admin], _coconut.typing.Type[Member]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Role]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('Admin', 'Member')  #30 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Role'))(_coconut_union_Role)  #30 (line in Coconut source)
class Admin(_coconut_union_Role, _coconut.collections.namedtuple("Admin", ()), _coconut.union_variant):  #31 (line in Coconut source)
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

class Member(_coconut_union_Role, _coconut.collections.namedtuple("Member", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)



if TYPE_CHECKING:  #30 (line in Coconut source)
    Role = Admin | Member  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Role.__union_variants__ = (Admin, Member)  #30 (line in Coconut source)
    _coconut_union_Role.__union__ = _coconut_union_Role  #30 (line in Coconut source)
    Role = _coconut_union_Role  #30 (line in Coconut source)

class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]')])):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: str  #35 (line in Coconut source)
        age: int  #35 (line in Coconut source)
        email: Maybe[str]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #35 (line in Coconut source)
class Address(_coconut.typing.NamedTuple("Address", [("street", 'str'), ("city", 'str')])):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('street', 'city')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        street: str  #36 (line in Coconut source)
        city: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, city,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'city'))  #36 (line in Coconut source)
class Home(_coconut.typing.NamedTuple("Home", [("user", 'User'), ("address", 'Maybe[Address]')])):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('user', 'address')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        user: User  #37 (line in Coconut source)
        address: Maybe[Address]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, address,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'address'))  #37 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #39 (line in Coconut source)



class Color(_coconut.typing.NamedTuple("Color", [("red", 'int'), ("green", 'int'), ("blue", 'int')])):  #42 (line in Coconut source)
    """Stored as #rrggbb."""  #43 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        red: int  #42 (line in Coconut source)
        green: int  #42 (line in Coconut source)
        blue: int  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __toSQLData__(self) -> SQLData:  #44 (line in Coconut source)
        return _coconut_tail_call_of(SQLText)(f"#{self.red:02x}{self.green:02x}{self.blue:02x}")  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __fromField__(f: Field) -> T.Any:  #47 (line in Coconut source)
        _coconut_case_match_to_0 = f.result  #48 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #49 (line in Coconut source)
            text = _coconut_sentinel  #49 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SQLText):  #49 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SQLText, 'SQLText', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[0]  #49 (line in Coconut source)
                _coconut_case_match_check_0 = True  #49 (line in Coconut source)
        if _coconut_case_match_check_0:  #49 (line in Coconut source)
            text = _coconut_match_set_name_text  #49 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(text) == 7):  #49 (line in Coconut source)
            _coconut_case_match_check_0 = False  #49 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                assert len(text) == 7  #49 (line in Coconut source)
            return _coconut_tail_call_of(Ok)(Color(*[int(text[i:i + 2], 16) for i in (1, 3, 5)]))  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
            return _coconut_tail_call_of(returnError)(ConversionFailed, f, "not a color", Color)  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #52 (line in Coconut source)

class Backwards(_coconut.typing.NamedTuple("Backwards", [("first", 'str'), ("second", 'str')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('first', 'second')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        first: str  #55 (line in Coconut source)
        second: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __fromRow__() -> RowParser[T.Any]:  #57 (line in Coconut source)
        def _coconut_lambda_0(b: T.Any, a: T.Any):  #58 (line in Coconut source)
            return Backwards(a, b)  #58 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #57 (line in Coconut source)
            lambda: {"T": lambda: T})  #58 (line in Coconut source)



        return _coconut_tail_call_of(liftA2)((_coconut_lambda_0)  #57 (line in Coconut source)
            , field(str), field(str))  #58 (line in Coconut source)


    def __toRow__(self) -> T.List[SQLData]:  #61 (line in Coconut source)
        return [toField(self.second), toField(self.first)]  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def with_db(action: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> T.Any:  #64 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withConnection(":memory:", action))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_db)  #64 (line in Coconut source)


def one(tp: T.Any, sql: str, *params: T.Any) -> T.Any:  #67 (line in Coconut source)
    """The first row of a query without tables."""  #68 (line in Coconut source)
    return with_db(lambda conn: query(tp, conn, sql, params))[0]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one)  #67 (line in Coconut source)


def test_users() -> None:  #72 (line in Coconut source)
    @do  #73 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #74 (line in Coconut source)
        await execute_(conn, "CREATE TABLE users (name TEXT, age INTEGER, email TEXT)")  #75 (line in Coconut source)
        await execute(conn, "INSERT INTO users VALUES (?, ?, ?)", User("Ada", 36, nothing))  #76 (line in Coconut source)
        await executeMany(conn, "INSERT INTO users VALUES (?, ?, ?)", [User("Bo", 7, Just("bo@x")), ("Cy", 41, None)])  #77 (line in Coconut source)
        adults = await query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))  #78 (line in Coconut source)
        n = await query_(int, conn, "SELECT count(*) FROM users")  #79 (line in Coconut source)
        named = await queryNamed(str, conn, "SELECT name FROM users WHERE age = :age", {":age": 7})  #80 (line in Coconut source)
        await executeNamed(conn, "DELETE FROM users WHERE name = @name", [NamedParam("@name", "Bo"),])  #81 (line in Coconut source)
        return liftA2(lambda *xs: (adults, n, named, *xs), changes(conn), totalChanges(conn))  #82 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #73 (line in Coconut source)


    assert with_db(go) == ([User("Ada", 36, nothing), User("Cy", 41, nothing)], [3,], ["Bo",], 1, 4)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_users)  #72 (line in Coconut source)


def test_fields() -> None:  #87 (line in Coconut source)
    noon = UTCTime(fromGregorian(2020, 1, 2), secondsToDiffTime(12 * 60 * 60))  #88 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #89 (line in Coconut source)
    values: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #89 (line in Coconut source)
        (int, 5), (float, 2.5), (str, "it's"), (bytes, b"\0x"), (bool, True), (Maybe[int], nothing), (Maybe[int], Just(3)),  #90 (line in Coconut source)
        (Day, fromGregorian(1999, 12, 31)), (UTCTime, noon), (Sum[int], Sum(3)), (Role, Admin()), (Color, Color(1, 2, 255)),  #91 (line in Coconut source)
        (Only[str], Only("x")), (SQLData, SQLFloat(1.5)), (SQLData, SQLNull()), (T.Optional[str], None), (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_0], "x")]  #92 (line in Coconut source)
    assert [one(tp, "SELECT ?", x) for tp, x in values] == [x for _, x in values]  #94 (line in Coconut source)
    assert one(T.Any, "SELECT 1, 'a', NULL, x'00', 1.5") == (1, "a", None, b"\0", 1.5)  #95 (line in Coconut source)
    assert one(float, "SELECT 2") == 2.0  #96 (line in Coconut source)
    assert [toField(x) for x in (Just("a"), nothing, True, Color(0, 0, 0), SQLBlob(b""))] == [  #97 (line in Coconut source)
        SQLText("a"), SQLNull(), SQLInteger(1), SQLText("#000000"), SQLBlob(b"")]  #98 (line in Coconut source)
    assert (isinstance)(raised(lambda: toField([1,])), TypeError) and (isinstance)(raised(lambda: toRow("abc")), TypeError)  #100 (line in Coconut source)
    assert (isinstance)(raised(lambda: fromField(complex)), TypeError)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fields)  #87 (line in Coconut source)


def test_times() -> None:  #104 (line in Coconut source)
    texts = ["2020-01-02 03:04:05", "2020-01-02T03:04:05Z", "2020-01-02 05:04:05+02:00", "2020-01-02 03:04:05.000"]  #105 (line in Coconut source)
    assert len({repr(parseUTCTime(text)) for text in texts}) == 1  #106 (line in Coconut source)
    assert (isinstance)(parseUTCTime("2020-01-02 03:04"), Right)  #107 (line in Coconut source)
    assert (isinstance)(parseUTCTime("yesterday"), Left) and (isinstance)(parseDay("2020-13-01"), Left)  #108 (line in Coconut source)
# as SQLite's own functions see them
    assert one(Day, "SELECT date(?, '+1 day')", parseUTCTime(texts[0]).x) == fromGregorian(2020, 1, 3)  #110 (line in Coconut source)
    assert one(UTCTime, "SELECT datetime('2020-01-02', '+1 hour')") == parseUTCTime("2020-01-02 01:00:00").x  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #104 (line in Coconut source)


def test_rows_of_rows() -> None:  #114 (line in Coconut source)
    sql = "SELECT 'Ada', 36, NULL, 'Main St', 'York' UNION ALL SELECT 'Bo', 7, 'bo@x', NULL, NULL ORDER BY 1"  #115 (line in Coconut source)
    ada, bo = User("Ada", 36, nothing), User("Bo", 7, Just("bo@x"))  #116 (line in Coconut source)
    assert with_db(lambda conn: query_(Home, conn, sql)) == [Home(ada, Just(Address("Main St", "York"))), Home(bo, nothing)]  #117 (line in Coconut source)
    assert one(Pair, "SELECT ?, ?", (1, "a")) == (1, "a")  #118 (line in Coconut source)
    assert toRow((ada, (1, "x"), Just(2))) == [  #119 (line in Coconut source)
        SQLText("Ada"), SQLInteger(36), SQLNull(), SQLInteger(1), SQLText("x"), SQLInteger(2)]  #120 (line in Coconut source)
    assert one(T.List[int], "SELECT 1, 2, 3") == [1, 2, 3] and one(T.Tuple[int, ...], "SELECT 1, 2") == (1, 2)  #122 (line in Coconut source)
    assert one(Backwards, "SELECT ?, ?", Backwards("a", "b")) == Backwards("a", "b")  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rows_of_rows)  #114 (line in Coconut source)


def test_row_parsers() -> None:  #126 (line in Coconut source)
    either_way = (alt)(fmap(str, field(int)), field(str))  #127 (line in Coconut source)
    assert with_db(lambda conn: queryWith_(liftA2((_coconut_comma_op), either_way, either_way), conn, "SELECT 1, 'a'")) == [("1", "a"),]  #128 (line in Coconut source)
    counting: RowParser = (bind)(field(str), (lambda name: (bind)(numFieldsRemaining, (lambda n: (  #129 (line in Coconut source)
        fmap(lambda xs: (name, n, xs), field(int)) if n == 1 else pure((name, n, 0)))))))  #130 (line in Coconut source)
    assert with_db(lambda conn: queryWith_(counting, conn, "SELECT 'x', 5")) == [("x", 1, 5),]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_row_parsers)  #126 (line in Coconut source)


def test_conversion_errors() -> None:  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def error(tp: T.Any, sql: str) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(raised)(lambda: one(tp, sql))  #136 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error, None, lambda: {"T": lambda: T, "str": lambda: str})  #136 (line in Coconut source)


    exc = error(int, "SELECT 'x'")  #138 (line in Coconut source)
    assert (isinstance)(exc, ConversionFailed) and (isinstance)(exc, ResultError)  #139 (line in Coconut source)
    assert (exc.errSQLType, exc.errHaskellType, exc.errMessage) == ("TEXT", "int", "need an int")  #140 (line in Coconut source)
    assert "2 values" in str(error(int, "SELECT 1, 2")) and "at least 3 slots" in str(error(User, "SELECT 'a', 1"))  #141 (line in Coconut source)
    assert "bool must be 0 or 1" in str(error(bool, "SELECT 2")) and "not a color" in str(error(Color, "SELECT 'x'"))  #142 (line in Coconut source)
    assert (isinstance)(error(int, "SELECT NULL"), ConversionFailed)  #143 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, bytes]  #144 (line in Coconut source)
    assert (isinstance)(error(_coconut.Annotated['_coconut.typing.Union[int, bytes]', _coconut_type_expr_1], "SELECT 'x'"), ManyErrors)  #144 (line in Coconut source)
    assert "not a Role: Guest" in str(error(Role, "SELECT 'Guest'"))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conversion_errors)  #135 (line in Coconut source)


def test_ok() -> None:  #148 (line in Coconut source)
    bad: T.Any = Errors([ValueError("a"),])  #149 (line in Coconut source)
    assert ((alt)(bad, Ok(1))) == Ok(1) == ((alt)(Ok(1), bad)) and len(((alt)(bad, bad)).errors) == 2  #150 (line in Coconut source)
    assert bad == Errors([]) != Ok(1) and ((bind)(Ok(1), (lambda x: pure(x + 1)))) == Ok(2) == fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Ok(1))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ok)  #148 (line in Coconut source)


def test_parameters() -> None:  #154 (line in Coconut source)
    def problem(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #155 (line in Coconut source)
        exc = raised(thunk)  #156 (line in Coconut source)
        assert (isinstance)(exc, FormatError)  #157 (line in Coconut source)
        return str(exc)  #158 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #155 (line in Coconut source)


    assert "contains 2 params, but 1 arguments given" in problem(lambda: one(int, "SELECT ? + ?", 1))  #160 (line in Coconut source)
    assert "Only unnamed '?' query parameters are accepted, ':x' given" in problem(lambda: one(int, "SELECT :x", 1))  #161 (line in Coconut source)
    named = lambda sql, params: with_db(lambda conn: queryNamed(int, conn, sql, params))  #162 (line in Coconut source)
    assert "Unknown named parameter ':y'" in problem(lambda: named("SELECT :x", {":y": 1}))  #163 (line in Coconut source)
    assert "contains 1 params, but 2" in problem(lambda: named("SELECT :x + :x", {":x": 1, ":y": 1}))  #164 (line in Coconut source)
    assert named("SELECT :x + :x + $y", {":x": 1, "$y": 5}) == [7,]  #165 (line in Coconut source)
# these aren't parameters
    tricky = """SELECT '?', "a?", [b?], /* ? */ ? -- ?\n FROM (SELECT 1 AS "a?", 2 AS [b?])"""  #167 (line in Coconut source)
    assert one(T.Any, tricky, "it''s ?") == ("?", 1, 2, "it''s ?")  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parameters)  #154 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def numbers(conn: Connection) -> IO[T.List[int]]:  #171 (line in Coconut source)
    return _coconut_tail_call_of(query_)(int, conn, "SELECT n FROM t ORDER BY n")  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbers)  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def with_table(action: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> T.Any:  #174 (line in Coconut source)
    return _coconut_tail_call_of(with_db)(lambda conn: (seqM)(execute_(conn, "CREATE TABLE t (n INTEGER PRIMARY KEY)"), action(conn)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_table)  #174 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def insert(conn: Connection, *ns: int) -> IO[Unit]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda n: execute(conn, "INSERT INTO t VALUES (?)", (n,)), ns)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #178 (line in Coconut source)


@pytest.mark.parametrize(  #181 (line in Coconut source)
    "transaction", [withTransaction, withImmediateTransaction, withExclusiveTransaction, withSavepoint])  #182 (line in Coconut source)
def test_transactions(transaction: T.Any) -> None:  #184 (line in Coconut source)
    @do  #185 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #186 (line in Coconut source)
        await insert(conn, 1)  #187 (line in Coconut source)
        await transaction(conn, insert(conn, 2, 3))  #188 (line in Coconut source)
        await IO(lambda: raised(lambda: unIO(transaction(conn, (seqM)(insert(conn, 4), throwIO(KeyError("no")))))))  #189 (line in Coconut source)
        exc: T.Any = await IO(lambda: raised(lambda: unIO(transaction(conn, insert(conn, 5, 1)))))  #190 (line in Coconut source)
        assert (isinstance)(exc, SQLError) and not conn.connectionHandle.in_transaction  #191 (line in Coconut source)
        return numbers(conn)  #192 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #185 (line in Coconut source)


    assert with_table(go) == [1, 2, 3]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transactions)  #181 (line in Coconut source)


def test_savepoints_nest() -> None:  #197 (line in Coconut source)
    @do  #198 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #199 (line in Coconut source)
        failing = withSavepoint(conn, (seqM)(insert(conn, 2), throwIO(KeyError("no"))))  #200 (line in Coconut source)
        await withTransaction(conn, (  #201 (line in Coconut source)
            (seqM)((seqM)(insert(conn, 1), IO(lambda: raised(lambda: unIO(failing)))), withSavepoint(conn, insert(conn, 3)))))  #202 (line in Coconut source)
        return numbers(conn)  #204 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #198 (line in Coconut source)


    assert with_table(go) == [1, 3]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_savepoints_nest)  #197 (line in Coconut source)


def test_what_already_rolled_back() -> None:  #209 (line in Coconut source)
# the error that's raised is the one that ended the transaction, and not one about there being none
    exc = raised(lambda: with_table(lambda conn: withTransaction(conn, (  #211 (line in Coconut source)
        (seqM)(insert(conn, 1), execute_(conn, "INSERT OR ROLLBACK INTO t VALUES (1)"))))))  #212 (line in Coconut source)
    assert (isinstance)(exc, SQLError) and "UNIQUE" in str(exc)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_already_rolled_back)  #209 (line in Coconut source)


def test_folds() -> None:  #217 (line in Coconut source)
    @do  #218 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #219 (line in Coconut source)
        await withTransaction(conn, executeMany(conn, "INSERT INTO t VALUES (?)", ((n,) for n in range(5000))))  #220 (line in Coconut source)
        total = await fold_(int, conn, "SELECT n FROM t", 0, lambda acc, n: pure(acc + n))  #221 (line in Coconut source)
        some = await fold(int, conn, "SELECT n FROM t WHERE n < ?", (3,), [], lambda acc, n: pure([*acc, n]))  #222 (line in Coconut source)
        named = await foldNamed(int, conn, "SELECT n FROM t WHERE n < :m", {":m": 3}, 0, lambda acc, n: pure(acc + n))  #223 (line in Coconut source)
        return pure((total, some, named))  #224 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #218 (line in Coconut source)


    assert with_table(go) == (sum(range(5000)), [0, 1, 2], 3)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #217 (line in Coconut source)


def test_statements() -> None:  #229 (line in Coconut source)
    @do  #230 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #231 (line in Coconut source)
        await insert(conn, 1, 2, 3)  #232 (line in Coconut source)

        @do  #234 (line in Coconut source)
        async def using(stmt) -> IO[T.Any]:  #235 (line in Coconut source)
            await bindParams(stmt, (1,))  #236 (line in Coconut source)
            rows = [await nextRow(int, stmt), await nextRow(int, stmt), await nextRow(int, stmt)]  #237 (line in Coconut source)
            await reset(stmt)  #238 (line in Coconut source)
            again = await nextRow(int, stmt)  #239 (line in Coconut source)
            other = await withBind(stmt, (2,), nextRow(int, stmt))  #240 (line in Coconut source)
            shape = (await columnCount(stmt), await columnName(stmt, 0))  #241 (line in Coconut source)
            return pure((rows, again, other, shape))  #242 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #234 (line in Coconut source)


        first = await withStatement(conn, "SELECT n AS num FROM t WHERE n > ? ORDER BY n", using)  #244 (line in Coconut source)
        named = await withStatement(conn, "SELECT :x", lambda s: (seqM)(bindNamed(s, {":x": 5}), nextRow(int, s)))  #245 (line in Coconut source)
        return pure((first, named))  #246 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #230 (line in Coconut source)


    first, named = with_table(go)  #248 (line in Coconut source)
    assert first == ([Just(2), Just(3), nothing], Just(2), Just(3), (1, "num")) and named == Just(5)  #249 (line in Coconut source)
    unbound = raised(lambda: with_db(lambda conn: withStatement(conn, "SELECT ?", lambda s: nextRow(int, s))))  #250 (line in Coconut source)
    assert (isinstance)(unbound, FormatError)  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        (isinstance)(raised(lambda: with_db(lambda conn: withStatement(conn, "SELECT 1", lambda s: columnName(s, 1)))), IndexError))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statements)  #229 (line in Coconut source)


def test_functions() -> None:  #257 (line in Coconut source)
    def shout(text: str, times: int) -> str:  #258 (line in Coconut source)
        return text.upper() + "!" * times  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shout, None, lambda: {"str": lambda: str, "int": lambda: int})  #258 (line in Coconut source)


    @_coconut_tco  #259 (line in Coconut source)
    def maybe_next(n: Maybe[int]) -> Maybe[int]:  #259 (line in Coconut source)
        return _coconut_tail_call_of(fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), n)  #259 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_next, None, lambda: {"Maybe": lambda: Maybe, "int": lambda: int})  #259 (line in Coconut source)


    def longest(*texts: str) -> str:  #260 (line in Coconut source)
        return max(texts, key=len)  #260 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(longest, None, lambda: {"str": lambda: str})  #260 (line in Coconut source)


    @do  #262 (line in Coconut source)
    async def go(conn: Connection) -> IO[T.Any]:  #263 (line in Coconut source)
        calls = await newIORef(0)  #264 (line in Coconut source)

        @_coconut_tco  #266 (line in Coconut source)
        def counted(x: int) -> IO[int]:  #266 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(modifyIORef(calls, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(x))  #266 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"int": lambda: int, "IO": lambda: IO})  #266 (line in Coconut source)


        created = [  #268 (line in Coconut source)
            await createFunction(conn, "shout", shout, deterministic=True),  #269 (line in Coconut source)
            await createFunction(conn, "maybe_next", maybe_next),  #270 (line in Coconut source)
            await createFunction(conn, "longest", longest),  #271 (line in Coconut source)
            await createFunction(conn, "counted", counted)]  #272 (line in Coconut source)
        assert created == [Right(()),] * 4  #274 (line in Coconut source)
        found = await query_(T.Any, conn, """
            SELECT shout('hi', 2), maybe_next(1), maybe_next(NULL), longest('a', 'bcd', 'ef'), counted(7), shout(1, 2)
        """)  #277 (line in Coconut source)
        deleted = await deleteFunction(conn, "shout")  #278 (line in Coconut source)
        assert deleted == Right(())  #279 (line in Coconut source)
        exc: T.Any = await IO(lambda: raised(lambda: unIO(query_(T.Any, conn, "SELECT shout('hi', 2)"))))  #280 (line in Coconut source)
        assert (isinstance)(exc, SQLError)  #281 (line in Coconut source)
        return (fmap)(lambda n: (found, n), readIORef(calls))  #282 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #262 (line in Coconut source)


    assert with_db(go) == ([("HI!!", 2, None, "bcd", 7, None),], 1)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #257 (line in Coconut source)


def test_the_rest(tmp_path: T.Any) -> None:  #287 (line in Coconut source)
    path = str(tmp_path / "x.db")  #288 (line in Coconut source)

    @do  #290 (line in Coconut source)
    async def go() -> IO[T.Any]:  #291 (line in Coconut source)
        conn = await open(path)  #292 (line in Coconut source)
        seen = await newIORef([])  #293 (line in Coconut source)
        await setTrace(conn, Just(lambda sql: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [sql,]}, 2, ())))))  #294 (line in Coconut source)
        await execute_(conn, "CREATE TABLE t (n INTEGER PRIMARY KEY)")  #295 (line in Coconut source)
        await setTrace(conn, nothing)  #296 (line in Coconut source)
        await insert(conn, 41, 42)  #297 (line in Coconut source)
        last = await lastInsertRowId(conn)  #298 (line in Coconut source)
        await close(conn)  #299 (line in Coconut source)
        return (fmap)(lambda sqls: (last, sqls), readIORef(seen))  #300 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #290 (line in Coconut source)


    assert unIO(go()) == (42, ["CREATE TABLE t (n INTEGER PRIMARY KEY)",])  #302 (line in Coconut source)
    assert unIO(withConnection(path, numbers)) == [41, 42]  #303 (line in Coconut source)
    assert (isinstance)(raised(lambda: with_db(lambda conn: execute_(conn, "SELEC 1"))), SQLError)  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_rest)  #287 (line in Coconut source)
