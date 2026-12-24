#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc13d03fe

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_persist.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Persist and Database.Persist.Sqlite."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import sqlite3  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)
from fractions import Fraction  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import sequence  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Conduit import runConduit  #13 (line in Coconut source)
from prelude.Conduit import sinkList  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #15 (line in Coconut source)
from prelude.Control.Lens import set_  #16 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #17 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #18 (line in Coconut source)
from prelude.Data.Aeson import encode  #18 (line in Coconut source)
from prelude.Data.Monoid import Sum  #19 (line in Coconut source)
from prelude.Data.Time import Day  #20 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #20 (line in Coconut source)
from prelude.Data.Time import UTCTime  #20 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #20 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDouble  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #21 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3d_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U21_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3e_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3e_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U2d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2f_U3c_U2d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U7c_U7c_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2b_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2d_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2a_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2f_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  #46 (line in Coconut source)
from prelude.Database.Persist.Types import Cascade  #46 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  #46 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #46 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  #46 (line in Coconut source)
from prelude.Database.Persist.Types import SetNull  #46 (line in Coconut source)
from prelude.Text.Show import show  #47 (line in Coconut source)
from prelude.tests.helpers import raised  #48 (line in Coconut source)
from prelude.Database.Persist.Sqlite import count  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import belongsTo  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import belongsToJust  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkForeignKeys  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkUnique  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkUniqueUpdateable  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import ConnectionPool  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import delete  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import deleteBy  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import deleteWhereCount  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import derivePersistField  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Entity  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entity  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entityDef  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entityFields  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import exists  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import existsBy  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import fieldLens  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import ForeignKeyViolation  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import fromPersistValue  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import get  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getBy  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getJust  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getMany  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insert  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insert_  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertBy  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertEntity  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertEntityMany  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertKey  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertMany  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertMany_  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertRecord  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertUnique  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Key  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import migrate  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import migrateModels  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import mkSqliteConnectionInfo  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import onlyUnique  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import OnlyUniqueException  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import PersistForeignConstraintUnmet  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import PersistUnsafeMigrationException  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import putMany  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawExecute  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawExecuteCount  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawQuery  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawSql  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import replace  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import replaceUnique  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import repsert  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import repsertMany  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import retryOnBusy  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runMigrationSilent  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runMigrationUnsafeQuiet  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlConn  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqliteInfo  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlPool  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlPoolWithIsolation  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectFirst  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectKeysList  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectList  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectSource  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Serializable  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import setConnLogFunc  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Single  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import SqlPersistT  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import sqlType  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import toDatabaseName  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import toPersistValue  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import transactionSave  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import transactionUndo  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import unique  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import updateGet  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import updateWhereCount  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import upsert  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import waitForDatabase  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import withSqliteConnInfo  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import withSqlitePool  #49 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green]], ...]]'  #132 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green')  #132 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #132 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ()  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ()  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)



if TYPE_CHECKING:  #132 (line in Coconut source)
    Color = Red | Green  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green)  #132 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #132 (line in Coconut source)
    Color = _coconut_union_Color  #132 (line in Coconut source)

class Address(_coconut.typing.NamedTuple("Address", [("street", 'str'), ("number", 'int')])):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('street', 'number')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        street: str  #137 (line in Coconut source)
        number: int  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, number,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'number'))  #137 (line in Coconut source)


@entity(unique=[("name",),])  #140 (line in Coconut source)
class Person(_coconut.typing.NamedTuple("Person", [("name", 'str'), ("age", 'Maybe[int]'), ("score", 'float')])):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('name', 'age', 'score')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        name: str  #141 (line in Coconut source)
        age: Maybe[int]  #141 (line in Coconut source)
        score: float  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, score,) = _coconut.data_field_getters(3)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    def __new__(cls, name: str, age: Maybe[int], score: float=0.0):  #141 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, age, score))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #141 (line in Coconut source)
        _field_defaults = {"score": __new__.__defaults__[0]}  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'score'))  #141 (line in Coconut source)


@entity(onDelete={"author": Cascade(), "editor": SetNull()})  #144 (line in Coconut source)
class BlogPost(_coconut.typing.NamedTuple("BlogPost", [("title", 'str'), ("author", 'Key[Person]'), ("editor", 'Maybe[Key[Person]]')])):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('title', 'author', 'editor')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        title: str  #145 (line in Coconut source)
        author: Key[Person]  #145 (line in Coconut source)
        editor: Maybe[Key[Person]]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, author, editor,) = _coconut.data_field_getters(3)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    def __new__(cls, title: str, author: Key[Person], editor: Maybe[Key[Person]]=nothing):  #145 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, author, editor))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #145 (line in Coconut source)
        _field_defaults = {"editor": __new__.__defaults__[0]}  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'author', 'editor'))  #145 (line in Coconut source)


@entity(primary=["course", "student"])  #148 (line in Coconut source)
class Grade(_coconut.typing.NamedTuple("Grade", [("course", 'str'), ("student", 'int'), ("mark", 'float')])):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('course', 'student', 'mark')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        course: str  #149 (line in Coconut source)
        student: int  #149 (line in Coconut source)
        mark: float  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (course, student, mark,) = _coconut.data_field_getters(3)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('course', 'student', 'mark'))  #149 (line in Coconut source)


@entity(primary=["code",], table="countries", columns={"code": "iso"})  #152 (line in Coconut source)
class Country(_coconut.typing.NamedTuple("Country", [("code", 'str'), ("title", 'str')])):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('code', 'title')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        code: str  #153 (line in Coconut source)
        title: str  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, title,) = _coconut.data_field_getters(2)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'title'))  #153 (line in Coconut source)


class Everything(_coconut.typing.NamedTuple("Everything", [("flag", 'bool'), ("day", 'Day'), ("color", 'Color'), ("home", 'Address'), ("tags", 'T.List[str]'), ("counts", 'T.Dict[str, int]'), ("total", 'Sum[int]'), ("raw", 'bytes'), ("text", '_coconut.typing.Optional[str]')])):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('flag', 'day', 'color', 'home', 'tags', 'counts', 'total', 'raw', 'text')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        flag: bool  #156 (line in Coconut source)
        day: Day  #156 (line in Coconut source)
        color: Color  #156 (line in Coconut source)
        home: Address  #156 (line in Coconut source)
        tags: T.List[str]  #156 (line in Coconut source)
        counts: T.Dict[str, int]  #156 (line in Coconut source)
        total: Sum[int]  #156 (line in Coconut source)
        raw: bytes  #156 (line in Coconut source)
        text: _coconut.typing.Optional[str]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flag, day, color, home, tags, counts, total, raw, text,) = _coconut.data_field_getters(9)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flag', 'day', 'color', 'home', 'tags', 'counts', 'total', 'raw', 'text'))  #156 (line in Coconut source)


P = entityFields(Person)  #169 (line in Coconut source)
B = entityFields(BlogPost)  #170 (line in Coconut source)
G = entityFields(Grade)  #171 (line in Coconut source)
MODELS = [Person, BlogPost, Grade, Country, Everything]  #172 (line in Coconut source)
ann, bob, cy = (  #173 (line in Coconut source)
    Person("Ann", Just(30), 1.5),  #174 (line in Coconut source)
    Person("Bob", nothing, 2.5),  #175 (line in Coconut source)
    Person("Cy", Just(10), 3.5))  #176 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def run(action: SqlPersistT[_coconut_typevar_A_0], *setup: SqlPersistT[T.Any]) -> _coconut_typevar_A_0:  #180 (line in Coconut source)
    """Runs an action on a new database in memory, that has all of the tables."""  #181 (line in Coconut source)
    migration: SqlPersistT[T.Any] = runMigrationSilent(migrateModels(MODELS))  #182 (line in Coconut source)
    before: SqlPersistT[T.Any] = reduce(  #183 (line in Coconut source)
        lambda m, step: m.__bind__(lambda _: step), setup, migration)  #184 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSqlite(":memory:", before.__bind__(lambda _: action)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #180 (line in Coconut source)


people: SqlPersistT[Unit] = insertMany_([ann, bob, cy])  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #195 (line in Coconut source)
    MaybeInt = _coconut.TypeAliasType("MaybeInt", 'Maybe[int]')  # type: _coconut.typing.TypeAlias  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    MaybeInt = _coconut_type_alias('MaybeInt', 'Maybe[int]', _coconut.globals())  #195 (line in Coconut source)

if TYPE_CHECKING:  #196 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #196 (line in Coconut source)

if TYPE_CHECKING:  #197 (line in Coconut source)
    Ints = _coconut.TypeAliasType("Ints", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    Ints = _coconut_type_alias('Ints', 'T.List[int]', _coconut.globals())  #197 (line in Coconut source)



_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #200 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #200 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #200 (line in Coconut source)
_coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #200 (line in Coconut source)
@pytest.mark.parametrize("tp, x", [  #200 (line in Coconut source)
    (int, 3),  #201 (line in Coconut source)
    (float, 2.5),  #202 (line in Coconut source)
    (str, "é"),  #203 (line in Coconut source)
    (bytes, b"\x00\xff"),  #204 (line in Coconut source)
    (bool, True),  #205 (line in Coconut source)
    (Fraction, Fraction(2, 3)),  #206 (line in Coconut source)
    (Color, Green()), (Address, Address("Main St", 3)), (Sum[int], Sum(4)),  #207 (line in Coconut source)
    (MaybeInt, Just(3)),  #208 (line in Coconut source)
    (MaybeInt, nothing),  #209 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_0], None), (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_1]  #210 (line in Coconut source)
    , 3),  #211 (line in Coconut source)
    (Pair, (1, "a")),  #212 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_2], 3), (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_3]  #213 (line in Coconut source)
    , "b"),  #214 (line in Coconut source)
    (Ints, [1, 2]),  #215 (line in Coconut source)
    (T.Dict[str, int], {"a": 1}),  #216 (line in Coconut source)
    (TimeOfDay, TimeOfDay(12, 30, 15)),  #217 (line in Coconut source)
    (UTCTime, UTCTime(fromGregorian(2024, 2, 29), secondsToDiffTime(3600))),  #218 (line in Coconut source)
    (Key[Person], Key(Person, 3)), (Key[Grade], Key(Grade, ("math", 2)))])  #219 (line in Coconut source)
def test_values(tp: T.Any, x: T.Any) -> None:  #221 (line in Coconut source)
    assert fromPersistValue(tp, toPersistValue(x)) == Right(x)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #200 (line in Coconut source)


def test_wrong_values() -> None:  #225 (line in Coconut source)
    assert [(isinstance)(fromPersistValue(tp, x), Left) for tp, x in [  #226 (line in Coconut source)
        (int, PersistText("a")),  #227 (line in Coconut source)
        (int, PersistNull()),  #228 (line in Coconut source)
        (int, PersistDouble(1.5)),  #229 (line in Coconut source)
        (str, PersistNull()),  #230 (line in Coconut source)
        (Color, PersistText("Blue")),  #231 (line in Coconut source)
        (Ints, PersistText("[")),  #232 (line in Coconut source)
        (Key[Grade], PersistInt64(1))]] == [True,  #233 (line in Coconut source)
        ] * 7  #234 (line in Coconut source)
    assert (  #235 (line in Coconut source)
        "expected integer from database"  #236 (line in Coconut source)
        in T.cast(T.Any, fromPersistValue(int, PersistText("a"))).x)  #237 (line in Coconut source)
# what SQLite gives for a bool or a float
    assert [fromPersistValue(bool, PersistInt64(1)), fromPersistValue(float, PersistInt64(1))] == [  #240 (line in Coconut source)
        Right(True), Right(1.0)]  #241 (line in Coconut source)
    parse = persistParser(MaybeInt)  #243 (line in Coconut source)
    assert [parse(PersistNull()), parse(PersistInt64(1))] == [  #244 (line in Coconut source)
        Right(nothing), Right(Just(1))]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_values)  #225 (line in Coconut source)


def test_sql_types() -> None:  #249 (line in Coconut source)
    assert [str(show(sqlType(tp))) for tp in (int, str, bool, float, bytes, MaybeInt, Key[Person], Ints)] == [  #250 (line in Coconut source)
        "SqlInt64",  #251 (line in Coconut source)
        "SqlString",  #252 (line in Coconut source)
        "SqlBool",  #253 (line in Coconut source)
        "SqlReal",  #254 (line in Coconut source)
        "SqlBlob",  #255 (line in Coconut source)
        "SqlInt64",  #256 (line in Coconut source)
        "SqlInt64",  #257 (line in Coconut source)
        "SqlString"]  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sql_types)  #249 (line in Coconut source)


@derivePersistField  #262 (line in Coconut source)
class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('x', 'y')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        x: int  #263 (line in Coconut source)
        y: int  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #263 (line in Coconut source)


def test_derived() -> None:  #266 (line in Coconut source)
    assert toPersistValue(Point(1, 2)) == PersistText("Point 1 2")  #267 (line in Coconut source)
    assert fromPersistValue(Point, PersistText("Point 1 2")) == Right(Point(1, 2))  #268 (line in Coconut source)
    assert (isinstance)(fromPersistValue(Point, PersistText("Point 1")), Left)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derived)  #266 (line in Coconut source)


def test_every_kind_of_column() -> None:  #272 (line in Coconut source)
    row = Everything(  #273 (line in Coconut source)
        True,  #274 (line in Coconut source)
        fromGregorian(2024, 2, 29),  #275 (line in Coconut source)
        Red(),  #276 (line in Coconut source)
        Address("A", 1),  #277 (line in Coconut source)
        ["x", "y"],  #278 (line in Coconut source)
        {"a": 1},  #279 (line in Coconut source)
        Sum(3),  #280 (line in Coconut source)
        b"\x01",  #281 (line in Coconut source)
        None)  #282 (line in Coconut source)
    assert run(insert(row).__bind__(get)) == Just(row)  #284 (line in Coconut source)


# Entities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_every_kind_of_column)  #272 (line in Coconut source)


def test_definitions() -> None:  #290 (line in Coconut source)
    definition = entityDef(BlogPost)  #291 (line in Coconut source)
    assert (definition.entityDB, [field.fieldDB for field in definition.entityFields]) == (  #292 (line in Coconut source)
        "blog_post", ["title", "author", "editor"])  #293 (line in Coconut source)
    assert [field.fieldReference for field in definition.entityFields] == [  #295 (line in Coconut source)
        nothing, Just(Person), Just(Person)]  #296 (line in Coconut source)
    assert [show(P.age), show(P.Id), show(Key(Person, 1)), show(Just(Key(Grade, ("a", 1))))] == [  #298 (line in Coconut source)
        "PersonAge", "PersonId", "PersonKey 1", 'Just (GradeKey ("a",1))']  #299 (line in Coconut source)
    assert (isinstance)(raised(lambda: P.height), AttributeError)  #301 (line in Coconut source)
    assert (isinstance)(raised(lambda: entity(unique=[("nme",),])(Person)), TypeError)  #302 (line in Coconut source)
    assert toDatabaseName("BlogPostID") == "blog_post_i_d"  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definitions)  #290 (line in Coconut source)


def test_entity_json() -> None:  #306 (line in Coconut source)
    row = Entity(Key(Person, 1), ann)  #307 (line in Coconut source)
    assert encode(row) == b'{"id":1,"name":"Ann","age":30,"score":1.5}'  #308 (line in Coconut source)
    assert eitherDecode(Entity[Person], encode(row)) == Right(row)  #309 (line in Coconut source)
    assert (isinstance)(eitherDecode(Entity[Person], b'{"name":"Ann"}'), Left)  #310 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_entity_json)  #306 (line in Coconut source)


@pytest.mark.parametrize("filters, names", [  #316 (line in Coconut source)
    ([], ["Ann", "Bob", "Cy"]),  #317 (line in Coconut source)
    ([(_coconut_op_U3d_U3d_U2e)(P.age, Just(30)),], ["Ann",]), ([(_coconut_op_U3d_U3d_U2e)(  #318 (line in Coconut source)
    P.age, nothing),], ["Bob",]), ([(_coconut_op_U21_U3d_U2e)(  #319 (line in Coconut source)
    P.age, nothing),], ["Ann", "Cy"]),  #320 (line in Coconut source)
    ([(_coconut_op_U21_U3d_U2e)(P.age, Just(30)),], ["Bob", "Cy"]),  #321 (line in Coconut source)
    ([(_coconut_op_U3e_U2e)(P.age, Just(10)),], ["Ann",]), ([(_coconut_op_U3e_U3d_U2e)(  #322 (line in Coconut source)
    P.age, Just(10)), (_coconut_op_U3c_U2e)(P.age, Just(30))], ["Cy",]), ([(_coconut_op_U3c_U3d_U2e)(  #323 (line in Coconut source)
    P.age, Just(30)),], ["Ann", "Cy"]),  #324 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.name, ["Ann", "Cy", "Di"]),], ["Ann", "Cy"]),  #325 (line in Coconut source)
    ([(_coconut_op_U2f_U3c_U2d_U2e)(P.name, ["Ann", "Cy"]),], ["Bob",]), ([(_coconut_op_U3c_U2d_U2e)(  #326 (line in Coconut source)
    P.name, []),], []), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #327 (line in Coconut source)
    P.name, []),], ["Ann", "Bob", "Cy"]),  #328 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.age, [Just(30), nothing]),], ["Ann", "Bob"]),  #329 (line in Coconut source)
    ([(_coconut_op_U2f_U3c_U2d_U2e)(P.age, [Just(30), nothing]),], ["Cy",]), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #330 (line in Coconut source)
    P.age, [Just(30),]),], ["Bob", "Cy"]),  #331 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.age, [nothing,]),], ["Bob",]), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #332 (line in Coconut source)
    P.age, [nothing,]),], ["Ann", "Cy"]),  #333 (line in Coconut source)
    ((_coconut_op_U7c_U7c_U2e)([(_coconut_op_U3d_U3d_U2e)(P.name, "Ann"),], [(_coconut_op_U3d_U3d_U2e)(P.name, "Bob"),]), ["Ann", "Bob"]),  #334 (line in Coconut source)
    ((_coconut_op_U7c_U7c_U2e)([(_coconut_op_U3d_U3d_U2e)(P.name, "Ann"),], [(_coconut_op_U3d_U3d_U2e)(P.age, nothing), (_coconut_op_U3e_U2e)(P.score, 5.0)]), ["Ann",]), ([(_coconut_op_U3e_U2e)(  #335 (line in Coconut source)
    P.Id, Key(Person, 1)),], ["Bob", "Cy"])])  #336 (line in Coconut source)
def test_filters(filters: T.Any, names: T.List[str]) -> None:  #338 (line in Coconut source)
    rows, n, there = run(_query(filters), people)  #339 (line in Coconut source)
    assert ([row.entityVal.name for row in rows], n, there) == (  #340 (line in Coconut source)
        names, len(names), bool(names))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #316 (line in Coconut source)


@do  #345 (line in Coconut source)
async def _query(filters: T.Any) -> SqlPersistT[(_coconut.typing.Tuple[T.List[Entity[Person]], int, bool])]:  #346 (line in Coconut source)
    rows = await selectList(Person, filters, [Asc(P.name),])  #347 (line in Coconut source)
    n = await count(Person, filters)  #348 (line in Coconut source)
    there = await exists(Person, filters)  #349 (line in Coconut source)
    return pure((rows, n, there))  #350 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #345 (line in Coconut source)


@pytest.mark.parametrize("opts, names", [  #353 (line in Coconut source)
    ([Desc(P.name),], ["Cy", "Bob", "Ann"]),  #354 (line in Coconut source)
    ([Asc(P.age),], ["Bob", "Cy", "Ann"]),  #355 (line in Coconut source)
    ([Desc(P.name), LimitTo(2)], ["Cy", "Bob"]),  #356 (line in Coconut source)
    ([Asc(P.name), OffsetBy(1)], ["Bob", "Cy"]),  #357 (line in Coconut source)
    ([Asc(P.name), LimitTo(1), OffsetBy(1)], ["Bob",])])  #358 (line in Coconut source)
def test_options(opts: T.Any, names: T.List[str]) -> None:  #360 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        [row.entityVal.name for row in run(selectList(Person, [], opts), people)]  #362 (line in Coconut source)
        == names)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #353 (line in Coconut source)


def test_other_selects() -> None:  #367 (line in Coconut source)
    assert run(selectFirst(Person, [(_coconut_op_U3d_U3d_U2e)(P.name, "Bob"),], []), people) == Just(  #368 (line in Coconut source)
        Entity(Key(Person, 2), bob))  #369 (line in Coconut source)
    assert run(selectFirst(Person, [(_coconut_op_U3d_U3d_U2e)(P.name, "Di"),], []), people) == nothing  #371 (line in Coconut source)
    assert run(selectKeysList(Person, [], [Desc(P.Id),]), people) == [  #372 (line in Coconut source)
        Key(Person, 3), Key(Person, 2), Key(Person, 1)]  #373 (line in Coconut source)
    streamed = runConduit((_coconut_op_U2e_U7c)(selectSource(Person, [], [Asc(P.name),]), sinkList))  #375 (line in Coconut source)
    assert [row.entityVal for row in run(streamed, people)] == [ann, bob, cy]  #376 (line in Coconut source)
    assert run(getBy(unique(Person, name="Cy")), people) == Just(  #377 (line in Coconut source)
        Entity(Key(Person, 3), cy))  #378 (line in Coconut source)
    assert run(existsBy(unique(Person, name="Di")), people) is False  #380 (line in Coconut source)
    assert run(getMany([Key(Person, 1), Key(Person, 9)]), people) == {  #381 (line in Coconut source)
        Key(Person, 1): ann}  #382 (line in Coconut source)
    assert run(getMany([]), people) == {}  #384 (line in Coconut source)
    assert run(get(Key(Person, 9))) == nothing  #385 (line in Coconut source)
    assert (  #386 (line in Coconut source)
        (isinstance)(  #388 (line in Coconut source)
        raised(lambda: run(getJust(Key(Person, 9)))),  #387 (line in Coconut source)
        PersistForeignConstraintUnmet))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_selects)  #367 (line in Coconut source)


def test_updates() -> None:  #392 (line in Coconut source)
    first = Key(Person, 1)  #393 (line in Coconut source)
    changed = [  #394 (line in Coconut source)
        updateGet(first, [(_coconut_op_U3d_U2e)(P.age, Just(5)), (_coconut_op_U2b_U3d_U2e)(P.score, 1.0)]),  #395 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2d_U3d_U2e)(P.score, 0.5),]),  #396 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2a_U3d_U2e)(P.score, 3.0),]),  #397 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2f_U3d_U2e)(P.score, 2.0),]),  #398 (line in Coconut source)
        updateGet(first, [])]  #399 (line in Coconut source)
    assert [(x.age, x.score) for x in run(sequence(changed), people)] == [  #401 (line in Coconut source)
        (Just(5), 2.5), (Just(5), 2.0), (Just(5), 6.0), (Just(5), 3.0), (Just(5), 3.0)]  #402 (line in Coconut source)
    assert (  #404 (line in Coconut source)
        run(updateWhereCount(Person, [(_coconut_op_U21_U3d_U2e)(P.age, nothing),], [(_coconut_op_U2b_U3d_U2e)(P.age, Just(1)),]), people)  #405 (line in Coconut source)
        == 2)  #406 (line in Coconut source)
    assert run(deleteWhereCount(Person, [(_coconut_op_U21_U3d_U2e)(P.age, nothing),]), people) == 2  #408 (line in Coconut source)
    assert run(selectKeysList(Person, [], []), people, delete(first)) == [  #409 (line in Coconut source)
        Key(Person, 2), Key(Person, 3)]  #410 (line in Coconut source)
    assert run(get(first), people, replace(first, Person("Al", nothing))) == Just(  #412 (line in Coconut source)
        Person("Al", nothing))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_updates)  #392 (line in Coconut source)


def test_insertions() -> None:  #417 (line in Coconut source)
    di = Person("Di", Just(1))  #418 (line in Coconut source)
    assert run(insertUnique(ann), people) == nothing  #419 (line in Coconut source)
    assert run(insertUnique(di), people) == Just(Key(Person, 4))  #420 (line in Coconut source)
    assert run(insertBy(ann), people) == Left(Entity(Key(Person, 1), ann))  #421 (line in Coconut source)
    assert run(insertBy(di), people) == Right(Key(Person, 4))  #422 (line in Coconut source)
    assert run(insertMany([ann, bob])) == [Key(Person, 1), Key(Person, 2)]  #423 (line in Coconut source)
    assert run(insertEntity(ann)) == Entity(Key(Person, 1), ann)  #424 (line in Coconut source)
    assert run(insertRecord(ann)) == ann  #425 (line in Coconut source)
    assert run(get(Key(Person, 7)), insertKey(Key(Person, 7), ann)) == Just(ann)  #426 (line in Coconut source)
    assert (  #427 (line in Coconut source)
        run(  #428 (line in Coconut source)
            count(Person, []),  #429 (line in Coconut source)
            insertEntityMany(  #430 (line in Coconut source)
                [Entity(Key(Person, n), Person(str(n), nothing)) for n in range(1, 4)]))  #431 (line in Coconut source)
        == 3)  #434 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(insert(ann), people)), Exception)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insertions)  #417 (line in Coconut source)


def test_many_rows() -> None:  #439 (line in Coconut source)
    """More than fit in one statement's parameters."""  #440 (line in Coconut source)
    rows = [Person(str(n), Just(n)) for n in range(2000)]  #441 (line in Coconut source)
    assert run(count(Person, []), insertMany_(rows)) == 2000  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_rows)  #439 (line in Coconut source)


def test_unique_keys() -> None:  #445 (line in Coconut source)
    older = Person("Ann", Just(31))  #446 (line in Coconut source)
    assert run(upsert(older, [(_coconut_op_U2b_U3d_U2e)(P.age, Just(5)),]), people).entityVal.age == Just(35)  #447 (line in Coconut source)
    assert run(upsert(older, []), people).entityVal == older  #448 (line in Coconut source)
    assert run(upsert(Person("Di", nothing), [(_coconut_op_U3d_U2e)(P.age, Just(5)),]), people) == Entity(  #449 (line in Coconut source)
        Key(Person, 4), Person("Di", nothing))  #450 (line in Coconut source)
    assert run(getBy(unique(Person, name="Ann")), people, putMany([older, Person("Di", nothing)])) == Just(  #452 (line in Coconut source)
        Entity(Key(Person, 1), older))  #453 (line in Coconut source)
    assert run(count(Person, []), people, putMany([older, Person("Di", nothing)])) == 4  #455 (line in Coconut source)
    assert run(checkUnique(ann), people) == Just(unique(Person, name="Ann"))  #456 (line in Coconut source)
    assert run(checkUniqueUpdateable(Entity(Key(Person, 1), ann)), people) == nothing  #457 (line in Coconut source)
    assert run(replaceUnique(Key(Person, 1), bob), people) == Just(  #458 (line in Coconut source)
        unique(Person, name="Bob"))  #459 (line in Coconut source)
    assert run(replaceUnique(Key(Person, 1), older), people) == nothing  #461 (line in Coconut source)
    assert run(onlyUnique(ann)) == unique(Person, name="Ann")  #462 (line in Coconut source)
    assert (  #463 (line in Coconut source)
        (isinstance)(  #465 (line in Coconut source)
        raised(lambda: run(onlyUnique(BlogPost("a", Key(Person, 1))))),  #464 (line in Coconut source)
        OnlyUniqueException))  #465 (line in Coconut source)
    assert run(count(Person, []), people, deleteBy(unique(Person, name="Ann"))) == 2  #467 (line in Coconut source)
    assert (isinstance)(raised(lambda: unique(Person, nme="a")), Exception)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unique_keys)  #445 (line in Coconut source)


def test_repsert() -> None:  #471 (line in Coconut source)
    key = Key(Person, 5)  #472 (line in Coconut source)
    assert run(get(key), repsert(key, ann)) == Just(ann)  #473 (line in Coconut source)
    assert run(get(key), repsert(key, ann), repsert(key, bob)) == Just(bob)  #474 (line in Coconut source)
    assert (  #475 (line in Coconut source)
        run(  #476 (line in Coconut source)
            count(Person, []),  #477 (line in Coconut source)
            people,  #478 (line in Coconut source)
            repsertMany(  #479 (line in Coconut source)
                [(Key(Person, 1), Person("A", nothing)), (key, Person("E", nothing))]))  #480 (line in Coconut source)
        == 4)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repsert)  #471 (line in Coconut source)


def test_primary_keys() -> None:  #487 (line in Coconut source)
    grade = Grade("math", 1, 5.0)  #488 (line in Coconut source)
    key = Key(Grade, ("math", 1))  #489 (line in Coconut source)
    assert run(insert(grade)) == key  #490 (line in Coconut source)
    assert run(get(key), insert(grade)) == Just(grade)  #491 (line in Coconut source)
    assert run(updateGet(key, [(_coconut_op_U2d_U3d_U2e)(G.mark, 1.0),]), insert(grade)) == Grade("math", 1, 4.0)  #492 (line in Coconut source)
    assert run(selectList(Grade, [(_coconut_op_U3d_U3d_U2e)(G.student, 1),], []), insert(grade)) == [  #493 (line in Coconut source)
        Entity(key, grade),]  #494 (line in Coconut source)
    assert run(getMany([key, Key(Grade, ("math", 2))]), insert(grade)) == {key: grade}  #496 (line in Coconut source)
    assert run(count(Grade, []), insert(grade), delete(key)) == 0  #497 (line in Coconut source)
    france = Country("FR", "France")  #498 (line in Coconut source)
    assert run(insert(france)) == Key(Country, "FR")  #499 (line in Coconut source)
    assert run(rawSql(Entity[Country], "SELECT ?? FROM countries WHERE iso = ?", [PersistText("FR"),]), insert(france)) == [  #500 (line in Coconut source)
        Entity(Key(Country, "FR"), france),]  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_primary_keys)  #487 (line in Coconut source)


def test_references() -> None:  #505 (line in Coconut source)
    post = BlogPost("Hi", Key(Person, 1), Just(Key(Person, 2)))  #506 (line in Coconut source)
    assert run(belongsTo(((lambda _coconut_obj: _coconut_obj.editor) if TYPE_CHECKING else _coconut.operator.attrgetter("editor")), post), people) == Just(bob)  #507 (line in Coconut source)
    assert run(belongsToJust(((lambda _coconut_obj: _coconut_obj.author) if TYPE_CHECKING else _coconut.operator.attrgetter("author")), post), people) == ann  #508 (line in Coconut source)
    assert run(count(BlogPost, []), people, insert(post), delete(Key(Person, 1))) == 0  #509 (line in Coconut source)
    assert run(selectFirst(BlogPost, [], []), people, insert(post), delete(Key(Person, 2))) == (  #510 (line in Coconut source)
        Just(Entity(Key(BlogPost, 1), post._replace(editor=nothing))))  #511 (line in Coconut source)
    assert "FOREIGN KEY" in str(  #513 (line in Coconut source)
        raised(lambda: run(insert(BlogPost("Hi", Key(Person, 9))), people)))  #514 (line in Coconut source)


# SQL:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_references)  #505 (line in Coconut source)


if TYPE_CHECKING:  #521 (line in Coconut source)
    Joined = _coconut.TypeAliasType("Joined", '(_coconut.typing.Tuple[Entity[Person], Single[str]])')  # type: _coconut.typing.TypeAlias  #521 (line in Coconut source)
else:  #521 (line in Coconut source)
    Joined = _coconut_type_alias('Joined', '(_coconut.typing.Tuple[Entity[Person], Single[str]])', _coconut.globals())  #521 (line in Coconut source)



def test_raw_sql() -> None:  #524 (line in Coconut source)
    post = insert(BlogPost("Hi", Key(Person, 1)))  #525 (line in Coconut source)
    assert run(rawSql(Single[int], "SELECT count(*) FROM person", []), people) == [  #526 (line in Coconut source)
        Single(3),]  #527 (line in Coconut source)
    joined = "SELECT ??, blog_post.title FROM person, blog_post WHERE person.id = blog_post.author"  #529 (line in Coconut source)
    assert run(rawSql(Joined, joined, []), people, post) == [  #530 (line in Coconut source)
        (Entity(Key(Person, 1), ann), Single("Hi")),]  #531 (line in Coconut source)
    outer = "SELECT ?? FROM person LEFT JOIN blog_post ON person.id = blog_post.author ORDER BY person.id"  #533 (line in Coconut source)
    assert run(rawSql(Maybe[Entity[BlogPost]], outer, []), people, post) == [  #534 (line in Coconut source)
        Just(Entity(Key(BlogPost, 1), BlogPost("Hi", Key(Person, 1)))), nothing, nothing]  #535 (line in Coconut source)
    assert (  #537 (line in Coconut source)
        run(rawExecuteCount("UPDATE person SET score = ?", [PersistInt64(1),]), people)  #538 (line in Coconut source)
        == 3)  #539 (line in Coconut source)
    rows = runConduit((_coconut_op_U2e_U7c)(rawQuery("SELECT id FROM person ORDER BY id", []), sinkList))  #541 (line in Coconut source)
    assert run(rows, people) == [[PersistInt64(1),], [PersistInt64(2),], [PersistInt64(3),]]  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_raw_sql)  #524 (line in Coconut source)


def test_logging() -> None:  #545 (line in Coconut source)
    logged: T.List[str] = []  #546 (line in Coconut source)
    info = mkSqliteConnectionInfo(":memory:")  #547 (line in Coconut source)
    log: T.Any = lambda loc, src, level, msg: IO(lambda: logged.append(str(msg)))  #548 (line in Coconut source)
    unIO(withSqliteConnInfo(info, lambda conn: (  #549 (line in Coconut source)
        runSqlConn(rawExecute("CREATE TABLE a(x)", []), setConnLogFunc(log, conn)))))  #550 (line in Coconut source)
    assert any(("CREATE TABLE a(x)" in msg for msg in logged))  #552 (line in Coconut source)


# Migrations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging)  #545 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def versions(*models: _coconut.typing.Sequence[type]) -> T.List[T.Any]:  #558 (line in Coconut source)
    """Migrates one database to each version of its models, and gives the statements for each."""  #559 (line in Coconut source)
    steps = [runMigrationUnsafeQuiet(migrateModels(version)) for version in models]  #560 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSqlite(":memory:", sequence(steps)))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versions)  #558 (line in Coconut source)


def test_migrations() -> None:  #564 (line in Coconut source)
    @entity(table="thing")  #565 (line in Coconut source)
    class V1(_coconut.typing.NamedTuple("V1", [("name", 'str')])):  #566 (line in Coconut source)
        __slots__ = ()  #566 (line in Coconut source)
        _coconut_is_data = True  #566 (line in Coconut source)
        __match_args__ = ('name',)  #566 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #566 (line in Coconut source)
        def __eq__(self, other):  #566 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #566 (line in Coconut source)
        def __hash__(self):  #566 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #566 (line in Coconut source)
        if not TYPE_CHECKING:  #566 (line in Coconut source)
            name: str  #566 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #566 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #566 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #566 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #566 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #566 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #566 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #566 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #566 (line in Coconut source)

    @entity(table="thing", defaults={"size": "3"}, unique={"UniqueName": ("name",)})  #568 (line in Coconut source)
    class V2(_coconut.typing.NamedTuple("V2", [("name", 'str'), ("size", 'int')])):  #569 (line in Coconut source)
        __slots__ = ()  #569 (line in Coconut source)
        _coconut_is_data = True  #569 (line in Coconut source)
        __match_args__ = ('name', 'size')  #569 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #569 (line in Coconut source)
        def __eq__(self, other):  #569 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #569 (line in Coconut source)
        def __hash__(self):  #569 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #569 (line in Coconut source)
        if not TYPE_CHECKING:  #569 (line in Coconut source)
            name: str  #569 (line in Coconut source)
            size: int  #569 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #569 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #569 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #569 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #569 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #569 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, size,) = _coconut.data_field_getters(2)  #569 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #569 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'size'))  #569 (line in Coconut source)

    first, again, changed, after = versions([V1,], [V1,], [V2,], [V2,])  #571 (line in Coconut source)
    assert first == [  #572 (line in Coconut source)
        'CREATE TABLE "thing"("id" INTEGER PRIMARY KEY,"name" VARCHAR NOT NULL)',]  #573 (line in Coconut source)
    assert (again, after) == ([], [])  #575 (line in Coconut source)
    assert len(changed) == 7 and "CREATE TEMP TABLE" in changed[1]  #576 (line in Coconut source)

    @do  #578 (line in Coconut source)
    async def keeps_rows() -> SqlPersistT[T.Any]:  #579 (line in Coconut source)
        await runMigrationSilent(migrate(V1))  #580 (line in Coconut source)
        await insert_(V1("a"))  #581 (line in Coconut source)
        await runMigrationSilent(migrate(V2))  #582 (line in Coconut source)
        return selectList(V2, [], [])  #583 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(keeps_rows, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #578 (line in Coconut source)


    assert unIO(runSqlite(":memory:", keeps_rows())) == [Entity(Key(V2, 1), V2("a", 3)),]  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_migrations)  #564 (line in Coconut source)


def test_unsafe_migrations() -> None:  #588 (line in Coconut source)
    @entity(table="thing")  #589 (line in Coconut source)
    class V1(_coconut.typing.NamedTuple("V1", [("name", 'str'), ("size", 'int')])):  #590 (line in Coconut source)
        __slots__ = ()  #590 (line in Coconut source)
        _coconut_is_data = True  #590 (line in Coconut source)
        __match_args__ = ('name', 'size')  #590 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #590 (line in Coconut source)
        def __eq__(self, other):  #590 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #590 (line in Coconut source)
        def __hash__(self):  #590 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #590 (line in Coconut source)
        if not TYPE_CHECKING:  #590 (line in Coconut source)
            name: str  #590 (line in Coconut source)
            size: int  #590 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #590 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #590 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #590 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #590 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #590 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, size,) = _coconut.data_field_getters(2)  #590 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #590 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'size'))  #590 (line in Coconut source)

    @entity(table="thing")  #592 (line in Coconut source)
    class V2(_coconut.typing.NamedTuple("V2", [("name", 'str')])):  #593 (line in Coconut source)
        __slots__ = ()  #593 (line in Coconut source)
        _coconut_is_data = True  #593 (line in Coconut source)
        __match_args__ = ('name',)  #593 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
        def __eq__(self, other):  #593 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #593 (line in Coconut source)
        def __hash__(self):  #593 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #593 (line in Coconut source)
        if not TYPE_CHECKING:  #593 (line in Coconut source)
            name: str  #593 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #593 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #593 (line in Coconut source)

    @entity(table="thing", safeToRemove=["size",])  #595 (line in Coconut source)
    class V3(_coconut.typing.NamedTuple("V3", [("name", 'str')])):  #596 (line in Coconut source)
        __slots__ = ()  #596 (line in Coconut source)
        _coconut_is_data = True  #596 (line in Coconut source)
        __match_args__ = ('name',)  #596 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #596 (line in Coconut source)
        def __eq__(self, other):  #596 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #596 (line in Coconut source)
        def __hash__(self):  #596 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #596 (line in Coconut source)
        if not TYPE_CHECKING:  #596 (line in Coconut source)
            name: str  #596 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #596 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #596 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #596 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #596 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #596 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #596 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #596 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #596 (line in Coconut source)

    @_coconut_tco  #598 (line in Coconut source)
    def migrating(model: type) -> SqlPersistT[T.Any]:  #598 (line in Coconut source)
        return _coconut_tail_call_of(runMigrationSilent(migrate(V1)).__bind__(lambda _: insert_(V1("a", 1))).__bind__)(lambda _: (  #599 (line in Coconut source)
            runMigrationSilent(migrate(model)).__bind__(lambda _: selectList(model, [], []))))  #600 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrating, None, lambda: {"type": lambda: type, "SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #598 (line in Coconut source)


    assert (  #603 (line in Coconut source)
        (isinstance)(  #605 (line in Coconut source)
        raised(lambda: unIO(runSqlite(":memory:", migrating(V2)))),  #604 (line in Coconut source)
        PersistUnsafeMigrationException))  #605 (line in Coconut source)
    assert [row.entityVal for row in unIO(runSqlite(":memory:", migrating(V3)))] == [  #607 (line in Coconut source)
        V3("a"),]  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unsafe_migrations)  #588 (line in Coconut source)


@entity(table="owner")  #612 (line in Coconut source)
class Owner1(_coconut.typing.NamedTuple("Owner1", [("name", 'str')])):  #613 (line in Coconut source)
    __slots__ = ()  #613 (line in Coconut source)
    _coconut_is_data = True  #613 (line in Coconut source)
    __match_args__ = ('name',)  #613 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #613 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #613 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #613 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #613 (line in Coconut source)
    def __eq__(self, other):  #613 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #613 (line in Coconut source)
    def __hash__(self):  #613 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #613 (line in Coconut source)
    if not TYPE_CHECKING:  #613 (line in Coconut source)
        name: str  #613 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #613 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #613 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #613 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #613 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #613 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #613 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #613 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #613 (line in Coconut source)


@entity(table="owner")  #616 (line in Coconut source)
class Owner2(_coconut.typing.NamedTuple("Owner2", [("name", 'str'), ("age", 'Maybe[int]')])):  #617 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ('name', 'age')  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        name: str  #617 (line in Coconut source)
        age: Maybe[int]  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #617 (line in Coconut source)


@entity(table="pet")  #620 (line in Coconut source)
class Pet(_coconut.typing.NamedTuple("Pet", [("name", 'str'), ("owner", 'Key[Owner1]')])):  #621 (line in Coconut source)
    __slots__ = ()  #621 (line in Coconut source)
    _coconut_is_data = True  #621 (line in Coconut source)
    __match_args__ = ('name', 'owner')  #621 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #621 (line in Coconut source)
    def __eq__(self, other):  #621 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #621 (line in Coconut source)
    def __hash__(self):  #621 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #621 (line in Coconut source)
    if not TYPE_CHECKING:  #621 (line in Coconut source)
        name: str  #621 (line in Coconut source)
        owner: Key[Owner1]  #621 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #621 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #621 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #621 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #621 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #621 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, owner,) = _coconut.data_field_getters(2)  #621 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #621 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'owner'))  #621 (line in Coconut source)


def test_migration_keeps_references() -> None:  #624 (line in Coconut source)
    @do  #625 (line in Coconut source)
    async def both() -> SqlPersistT[T.Any]:  #626 (line in Coconut source)
        await runMigrationSilent(migrateModels([Owner1, Pet]))  #627 (line in Coconut source)
        key = await insert(Owner1("a"))  #628 (line in Coconut source)
        await insert_(Pet("b", key))  #629 (line in Coconut source)
        await runMigrationSilent(migrate(Owner2))  #630 (line in Coconut source)
        pets = await selectList(Pet, [], [])  #631 (line in Coconut source)
        owners = await selectList(Owner2, [], [])  #632 (line in Coconut source)
        return pure((len(pets), owners))  #633 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #625 (line in Coconut source)


    assert unIO(runSqlite(":memory:", both())) == (  #635 (line in Coconut source)
        1, [Entity(Key(Owner2, 1), Owner2("a", nothing)),])  #636 (line in Coconut source)


# Transactions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_migration_keeps_references)  #624 (line in Coconut source)


def test_transactions(tmp_path: T.Any) -> None:  #643 (line in Coconut source)
    path = str(tmp_path / "test.db")  #644 (line in Coconut source)
    fail: SqlPersistT[T.Any] = liftIO(throwIO(ValueError("no")))  #645 (line in Coconut source)
    unIO(runSqlite(path, runMigrationSilent(migrateModels(MODELS))))  #646 (line in Coconut source)
    assert (  #647 (line in Coconut source)
        (isinstance)(  #649 (line in Coconut source)
        raised(lambda: unIO(runSqlite(path, (seqM)(insert(ann), fail)))),  #648 (line in Coconut source)
        ValueError))  #649 (line in Coconut source)
    total = lambda: unIO(runSqlite(path, count(Person, [])))  #651 (line in Coconut source)
    assert total() == 0  #652 (line in Coconut source)
    assert raised(  #653 (line in Coconut source)
        lambda: unIO(  #654 (line in Coconut source)
            runSqlite(  #655 (line in Coconut source)
                path, (seqM)((seqM)((seqM)(insert(ann), transactionSave()), insert(bob)), fail))))  #656 (line in Coconut source)
    assert total() == 1  #660 (line in Coconut source)
    unIO(runSqlite(path, (seqM)((seqM)(insert(bob), transactionUndo()), insert(cy))))  #661 (line in Coconut source)
    assert total() == 2  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transactions)  #643 (line in Coconut source)


def test_pools(tmp_path: T.Any) -> None:  #665 (line in Coconut source)
    path = str(tmp_path / "test.db")  #666 (line in Coconut source)

    @_coconut_tco  #668 (line in Coconut source)
    def using(pool: ConnectionPool) -> IO[T.List[int]]:  #668 (line in Coconut source)
        setup = runSqlPool((seqM)(runMigrationSilent(migrateModels(MODELS)), people), pool)  #669 (line in Coconut source)
        return _coconut_tail_call_of(setup.__bind__)(  #670 (line in Coconut source)
            lambda _: sequence([runSqlPool(count(Person, []), pool) for _ in range(5)]))  #671 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"ConnectionPool": lambda: ConnectionPool, "IO": lambda: IO, "T": lambda: T, "int": lambda: int})  #668 (line in Coconut source)


    assert unIO(withSqlitePool(path, 2, using)) == [3,] * 5  #674 (line in Coconut source)
    serializable = withSqlitePool(  #675 (line in Coconut source)
        path, 1, lambda pool: runSqlPoolWithIsolation(count(Person, []), pool, Serializable()))  #676 (line in Coconut source)
    assert unIO(serializable) == 3  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pools)  #665 (line in Coconut source)


def test_lenses() -> None:  #681 (line in Coconut source)
    row = Entity(Key(Person, 1), ann)  #682 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(row, fieldLens(P.age)), (_coconut_op_U5e_U2e)(row, fieldLens(P.Id))) == (  #683 (line in Coconut source)
        Just(30), Key(Person, 1))  #684 (line in Coconut source)
    assert set_(fieldLens(P.name), "Al", row) == Entity(  #686 (line in Coconut source)
        Key(Person, 1), ann._replace(name="Al"))  #687 (line in Coconut source)
    assert set_(fieldLens(P.Id), Key(Person, 2), row) == Entity(Key(Person, 2), ann)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #681 (line in Coconut source)


def test_checking_foreign_keys() -> None:  #692 (line in Coconut source)
    unchecked = mkSqliteConnectionInfo(":memory:")._replace(fkEnabled=False)  #693 (line in Coconut source)
    lost = (seqM)(runMigrationSilent(migrateModels(MODELS)), insert_(  #694 (line in Coconut source)
        BlogPost("a", Key(Person, 9))))  #695 (line in Coconut source)
    violations = runConduit((_coconut_op_U2e_U7c)(checkForeignKeys, sinkList))  #697 (line in Coconut source)
    assert unIO(runSqliteInfo(unchecked, (seqM)(lost, violations))) == [  #698 (line in Coconut source)
        ForeignKeyViolation("blog_post", "author", 1),]  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking_foreign_keys)  #692 (line in Coconut source)


def test_retrying() -> None:  #703 (line in Coconut source)
    tries: T.List[int] = []  #704 (line in Coconut source)

    def attempt() -> int:  #706 (line in Coconut source)
        tries.append(1)  #707 (line in Coconut source)
        if len(tries) < 4:  #708 (line in Coconut source)
            raise sqlite3.OperationalError("database is locked")  #709 (line in Coconut source)
        return len(tries)  #710 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"int": lambda: int})  #706 (line in Coconut source)


    assert unIO(retryOnBusy(IO(attempt))) == 4  #712 (line in Coconut source)
    assert (  #713 (line in Coconut source)
        (isinstance)(  #717 (line in Coconut source)
        raised(  #714 (line in Coconut source)
            lambda: unIO(retryOnBusy(throwIO(sqlite3.OperationalError("no such table"))))),  #715 (line in Coconut source)
        sqlite3.OperationalError))  #717 (line in Coconut source)
    assert run(waitForDatabase) == ()  #719 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_retrying)  #703 (line in Coconut source)
