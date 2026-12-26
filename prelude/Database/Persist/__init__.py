#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8b8214e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Database/Persist/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist (the persistent package): a database whose tables are data
types. Database.Persist.Sqlite and Database.Persist.Postgresql have this, and
how to use it with each of those databases.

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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistJSON  #23 (line in Coconut source)
from prelude.Database.Persist.PersistValue import derivePersistField  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValueError  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValue  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlType  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import sqlType  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Database.Persist.Types import Key  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import toSqlKey  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import fromSqlKey  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import keyToValues  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import EntityFields  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import entityFields  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import persistIdField  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import CascadeAction  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import UniqueDef  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import entity  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import toDatabaseName  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import fromPersistValues  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import unique  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueKeys  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToValues  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistUpdate  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import Update  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import limitOffsetOrder  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistError  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistMarshalError  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistInvalidField  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import PersistForeignConstraintUnmet  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import OnlyUniqueException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import UpdateException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import KeyNotFound  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Types import UpsertError  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Database.Persist.Class import get  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getJust  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getJustEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import existsBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import getByValue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import selectList  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import selectFirst  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import selectSource  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import selectKeysList  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import selectKeys  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import count  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import exists  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import belongsTo  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import belongsToJust  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insert_  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertMany_  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertEntityMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertKey  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertRecord  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertUniqueEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import insertBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import replace  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import update  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import updateGet  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import updateWhere  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import updateWhereCount  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import delete  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import deleteBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import deleteWhere  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import deleteWhereCount  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import repsert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import repsertMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import upsert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import upsertBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import putMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import onlyUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import checkUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import checkUniqueUpdateable  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.Class import replaceUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistByteString  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDouble  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistRational  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistBool  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDay  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistTimeOfDay  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistUTCTime  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistMap  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistArray  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistLiteral  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlString  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt32  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt64  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlReal  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlNumeric  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBool  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDay  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlTime  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDayTime  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBlob  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlOther  # NOQA (re-exported)  #128 (line in Coconut source)
from prelude.Database.Persist.Types import Cascade  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Restrict  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import SetNull  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import SetDefault  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Gt  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Lt  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Ge  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Le  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import In  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import BackendSpecificFilter  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import FilterAnd  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import FilterOr  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Add  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Database.Persist.Class import fieldLens  # NOQA (re-exported)  #182 (line in Coconut source)
from prelude.Database.Persist.Class import insertUnique_  # NOQA (re-exported)  #182 (line in Coconut source)



if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _compared(op: PersistFilter, x: T.Any, y: T.Any) -> T.Any:  #203 (line in Coconut source)
        """A filter of an entity's field, or whatever something else's __sqlCompare__ makes of it."""  #203 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(EntityField, _coconut.typing.cast(EntityField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #206 (line in Coconut source)
            _coconut_case_x_0 = x  #206 (line in Coconut source)
            return FieldFilter(_coconut_case_x_0, y, op)  #206 (line in Coconut source)
        _coconut_case_x_1 = x  #207 (line in Coconut source)
        _coconut_case_y_0 = y  #207 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__sqlCompare__"):  #207 (line in Coconut source)
            return method(_coconut_case_x_1, "__sqlCompare__")(op, _coconut_case_y_0)  #207 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #208 (line in Coconut source)
        raise TypeError(f"not a field to compare: {_coconut_case_x_2!r}")  #209 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": 'PersistFilter', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #203 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """A filter of an entity's field, or whatever something else's __sqlCompare__ makes of it."""  #203 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #206 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #206 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_0  #206 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, EntityField):  #206 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                op = _coconut_match_set_name_op  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)
                y = _coconut_match_set_name_y  #206 (line in Coconut source)

                return _coconut_tail_call_of(FieldFilter)(x, y, op)  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #207 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #207 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_3  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #207 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                op = _coconut_match_set_name_op  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  #207 (line in Coconut source)
                y = _coconut_match_set_name_y  #207 (line in Coconut source)
                if (defines)(x, "__sqlCompare__"):  #207 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__sqlCompare__"))(op, y)  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_0 = False  #207 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  #208 (line in Coconut source)

                raise TypeError(f"not a field to compare: {x!r}")  #209 (line in Coconut source)



        if _coconut_match_check_0 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




@_coconut_tco  #212 (line in Coconut source)
def _coconut_op_U3d_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    (==.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Eq(), field, x)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U2e)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _coconut_op_U21_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    (!=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    -- also of rows where the field is null, unless that's what it's compared with
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Ne(), field, x)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3d_U2e)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _coconut_op_U3c_U2e(field: T.Any, x: T.Any) -> T.Any:  #227 (line in Coconut source)
    """
    (<.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Lt(), field, x)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _coconut_op_U3c_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #234 (line in Coconut source)
    """
    (<=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Le(), field, x)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U2e)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _coconut_op_U3e_U2e(field: T.Any, x: T.Any) -> T.Any:  #241 (line in Coconut source)
    """
    (>.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Gt(), field, x)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2e)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _coconut_op_U3e_U3d_U2e(field: T.Any, x: T.Any) -> T.Any:  #248 (line in Coconut source)
    """
    (>=.) :: PersistField typ => EntityField v typ -> typ -> Filter v
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(Ge(), field, x)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3d_U2e)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _coconut_op_U3c_U2d_U2e(field: T.Any, xs: T.Any) -> T.Any:  #255 (line in Coconut source)
    """
    (<-.) :: PersistField typ => EntityField v typ -> [typ] -> Filter v
    -- is one of
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(In(), field, xs)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U2e)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _coconut_op_U2f_U3c_U2d_U2e(field: T.Any, xs: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    (/<-.) :: PersistField typ => EntityField v typ -> [typ] -> Filter v
    -- isn't any of
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(NotIn(), field, xs)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3c_U2d_U2e)  #263 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _either(a: T.Any, b: T.Any) -> T.Any:  #271 (line in Coconut source)

        _coconut_case_a_0 = a  #273 (line in Coconut source)
        _coconut_case_b_0 = b  #273 (line in Coconut source)
        if (defines)(_coconut_case_a_0, "__sqlOr__"):  #273 (line in Coconut source)
            return method(_coconut_case_a_0, "__sqlOr__")(_coconut_case_b_0)  #273 (line in Coconut source)
        _coconut_case_a_1 = _coconut_sentinel  #274 (line in Coconut source)
        return [FilterOr([FilterAnd(list(_coconut_case_a_1)), FilterAnd(list(b))]),]  #274 (line in Coconut source)


else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #271 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_1:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #273 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #273 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #273 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                a = _coconut_match_set_name_a  #273 (line in Coconut source)
                b = _coconut_match_set_name_b  #273 (line in Coconut source)
                if (defines)(a, "__sqlOr__"):  #273 (line in Coconut source)

                    return _coconut_tail_call_of(method(a, "__sqlOr__"))(b)  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_1 = False  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #274 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #274 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_8  #274 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_9  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)
                a = _coconut_match_set_name_a  #274 (line in Coconut source)
                b = _coconut_match_set_name_b  #274 (line in Coconut source)

                return [FilterOr([FilterAnd(list(a)), FilterAnd(list(b))]),]  #274 (line in Coconut source)



        if _coconut_match_check_1 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




@_coconut_tco  #277 (line in Coconut source)
def _coconut_op_U7c_U7c_U2e(a: T.Any, b: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    (||.) :: [Filter v] -> [Filter v] -> [Filter v]
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_either)(a, b)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U2e)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _updated(  #284 (line in Coconut source)
    op: PersistUpdate,  #285 (line in Coconut source)
    field: EntityField[T.Any, T.Any],  #286 (line in Coconut source)
    x: T.Any  #287 (line in Coconut source)
    ) -> Update[T.Any]:  #288 (line in Coconut source)
    return _coconut_tail_call_of(Update)(field, x, op)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _coconut_op_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #291 (line in Coconut source)
    """
    (=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Assign(), field, x)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U2e)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _coconut_op_U2b_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #298 (line in Coconut source)
    """
    (+=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Add(), field, x)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U3d_U2e)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _coconut_op_U2d_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #305 (line in Coconut source)
    """
    (-=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Subtract(), field, x)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3d_U2e)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _coconut_op_U2a_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #312 (line in Coconut source)
    """
    (*=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Multiply(), field, x)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U3d_U2e)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _coconut_op_U2f_U3d_U2e(field: EntityField[T.Any, T.Any], x: T.Any) -> Update[T.Any]:  #319 (line in Coconut source)
    """
    (/=.) :: PersistField typ => EntityField v typ -> typ -> Update v
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(Divide(), field, x)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U2e)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def listToJSON(xs: _coconut.typing.Sequence[PersistValue]) -> str:  #326 (line in Coconut source)
    """
    listToJSON :: [PersistValue] -> Text
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(list(xs)))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToJSON)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def mapToJSON(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, PersistValue])]) -> str:  #333 (line in Coconut source)
    """
    mapToJSON :: [(Text, PersistValue)] -> Text
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(toPersistJSON)(toPersistValue(dict(items)))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapToJSON)  #333 (line in Coconut source)


__all__ = [  #340 (line in Coconut source)
    "listToJSON",  #341 (line in Coconut source)
    "mapToJSON", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #342 (line in Coconut source)
    "derivePersistField",  #357 (line in Coconut source)
    "PersistValue",  #358 (line in Coconut source)
    "toPersistValue",  #359 (line in Coconut source)
    "fromPersistValueError",  #360 (line in Coconut source)
    "fromPersistValue",  #361 (line in Coconut source)
    "SqlType",  #362 (line in Coconut source)
    "sqlType",  #363 (line in Coconut source)
    "Key",  #364 (line in Coconut source)
    "toSqlKey",  #365 (line in Coconut source)
    "fromSqlKey",  #366 (line in Coconut source)
    "keyToValues",  #367 (line in Coconut source)
    "keyFromValues",  #368 (line in Coconut source)
    "Entity",  #369 (line in Coconut source)
    "EntityField",  #370 (line in Coconut source)
    "EntityFields",  #371 (line in Coconut source)
    "entityFields",  #372 (line in Coconut source)
    "persistIdField",  #373 (line in Coconut source)
    "CascadeAction",  #374 (line in Coconut source)
    "FieldDef",  #375 (line in Coconut source)
    "UniqueDef",  #376 (line in Coconut source)
    "EntityDef",  #377 (line in Coconut source)
    "entity",  #378 (line in Coconut source)
    "toDatabaseName",  #379 (line in Coconut source)
    "entityDef",  #380 (line in Coconut source)
    "getEntityKeyFields",  #381 (line in Coconut source)
    "keyAndEntityFields",  #382 (line in Coconut source)
    "persistFieldDef",  #383 (line in Coconut source)
    "toPersistFields",  #384 (line in Coconut source)
    "fromPersistValues",  #385 (line in Coconut source)
    "fromEntityValues",  #386 (line in Coconut source)
    "Unique",  #387 (line in Coconut source)
    "unique",  #388 (line in Coconut source)
    "persistUniqueKeys",  #389 (line in Coconut source)
    "persistUniqueToFieldNames",  #390 (line in Coconut source)
    "persistUniqueToValues",  #391 (line in Coconut source)
    "PersistFilter",  #392 (line in Coconut source)
    "Filter",  #393 (line in Coconut source)
    "PersistUpdate",  #394 (line in Coconut source)
    "Update",  #395 (line in Coconut source)
    "SelectOpt",  #396 (line in Coconut source)
    "limitOffsetOrder",  #397 (line in Coconut source)
    "PersistException",  #398 (line in Coconut source)
    "PersistError",  #399 (line in Coconut source)
    "PersistMarshalError",  #400 (line in Coconut source)
    "PersistInvalidField",  #401 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #402 (line in Coconut source)
    "OnlyUniqueException",  #403 (line in Coconut source)
    "UpdateException",  #404 (line in Coconut source)
    "KeyNotFound",  #405 (line in Coconut source)
    "UpsertError",  #406 (line in Coconut source)
    "get",  #407 (line in Coconut source)
    "getEntity",  #408 (line in Coconut source)
    "getJust",  #409 (line in Coconut source)
    "getJustEntity",  #410 (line in Coconut source)
    "getMany",  #411 (line in Coconut source)
    "getBy",  #412 (line in Coconut source)
    "existsBy",  #413 (line in Coconut source)
    "getByValue",  #414 (line in Coconut source)
    "selectList",  #415 (line in Coconut source)
    "selectFirst",  #416 (line in Coconut source)
    "selectSource",  #417 (line in Coconut source)
    "selectKeysList",  #418 (line in Coconut source)
    "selectKeys",  #419 (line in Coconut source)
    "count",  #420 (line in Coconut source)
    "exists",  #421 (line in Coconut source)
    "belongsTo",  #422 (line in Coconut source)
    "belongsToJust",  #423 (line in Coconut source)
    "insert",  #424 (line in Coconut source)
    "insert_",  #425 (line in Coconut source)
    "insertMany",  #426 (line in Coconut source)
    "insertMany_",  #427 (line in Coconut source)
    "insertEntityMany",  #428 (line in Coconut source)
    "insertKey",  #429 (line in Coconut source)
    "insertEntity",  #430 (line in Coconut source)
    "insertRecord",  #431 (line in Coconut source)
    "insertUnique",  #432 (line in Coconut source)
    "insertUniqueEntity",  #433 (line in Coconut source)
    "insertBy",  #434 (line in Coconut source)
    "replace",  #435 (line in Coconut source)
    "update",  #436 (line in Coconut source)
    "updateGet",  #437 (line in Coconut source)
    "updateWhere",  #438 (line in Coconut source)
    "updateWhereCount",  #439 (line in Coconut source)
    "delete",  #440 (line in Coconut source)
    "deleteBy",  #441 (line in Coconut source)
    "deleteWhere",  #442 (line in Coconut source)
    "deleteWhereCount",  #443 (line in Coconut source)
    "repsert",  #444 (line in Coconut source)
    "repsertMany",  #445 (line in Coconut source)
    "upsert",  #446 (line in Coconut source)
    "upsertBy",  #447 (line in Coconut source)
    "putMany",  #448 (line in Coconut source)
    "onlyUnique",  #449 (line in Coconut source)
    "checkUnique",  #450 (line in Coconut source)
    "checkUniqueUpdateable",  #451 (line in Coconut source)
    "replaceUnique",  #452 (line in Coconut source)
    "PersistText",  #453 (line in Coconut source)
    "PersistByteString",  #454 (line in Coconut source)
    "PersistInt64",  #455 (line in Coconut source)
    "PersistDouble",  #456 (line in Coconut source)
    "PersistRational",  #457 (line in Coconut source)
    "PersistBool",  #458 (line in Coconut source)
    "PersistDay",  #459 (line in Coconut source)
    "PersistTimeOfDay",  #460 (line in Coconut source)
    "PersistUTCTime",  #461 (line in Coconut source)
    "PersistNull",  #462 (line in Coconut source)
    "PersistList",  #463 (line in Coconut source)
    "PersistMap",  #464 (line in Coconut source)
    "PersistArray",  #465 (line in Coconut source)
    "PersistLiteral",  #466 (line in Coconut source)
    "SqlString",  #467 (line in Coconut source)
    "SqlInt32",  #468 (line in Coconut source)
    "SqlInt64",  #469 (line in Coconut source)
    "SqlReal",  #470 (line in Coconut source)
    "SqlNumeric",  #471 (line in Coconut source)
    "SqlBool",  #472 (line in Coconut source)
    "SqlDay",  #473 (line in Coconut source)
    "SqlTime",  #474 (line in Coconut source)
    "SqlDayTime",  #475 (line in Coconut source)
    "SqlBlob",  #476 (line in Coconut source)
    "SqlOther",  #477 (line in Coconut source)
    "Cascade",  #478 (line in Coconut source)
    "Restrict",  #479 (line in Coconut source)
    "SetNull",  #480 (line in Coconut source)
    "SetDefault",  #481 (line in Coconut source)
    "Eq",  #482 (line in Coconut source)
    "Ne",  #483 (line in Coconut source)
    "Gt",  #484 (line in Coconut source)
    "Lt",  #485 (line in Coconut source)
    "Ge",  #486 (line in Coconut source)
    "Le",  #487 (line in Coconut source)
    "In",  #488 (line in Coconut source)
    "NotIn",  #489 (line in Coconut source)
    "BackendSpecificFilter",  #490 (line in Coconut source)
    "FieldFilter",  #491 (line in Coconut source)
    "FilterAnd",  #492 (line in Coconut source)
    "FilterOr",  #493 (line in Coconut source)
    "Assign",  #494 (line in Coconut source)
    "Add",  #495 (line in Coconut source)
    "Subtract",  #496 (line in Coconut source)
    "Multiply",  #497 (line in Coconut source)
    "Divide",  #498 (line in Coconut source)
    "Asc",  #499 (line in Coconut source)
    "Desc",  #500 (line in Coconut source)
    "OffsetBy",  #501 (line in Coconut source)
    "LimitTo",  #502 (line in Coconut source)
    "fieldLens",  #503 (line in Coconut source)
    "insertUnique_"]  #504 (line in Coconut source)
