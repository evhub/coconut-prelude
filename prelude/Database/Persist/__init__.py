#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5c00350

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": 'PersistFilter', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #201 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """A filter of an entity's field, or whatever something else's __sqlCompare__ makes of it."""  #200 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #200 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #203 (line in Coconut source)
                op = _coconut_sentinel  #203 (line in Coconut source)
                x = _coconut_sentinel  #203 (line in Coconut source)
                y = _coconut_sentinel  #203 (line in Coconut source)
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
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #204 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #204 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #204 (line in Coconut source)
                op = _coconut_sentinel  #204 (line in Coconut source)
                x = _coconut_sentinel  #204 (line in Coconut source)
                y = _coconut_sentinel  #204 (line in Coconut source)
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
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
                x = _coconut_sentinel  #205 (line in Coconut source)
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

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #269 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #268 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #268 (line in Coconut source)
        if not _coconut_match_check_1:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #270 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #270 (line in Coconut source)
                a = _coconut_sentinel  #270 (line in Coconut source)
                b = _coconut_sentinel  #270 (line in Coconut source)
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
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #271 (line in Coconut source)
                a = _coconut_sentinel  #271 (line in Coconut source)
                b = _coconut_sentinel  #271 (line in Coconut source)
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
def _updated(op: PersistUpdate, field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #281 (line in Coconut source)
    return _coconut_tail_call_of(Update)(field, x, op)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _coconut_op_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #284 (line in Coconut source)
    """
    (=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Assign(), field, x)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U2e)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _coconut_op_U2b_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #291 (line in Coconut source)
    """
    (+=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Add(), field, x)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U3d_U2e)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _coconut_op_U2d_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #298 (line in Coconut source)
    """
    (-=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Subtract(), field, x)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3d_U2e)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _coconut_op_U2a_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #305 (line in Coconut source)
    """
    (*=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Multiply(), field, x)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U3d_U2e)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _coconut_op_U2f_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #312 (line in Coconut source)
    """
    (/=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Divide(), field, x)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U2e)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def listToJSON(xs: _coconut.typing.Sequence[PersistValue]) -> str:  #319 (line in Coconut source)
    """
    listToJSON :: [PersistValue] -> Text
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(list(xs)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToJSON)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def mapToJSON(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, PersistValue])]) -> str:  #326 (line in Coconut source)
    """
    mapToJSON :: [(Text, PersistValue)] -> Text
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(dict(items)))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapToJSON)  #326 (line in Coconut source)


__all__ = [  #333 (line in Coconut source)
    "listToJSON",  #334 (line in Coconut source)
    "mapToJSON", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #335 (line in Coconut source)
    "derivePersistField",  #350 (line in Coconut source)
    "PersistValue",  #351 (line in Coconut source)
    "toPersistValue",  #352 (line in Coconut source)
    "fromPersistValueError",  #353 (line in Coconut source)
    "fromPersistValue",  #354 (line in Coconut source)
    "SqlType",  #355 (line in Coconut source)
    "sqlType",  #356 (line in Coconut source)
    "Key",  #357 (line in Coconut source)
    "toSqlKey",  #358 (line in Coconut source)
    "fromSqlKey",  #359 (line in Coconut source)
    "keyToValues",  #360 (line in Coconut source)
    "keyFromValues",  #361 (line in Coconut source)
    "Entity",  #362 (line in Coconut source)
    "EntityField",  #363 (line in Coconut source)
    "EntityFields",  #364 (line in Coconut source)
    "entityFields",  #365 (line in Coconut source)
    "persistIdField",  #366 (line in Coconut source)
    "CascadeAction",  #367 (line in Coconut source)
    "FieldDef",  #368 (line in Coconut source)
    "UniqueDef",  #369 (line in Coconut source)
    "EntityDef",  #370 (line in Coconut source)
    "entity",  #371 (line in Coconut source)
    "toDatabaseName",  #372 (line in Coconut source)
    "entityDef",  #373 (line in Coconut source)
    "getEntityKeyFields",  #374 (line in Coconut source)
    "keyAndEntityFields",  #375 (line in Coconut source)
    "persistFieldDef",  #376 (line in Coconut source)
    "toPersistFields",  #377 (line in Coconut source)
    "fromPersistValues",  #378 (line in Coconut source)
    "fromEntityValues",  #379 (line in Coconut source)
    "Unique",  #380 (line in Coconut source)
    "unique",  #381 (line in Coconut source)
    "persistUniqueKeys",  #382 (line in Coconut source)
    "persistUniqueToFieldNames",  #383 (line in Coconut source)
    "persistUniqueToValues",  #384 (line in Coconut source)
    "PersistFilter",  #385 (line in Coconut source)
    "Filter",  #386 (line in Coconut source)
    "PersistUpdate",  #387 (line in Coconut source)
    "Update",  #388 (line in Coconut source)
    "SelectOpt",  #389 (line in Coconut source)
    "limitOffsetOrder",  #390 (line in Coconut source)
    "PersistException",  #391 (line in Coconut source)
    "PersistError",  #392 (line in Coconut source)
    "PersistMarshalError",  #393 (line in Coconut source)
    "PersistInvalidField",  #394 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #395 (line in Coconut source)
    "OnlyUniqueException",  #396 (line in Coconut source)
    "UpdateException",  #397 (line in Coconut source)
    "KeyNotFound",  #398 (line in Coconut source)
    "UpsertError",  #399 (line in Coconut source)
    "get",  #400 (line in Coconut source)
    "getEntity",  #401 (line in Coconut source)
    "getJust",  #402 (line in Coconut source)
    "getJustEntity",  #403 (line in Coconut source)
    "getMany",  #404 (line in Coconut source)
    "getBy",  #405 (line in Coconut source)
    "existsBy",  #406 (line in Coconut source)
    "getByValue",  #407 (line in Coconut source)
    "selectList",  #408 (line in Coconut source)
    "selectFirst",  #409 (line in Coconut source)
    "selectSource",  #410 (line in Coconut source)
    "selectKeysList",  #411 (line in Coconut source)
    "selectKeys",  #412 (line in Coconut source)
    "count",  #413 (line in Coconut source)
    "exists",  #414 (line in Coconut source)
    "belongsTo",  #415 (line in Coconut source)
    "belongsToJust",  #416 (line in Coconut source)
    "insert",  #417 (line in Coconut source)
    "insert_",  #418 (line in Coconut source)
    "insertMany",  #419 (line in Coconut source)
    "insertMany_",  #420 (line in Coconut source)
    "insertEntityMany",  #421 (line in Coconut source)
    "insertKey",  #422 (line in Coconut source)
    "insertEntity",  #423 (line in Coconut source)
    "insertRecord",  #424 (line in Coconut source)
    "insertUnique",  #425 (line in Coconut source)
    "insertUniqueEntity",  #426 (line in Coconut source)
    "insertBy",  #427 (line in Coconut source)
    "replace",  #428 (line in Coconut source)
    "update",  #429 (line in Coconut source)
    "updateGet",  #430 (line in Coconut source)
    "updateWhere",  #431 (line in Coconut source)
    "updateWhereCount",  #432 (line in Coconut source)
    "delete",  #433 (line in Coconut source)
    "deleteBy",  #434 (line in Coconut source)
    "deleteWhere",  #435 (line in Coconut source)
    "deleteWhereCount",  #436 (line in Coconut source)
    "repsert",  #437 (line in Coconut source)
    "repsertMany",  #438 (line in Coconut source)
    "upsert",  #439 (line in Coconut source)
    "upsertBy",  #440 (line in Coconut source)
    "putMany",  #441 (line in Coconut source)
    "onlyUnique",  #442 (line in Coconut source)
    "checkUnique",  #443 (line in Coconut source)
    "checkUniqueUpdateable",  #444 (line in Coconut source)
    "replaceUnique",  #445 (line in Coconut source)
    "PersistText",  #446 (line in Coconut source)
    "PersistByteString",  #447 (line in Coconut source)
    "PersistInt64",  #448 (line in Coconut source)
    "PersistDouble",  #449 (line in Coconut source)
    "PersistRational",  #450 (line in Coconut source)
    "PersistBool",  #451 (line in Coconut source)
    "PersistDay",  #452 (line in Coconut source)
    "PersistTimeOfDay",  #453 (line in Coconut source)
    "PersistUTCTime",  #454 (line in Coconut source)
    "PersistNull",  #455 (line in Coconut source)
    "PersistList",  #456 (line in Coconut source)
    "PersistMap",  #457 (line in Coconut source)
    "SqlString",  #458 (line in Coconut source)
    "SqlInt32",  #459 (line in Coconut source)
    "SqlInt64",  #460 (line in Coconut source)
    "SqlReal",  #461 (line in Coconut source)
    "SqlNumeric",  #462 (line in Coconut source)
    "SqlBool",  #463 (line in Coconut source)
    "SqlDay",  #464 (line in Coconut source)
    "SqlTime",  #465 (line in Coconut source)
    "SqlDayTime",  #466 (line in Coconut source)
    "SqlBlob",  #467 (line in Coconut source)
    "SqlOther",  #468 (line in Coconut source)
    "Cascade",  #469 (line in Coconut source)
    "Restrict",  #470 (line in Coconut source)
    "SetNull",  #471 (line in Coconut source)
    "SetDefault",  #472 (line in Coconut source)
    "Eq",  #473 (line in Coconut source)
    "Ne",  #474 (line in Coconut source)
    "Gt",  #475 (line in Coconut source)
    "Lt",  #476 (line in Coconut source)
    "Ge",  #477 (line in Coconut source)
    "Le",  #478 (line in Coconut source)
    "In",  #479 (line in Coconut source)
    "NotIn",  #480 (line in Coconut source)
    "BackendSpecificFilter",  #481 (line in Coconut source)
    "FieldFilter",  #482 (line in Coconut source)
    "FilterAnd",  #483 (line in Coconut source)
    "FilterOr",  #484 (line in Coconut source)
    "Assign",  #485 (line in Coconut source)
    "Add",  #486 (line in Coconut source)
    "Subtract",  #487 (line in Coconut source)
    "Multiply",  #488 (line in Coconut source)
    "Divide",  #489 (line in Coconut source)
    "Asc",  #490 (line in Coconut source)
    "Desc",  #491 (line in Coconut source)
    "OffsetBy",  #492 (line in Coconut source)
    "LimitTo",  #493 (line in Coconut source)
    "fieldLens",  #494 (line in Coconut source)
    "insertUnique_"]  #495 (line in Coconut source)
