#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8910623

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Database/Persist/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist (the persistent package): a database whose tables are data
types. Database.Persist.Sqlite has this, and how to use it with SQLite.

Haskell has a constructor for each field of an entity, such as PersonAge. Here
they're attributes of entityFields(Person):

    P = entityFields(Person)
    selectList(Person, [P.age >=. Just(18), P.name !=. "Ann"], [Desc(P.age), LimitTo(5)])
    selectList(Person, [P.age ==. nothing] ||. [P.age <. Just(10)], [])
    updateWhere(Person, [P.name <-. ["Ann", "Bob"]], [P.age =. Just(30)])
    getBy(unique(Person, name="Ann"))

A filter's value isn't checked against its field's type until it's used, and
comparing with Nothing asks whether the field is null, as in Haskell. All of
a list of filters have to be true; ||. is for either of two lists.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistJSON  #22 (line in Coconut source)
from prelude.Database.Persist.PersistValue import derivePersistField  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValueError  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValue  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlType  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.PersistValue import sqlType  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Key  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import toSqlKey  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import fromSqlKey  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import keyToValues  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import EntityFields  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import entityFields  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import persistIdField  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import CascadeAction  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import UniqueDef  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import entity  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import toDatabaseName  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import fromPersistValues  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import unique  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueKeys  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToValues  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistUpdate  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import Update  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import limitOffsetOrder  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistException  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistError  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistMarshalError  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistInvalidField  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import PersistForeignConstraintUnmet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import OnlyUniqueException  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import UpdateException  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import KeyNotFound  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Types import UpsertError  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Database.Persist.Class import get  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getEntity  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getJust  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getJustEntity  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getMany  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getBy  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import existsBy  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import getByValue  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import selectList  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import selectFirst  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import selectSource  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import selectKeysList  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import selectKeys  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import count  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import exists  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import belongsTo  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import belongsToJust  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insert  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insert_  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertMany  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertMany_  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertEntityMany  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertKey  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertEntity  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertRecord  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertUnique  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertUniqueEntity  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import insertBy  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import replace  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import update  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import updateGet  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import updateWhere  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import updateWhereCount  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import delete  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import deleteBy  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import deleteWhere  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import deleteWhereCount  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import repsert  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import repsertMany  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import upsert  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import upsertBy  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import putMany  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import onlyUnique  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import checkUnique  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import checkUniqueUpdateable  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.Class import replaceUnique  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistByteString  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDouble  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistRational  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistBool  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDay  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistTimeOfDay  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistUTCTime  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistMap  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlString  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt32  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt64  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlReal  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlNumeric  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBool  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDay  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlTime  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDayTime  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBlob  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlOther  # NOQA (re-exported)  #127 (line in Coconut source)
from prelude.Database.Persist.Types import Cascade  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Restrict  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import SetNull  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import SetDefault  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Gt  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Lt  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Ge  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Le  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import In  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import BackendSpecificFilter  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import FilterAnd  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import FilterOr  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Add  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  # NOQA (re-exported)  #152 (line in Coconut source)
from prelude.Database.Persist.Class import fieldLens  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.Database.Persist.Class import insertUnique_  # NOQA (re-exported)  #179 (line in Coconut source)



if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _compared(op: PersistFilter, x: T.Any, y: T.Any) -> T.Any:  #200 (line in Coconut source)
        """A filter of an entity's field, or whatever something else's __sqlCompare__ makes of it."""  #200 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(EntityField, _coconut.typing.cast(EntityField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #203 (line in Coconut source)
            _coconut_case_x_0 = x  #203 (line in Coconut source)
            return FieldFilter(_coconut_case_x_0, y, op)  #203 (line in Coconut source)
        _coconut_case_x_1 = x  #204 (line in Coconut source)
        _coconut_case_y_0 = y  #204 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__sqlCompare__"):  #204 (line in Coconut source)
            return method(_coconut_case_x_1, "__sqlCompare__")(op, _coconut_case_y_0)  #204 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #205 (line in Coconut source)
        raise TypeError(f"not a field to compare: {_coconut_case_x_2!r}")  #206 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": 'PersistFilter', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #201 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """A filter of an entity's field, or whatever something else's __sqlCompare__ makes of it."""  #200 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #203 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #203 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_0  #203 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #203 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, EntityField):  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                op = _coconut_match_set_name_op  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)
                y = _coconut_match_set_name_y  #203 (line in Coconut source)

                return _coconut_tail_call_of(FieldFilter)(x, y, op)  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #204 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #204 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #204 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_3  #204 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #204 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                op = _coconut_match_set_name_op  #204 (line in Coconut source)
                x = _coconut_match_set_name_x  #204 (line in Coconut source)
                y = _coconut_match_set_name_y  #204 (line in Coconut source)
                if (defines)(x, "__sqlCompare__"):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__sqlCompare__"))(op, y)  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_0 = False  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)

                raise TypeError(f"not a field to compare: {x!r}")  #206 (line in Coconut source)



        if _coconut_match_check_0 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




@_coconut_tco  #209 (line in Coconut source)
def _coconut_op_U3d_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #209 (line in Coconut source)
    """
    (==.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Eq(), field, x)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U2e)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _coconut_op_U21_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    (!=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    -- also of rows where the field is null, unless that's what it's compared with
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Ne(), field, x)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3d_U2e)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _coconut_op_U3c_U2e(field: T.Any, x: T.Any) -> T.Any:  #224 (line in Coconut source)
    """
    (<.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Lt(), field, x)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _coconut_op_U3c_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #231 (line in Coconut source)
    """
    (<=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Le(), field, x)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U2e)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _coconut_op_U3e_U2e(field: T.Any, x: T.Any) -> T.Any:  #238 (line in Coconut source)
    """
    (>.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Gt(), field, x)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2e)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _coconut_op_U3e_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #245 (line in Coconut source)
    """
    (>=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Ge(), field, x)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3d_U2e)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _coconut_op_U3c_U2d_U2e(field: T.Any, xs: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    (<-.) :: PersistField typ => EntityField v typ -> [typ] -> Filter v
    -- is one of
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(In(), field, xs)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U2e)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _coconut_op_U2f_U3c_U2d_U2e(field: T.Any, xs: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    (/<-.) :: PersistField typ => EntityField v typ -> [typ] -> Filter v
    -- isn't any of
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(NotIn(), field, xs)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3c_U2d_U2e)  #260 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def _either(a: T.Any, b: T.Any) -> T.Any:  #268 (line in Coconut source)

        _coconut_case_a_0 = a  #270 (line in Coconut source)
        _coconut_case_b_0 = b  #270 (line in Coconut source)
        if (defines)(_coconut_case_a_0, "__sqlOr__"):  #270 (line in Coconut source)
            return method(_coconut_case_a_0, "__sqlOr__")(_coconut_case_b_0)  #270 (line in Coconut source)
        _coconut_case_a_1 = _coconut_sentinel  #271 (line in Coconut source)
        return [FilterOr([FilterAnd(list(_coconut_case_a_1)), FilterAnd(list(b))]),]  #271 (line in Coconut source)


else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #269 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #268 (line in Coconut source)
        if not _coconut_match_check_1:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #270 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #270 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #270 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_1 = True  #270 (line in Coconut source)
            if _coconut_match_check_1:  #270 (line in Coconut source)
                a = _coconut_match_set_name_a  #270 (line in Coconut source)
                b = _coconut_match_set_name_b  #270 (line in Coconut source)
                if (defines)(a, "__sqlOr__"):  #270 (line in Coconut source)

                    return _coconut_tail_call_of(method(a, "__sqlOr__"))(b)  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut_match_check_1 = False  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #271 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #271 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_8  #271 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_9  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                a = _coconut_match_set_name_a  #271 (line in Coconut source)
                b = _coconut_match_set_name_b  #271 (line in Coconut source)

                return [FilterOr([FilterAnd(list(a)), FilterAnd(list(b))]),]  #271 (line in Coconut source)



        if _coconut_match_check_1 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either:', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)




@_coconut_tco  #274 (line in Coconut source)
def _coconut_op_U7c_U7c_U2e(a: T.Any, b: T.Any) -> T.Any:  #274 (line in Coconut source)
    """
    (||.) :: [Filter v] -> [Filter v] -> [Filter v]
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_either)(a, b)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U2e)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _updated(  #281 (line in Coconut source)
    op: PersistUpdate,  #282 (line in Coconut source)
    field: EntityField[T.Any, T.Any],  #283 (line in Coconut source)
    x: T.Any  #284 (line in Coconut source)
    ) -> Update[T.Any]:  #285 (line in Coconut source)
    return _coconut_tail_call_of(Update)(field, x, op)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _coconut_op_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #288 (line in Coconut source)
    """
    (=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Assign(), field, x)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U2e)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _coconut_op_U2b_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #295 (line in Coconut source)
    """
    (+=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Add(), field, x)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U3d_U2e)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _coconut_op_U2d_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #302 (line in Coconut source)
    """
    (-=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Subtract(), field, x)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3d_U2e)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _coconut_op_U2a_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #309 (line in Coconut source)
    """
    (*=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Multiply(), field, x)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U3d_U2e)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _coconut_op_U2f_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #316 (line in Coconut source)
    """
    (/=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Divide(), field, x)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U2e)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def listToJSON(xs: _coconut.typing.Sequence[PersistValue]) -> str:  #323 (line in Coconut source)
    """
    listToJSON :: [PersistValue] -> Text
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(list(xs)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToJSON)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def mapToJSON(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, PersistValue])]) -> str:  #330 (line in Coconut source)
    """
    mapToJSON :: [(Text, PersistValue)] -> Text
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(dict(items)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapToJSON)  #330 (line in Coconut source)


__all__ = [  #337 (line in Coconut source)
    "listToJSON",  #338 (line in Coconut source)
    "mapToJSON", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #339 (line in Coconut source)
    "derivePersistField",  #354 (line in Coconut source)
    "PersistValue",  #355 (line in Coconut source)
    "toPersistValue",  #356 (line in Coconut source)
    "fromPersistValueError",  #357 (line in Coconut source)
    "fromPersistValue",  #358 (line in Coconut source)
    "SqlType",  #359 (line in Coconut source)
    "sqlType",  #360 (line in Coconut source)
    "Key",  #361 (line in Coconut source)
    "toSqlKey",  #362 (line in Coconut source)
    "fromSqlKey",  #363 (line in Coconut source)
    "keyToValues",  #364 (line in Coconut source)
    "keyFromValues",  #365 (line in Coconut source)
    "Entity",  #366 (line in Coconut source)
    "EntityField",  #367 (line in Coconut source)
    "EntityFields",  #368 (line in Coconut source)
    "entityFields",  #369 (line in Coconut source)
    "persistIdField",  #370 (line in Coconut source)
    "CascadeAction",  #371 (line in Coconut source)
    "FieldDef",  #372 (line in Coconut source)
    "UniqueDef",  #373 (line in Coconut source)
    "EntityDef",  #374 (line in Coconut source)
    "entity",  #375 (line in Coconut source)
    "toDatabaseName",  #376 (line in Coconut source)
    "entityDef",  #377 (line in Coconut source)
    "getEntityKeyFields",  #378 (line in Coconut source)
    "keyAndEntityFields",  #379 (line in Coconut source)
    "persistFieldDef",  #380 (line in Coconut source)
    "toPersistFields",  #381 (line in Coconut source)
    "fromPersistValues",  #382 (line in Coconut source)
    "fromEntityValues",  #383 (line in Coconut source)
    "Unique",  #384 (line in Coconut source)
    "unique",  #385 (line in Coconut source)
    "persistUniqueKeys",  #386 (line in Coconut source)
    "persistUniqueToFieldNames",  #387 (line in Coconut source)
    "persistUniqueToValues",  #388 (line in Coconut source)
    "PersistFilter",  #389 (line in Coconut source)
    "Filter",  #390 (line in Coconut source)
    "PersistUpdate",  #391 (line in Coconut source)
    "Update",  #392 (line in Coconut source)
    "SelectOpt",  #393 (line in Coconut source)
    "limitOffsetOrder",  #394 (line in Coconut source)
    "PersistException",  #395 (line in Coconut source)
    "PersistError",  #396 (line in Coconut source)
    "PersistMarshalError",  #397 (line in Coconut source)
    "PersistInvalidField",  #398 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #399 (line in Coconut source)
    "OnlyUniqueException",  #400 (line in Coconut source)
    "UpdateException",  #401 (line in Coconut source)
    "KeyNotFound",  #402 (line in Coconut source)
    "UpsertError",  #403 (line in Coconut source)
    "get",  #404 (line in Coconut source)
    "getEntity",  #405 (line in Coconut source)
    "getJust",  #406 (line in Coconut source)
    "getJustEntity",  #407 (line in Coconut source)
    "getMany",  #408 (line in Coconut source)
    "getBy",  #409 (line in Coconut source)
    "existsBy",  #410 (line in Coconut source)
    "getByValue",  #411 (line in Coconut source)
    "selectList",  #412 (line in Coconut source)
    "selectFirst",  #413 (line in Coconut source)
    "selectSource",  #414 (line in Coconut source)
    "selectKeysList",  #415 (line in Coconut source)
    "selectKeys",  #416 (line in Coconut source)
    "count",  #417 (line in Coconut source)
    "exists",  #418 (line in Coconut source)
    "belongsTo",  #419 (line in Coconut source)
    "belongsToJust",  #420 (line in Coconut source)
    "insert",  #421 (line in Coconut source)
    "insert_",  #422 (line in Coconut source)
    "insertMany",  #423 (line in Coconut source)
    "insertMany_",  #424 (line in Coconut source)
    "insertEntityMany",  #425 (line in Coconut source)
    "insertKey",  #426 (line in Coconut source)
    "insertEntity",  #427 (line in Coconut source)
    "insertRecord",  #428 (line in Coconut source)
    "insertUnique",  #429 (line in Coconut source)
    "insertUniqueEntity",  #430 (line in Coconut source)
    "insertBy",  #431 (line in Coconut source)
    "replace",  #432 (line in Coconut source)
    "update",  #433 (line in Coconut source)
    "updateGet",  #434 (line in Coconut source)
    "updateWhere",  #435 (line in Coconut source)
    "updateWhereCount",  #436 (line in Coconut source)
    "delete",  #437 (line in Coconut source)
    "deleteBy",  #438 (line in Coconut source)
    "deleteWhere",  #439 (line in Coconut source)
    "deleteWhereCount",  #440 (line in Coconut source)
    "repsert",  #441 (line in Coconut source)
    "repsertMany",  #442 (line in Coconut source)
    "upsert",  #443 (line in Coconut source)
    "upsertBy",  #444 (line in Coconut source)
    "putMany",  #445 (line in Coconut source)
    "onlyUnique",  #446 (line in Coconut source)
    "checkUnique",  #447 (line in Coconut source)
    "checkUniqueUpdateable",  #448 (line in Coconut source)
    "replaceUnique",  #449 (line in Coconut source)
    "PersistText",  #450 (line in Coconut source)
    "PersistByteString",  #451 (line in Coconut source)
    "PersistInt64",  #452 (line in Coconut source)
    "PersistDouble",  #453 (line in Coconut source)
    "PersistRational",  #454 (line in Coconut source)
    "PersistBool",  #455 (line in Coconut source)
    "PersistDay",  #456 (line in Coconut source)
    "PersistTimeOfDay",  #457 (line in Coconut source)
    "PersistUTCTime",  #458 (line in Coconut source)
    "PersistNull",  #459 (line in Coconut source)
    "PersistList",  #460 (line in Coconut source)
    "PersistMap",  #461 (line in Coconut source)
    "SqlString",  #462 (line in Coconut source)
    "SqlInt32",  #463 (line in Coconut source)
    "SqlInt64",  #464 (line in Coconut source)
    "SqlReal",  #465 (line in Coconut source)
    "SqlNumeric",  #466 (line in Coconut source)
    "SqlBool",  #467 (line in Coconut source)
    "SqlDay",  #468 (line in Coconut source)
    "SqlTime",  #469 (line in Coconut source)
    "SqlDayTime",  #470 (line in Coconut source)
    "SqlBlob",  #471 (line in Coconut source)
    "SqlOther",  #472 (line in Coconut source)
    "Cascade",  #473 (line in Coconut source)
    "Restrict",  #474 (line in Coconut source)
    "SetNull",  #475 (line in Coconut source)
    "SetDefault",  #476 (line in Coconut source)
    "Eq",  #477 (line in Coconut source)
    "Ne",  #478 (line in Coconut source)
    "Gt",  #479 (line in Coconut source)
    "Lt",  #480 (line in Coconut source)
    "Ge",  #481 (line in Coconut source)
    "Le",  #482 (line in Coconut source)
    "In",  #483 (line in Coconut source)
    "NotIn",  #484 (line in Coconut source)
    "BackendSpecificFilter",  #485 (line in Coconut source)
    "FieldFilter",  #486 (line in Coconut source)
    "FilterAnd",  #487 (line in Coconut source)
    "FilterOr",  #488 (line in Coconut source)
    "Assign",  #489 (line in Coconut source)
    "Add",  #490 (line in Coconut source)
    "Subtract",  #491 (line in Coconut source)
    "Multiply",  #492 (line in Coconut source)
    "Divide",  #493 (line in Coconut source)
    "Asc",  #494 (line in Coconut source)
    "Desc",  #495 (line in Coconut source)
    "OffsetBy",  #496 (line in Coconut source)
    "LimitTo",  #497 (line in Coconut source)
    "fieldLens",  #498 (line in Coconut source)
    "insertUnique_"]  #499 (line in Coconut source)
