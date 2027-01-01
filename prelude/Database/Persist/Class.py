#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd71ae880

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Database/Persist/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Class: what can be done with entities. An action that isn't
about a particular record, or key, or field takes the entity first, which
Haskell infers: selectList(Person, [], []).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)


from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Monad import mapM  #25 (line in Coconut source)
from prelude.Control.Monad import mapM_  #25 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistBool  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #27 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import PrefixTableName  #33 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import decorateSQLWithLimitOffset  #33 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import filterClauseWithVals  #33 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import orderClause  #33 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import updateClause  #33 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #40 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _parsed  #40 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _rows  #40 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #40 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #40 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #40 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import ISRInsertGet  #48 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import ISRSingle  #48 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #48 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #48 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #54 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  #54 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #54 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  #54 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  #54 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  #54 (line in Coconut source)
from prelude.Database.Persist.Types import In  #54 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #54 (line in Coconut source)
from prelude.Database.Persist.Types import KeyNotFound  #54 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #54 (line in Coconut source)
from prelude.Database.Persist.Types import OnlyUniqueException  #54 (line in Coconut source)
from prelude.Database.Persist.Types import PersistForeignConstraintUnmet  #54 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  #54 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  #54 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #54 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #54 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #54 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #54 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #54 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #54 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  #54 (line in Coconut source)
from prelude.Database.Persist.Types import keyToValues  #54 (line in Coconut source)
from prelude.Database.Persist.Types import limitOffsetOrder  #54 (line in Coconut source)
from prelude.Database.Persist.Types import persistIdField  #54 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueKeys  #54 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  #54 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToValues  #54 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  #54 (line in Coconut source)


# SQL:


@_coconut_tco  #89 (line in Coconut source)
def _table(conn: SqlBackend, entity: T.Any) -> str:  #89 (line in Coconut source)
    return _coconut_tail_call_of(conn.connEscape)(  #89 (line in Coconut source)
        entityDef(entity).entityDB)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #89 (line in Coconut source)


def _names(conn: SqlBackend, fields: _coconut.typing.Iterable[FieldDef]) -> str:  #94 (line in Coconut source)
    return ",".join(  #94 (line in Coconut source)
        [conn.connEscape(field.fieldDB) for field in fields])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #94 (line in Coconut source)


def _by_key(conn: SqlBackend, definition: EntityDef) -> str:  #99 (line in Coconut source)
    return " WHERE " + " AND ".join(  #100 (line in Coconut source)
        [f"{conn.connEscape(field.fieldDB)}=?" for field in getEntityKeyFields(definition)])  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_key)  #99 (line in Coconut source)


def _insert_sql(  #105 (line in Coconut source)
    conn: SqlBackend,  #106 (line in Coconut source)
    definition: EntityDef,  #107 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #108 (line in Coconut source)
    rows: int=1  #109 (line in Coconut source)
    ) -> str:  #110 (line in Coconut source)
    """INSERT, with a ? for each field of each row."""  #111 (line in Coconut source)
    start = f"INSERT INTO {conn.connEscape(definition.entityDB)}"  #112 (line in Coconut source)
    marks = ",".join(["?" for _ in fields])  #113 (line in Coconut source)
    return f"{start}({_names(conn, fields)}) VALUES " + ",".join([f"({marks})" for _ in range(rows)]) if fields else (  #114 (line in Coconut source)
        start + " DEFAULT VALUES")  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #105 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #119 (line in Coconut source)

def _select(  #119 (line in Coconut source)
    entity: type[_coconut_typevar_R_0],  #120 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_0]],  #121 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_0]],  #122 (line in Coconut source)
    columns: _coconut.typing.Callable[[EntityDef], _coconut.typing.Iterable[FieldDef]],  #123 (line in Coconut source)
    conn: SqlBackend) -> (  #124 (line in Coconut source)
    _coconut.typing.Tuple[str, T.List[PersistValue]]):  #125 (line in Coconut source)
    limit, offset, orders = limitOffsetOrder(opts)  #126 (line in Coconut source)
    where_sql, values = filterClauseWithVals(nothing, conn, filters)  #127 (line in Coconut source)
    order_sql = orderClause(nothing, conn, orders)  #128 (line in Coconut source)
    sql = f"SELECT {_names(conn, columns(entityDef(entity)))} FROM {_table(conn, entity)}{where_sql}{order_sql}"  #129 (line in Coconut source)
    return (decorateSQLWithLimitOffset(conn.connNoLimit, limit, offset, sql), values)  #130 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #119 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def get(key: Key[_coconut_typevar_R_1]) -> SqlPersistT[Maybe[_coconut_typevar_R_1]]:  #136 (line in Coconut source)
    """
    get :: Key record -> ReaderT backend m (Maybe record)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__fmap__)(lambda found: found.__fmap__(((lambda _coconut_obj: _coconut_obj.entityVal) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal"))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #136 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def getEntity(key: Key[_coconut_typevar_R_2]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_2]]]:  #143 (line in Coconut source)
    """
    getEntity :: Key e -> ReaderT backend m (Maybe (Entity e))
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(selectFirst)(key.entity, [FieldFilter(persistIdField(key.entity), key, Eq()),], [])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntity)  #143 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def _found(what: str, found: Maybe[_coconut_typevar_A_0]) -> SqlPersistT[_coconut_typevar_A_0]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #151 (line in Coconut source)
        lambda _: maybe(throwIO(PersistForeignConstraintUnmet(what)), IO.__pure__, found))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #150 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def getJust(key: Key[_coconut_typevar_R_3]) -> SqlPersistT[_coconut_typevar_R_3]:  #156 (line in Coconut source)
    """
    getJust :: Key record -> ReaderT backend m record
    -- a PersistForeignConstraintUnmet if it isn't there
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(get(key).__bind__)(_coconut_partial(_found, repr(key)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJust)  #156 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def getJustEntity(key: Key[_coconut_typevar_R_4]) -> SqlPersistT[Entity[_coconut_typevar_R_4]]:  #164 (line in Coconut source)
    """
    getJustEntity :: Key record -> ReaderT backend m (Entity record)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__bind__)(_coconut_partial(_found, repr(key)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJustEntity)  #164 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def getMany(keys: _coconut.typing.Sequence[Key[_coconut_typevar_R_5]]) -> SqlPersistT[T.Mapping[Key[_coconut_typevar_R_5], _coconut_typevar_R_5]]:  #171 (line in Coconut source)
    """
    getMany :: [Key record] -> ReaderT backend m (Map (Key record) record)
    -- those that are there
    """  #175 (line in Coconut source)
    _coconut_case_match_to_0 = list(keys)  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #177 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #177 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #177 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #177 (line in Coconut source)
            _coconut_case_match_check_0 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #177 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(frozendict()))  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #178 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #178 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #178 (line in Coconut source)
                key = _coconut.unmatched  #178 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #178 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_case_match_to_0[0]  #178 (line in Coconut source)
                _coconut_case_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_case_match_check_0:  #178 (line in Coconut source)
                key = _coconut_match_set_name_key  #178 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #178 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [key] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
            return _coconut_tail_call_of(selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In()),], []).__fmap__)(  #178 (line in Coconut source)
                lambda rows: frozendict(((row.entityKey, row.entityVal) for row in rows)))  #179 (line in Coconut source)


    raise _coconut_MatchError('match list(keys):', _coconut_case_match_to_0)  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMany)  #171 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def getBy(key: Unique[_coconut_typevar_R_6]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_6]]]:  #183 (line in Coconut source)
    """
    getBy :: Unique record -> ReaderT backend m (Maybe (Entity record))
    -- the row with a unique key: getBy(unique(Person, name="ann"))
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(queryRows(_coconut_partial(fromEntityValues, key.entity), lambda conn: (  #188 (line in Coconut source)
        f"SELECT {_names(conn, keyAndEntityFields(entityDef(key.entity)))} FROM {_table(conn, key.entity)}"  #189 (line in Coconut source)
        + _by_unique(conn, key),  #190 (line in Coconut source)
        persistUniqueToValues(key)  #191 (line in Coconut source)
        )).__fmap__)(_first)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBy)  #183 (line in Coconut source)


def _by_unique(conn: SqlBackend, key: Unique[T.Any]) -> str:  #195 (line in Coconut source)
    return " WHERE " + " AND ".join(  #196 (line in Coconut source)
        [f"{conn.connEscape(name)}=?" for _, name in persistUniqueToFieldNames(key)])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_unique)  #195 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def _first(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #201 (line in Coconut source)
    if xs:  #201 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #201 (line in Coconut source)
    return nothing  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def existsBy(key: Unique[T.Any]) -> SqlPersistT[bool]:  #204 (line in Coconut source)
    """
    existsBy :: Unique record -> ReaderT backend m Bool
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(getBy(key).__fmap__)(_coconut_complex_partial(isinstance, {1: Just}, 2, ()))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsBy)  #204 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #212 (line in Coconut source)

@do  #211 (line in Coconut source)
@_coconut_lazy_annotated  #212 (line in Coconut source)
async def _first_match(keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_7]]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_7]]]:  #212 (line in Coconut source)
    """The first row that has any of some unique keys."""  #213 (line in Coconut source)
    if not keys:  #214 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #215 (line in Coconut source)
    found = await getBy(keys[0])  #216 (line in Coconut source)
    return (  #217 (line in Coconut source)
        _first_match(keys[1:])  #218 (line in Coconut source)
        if (isinstance)(found, Nothing)  #219 (line in Coconut source)
        else withBackend(lambda _: IO.__pure__(found)))  #220 (line in Coconut source)



_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def getByValue(record: _coconut_typevar_R_8) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_8]]]:  #224 (line in Coconut source)
    """
    getByValue :: AtLeastOneUniqueKey record => record -> ReaderT backend m (Maybe (Entity record))
    -- a row with one of the unique keys that the record has
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_first_match)(persistUniqueKeys(record))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getByValue)  #224 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def selectList(  #232 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #233 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_9]],  #234 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_9]]  #235 (line in Coconut source)
    ) -> SqlPersistT[T.List[Entity[_coconut_typevar_R_9]]]:  #236 (line in Coconut source)
    """
    selectList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Entity record]
    -- all of the rows that every filter is true of
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(  #241 (line in Coconut source)
        fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectList)  #232 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def selectFirst(  #246 (line in Coconut source)
    entity: type[_coconut_typevar_R_10],  #247 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_10]],  #248 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_10]]  #249 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_10]]]:  #250 (line in Coconut source)
    """
    selectFirst :: [Filter record] -> [SelectOpt record] -> ReaderT backend m (Maybe (Entity record))
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(selectList(entity, filters, [LimitTo(1), *opts]).__fmap__)(_first)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFirst)  #246 (line in Coconut source)


_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def selectSource(  #257 (line in Coconut source)
    entity: type[_coconut_typevar_R_11],  #258 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_11]],  #259 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_11]]  #260 (line in Coconut source)
    ) -> ConduitT[T.Any, Entity[_coconut_typevar_R_11], Unit]:  #261 (line in Coconut source)
    """
    selectSource :: [Filter record] -> [SelectOpt record] -> ConduitM () (Entity record) (ReaderT backend m) ()
    -- selectList, but each row is only read when it's needed
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(  #266 (line in Coconut source)
        fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #257 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def selectKeysList(  #271 (line in Coconut source)
    entity: type[_coconut_typevar_R_12],  #272 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_12]],  #273 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_12]]  #274 (line in Coconut source)
    ) -> SqlPersistT[T.List[Key[_coconut_typevar_R_12]]]:  #275 (line in Coconut source)
    """
    selectKeysList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Key record]
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(  #279 (line in Coconut source)
        keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeysList)  #271 (line in Coconut source)


_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def selectKeys(  #284 (line in Coconut source)
    entity: type[_coconut_typevar_R_13],  #285 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_13]],  #286 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_13]]  #287 (line in Coconut source)
    ) -> ConduitT[T.Any, Key[_coconut_typevar_R_13], Unit]:  #288 (line in Coconut source)
    """
    selectKeys :: [Filter record] -> [SelectOpt record] -> ConduitT () (Key record) (ReaderT backend m) ()
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(  #292 (line in Coconut source)
        keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeys)  #284 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _number(sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]) -> SqlPersistT[int]:  #297 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def _coconut_lambda_0(row: T.List[PersistValue]) -> Either[str, int]:  #298 (line in Coconut source)
        if (isinstance)(row[0], (PersistInt64, PersistBool)):  #301 (line in Coconut source)
            # (whether something exists is a number in SQLite, and a bool in PostgreSQL)
            return _coconut_tail_call_of(Right)(int(row[0][0]))  #300 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a number")  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "PersistValue": lambda: PersistValue, "Either": lambda: Either, "str": lambda: str, "int": lambda: int})  #298 (line in Coconut source)



    return _coconut_tail_call_of(queryRows((_coconut_lambda_0)  #298 (line in Coconut source)
        , sql).__fmap__)(_coconut.operator.itemgetter((0)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #297 (line in Coconut source)


_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def count(entity: type[_coconut_typevar_R_14], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_14]]) -> SqlPersistT[int]:  #306 (line in Coconut source)
    """
    count :: [Filter record] -> ReaderT backend m Int
    """  #309 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #311 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #312 (line in Coconut source)
        return (f"SELECT COUNT(*) FROM {_table(conn, entity)}{where_sql}", values)  #313 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #311 (line in Coconut source)


    return _coconut_tail_call_of(_number)(sql)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #306 (line in Coconut source)


_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def exists(entity: type[_coconut_typevar_R_15], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_15]]) -> SqlPersistT[bool]:  #318 (line in Coconut source)
    """
    exists :: [Filter record] -> ReaderT backend m Bool
    """  #321 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #323 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #324 (line in Coconut source)
        return (f"SELECT EXISTS(SELECT 1 FROM {_table(conn, entity)}{where_sql})", values)  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #323 (line in Coconut source)


    return _coconut_tail_call_of(_number(sql).__fmap__)(bool)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #318 (line in Coconut source)


_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #330 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def belongsTo(foreign: _coconut.typing.Callable[[_coconut_typevar_R_16], Maybe[Key[_coconut_typevar_S_0]]], record: _coconut_typevar_R_16) -> SqlPersistT[Maybe[_coconut_typevar_S_0]]:  #330 (line in Coconut source)
    """
    belongsTo :: (ent1 -> Maybe (Key ent2)) -> ent1 -> ReaderT backend m (Maybe ent2)
    -- what a field that may be a key refers to: belongsTo(.editor, post)
    """  #334 (line in Coconut source)
    _coconut_case_match_to_1 = foreign(record)  #335 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #336 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #336 (line in Coconut source)
        key = _coconut.unmatched  #336 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #336 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #336 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #336 (line in Coconut source)
            _coconut_case_match_check_1 = True  #336 (line in Coconut source)
    if _coconut_case_match_check_1:  #336 (line in Coconut source)
        key = _coconut_match_set_name_key  #336 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #336 (line in Coconut source)
        return _coconut_tail_call_of(get)(key)  #336 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #337 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #337 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #337 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #337 (line in Coconut source)
                _coconut_case_match_check_1 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
            return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(nothing))  #337 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #335 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #335 (line in Coconut source)
                _coconut.match_already_handled()  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #335 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #335 (line in Coconut source)

    raise _coconut_MatchError('match foreign(record):', _coconut_case_match_to_1)  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsTo)  #330 (line in Coconut source)


_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #340 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def belongsToJust(foreign: _coconut.typing.Callable[[_coconut_typevar_R_17], Key[_coconut_typevar_S_1]], record: _coconut_typevar_R_17) -> SqlPersistT[_coconut_typevar_S_1]:  #340 (line in Coconut source)
    """
    belongsToJust :: (ent1 -> Key ent2) -> ent1 -> ReaderT backend m ent2
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(getJust)(foreign(record))  #344 (line in Coconut source)


# Inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsToJust)  #340 (line in Coconut source)


_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def insert(record: _coconut_typevar_R_18) -> SqlPersistT[Key[_coconut_typevar_R_18]]:  #350 (line in Coconut source)
    """
    insert :: record -> ReaderT backend m (Key record)
    -- a new row, whose key is the result
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(_coconut_complex_partial(_inserted, {1: record}, 2, ()))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #350 (line in Coconut source)


_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def _inserted(conn: SqlBackend, record: _coconut_typevar_R_19) -> IO[Key[_coconut_typevar_R_19]]:  #358 (line in Coconut source)
    entity: type[_coconut_typevar_R_19] = type(record)  #359 (line in Coconut source)
    definition = entityDef(entity)  #360 (line in Coconut source)
    sql = _insert_sql(conn, definition, definition.entityFields)  #361 (line in Coconut source)
    values = toPersistFields(record)  #362 (line in Coconut source)
    if definition.entityPrimary:  #363 (line in Coconut source)
        return _coconut_tail_call_of(_execute(conn, sql, values).__fmap__)(lambda _: _natural_key(record))  #364 (line in Coconut source)
    _coconut_case_match_to_2 = conn.connInsertSql(definition, sql)  #365 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #366 (line in Coconut source)
        _coconut_match_set_name_returning = _coconut.unmatched  #366 (line in Coconut source)
        returning = _coconut.unmatched  #366 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ISRSingle if TYPE_CHECKING or _coconut_type(ISRSingle) is _coconut_type else _coconut_checkable(ISRSingle)):  #366 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, ISRSingle, 'ISRSingle', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #366 (line in Coconut source)
            _coconut_match_set_name_returning = _coconut_match_temp_2[0]  #366 (line in Coconut source)
            _coconut_case_match_check_2 = True  #366 (line in Coconut source)
    if _coconut_case_match_check_2:  #366 (line in Coconut source)
        returning = _coconut_match_set_name_returning  #366 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #366 (line in Coconut source)
        rows = _rows(conn, returning, values)  #366 (line in Coconut source)
    else:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #367 (line in Coconut source)
            _coconut_match_set_name_first = _coconut.unmatched  #367 (line in Coconut source)
            _coconut_match_set_name_query = _coconut.unmatched  #367 (line in Coconut source)
            first = _coconut.unmatched  #367 (line in Coconut source)
            query = _coconut.unmatched  #367 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ISRInsertGet if TYPE_CHECKING or _coconut_type(ISRInsertGet) is _coconut_type else _coconut_checkable(ISRInsertGet)):  #367 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, ISRInsertGet, 'ISRInsertGet', 2)  # type: _coconut_matched_fields  #367 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #367 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_3[0]  #367 (line in Coconut source)
                _coconut_match_set_name_query = _coconut_match_temp_3[1]  #367 (line in Coconut source)
                _coconut_case_match_check_2 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_2:  #367 (line in Coconut source)
            first = _coconut_match_set_name_first  #367 (line in Coconut source)
            query = _coconut_match_set_name_query  #367 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #367 (line in Coconut source)
            rows = _execute(conn, first, values).__bind__(  #367 (line in Coconut source)
                lambda _: _rows(conn, query, []))  #368 (line in Coconut source)
        else:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(ISRSingle, 1)[0] or ISRSingle) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(ISRInsertGet, 2)[0] or ISRInsertGet):  #365 (line in Coconut source)
                    _coconut.match_already_handled()  #365 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #365 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #365 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #365 (line in Coconut source)
                raise _coconut_MatchError('rows = match conn.connInsertSql(definition, sql):', _coconut_case_match_to_2)  #365 (line in Coconut source)

    return _coconut_tail_call_of(rows.__bind__)(lambda found: _key_from(entity, found[0]))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted)  #358 (line in Coconut source)


_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def _key_from(entity: type[_coconut_typevar_R_20], row: T.List[PersistValue]) -> IO[Key[_coconut_typevar_R_20]]:  #373 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(keyFromValues(entity, row), row)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_from)  #373 (line in Coconut source)


_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def _natural_key(record: _coconut_typevar_R_21) -> Key[_coconut_typevar_R_21]:  #377 (line in Coconut source)
    """The key of a record whose key is some of its fields."""  #378 (line in Coconut source)
    values: T.Tuple[T.Any, ...] = tuple(  #379 (line in Coconut source)
        (getattr(record, field.fieldHaskell)  #380 (line in Coconut source)
        for field in entityDef(type(record)).entityPrimary))  #381 (line in Coconut source)
    return _coconut_tail_call_of(Key)(type(record), values if len(values) > 1 else next(iter(values)))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_key)  #377 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def insert_(record: T.Any) -> SqlPersistT[Unit]:  #386 (line in Coconut source)
    """
    insert_ :: record -> ReaderT backend m ()
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(const(()))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #386 (line in Coconut source)


_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def insertMany(records: _coconut.typing.Sequence[_coconut_typevar_R_22]) -> SqlPersistT[T.List[Key[_coconut_typevar_R_22]]]:  #393 (line in Coconut source)
    """
    insertMany :: [record] -> ReaderT backend m [Key record]
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: mapM(  #397 (line in Coconut source)
        lambda chunk: _inserted_many(conn, chunk), [  #398 (line in Coconut source)
            *_chunks(  #400 (line in Coconut source)
                _rows_at_once(conn, len(entityDef(type(records[0])).entityFields)),  #401 (line in Coconut source)
                list(records)),]  #402 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(flatten, (list, 0, False))) if records else IO.__pure__([]))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #393 (line in Coconut source)


_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def _inserted_many(conn: SqlBackend, records: T.List[_coconut_typevar_R_23]) -> IO[T.List[Key[_coconut_typevar_R_23]]]:  #408 (line in Coconut source)
    """In one statement, if the keys can come back in the order of the rows."""  #409 (line in Coconut source)
    entity: type[_coconut_typevar_R_23] = type(records[0])  #410 (line in Coconut source)
    definition = entityDef(entity)  #411 (line in Coconut source)
    fields = definition.entityFields  #412 (line in Coconut source)
    _coconut_case_match_to_3 = conn.connInsertSql(  #413 (line in Coconut source)
        definition, _insert_sql(conn, definition, fields, len(records)))  #414 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #416 (line in Coconut source)
    if TYPE_CHECKING:  #416 (line in Coconut source)
        _coconut_match_set_name_sql = _coconut.unmatched  #416 (line in Coconut source)
        sql = _coconut.unmatched  #416 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ISRSingle if TYPE_CHECKING or _coconut_type(ISRSingle) is _coconut_type else _coconut_checkable(ISRSingle)):  #416 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, ISRSingle, 'ISRSingle', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #416 (line in Coconut source)
            _coconut_match_set_name_sql = _coconut_match_temp_4[0]  #416 (line in Coconut source)
            _coconut_case_match_check_3 = True  #416 (line in Coconut source)
    if _coconut_case_match_check_3:  #416 (line in Coconut source)
        sql = _coconut_match_set_name_sql  #416 (line in Coconut source)
    if _coconut_case_match_check_3 and not ((fields  #416 (line in Coconut source)
        and not definition.entityPrimary  #418 (line in Coconut source)
        and all((type(record) is entity for record in records)))):  #419 (line in Coconut source)
        _coconut_case_match_check_3 = False  #416 (line in Coconut source)

    if _coconut_case_match_check_3 is True:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            assert (fields  #417 (line in Coconut source)
                and not definition.entityPrimary  #418 (line in Coconut source)
                and all((type(record) is entity for record in records)))  #419 (line in Coconut source)
        values = (  #421 (line in Coconut source)
            (list)(  #425 (line in Coconut source)
            (flatten)(  #424 (line in Coconut source)
            (map)(toPersistFields, records))))  #423 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, values).__bind__)(_coconut_partial(mapM, _coconut_partial(_key_from, entity)))  #427 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #428 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(_coconut_partial(_inserted, conn), records)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted_many)  #408 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _insert_all(  #432 (line in Coconut source)
    entity: T.Any,  #433 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #434 (line in Coconut source)
    rows: T.List[T.List[PersistValue]],  #435 (line in Coconut source)
    ending: _coconut.typing.Callable[[SqlBackend], str]=const("")  #436 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #437 (line in Coconut source)
    """Several rows of the same table, in as few statements as there can be, each with ending after it."""  #438 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #439 (line in Coconut source)
        else:  #439 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #439 (line in Coconut source)
            except _coconut.NameError: pass  #439 (line in Coconut source)
        @_coconut_tco  #439 (line in Coconut source)
        def _coconut_lambda_1(chunk: T.Any):  #441 (line in Coconut source)
            return _coconut_tail_call_of(_execute)(  #441 (line in Coconut source)
                        conn,  #442 (line in Coconut source)
                        _insert_sql(conn, entityDef(entity), fields, len(chunk)) + ending(conn),  #443 (line in Coconut source)
                        (list)((flatten)(chunk)))  #444 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #439 (line in Coconut source)
                lambda: {"T": lambda: T})  #441 (line in Coconut source)




        return _coconut_lambda_1  #439 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (  #439 (line in Coconut source)
        mapM_(  #440 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))),  #441 (line in Coconut source)
            _chunks(_rows_at_once(conn, len(fields)), rows))))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_all)  #432 (line in Coconut source)


def _rows_at_once(conn: SqlBackend, fields: int) -> int:  #451 (line in Coconut source)
    return max(1, conn.connMaxParams // fields) if fields else 1  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_at_once)  #451 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #455 (line in Coconut source)

def _chunks(size: int, xs: T.List[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #455 (line in Coconut source)
    return [xs[i:i + size] for i in range(0, len(xs), size)]  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #455 (line in Coconut source)


def _same_type(records: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #460 (line in Coconut source)
    """The records of each type, together."""  #461 (line in Coconut source)
    return (  #462 (line in Coconut source)
        (list)(  #466 (line in Coconut source)
        ((collectby)(type, records))  #464 (line in Coconut source)
        .items()))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_type)  #460 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def insertMany_(records: _coconut.typing.Sequence[T.Any]) -> SqlPersistT[Unit]:  #470 (line in Coconut source)
    """
    insertMany_ :: [record] -> ReaderT backend m ()
    -- the quickest way to insert many rows
    """  #474 (line in Coconut source)
    if TYPE_CHECKING:  #475 (line in Coconut source)
        _coconut_lambda_2 = (  #476 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #475 (line in Coconut source)
            _insert_all(  #476 (line in Coconut source)
                entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #477 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #475 (line in Coconut source)
    else:  #475 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #475 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut.unmatched  #475 (line in Coconut source)
                _coconut_match_set_name_group = _coconut.unmatched  #475 (line in Coconut source)
                entity = _coconut.unmatched  #475 (line in Coconut source)
                group = _coconut.unmatched  #475 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #476 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #475 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #475 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #475 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_5[0]  #475 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_5[1]  #475 (line in Coconut source)
            if _coconut_match_kwargs:  #475 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #475 (line in Coconut source)
            group = _coconut_match_set_name_group  #475 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #475 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #475 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #476 (line in Coconut source)
                    entity, entityDef(entity).entityFields, list(map(toPersistFields, group)))  #477 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #475 (line in Coconut source)
        _insert_all(  #476 (line in Coconut source)
            entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #477 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #475 (line in Coconut source)
        , _same_type(records))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany_)  #470 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def insertEntityMany(rows: _coconut.typing.Sequence[Entity[T.Any]]) -> SqlPersistT[Unit]:  #482 (line in Coconut source)
    """
    insertEntityMany :: [Entity record] -> ReaderT backend m ()
    -- rows whose keys are already known
    """  #486 (line in Coconut source)
    if TYPE_CHECKING:  #487 (line in Coconut source)
        _coconut_lambda_3 = (  #488 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #487 (line in Coconut source)
            _insert_all(  #488 (line in Coconut source)
                entity,  #489 (line in Coconut source)
                keyAndEntityFields(entityDef(entity)),  #490 (line in Coconut source)
                list(map(_entity_values, group))))) for  #491 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #487 (line in Coconut source)
    else:  #487 (line in Coconut source)
        @_coconut_tco  #487 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #487 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut.unmatched  #487 (line in Coconut source)
                _coconut_match_set_name_group = _coconut.unmatched  #487 (line in Coconut source)
                entity = _coconut.unmatched  #487 (line in Coconut source)
                group = _coconut.unmatched  #487 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #488 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #487 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #487 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #487 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_6[0]  #487 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_6[1]  #487 (line in Coconut source)
            if _coconut_match_kwargs:  #487 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #487 (line in Coconut source)
            group = _coconut_match_set_name_group  #487 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #487 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #487 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #488 (line in Coconut source)
                    entity,  #489 (line in Coconut source)
                    keyAndEntityFields(entityDef(entity)),  #490 (line in Coconut source)
                    list(map(_entity_values, group)))  #491 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #487 (line in Coconut source)
        _insert_all(  #488 (line in Coconut source)
            entity,  #489 (line in Coconut source)
            keyAndEntityFields(entityDef(entity)),  #490 (line in Coconut source)
            list(map(_entity_values, group))))) for  #491 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #487 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntityMany)  #482 (line in Coconut source)


def _entity_values(row: Entity[T.Any]) -> T.List[PersistValue]:  #496 (line in Coconut source)
    values = toPersistFields(row.entityVal)  #497 (line in Coconut source)
    return (  #498 (line in Coconut source)
        values  #499 (line in Coconut source)
        if entityDef(row.entityKey.entity).entityPrimary  #500 (line in Coconut source)
        else [*keyToValues(row.entityKey), *values])  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entity_values)  #496 (line in Coconut source)


_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #508 (line in Coconut source)
def insertKey(key: Key[_coconut_typevar_R_24], record: _coconut_typevar_R_24) -> SqlPersistT[Unit]:  #505 (line in Coconut source)
    """
    insertKey :: Key record -> record -> ReaderT backend m ()
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(insertEntityMany)([Entity(key, record),])  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertKey)  #505 (line in Coconut source)


_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #512 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def insertEntity(record: _coconut_typevar_R_25) -> SqlPersistT[Entity[_coconut_typevar_R_25]]:  #512 (line in Coconut source)
    """
    insertEntity :: record -> ReaderT backend m (Entity record)
    -- insert, with the record in the result too
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda key: Entity(key, record))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntity)  #512 (line in Coconut source)


_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def insertRecord(record: _coconut_typevar_R_26) -> SqlPersistT[_coconut_typevar_R_26]:  #520 (line in Coconut source)
    """
    insertRecord :: record -> ReaderT backend m record
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda _: record)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRecord)  #520 (line in Coconut source)


_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #527 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def insertUnique(record: _coconut_typevar_R_27) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_27]]]:  #527 (line in Coconut source)
    """
    insertUnique :: record -> ReaderT backend m (Maybe (Key record))
    -- Nothing if there's already a row with one of its unique keys
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: _inserted_unless_there(record) if conn.connOnConflict else (  #532 (line in Coconut source)
        insertBy(record).__fmap__(lambda result: either(const(nothing), Just, result))))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique)  #527 (line in Coconut source)


_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #537 (line in Coconut source)

@_coconut_tco  #538 (line in Coconut source)
def _inserted_unless_there(record: _coconut_typevar_R_28) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_28]]]:  #537 (line in Coconut source)
    entity: type[_coconut_typevar_R_28] = type(record)  #538 (line in Coconut source)
    definition = entityDef(entity)  #539 (line in Coconut source)

    @_coconut_tco  #541 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[Maybe[Key[_coconut_typevar_R_28]]]:  #541 (line in Coconut source)
        sql = _insert_sql(conn, definition, definition.entityFields) + (  #542 (line in Coconut source)
            " ON CONFLICT DO NOTHING RETURNING "  #543 (line in Coconut source)
            + _names(conn, getEntityKeyFields(definition)))  #544 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, toPersistFields(record)).__bind__)(  #546 (line in Coconut source)
            lambda rows: _key_from(entity, rows[0]).__fmap__(Just) if rows else IO.__pure__(  #547 (line in Coconut source)
                nothing))  #548 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "Maybe": lambda: Maybe, "Key": lambda: Key, "_coconut_typevar_R_28": lambda: _coconut_typevar_R_28})  #541 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted_unless_there)  #537 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def insertUnique_(record: T.Any) -> SqlPersistT[Maybe[Unit]]:  #555 (line in Coconut source)
    """
    insertUnique_ :: record -> ReaderT backend m (Maybe ())
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(  #559 (line in Coconut source)
        lambda result: Just(()) if (isinstance)(result, Just) else nothing)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique_)  #555 (line in Coconut source)


_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def insertUniqueEntity(record: _coconut_typevar_R_29) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_29]]]:  #564 (line in Coconut source)
    """
    insertUniqueEntity :: record -> ReaderT backend m (Maybe (Entity record))
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(lambda found: found.__fmap__(lambda key: Entity(key, record)))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUniqueEntity)  #564 (line in Coconut source)


_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #572 (line in Coconut source)

@do  #571 (line in Coconut source)
@_coconut_lazy_annotated  #572 (line in Coconut source)
async def insertBy(record: _coconut_typevar_R_30) -> SqlPersistT[Either[Entity[_coconut_typevar_R_30], Key[_coconut_typevar_R_30]]]:  #572 (line in Coconut source)
    """
    insertBy :: record -> ReaderT backend m (Either (Entity record) (Key record))
    -- the key of a new row, or else the one that has one of its unique keys
    """  #576 (line in Coconut source)
    _coconut_case_match_to_4 = (await getByValue(record))  #577 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #578 (line in Coconut source)
    if TYPE_CHECKING:  #578 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #578 (line in Coconut source)
        _coconut_match_set_name_row = _coconut.unmatched  #578 (line in Coconut source)
        row = _coconut.unmatched  #578 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #578 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #578 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #578 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_7[0]  #578 (line in Coconut source)
            _coconut_case_match_check_4 = True  #578 (line in Coconut source)
    if _coconut_case_match_check_4:  #578 (line in Coconut source)
        row = _coconut_match_set_name_row  #578 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #578 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(Left(row)))  #579 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #580 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #580 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #580 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #580 (line in Coconut source)
                _coconut_case_match_check_4 = True  #580 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #580 (line in Coconut source)
            return insert(record).__fmap__(Right)  #581 (line in Coconut source)


    # Changing:


    if _coconut_case_match_check_4 is False:  #577 (line in Coconut source)
        if TYPE_CHECKING:  #577 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #577 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #577 (line in Coconut source)
                _coconut.match_already_handled()  #577 (line in Coconut source)
            else:  #577 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #577 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #577 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _change_by_key(  #587 (line in Coconut source)
    start: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, T.List[PersistValue]])],  #588 (line in Coconut source)
    key: Key[T.Any]  #589 (line in Coconut source)
    ) -> SqlPersistT[int]:  #590 (line in Coconut source)
    """How many rows (0 or 1) a statement about the one with a key changed."""  #591 (line in Coconut source)

    @_coconut_tco  #593 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #593 (line in Coconut source)
        sql, values = start(conn)  #594 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #595 (line in Coconut source)
            conn, sql + _by_key(conn, entityDef(key.entity)), values + keyToValues(key))  #596 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #593 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_by_key)  #587 (line in Coconut source)


_coconut_typevar_R_31 = _coconut.typing.TypeVar("_coconut_typevar_R_31", infer_variance=True)  #602 (line in Coconut source)

@_coconut_tco  #606 (line in Coconut source)
def replace(key: Key[_coconut_typevar_R_31], record: _coconut_typevar_R_31) -> SqlPersistT[Unit]:  #602 (line in Coconut source)
    """
    replace :: Key record -> record -> ReaderT backend m ()
    -- does nothing if the row isn't there
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(_replaced(key, record).__fmap__)(const(()))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #602 (line in Coconut source)


_coconut_typevar_R_32 = _coconut.typing.TypeVar("_coconut_typevar_R_32", infer_variance=True)  #610 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def _replaced(key: Key[_coconut_typevar_R_32], record: _coconut_typevar_R_32) -> SqlPersistT[int]:  #610 (line in Coconut source)
    definition = entityDef(key.entity)  #611 (line in Coconut source)
    # (a record with no fields still has to say whether its row is there)
    fields = definition.entityFields or getEntityKeyFields(definition)  #613 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key)(lambda conn: (  #614 (line in Coconut source)
        f"UPDATE {_table(conn, key.entity)} SET " + ",".join(  #615 (line in Coconut source)
            [f"{conn.connEscape(field.fieldDB)}=?" for field in fields]),  #616 (line in Coconut source)
        toPersistFields(record) or keyToValues(key))  #618 (line in Coconut source)
        , key)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #610 (line in Coconut source)


_coconut_typevar_R_33 = _coconut.typing.TypeVar("_coconut_typevar_R_33", infer_variance=True)  #622 (line in Coconut source)

@_coconut_tco  #625 (line in Coconut source)
def update(key: Key[_coconut_typevar_R_33], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_33]]) -> SqlPersistT[Unit]:  #622 (line in Coconut source)
    """
    update :: Key record -> [Update record] -> ReaderT backend m ()
    """  #625 (line in Coconut source)

    def start(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #627 (line in Coconut source)
        sql, values = updateClause(nothing, conn, updates)  #628 (line in Coconut source)
        return (f"UPDATE {_table(conn, key.entity)} SET {sql}", values)  #629 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #627 (line in Coconut source)


    if updates:  #633 (line in Coconut source)
        return _coconut_tail_call_of(_change_by_key(start, key).__fmap__)(const(()))  #632 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #622 (line in Coconut source)


_coconut_typevar_R_34 = _coconut.typing.TypeVar("_coconut_typevar_R_34", infer_variance=True)  #639 (line in Coconut source)

@do  #638 (line in Coconut source)
@_coconut_lazy_annotated  #639 (line in Coconut source)
async def updateGet(key: Key[_coconut_typevar_R_34], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_34]]) -> SqlPersistT[_coconut_typevar_R_34]:  #639 (line in Coconut source)
    """
    updateGet :: Key record -> [Update record] -> ReaderT backend m record
    -- the row after the change, or KeyNotFound
    """  #643 (line in Coconut source)
    await update(key, updates)  #644 (line in Coconut source)
    found = await get(key)  #645 (line in Coconut source)
    return withBackend(lambda _: maybe(throwIO(KeyNotFound(repr(key))), IO.__pure__, found))  #646 (line in Coconut source)



_coconut_typevar_R_35 = _coconut.typing.TypeVar("_coconut_typevar_R_35", infer_variance=True)  #649 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def updateWhere(  #649 (line in Coconut source)
    entity: type[_coconut_typevar_R_35],  #650 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_35]],  #651 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_35]]  #652 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #653 (line in Coconut source)
    """
    updateWhere :: [Filter record] -> [Update record] -> ReaderT backend m ()
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(updateWhereCount(entity, filters, updates).__fmap__)(const(()))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhere)  #649 (line in Coconut source)


_coconut_typevar_R_36 = _coconut.typing.TypeVar("_coconut_typevar_R_36", infer_variance=True)  #660 (line in Coconut source)

@_coconut_tco  #668 (line in Coconut source)
def updateWhereCount(  #660 (line in Coconut source)
    entity: type[_coconut_typevar_R_36],  #661 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_36]],  #662 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_36]]  #663 (line in Coconut source)
    ) -> SqlPersistT[int]:  #664 (line in Coconut source)
    """
    updateWhereCount :: [Filter val] -> [Update val] -> ReaderT backend m Int64
    -- how many rows were changed
    """  #668 (line in Coconut source)

    @_coconut_tco  #670 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #670 (line in Coconut source)
        changes, new_values = updateClause(nothing, conn, updates)  #671 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #672 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #673 (line in Coconut source)
            conn,  #674 (line in Coconut source)
            f"UPDATE {_table(conn, entity)} SET {changes}{where_sql}",  #675 (line in Coconut source)
            new_values + values)  #676 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #670 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run if updates else lambda _: IO.__pure__(0))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhereCount)  #660 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def delete(key: Key[T.Any]) -> SqlPersistT[Unit]:  #682 (line in Coconut source)
    """
    delete :: Key record -> ReaderT backend m ()
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key(  #686 (line in Coconut source)
        lambda conn: (f"DELETE FROM {_table(conn, key.entity)}", []), key  #687 (line in Coconut source)
        ).__fmap__)(const(()))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #682 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def deleteBy(key: Unique[T.Any]) -> SqlPersistT[Unit]:  #691 (line in Coconut source)
    """
    deleteBy :: Unique record -> ReaderT backend m ()
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(lambda conn: _execute(  #695 (line in Coconut source)
        conn,  #696 (line in Coconut source)
        f"DELETE FROM {_table(conn, key.entity)}{_by_unique(conn, key)}",  #697 (line in Coconut source)
        persistUniqueToValues(key)  #698 (line in Coconut source)
        )).__fmap__)(const(()))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #691 (line in Coconut source)


_coconut_typevar_R_37 = _coconut.typing.TypeVar("_coconut_typevar_R_37", infer_variance=True)  #702 (line in Coconut source)

@_coconut_tco  #705 (line in Coconut source)
def deleteWhere(entity: type[_coconut_typevar_R_37], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_37]]) -> SqlPersistT[Unit]:  #702 (line in Coconut source)
    """
    deleteWhere :: [Filter record] -> ReaderT backend m ()
    """  #705 (line in Coconut source)
    return _coconut_tail_call_of(deleteWhereCount(entity, filters).__fmap__)(const(()))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhere)  #702 (line in Coconut source)


_coconut_typevar_R_38 = _coconut.typing.TypeVar("_coconut_typevar_R_38", infer_variance=True)  #709 (line in Coconut source)

@_coconut_tco  #713 (line in Coconut source)
def deleteWhereCount(entity: type[_coconut_typevar_R_38], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_38]]) -> SqlPersistT[int]:  #709 (line in Coconut source)
    """
    deleteWhereCount :: [Filter val] -> ReaderT backend m Int64
    -- how many rows were deleted
    """  #713 (line in Coconut source)

    @_coconut_tco  #715 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #715 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #716 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, f"DELETE FROM {_table(conn, entity)}{where_sql}", values)  #717 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #715 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #719 (line in Coconut source)


# Changing or inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhereCount)  #709 (line in Coconut source)


def _replacing(  #725 (line in Coconut source)
    conn: SqlBackend,  #726 (line in Coconut source)
    keys: _coconut.typing.Iterable[FieldDef],  #727 (line in Coconut source)
    fields: _coconut.typing.Iterable[FieldDef]  #728 (line in Coconut source)
    ) -> str:  #729 (line in Coconut source)
    """What makes an INSERT replace the fields of the rows that have the same keys."""  #730 (line in Coconut source)
    _coconut_where_names_0 = [conn.connEscape(field.fieldDB) for field in fields]  #732 (line in Coconut source)
    changes = ",".join([f"{name}=EXCLUDED.{name}" for name in _coconut_where_names_0])  #731 (line in Coconut source)

    return f" ON CONFLICT ({_names(conn, keys)}) DO " + (  #733 (line in Coconut source)
        f"UPDATE SET {changes}" if changes else "NOTHING")  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replacing)  #725 (line in Coconut source)


_coconut_typevar_R_39 = _coconut.typing.TypeVar("_coconut_typevar_R_39", infer_variance=True)  #738 (line in Coconut source)

@_coconut_tco  #742 (line in Coconut source)
def repsert(key: Key[_coconut_typevar_R_39], record: _coconut_typevar_R_39) -> SqlPersistT[Unit]:  #738 (line in Coconut source)
    """
    repsert :: Key record -> record -> ReaderT backend m ()
    -- replaces a row, or inserts it if it isn't there
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(repsertMany)([(key, record),])  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsert)  #738 (line in Coconut source)


_coconut_typevar_R_40 = _coconut.typing.TypeVar("_coconut_typevar_R_40", infer_variance=True)  #746 (line in Coconut source)

@_coconut_tco  #749 (line in Coconut source)
def repsertMany(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[Key[_coconut_typevar_R_40], _coconut_typevar_R_40])]) -> SqlPersistT[Unit]:  #746 (line in Coconut source)
    """
    repsertMany :: [(Key record, record)] -> ReaderT backend m ()
    """  #749 (line in Coconut source)
    # (a statement can't replace a row twice)
    last = [*{key: Entity(key, record) for key, record in rows}.values(),]  #751 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #752 (line in Coconut source)
        _repsert_all(last) if conn.connOnConflict else mapM_(_repsert_one, last)))  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsertMany)  #746 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def _repsert_all(rows: T.List[Entity[T.Any]]) -> SqlPersistT[Unit]:  #757 (line in Coconut source)
    if TYPE_CHECKING:  #758 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((_insert_all(  #758 (line in Coconut source)
            entity,  #759 (line in Coconut source)
            keyAndEntityFields(entityDef(entity)),  #760 (line in Coconut source)
            list(map(_entity_values, group)),  #761 (line in Coconut source)
            lambda conn: _replacing(  #762 (line in Coconut source)
                conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields)))) for  #763 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #758 (line in Coconut source)
    else:  #758 (line in Coconut source)
        @_coconut_tco  #758 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #758 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #758 (line in Coconut source)
            if TYPE_CHECKING:  #758 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut.unmatched  #758 (line in Coconut source)
                _coconut_match_set_name_group = _coconut.unmatched  #758 (line in Coconut source)
                entity = _coconut.unmatched  #758 (line in Coconut source)
                group = _coconut.unmatched  #758 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #758 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #758 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #758 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #758 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #758 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #758 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #758 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_9[0]  #758 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_9[1]  #758 (line in Coconut source)
            if _coconut_match_kwargs:  #758 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #758 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #758 (line in Coconut source)
            group = _coconut_match_set_name_group  #758 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #758 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #758 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #758 (line in Coconut source)
                entity,  #759 (line in Coconut source)
                keyAndEntityFields(entityDef(entity)),  #760 (line in Coconut source)
                list(map(_entity_values, group)),  #761 (line in Coconut source)
                lambda conn: _replacing(  #762 (line in Coconut source)
                    conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields))  #763 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((_insert_all(  #758 (line in Coconut source)
        entity,  #759 (line in Coconut source)
        keyAndEntityFields(entityDef(entity)),  #760 (line in Coconut source)
        list(map(_entity_values, group)),  #761 (line in Coconut source)
        lambda conn: _replacing(  #762 (line in Coconut source)
            conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields)))) for  #763 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #758 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repsert_all)  #757 (line in Coconut source)


@do  #768 (line in Coconut source)
@_coconut_lazy_annotated  #769 (line in Coconut source)
async def _repsert_one(row: Entity[T.Any]) -> SqlPersistT[Unit]:  #769 (line in Coconut source)
    changed = await _replaced(row.entityKey, row.entityVal)  #770 (line in Coconut source)
    return (  #771 (line in Coconut source)
        withBackend(lambda _: IO.__pure__(()))  #772 (line in Coconut source)
        if changed  #773 (line in Coconut source)
        else insertKey(row.entityKey, row.entityVal))  #774 (line in Coconut source)



_coconut_typevar_R_41 = _coconut.typing.TypeVar("_coconut_typevar_R_41", infer_variance=True)  #778 (line in Coconut source)

@_coconut_tco  #783 (line in Coconut source)
def upsert(record: _coconut_typevar_R_41, updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_41]]) -> SqlPersistT[Entity[_coconut_typevar_R_41]]:  #778 (line in Coconut source)
    """
    upsert :: OnlyOneUniqueKey record => record -> [Update record] -> ReaderT backend m (Entity record)
    -- inserts a record, or else updates the row that has its unique key (and
    --  replaces it, if there aren't any updates)
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertBy(key, record, updates))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #778 (line in Coconut source)


_coconut_typevar_R_42 = _coconut.typing.TypeVar("_coconut_typevar_R_42", infer_variance=True)  #787 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def upsertBy(  #787 (line in Coconut source)
    key: Unique[_coconut_typevar_R_42],  #788 (line in Coconut source)
    record: _coconut_typevar_R_42,  #789 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_42]]  #790 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_42]]:  #791 (line in Coconut source)
    """
    upsertBy :: Unique record -> record -> [Update record] -> ReaderT backend m (Entity record)
    """  #794 (line in Coconut source)
    # (whose record can have another unique key than the one to look for)
    in_one = key in persistUniqueKeys(record)  #796 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #797 (line in Coconut source)
        _upsert_in_one if conn.connOnConflict and in_one else _upsert_in_steps  #798 (line in Coconut source)
        )(key, record, updates))  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertBy)  #787 (line in Coconut source)


_coconut_typevar_R_43 = _coconut.typing.TypeVar("_coconut_typevar_R_43", infer_variance=True)  #802 (line in Coconut source)

@_coconut_tco  #807 (line in Coconut source)
def _upsert_in_one(  #802 (line in Coconut source)
    key: Unique[_coconut_typevar_R_43],  #803 (line in Coconut source)
    record: _coconut_typevar_R_43,  #804 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_43]]  #805 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_43]]:  #806 (line in Coconut source)
    entity: type[_coconut_typevar_R_43] = type(record)  #807 (line in Coconut source)
    definition = entityDef(entity)  #808 (line in Coconut source)

    @_coconut_tco  #810 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[Entity[_coconut_typevar_R_43]]:  #810 (line in Coconut source)
        keys = ",".join(  #811 (line in Coconut source)
            [conn.connEscape(_coconut_comp_name) for _, _coconut_comp_name in persistUniqueToFieldNames(key)])  #812 (line in Coconut source)
        _coconut_where_names_1 = [conn.connEscape(field.fieldDB) for field in definition.entityFields]  #818 (line in Coconut source)
        changes, new_values = (  #814 (line in Coconut source)
            updateClause(Just(PrefixTableName()), conn, updates) if updates  #815 (line in Coconut source)
            else (",".join([f"{_coconut_comp_name}=EXCLUDED.{_coconut_comp_name}" for _coconut_comp_name in _coconut_where_names_1]), []))  #816 (line in Coconut source)

        sql = (  #819 (line in Coconut source)
            _insert_sql(conn, definition, definition.entityFields)  #820 (line in Coconut source)
            + f" ON CONFLICT ({keys}) DO UPDATE SET {changes} RETURNING "  #821 (line in Coconut source)
            + _names(conn, keyAndEntityFields(definition)))  #822 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, toPersistFields(record) + new_values).__bind__)(  #824 (line in Coconut source)
            lambda rows: _parsed(fromEntityValues(entity, rows[0]), rows[0]))  #825 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "Entity": lambda: Entity, "_coconut_typevar_R_43": lambda: _coconut_typevar_R_43})  #810 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upsert_in_one)  #802 (line in Coconut source)


_coconut_typevar_R_44 = _coconut.typing.TypeVar("_coconut_typevar_R_44", infer_variance=True)  #832 (line in Coconut source)

@do  #831 (line in Coconut source)
@_coconut_lazy_annotated  #832 (line in Coconut source)
async def _upsert_in_steps(  #832 (line in Coconut source)
    key: Unique[_coconut_typevar_R_44],  #833 (line in Coconut source)
    record: _coconut_typevar_R_44,  #834 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_44]]  #835 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_44]]:  #836 (line in Coconut source)
    _coconut_case_match_to_5 = (await getBy(key))  #837 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #838 (line in Coconut source)
    if TYPE_CHECKING:  #838 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #838 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #838 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #838 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #838 (line in Coconut source)
            _coconut_case_match_check_5 = True  #838 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #838 (line in Coconut source)
        return insertEntity(record)  #839 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #840 (line in Coconut source)
        if TYPE_CHECKING:  #840 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #840 (line in Coconut source)
            _coconut_match_set_name_row = _coconut.unmatched  #840 (line in Coconut source)
            row = _coconut.unmatched  #840 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #840 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #840 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #840 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_temp_11[0]  #840 (line in Coconut source)
                _coconut_case_match_check_5 = True  #840 (line in Coconut source)
        if _coconut_case_match_check_5:  #840 (line in Coconut source)
            row = _coconut_match_set_name_row  #840 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #840 (line in Coconut source)
            if not updates:  #841 (line in Coconut source)
                await replace(row.entityKey, record)  #842 (line in Coconut source)
            return updateGet(row.entityKey, updates).__fmap__(  #843 (line in Coconut source)
                lambda new: Entity(row.entityKey, new))  #844 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #837 (line in Coconut source)
        if TYPE_CHECKING:  #837 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #837 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #837 (line in Coconut source)
                _coconut.match_already_handled()  #837 (line in Coconut source)
            else:  #837 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #837 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #837 (line in Coconut source)


_coconut_typevar_R_45 = _coconut.typing.TypeVar("_coconut_typevar_R_45", infer_variance=True)  #848 (line in Coconut source)

@_coconut_tco  #852 (line in Coconut source)
def putMany(records: _coconut.typing.Sequence[_coconut_typevar_R_45]) -> SqlPersistT[Unit]:  #848 (line in Coconut source)
    """
    putMany :: [record] -> ReaderT backend m ()
    -- inserts each record, or replaces the row that has one of its unique keys
    """  #852 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #853 (line in Coconut source)
        if TYPE_CHECKING:  #853 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #853 (line in Coconut source)
        else:  #853 (line in Coconut source)
            try: conn = _coconut_lambda_locals_1['conn'] if 'conn' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #853 (line in Coconut source)
            except _coconut.NameError: pass  #853 (line in Coconut source)
        if TYPE_CHECKING:  #853 (line in Coconut source)
            _coconut_lambda_5 = (  #855 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #854 (line in Coconut source)
                    _put_all(entity, group)  #855 (line in Coconut source)
                    if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1  #856 (line in Coconut source)
                    else mapM_(_put_one, group))) for  #857 (line in Coconut source)
                [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #854 (line in Coconut source)
        else:  #853 (line in Coconut source)
            @_coconut_tco  #853 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #853 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #853 (line in Coconut source)
                if TYPE_CHECKING:  #853 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut.unmatched  #853 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut.unmatched  #853 (line in Coconut source)
                    entity = _coconut.unmatched  #853 (line in Coconut source)
                    group = _coconut.unmatched  #853 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #856 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #853 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #853 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #853 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #853 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #853 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #853 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_match_temp_12[0]  #853 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_match_temp_12[1]  #853 (line in Coconut source)
                if _coconut_match_kwargs:  #853 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #853 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #853 (line in Coconut source)
                group = _coconut_match_set_name_group  #853 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #853 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #853 (line in Coconut source)
                if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1:  #856 (line in Coconut source)
                    return _coconut_tail_call_of(_put_all)(entity, group)  #855 (line in Coconut source)
                return _coconut_tail_call_of(mapM_)(_put_one, group)  #857 (line in Coconut source)

        return _coconut_lambda_5  #853 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #853 (line in Coconut source)
        mapM_((((lambda _coconut_lambda_arg_0: ([((  #854 (line in Coconut source)
            _put_all(entity, group)  #855 (line in Coconut source)
            if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1  #856 (line in Coconut source)
            else mapM_(_put_one, group))) for  #857 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))))  #854 (line in Coconut source)
        , _same_type(records))))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMany)  #848 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def _put_all(entity: T.Any, records: T.List[T.Any]) -> SqlPersistT[Unit]:  #862 (line in Coconut source)
    """Of an entity with one unique key, whose rows can each be replaced only once."""  #863 (line in Coconut source)
    fields = entityDef(entity).entityFields  #864 (line in Coconut source)
    names = {name for _, name in entityDef(entity).entityUniques[0].uniqueFields}  #865 (line in Coconut source)
    # (NULL isn't the same as another NULL)
    last = {  #867 (line in Coconut source)
        tuple(  #868 (line in Coconut source)
            (i if x == PersistNull() else x  #869 (line in Coconut source)
            for x in persistUniqueToValues(persistUniqueKeys(record)[0])))  #870 (line in Coconut source)
        : record  #871 (line in Coconut source)
        for i, record in enumerate(records)}  #872 (line in Coconut source)
    return _coconut_tail_call_of(_insert_all)(  #874 (line in Coconut source)
        entity,  #875 (line in Coconut source)
        fields,  #876 (line in Coconut source)
        [toPersistFields(record) for record in last.values()],  #877 (line in Coconut source)
        lambda conn: _replacing(  #878 (line in Coconut source)
            conn, [field for field in fields if field.fieldDB in names], fields))  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #862 (line in Coconut source)


@_coconut_tco  #884 (line in Coconut source)
def _put_one(record: T.Any) -> SqlPersistT[Unit]:  #884 (line in Coconut source)
    return _coconut_tail_call_of(getByValue(record).__bind__)(lambda found: maybe(  #885 (line in Coconut source)
        insert_(record), lambda row: replace(row.entityKey, record), found))  #886 (line in Coconut source)


# Unique keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_one)  #884 (line in Coconut source)


_coconut_typevar_R_46 = _coconut.typing.TypeVar("_coconut_typevar_R_46", infer_variance=True)  #893 (line in Coconut source)

@_coconut_tco  #896 (line in Coconut source)
def onlyUnique(record: _coconut_typevar_R_46) -> SqlPersistT[Unique[_coconut_typevar_R_46]]:  #893 (line in Coconut source)
    """
    onlyUnique :: OnlyOneUniqueKey record => record -> ReaderT backend m (Unique record)
    """  #896 (line in Coconut source)
    keys = persistUniqueKeys(record)  #897 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(keys[0]) if len(keys) == 1 else throwIO(OnlyUniqueException(  #898 (line in Coconut source)
        f"{type(record).__name__} should have one unique key, but has {len(keys)}")))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onlyUnique)  #893 (line in Coconut source)


_coconut_typevar_R_47 = _coconut.typing.TypeVar("_coconut_typevar_R_47", infer_variance=True)  #904 (line in Coconut source)

@do  #903 (line in Coconut source)
@_coconut_lazy_annotated  #904 (line in Coconut source)
async def _first_conflict(  #904 (line in Coconut source)
    own: Maybe[Key[_coconut_typevar_R_47]],  #905 (line in Coconut source)
    keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_47]]  #906 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_47]]]:  #907 (line in Coconut source)
    """The first of some unique keys that a row other than own has."""  #908 (line in Coconut source)
    if not keys:  #909 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #910 (line in Coconut source)
    found = await getBy(keys[0])  #911 (line in Coconut source)
    is_other = (isinstance)(found, Just) and Just(found.x.entityKey) != own  #912 (line in Coconut source)
    return (  #913 (line in Coconut source)
        withBackend(lambda _: IO.__pure__(Just(keys[0])))  #914 (line in Coconut source)
        if is_other  #915 (line in Coconut source)
        else _first_conflict(own, keys[1:]))  #916 (line in Coconut source)



_coconut_typevar_R_48 = _coconut.typing.TypeVar("_coconut_typevar_R_48", infer_variance=True)  #920 (line in Coconut source)

@_coconut_tco  #925 (line in Coconut source)
def checkUnique(record: _coconut_typevar_R_48) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_48]]]:  #920 (line in Coconut source)
    """
    checkUnique :: record -> ReaderT backend m (Maybe (Unique record))
    -- a unique key of the record that a row already has, which would keep it
    --  from being inserted
    """  #925 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(nothing, persistUniqueKeys(record))  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUnique)  #920 (line in Coconut source)


_coconut_typevar_R_49 = _coconut.typing.TypeVar("_coconut_typevar_R_49", infer_variance=True)  #929 (line in Coconut source)

@_coconut_tco  #933 (line in Coconut source)
def checkUniqueUpdateable(row: Entity[_coconut_typevar_R_49]) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_49]]]:  #929 (line in Coconut source)
    """
    checkUniqueUpdateable :: Entity record -> ReaderT backend m (Maybe (Unique record))
    -- one that another row has, which would keep this one from being replaced
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(Just(row.entityKey), persistUniqueKeys(row.entityVal))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUniqueUpdateable)  #929 (line in Coconut source)


_coconut_typevar_R_50 = _coconut.typing.TypeVar("_coconut_typevar_R_50", infer_variance=True)  #938 (line in Coconut source)

@do  #937 (line in Coconut source)
@_coconut_lazy_annotated  #938 (line in Coconut source)
async def replaceUnique(key: Key[_coconut_typevar_R_50], record: _coconut_typevar_R_50) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_50]]]:  #938 (line in Coconut source)
    """
    replaceUnique :: Key record -> record -> ReaderT backend m (Maybe (Unique record))
    -- replaces a row, unless another has one of the new unique keys, which is
    --  then the result
    """  #943 (line in Coconut source)
    conflict = await checkUniqueUpdateable(Entity(key, record))  #944 (line in Coconut source)
    if (isinstance)(conflict, Nothing):  #945 (line in Coconut source)
        await replace(key, record)  #946 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(conflict))  #947 (line in Coconut source)



@_coconut_tco  #950 (line in Coconut source)
def fieldLens(field: EntityField[T.Any, T.Any]) -> T.Any:  #950 (line in Coconut source)
    """
    fieldLens :: EntityField record field -> Lens' (Entity record) field
    -- a lens to a field, or to the key if it's Id, of an Entity
    """  #954 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens  #955 (line in Coconut source)

    return _coconut_tail_call_of(lens)(  #957 (line in Coconut source)
        lambda row: row.entityKey if field.name == "Id" else getattr(  #958 (line in Coconut source)
            row.entityVal, field.name),  #959 (line in Coconut source)
        lambda row, x: row._replace(**(  #961 (line in Coconut source)
                {"entityKey": x}  #963 (line in Coconut source)
                if field.name == "Id"  #964 (line in Coconut source)
                else {"entityVal": row.entityVal._replace(**{field.name: x})})))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLens)  #950 (line in Coconut source)


__all__ = [  #971 (line in Coconut source)
    "fieldLens",  #972 (line in Coconut source)
    "get",  #973 (line in Coconut source)
    "getEntity",  #974 (line in Coconut source)
    "getJust",  #975 (line in Coconut source)
    "getJustEntity",  #976 (line in Coconut source)
    "getMany",  #977 (line in Coconut source)
    "getBy",  #978 (line in Coconut source)
    "existsBy",  #979 (line in Coconut source)
    "getByValue",  #980 (line in Coconut source)
    "selectList",  #981 (line in Coconut source)
    "selectFirst",  #982 (line in Coconut source)
    "selectSource",  #983 (line in Coconut source)
    "selectKeysList",  #984 (line in Coconut source)
    "selectKeys",  #985 (line in Coconut source)
    "count",  #986 (line in Coconut source)
    "exists",  #987 (line in Coconut source)
    "belongsTo",  #988 (line in Coconut source)
    "belongsToJust",  #989 (line in Coconut source)
    "insert",  #990 (line in Coconut source)
    "insert_",  #991 (line in Coconut source)
    "insertMany",  #992 (line in Coconut source)
    "insertMany_",  #993 (line in Coconut source)
    "insertEntityMany",  #994 (line in Coconut source)
    "insertKey",  #995 (line in Coconut source)
    "insertEntity",  #996 (line in Coconut source)
    "insertRecord",  #997 (line in Coconut source)
    "insertUnique",  #998 (line in Coconut source)
    "insertUnique_",  #999 (line in Coconut source)
    "insertUniqueEntity",  #1000 (line in Coconut source)
    "insertBy",  #1001 (line in Coconut source)
    "replace",  #1002 (line in Coconut source)
    "update",  #1003 (line in Coconut source)
    "updateGet",  #1004 (line in Coconut source)
    "updateWhere",  #1005 (line in Coconut source)
    "updateWhereCount",  #1006 (line in Coconut source)
    "delete",  #1007 (line in Coconut source)
    "deleteBy",  #1008 (line in Coconut source)
    "deleteWhere",  #1009 (line in Coconut source)
    "deleteWhereCount",  #1010 (line in Coconut source)
    "repsert",  #1011 (line in Coconut source)
    "repsertMany",  #1012 (line in Coconut source)
    "upsert",  #1013 (line in Coconut source)
    "upsertBy",  #1014 (line in Coconut source)
    "putMany",  #1015 (line in Coconut source)
    "onlyUnique",  #1016 (line in Coconut source)
    "checkUnique",  #1017 (line in Coconut source)
    "checkUniqueUpdateable",  #1018 (line in Coconut source)
    "replaceUnique"]  #1019 (line in Coconut source)
