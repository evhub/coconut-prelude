#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13c575af

# Compiled with Coconut version 3.4.0-post_dev38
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)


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
from prelude.Database.Persist.PersistValue import PersistInt64  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #27 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import decorateSQLWithLimitOffset  #28 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import filterClauseWithVals  #28 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import orderClause  #28 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import updateClause  #28 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #34 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _parsed  #34 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _rows  #34 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #34 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #34 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #34 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #42 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #42 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #43 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  #43 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #43 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  #43 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  #43 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  #43 (line in Coconut source)
from prelude.Database.Persist.Types import In  #43 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #43 (line in Coconut source)
from prelude.Database.Persist.Types import KeyNotFound  #43 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #43 (line in Coconut source)
from prelude.Database.Persist.Types import OnlyUniqueException  #43 (line in Coconut source)
from prelude.Database.Persist.Types import PersistForeignConstraintUnmet  #43 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  #43 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  #43 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #43 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #43 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #43 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #43 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #43 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #43 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  #43 (line in Coconut source)
from prelude.Database.Persist.Types import keyToValues  #43 (line in Coconut source)
from prelude.Database.Persist.Types import limitOffsetOrder  #43 (line in Coconut source)
from prelude.Database.Persist.Types import persistIdField  #43 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueKeys  #43 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  #43 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToValues  #43 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  #43 (line in Coconut source)


# SQL:


@_coconut_tco  #78 (line in Coconut source)
def _table(conn: SqlBackend, entity: T.Any) -> str:  #78 (line in Coconut source)
    return _coconut_tail_call_of(conn.connEscape)(  #78 (line in Coconut source)
        entityDef(entity).entityDB)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #78 (line in Coconut source)


def _names(conn: SqlBackend, fields: _coconut.typing.Iterable[FieldDef]) -> str:  #83 (line in Coconut source)
    return ",".join(  #83 (line in Coconut source)
        (conn.connEscape(field.fieldDB) for field in fields))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #83 (line in Coconut source)


def _by_key(conn: SqlBackend, definition: EntityDef) -> str:  #88 (line in Coconut source)
    return " WHERE " + " AND ".join(  #89 (line in Coconut source)
        (f"{conn.connEscape(field.fieldDB)}=?" for field in getEntityKeyFields(definition)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_key)  #88 (line in Coconut source)


def _insert_sql(  #94 (line in Coconut source)
    conn: SqlBackend,  #95 (line in Coconut source)
    definition: EntityDef,  #96 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #97 (line in Coconut source)
    rows: int=1  #98 (line in Coconut source)
    ) -> str:  #99 (line in Coconut source)
    """INSERT, with a ? for each field of each row."""  #100 (line in Coconut source)
    start = f"INSERT INTO {conn.connEscape(definition.entityDB)}"  #101 (line in Coconut source)
    marks = ",".join(("?" for _ in fields))  #102 (line in Coconut source)
    return f"{start}({_names(conn, fields)}) VALUES " + ",".join((f"({marks})" for _ in range(rows))) if fields else (  #103 (line in Coconut source)
        start + " DEFAULT VALUES")  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #94 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #108 (line in Coconut source)

def _select(  #108 (line in Coconut source)
    entity: type[_coconut_typevar_R_0], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_0]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_0]], columns: _coconut.typing.Callable[[EntityDef], _coconut.typing.Iterable[FieldDef]], conn: SqlBackend  #109 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #110 (line in Coconut source)
    limit, offset, orders = limitOffsetOrder(opts)  #111 (line in Coconut source)
    where_sql, values = filterClauseWithVals(nothing, conn, filters)  #112 (line in Coconut source)
    order_sql = orderClause(nothing, conn, orders)  #113 (line in Coconut source)
    sql = f"SELECT {_names(conn, columns(entityDef(entity)))} FROM {_table(conn, entity)}{where_sql}{order_sql}"  #114 (line in Coconut source)
    return (decorateSQLWithLimitOffset(conn.connNoLimit, limit, offset, sql), values)  #115 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #108 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def get(key: Key[_coconut_typevar_R_1]) -> SqlPersistT[Maybe[_coconut_typevar_R_1]]:  #121 (line in Coconut source)
    """
    get :: Key record -> ReaderT backend m (Maybe record)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__fmap__)(lambda found: found.__fmap__(((lambda _coconut_obj: _coconut_obj.entityVal) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal"))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #121 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def getEntity(key: Key[_coconut_typevar_R_2]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_2]]]:  #128 (line in Coconut source)
    """
    getEntity :: Key e -> ReaderT backend m (Maybe (Entity e))
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(selectFirst)(key.entity, [FieldFilter(persistIdField(key.entity), key, Eq()),], [])  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntity)  #128 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def _found(what: str, found: Maybe[_coconut_typevar_A_0]) -> SqlPersistT[_coconut_typevar_A_0]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #136 (line in Coconut source)
        lambda _: maybe(throwIO(PersistForeignConstraintUnmet(what)), IO.__pure__, found))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #135 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def getJust(key: Key[_coconut_typevar_R_3]) -> SqlPersistT[_coconut_typevar_R_3]:  #141 (line in Coconut source)
    """
    getJust :: Key record -> ReaderT backend m record
    -- a PersistForeignConstraintUnmet if it isn't there
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(get(key).__bind__)(_coconut_partial(_found, repr(key)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJust)  #141 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def getJustEntity(key: Key[_coconut_typevar_R_4]) -> SqlPersistT[Entity[_coconut_typevar_R_4]]:  #149 (line in Coconut source)
    """
    getJustEntity :: Key record -> ReaderT backend m (Entity record)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__bind__)(_coconut_partial(_found, repr(key)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJustEntity)  #149 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def getMany(keys: _coconut.typing.Sequence[Key[_coconut_typevar_R_5]]) -> SqlPersistT[T.Mapping[Key[_coconut_typevar_R_5], _coconut_typevar_R_5]]:  #156 (line in Coconut source)
    """
    getMany :: [Key record] -> ReaderT backend m (Map (Key record) record)
    -- those that are there
    """  #160 (line in Coconut source)
    _coconut_case_match_to_0 = list(keys)  #161 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #162 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #162 (line in Coconut source)
        _coconut_case_match_check_0 = True  #162 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #162 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = withBackend(_ => IO.__pure__(frozendict()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
        return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(frozendict()))  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #163 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #163 (line in Coconut source)
            key = _coconut_sentinel  #163 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #163 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_case_match_to_0[0]  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_0:  #163 (line in Coconut source)
            key = _coconut_match_set_name_key  #163 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #163 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [key] + _ = selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In())], []).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
            return _coconut_tail_call_of(selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In()),], []).__fmap__)(  #163 (line in Coconut source)
                lambda rows: frozendict(((row.entityKey, row.entityVal) for row in rows)))  #164 (line in Coconut source)


    raise _coconut_MatchError('match list(keys):', _coconut_case_match_to_0)  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMany)  #156 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def getBy(key: Unique[_coconut_typevar_R_6]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_6]]]:  #168 (line in Coconut source)
    """
    getBy :: Unique record -> ReaderT backend m (Maybe (Entity record))
    -- the row with a unique key: getBy(unique(Person, name="ann"))
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(queryRows(_coconut_partial(fromEntityValues, key.entity), lambda conn: (  #173 (line in Coconut source)
        f"SELECT {_names(conn, keyAndEntityFields(entityDef(key.entity)))} FROM {_table(conn, key.entity)}"  #174 (line in Coconut source)
        + _by_unique(conn, key),  #175 (line in Coconut source)
        persistUniqueToValues(key)  #176 (line in Coconut source)
        )).__fmap__)(_first)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBy)  #168 (line in Coconut source)


def _by_unique(conn: SqlBackend, key: Unique[T.Any]) -> str:  #180 (line in Coconut source)
    return " WHERE " + " AND ".join(  #181 (line in Coconut source)
        (f"{conn.connEscape(name)}=?" for _, name in persistUniqueToFieldNames(key)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_unique)  #180 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def _first(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #186 (line in Coconut source)
    if xs:  #186 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #186 (line in Coconut source)
    return nothing  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def existsBy(key: Unique[T.Any]) -> SqlPersistT[bool]:  #189 (line in Coconut source)
    """
    existsBy :: Unique record -> ReaderT backend m Bool
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(getBy(key).__fmap__)(_coconut_complex_partial(isinstance, {1: Just}, 2, ()))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsBy)  #189 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #196 (line in Coconut source)

@do  #196 (line in Coconut source)
async def _first_match(keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_7]]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_7]]]:  #197 (line in Coconut source)
    """The first row that has any of some unique keys."""  #198 (line in Coconut source)
    if not keys:  #199 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #200 (line in Coconut source)
    found = await getBy(keys[0])  #201 (line in Coconut source)
    return (  #202 (line in Coconut source)
        _first_match(keys[1:])  #203 (line in Coconut source)
        if (isinstance)(found, Nothing)  #204 (line in Coconut source)
        else withBackend(lambda _: IO.__pure__(found)))  #205 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_match)  #196 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def getByValue(record: _coconut_typevar_R_8) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_8]]]:  #209 (line in Coconut source)
    """
    getByValue :: AtLeastOneUniqueKey record => record -> ReaderT backend m (Maybe (Entity record))
    -- a row with one of the unique keys that the record has
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_first_match)(persistUniqueKeys(record))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getByValue)  #209 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def selectList(  #217 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #218 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_9]],  #219 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_9]]  #220 (line in Coconut source)
    ) -> SqlPersistT[T.List[Entity[_coconut_typevar_R_9]]]:  #221 (line in Coconut source)
    """
    selectList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Entity record]
    -- all of the rows that every filter is true of
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(  #226 (line in Coconut source)
        fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectList)  #217 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def selectFirst(  #231 (line in Coconut source)
    entity: type[_coconut_typevar_R_10],  #232 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_10]],  #233 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_10]]  #234 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_10]]]:  #235 (line in Coconut source)
    """
    selectFirst :: [Filter record] -> [SelectOpt record] -> ReaderT backend m (Maybe (Entity record))
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(selectList(entity, filters, [LimitTo(1), *opts]).__fmap__)(_first)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFirst)  #231 (line in Coconut source)


_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def selectSource(  #242 (line in Coconut source)
    entity: type[_coconut_typevar_R_11],  #243 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_11]],  #244 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_11]]  #245 (line in Coconut source)
    ) -> ConduitT[T.Any, Entity[_coconut_typevar_R_11], Unit]:  #246 (line in Coconut source)
    """
    selectSource :: [Filter record] -> [SelectOpt record] -> ConduitM () (Entity record) (ReaderT backend m) ()
    -- selectList, but each row is only read when it's needed
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(  #251 (line in Coconut source)
        fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #242 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def selectKeysList(  #256 (line in Coconut source)
    entity: type[_coconut_typevar_R_12],  #257 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_12]],  #258 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_12]]  #259 (line in Coconut source)
    ) -> SqlPersistT[T.List[Key[_coconut_typevar_R_12]]]:  #260 (line in Coconut source)
    """
    selectKeysList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Key record]
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(  #264 (line in Coconut source)
        keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeysList)  #256 (line in Coconut source)


_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def selectKeys(  #269 (line in Coconut source)
    entity: type[_coconut_typevar_R_13],  #270 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_13]],  #271 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_13]]  #272 (line in Coconut source)
    ) -> ConduitT[T.Any, Key[_coconut_typevar_R_13], Unit]:  #273 (line in Coconut source)
    """
    selectKeys :: [Filter record] -> [SelectOpt record] -> ConduitT () (Key record) (ReaderT backend m) ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(  #277 (line in Coconut source)
        keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeys)  #269 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _number(sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]) -> SqlPersistT[int]:  #282 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _coconut_lambda_0(row: T.List[PersistValue]) -> Either[str, int]:  #283 (line in Coconut source)
        if (isinstance)(row[0], PersistInt64):  #284 (line in Coconut source)
            return _coconut_tail_call_of(Right)(row[0].int64)  #284 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a number")  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "PersistValue": lambda: PersistValue, "Either": lambda: Either, "str": lambda: str, "int": lambda: int})  #283 (line in Coconut source)



    return _coconut_tail_call_of(queryRows((_coconut_lambda_0)  #283 (line in Coconut source)
        , sql).__fmap__)(_coconut.operator.itemgetter((0)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #282 (line in Coconut source)


_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def count(entity: type[_coconut_typevar_R_14], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_14]]) -> SqlPersistT[int]:  #288 (line in Coconut source)
    """
    count :: [Filter record] -> ReaderT backend m Int
    """  #291 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #293 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #294 (line in Coconut source)
        return (f"SELECT COUNT(*) FROM {_table(conn, entity)}{where_sql}", values)  #295 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #293 (line in Coconut source)


    return _coconut_tail_call_of(_number)(sql)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #288 (line in Coconut source)


_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def exists(entity: type[_coconut_typevar_R_15], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_15]]) -> SqlPersistT[bool]:  #300 (line in Coconut source)
    """
    exists :: [Filter record] -> ReaderT backend m Bool
    """  #303 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #305 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #306 (line in Coconut source)
        return (f"SELECT EXISTS(SELECT 1 FROM {_table(conn, entity)}{where_sql})", values)  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #305 (line in Coconut source)


    return _coconut_tail_call_of(_number(sql).__fmap__)(bool)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #300 (line in Coconut source)


_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def belongsTo(foreign: _coconut.typing.Callable[[_coconut_typevar_R_16], Maybe[Key[_coconut_typevar_S_0]]], record: _coconut_typevar_R_16) -> SqlPersistT[Maybe[_coconut_typevar_S_0]]:  #312 (line in Coconut source)
    """
    belongsTo :: (ent1 -> Maybe (Key ent2)) -> ent1 -> ReaderT backend m (Maybe ent2)
    -- what a field that may be a key refers to: belongsTo(.editor, post)
    """  #316 (line in Coconut source)
    _coconut_case_match_to_1 = foreign(record)  #317 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #318 (line in Coconut source)
    if TYPE_CHECKING:  #318 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #318 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #318 (line in Coconut source)
        key = _coconut_sentinel  #318 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #318 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #318 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #318 (line in Coconut source)
            _coconut_case_match_check_1 = True  #318 (line in Coconut source)
    if _coconut_case_match_check_1:  #318 (line in Coconut source)
        key = _coconut_match_set_name_key  #318 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #318 (line in Coconut source)
        return _coconut_tail_call_of(get)(key)  #318 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #319 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #319 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #319 (line in Coconut source)
                _coconut_case_match_check_1 = True  #319 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #319 (line in Coconut source)
            return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(nothing))  #319 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #317 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #317 (line in Coconut source)
                _coconut.match_already_handled()  #317 (line in Coconut source)
            else:  #317 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #317 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #317 (line in Coconut source)

    raise _coconut_MatchError('match foreign(record):', _coconut_case_match_to_1)  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsTo)  #312 (line in Coconut source)


_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def belongsToJust(foreign: _coconut.typing.Callable[[_coconut_typevar_R_17], Key[_coconut_typevar_S_1]], record: _coconut_typevar_R_17) -> SqlPersistT[_coconut_typevar_S_1]:  #322 (line in Coconut source)
    """
    belongsToJust :: (ent1 -> Key ent2) -> ent1 -> ReaderT backend m ent2
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(getJust)(foreign(record))  #326 (line in Coconut source)


# Inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsToJust)  #322 (line in Coconut source)


_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def insert(record: _coconut_typevar_R_18) -> SqlPersistT[Key[_coconut_typevar_R_18]]:  #332 (line in Coconut source)
    """
    insert :: record -> ReaderT backend m (Key record)
    -- a new row, whose key is the result
    """  #336 (line in Coconut source)
    entity: type[_coconut_typevar_R_18] = type(record)  #337 (line in Coconut source)
    definition = entityDef(entity)  #338 (line in Coconut source)
    values = toPersistFields(record)  #339 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _execute(conn, _insert_sql(conn, definition, definition.entityFields), values).__bind__(  #340 (line in Coconut source)
        lambda _: IO.__pure__(_natural_key(record)) if definition.entityPrimary else _rows(  #341 (line in Coconut source)
            conn, conn.connInsertedId(definition), []  #342 (line in Coconut source)
        ).__bind__(lambda rows: _parsed(keyFromValues(entity, rows[0]), rows[0]))))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #332 (line in Coconut source)


_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def _natural_key(record: _coconut_typevar_R_19) -> Key[_coconut_typevar_R_19]:  #347 (line in Coconut source)
    """The key of a record whose key is some of its fields."""  #348 (line in Coconut source)
    values: T.Tuple[T.Any, ...] = tuple(  #349 (line in Coconut source)
        (getattr(record, field.fieldHaskell)  #350 (line in Coconut source)
        for field in entityDef(type(record)).entityPrimary))  #351 (line in Coconut source)
    return _coconut_tail_call_of(Key)(type(record), values if len(values) > 1 else next(iter(values)))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_key)  #347 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def insert_(record: T.Any) -> SqlPersistT[Unit]:  #356 (line in Coconut source)
    """
    insert_ :: record -> ReaderT backend m ()
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(const(()))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #356 (line in Coconut source)


_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def insertMany(records: _coconut.typing.Sequence[_coconut_typevar_R_20]) -> SqlPersistT[T.List[Key[_coconut_typevar_R_20]]]:  #363 (line in Coconut source)
    """
    insertMany :: [record] -> ReaderT backend m [Key record]
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(insert, list(records))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _insert_all(  #370 (line in Coconut source)
    entity: T.Any,  #371 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #372 (line in Coconut source)
    rows: T.List[T.List[PersistValue]]  #373 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #374 (line in Coconut source)
    """Several rows of the same table, in as few statements as there can be."""  #375 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #376 (line in Coconut source)
        else:  #376 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #376 (line in Coconut source)
            except _coconut.NameError: pass  #376 (line in Coconut source)
        @_coconut_tco  #376 (line in Coconut source)
        def _coconut_lambda_1(chunk: T.Any):  #378 (line in Coconut source)
            return _coconut_tail_call_of(_execute)(  #378 (line in Coconut source)
                        conn,  #379 (line in Coconut source)
                        _insert_sql(conn, entityDef(entity), fields, len(chunk)),  #380 (line in Coconut source)
                        (list)((flatten)(chunk)))  #381 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #376 (line in Coconut source)
                lambda: {"T": lambda: T})  #378 (line in Coconut source)



        return _coconut_lambda_1  #386 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (  #376 (line in Coconut source)
        mapM_(  #377 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))),  #378 (line in Coconut source)
            _chunks(max(1, conn.connMaxParams // len(fields)) if fields else 1, rows))))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_all)  #370 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #388 (line in Coconut source)

def _chunks(size: int, xs: T.List[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #388 (line in Coconut source)
    return [xs[i:i + size] for i in range(0, len(xs), size)]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #388 (line in Coconut source)


def _same_type(records: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #393 (line in Coconut source)
    """The records of each type, together."""  #394 (line in Coconut source)
    return (  #395 (line in Coconut source)
        (list)(  #399 (line in Coconut source)
        ((collectby)(type, records))  #397 (line in Coconut source)
        .items()))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_type)  #393 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def insertMany_(records: _coconut.typing.Sequence[T.Any]) -> SqlPersistT[Unit]:  #403 (line in Coconut source)
    """
    insertMany_ :: [record] -> ReaderT backend m ()
    -- the quickest way to insert many rows
    """  #407 (line in Coconut source)
    if TYPE_CHECKING:  #408 (line in Coconut source)
        _coconut_lambda_2 = (  #409 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #408 (line in Coconut source)
            _insert_all(entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #409 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #408 (line in Coconut source)
    else:  #408 (line in Coconut source)
        @_coconut_tco  #408 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
            _coconut_match_check_0 = False  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #408 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #408 (line in Coconut source)
                entity = _coconut_sentinel  #408 (line in Coconut source)
                group = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #408 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #408 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut_match_temp_2[0]  #408 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_match_temp_2[1]  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_0 = True  #408 (line in Coconut source)
            if _coconut_match_check_0:  #408 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #408 (line in Coconut source)
                group = _coconut_match_set_name_group  #408 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #408 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((entity, group)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
            if _coconut_match_check_0 is False:  #408 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((entity, group)) => (', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(entity, entityDef(entity).entityFields, list(map(toPersistFields, group)))  #409 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #408 (line in Coconut source)
        _insert_all(entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #409 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #408 (line in Coconut source)
        , _same_type(records))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany_)  #403 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def insertEntityMany(rows: _coconut.typing.Sequence[Entity[T.Any]]) -> SqlPersistT[Unit]:  #413 (line in Coconut source)
    """
    insertEntityMany :: [Entity record] -> ReaderT backend m ()
    -- rows whose keys are already known
    """  #417 (line in Coconut source)
    if TYPE_CHECKING:  #418 (line in Coconut source)
        _coconut_lambda_3 = (  #419 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #418 (line in Coconut source)
            _insert_all(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group))))) for  #419 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #418 (line in Coconut source)
    else:  #418 (line in Coconut source)
        @_coconut_tco  #418 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #418 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #418 (line in Coconut source)
            _coconut_match_check_1 = False  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #418 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #418 (line in Coconut source)
                entity = _coconut_sentinel  #418 (line in Coconut source)
                group = _coconut_sentinel  #418 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #419 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #418 (line in Coconut source)
            if _coconut_match_args_len == 1:  #418 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #418 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #418 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut_match_temp_3[0]  #418 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_match_temp_3[1]  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_1 = True  #418 (line in Coconut source)
            if _coconut_match_check_1:  #418 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #418 (line in Coconut source)
                group = _coconut_match_set_name_group  #418 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #418 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((entity, group)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #418 (line in Coconut source)
            if _coconut_match_check_1 is False:  #418 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((entity, group)) => (', _coconut_match_args, _coconut_match_kwargs)  #418 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group)))  #419 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #418 (line in Coconut source)
        _insert_all(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group))))) for  #419 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #418 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntityMany)  #413 (line in Coconut source)


def _entity_values(row: Entity[T.Any]) -> T.List[PersistValue]:  #423 (line in Coconut source)
    values = toPersistFields(row.entityVal)  #424 (line in Coconut source)
    return (  #425 (line in Coconut source)
        values  #426 (line in Coconut source)
        if entityDef(row.entityKey.entity).entityPrimary  #427 (line in Coconut source)
        else [*keyToValues(row.entityKey), *values])  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entity_values)  #423 (line in Coconut source)


_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #432 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def insertKey(key: Key[_coconut_typevar_R_21], record: _coconut_typevar_R_21) -> SqlPersistT[Unit]:  #432 (line in Coconut source)
    """
    insertKey :: Key record -> record -> ReaderT backend m ()
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(insertEntityMany)([Entity(key, record),])  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertKey)  #432 (line in Coconut source)


_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def insertEntity(record: _coconut_typevar_R_22) -> SqlPersistT[Entity[_coconut_typevar_R_22]]:  #439 (line in Coconut source)
    """
    insertEntity :: record -> ReaderT backend m (Entity record)
    -- insert, with the record in the result too
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda key: Entity(key, record))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntity)  #439 (line in Coconut source)


_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def insertRecord(record: _coconut_typevar_R_23) -> SqlPersistT[_coconut_typevar_R_23]:  #447 (line in Coconut source)
    """
    insertRecord :: record -> ReaderT backend m record
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda _: record)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRecord)  #447 (line in Coconut source)


_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def insertUnique(record: _coconut_typevar_R_24) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_24]]]:  #454 (line in Coconut source)
    """
    insertUnique :: record -> ReaderT backend m (Maybe (Key record))
    -- Nothing if there's already a row with one of its unique keys
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(insertBy(record).__fmap__)(lambda result: either(const(nothing), Just, result))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique)  #454 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def insertUnique_(record: T.Any) -> SqlPersistT[Maybe[Unit]]:  #462 (line in Coconut source)
    """
    insertUnique_ :: record -> ReaderT backend m (Maybe ())
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(  #466 (line in Coconut source)
        lambda result: Just(()) if (isinstance)(result, Just) else nothing)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique_)  #462 (line in Coconut source)


_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #471 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def insertUniqueEntity(record: _coconut_typevar_R_25) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_25]]]:  #471 (line in Coconut source)
    """
    insertUniqueEntity :: record -> ReaderT backend m (Maybe (Entity record))
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(lambda found: found.__fmap__(lambda key: Entity(key, record)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUniqueEntity)  #471 (line in Coconut source)


_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #478 (line in Coconut source)

@do  #478 (line in Coconut source)
async def insertBy(record: _coconut_typevar_R_26) -> SqlPersistT[Either[Entity[_coconut_typevar_R_26], Key[_coconut_typevar_R_26]]]:  #479 (line in Coconut source)
    """
    insertBy :: record -> ReaderT backend m (Either (Entity record) (Key record))
    -- the key of a new row, or else the one that has one of its unique keys
    """  #483 (line in Coconut source)
    _coconut_case_match_to_2 = (await getByValue(record))  #484 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #485 (line in Coconut source)
    if TYPE_CHECKING:  #485 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #485 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #485 (line in Coconut source)
        row = _coconut_sentinel  #485 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #485 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #485 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_4[0]  #485 (line in Coconut source)
            _coconut_case_match_check_2 = True  #485 (line in Coconut source)
    if _coconut_case_match_check_2:  #485 (line in Coconut source)
        row = _coconut_match_set_name_row  #485 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #485 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(Left(row)))  #486 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #487 (line in Coconut source)
        if TYPE_CHECKING:  #487 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #487 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #487 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #487 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #487 (line in Coconut source)
                _coconut_case_match_check_2 = True  #487 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #487 (line in Coconut source)
            return insert(record).__fmap__(Right)  #488 (line in Coconut source)


# Changing:


    if _coconut_case_match_check_2 is False:  #484 (line in Coconut source)
        if TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #484 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #484 (line in Coconut source)
                _coconut.match_already_handled()  #484 (line in Coconut source)
            else:  #484 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #484 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #478 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _change_by_key(start: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, T.List[PersistValue]])], key: Key[T.Any]) -> SqlPersistT[int]:  #494 (line in Coconut source)
    """How many rows (0 or 1) a statement about the one with a key changed."""  #495 (line in Coconut source)

    @_coconut_tco  #497 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #497 (line in Coconut source)
        sql, values = start(conn)  #498 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #499 (line in Coconut source)
            conn, sql + _by_key(conn, entityDef(key.entity)), values + keyToValues(key))  #500 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #497 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_by_key)  #494 (line in Coconut source)


_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #506 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def replace(key: Key[_coconut_typevar_R_27], record: _coconut_typevar_R_27) -> SqlPersistT[Unit]:  #506 (line in Coconut source)
    """
    replace :: Key record -> record -> ReaderT backend m ()
    -- does nothing if the row isn't there
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_replaced(key, record).__fmap__)(const(()))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #506 (line in Coconut source)


_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def _replaced(key: Key[_coconut_typevar_R_28], record: _coconut_typevar_R_28) -> SqlPersistT[int]:  #514 (line in Coconut source)
    definition = entityDef(key.entity)  #515 (line in Coconut source)
# (a record with no fields still has to say whether its row is there)
    fields = definition.entityFields or getEntityKeyFields(definition)  #517 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key)(lambda conn: (  #518 (line in Coconut source)
        f"UPDATE {_table(conn, key.entity)} SET " + ",".join(  #519 (line in Coconut source)
            (f"{conn.connEscape(field.fieldDB)}=?" for field in fields)),  #520 (line in Coconut source)
        toPersistFields(record) or keyToValues(key))  #522 (line in Coconut source)
        , key)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #514 (line in Coconut source)


_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #526 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def update(key: Key[_coconut_typevar_R_29], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_29]]) -> SqlPersistT[Unit]:  #526 (line in Coconut source)
    """
    update :: Key record -> [Update record] -> ReaderT backend m ()
    """  #529 (line in Coconut source)

    def start(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #531 (line in Coconut source)
        sql, values = updateClause(conn, updates)  #532 (line in Coconut source)
        return (f"UPDATE {_table(conn, key.entity)} SET {sql}", values)  #533 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #531 (line in Coconut source)


    if updates:  #537 (line in Coconut source)
        return _coconut_tail_call_of(_change_by_key(start, key).__fmap__)(const(()))  #536 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #526 (line in Coconut source)


_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #542 (line in Coconut source)

@do  #542 (line in Coconut source)
async def updateGet(key: Key[_coconut_typevar_R_30], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_30]]) -> SqlPersistT[_coconut_typevar_R_30]:  #543 (line in Coconut source)
    """
    updateGet :: Key record -> [Update record] -> ReaderT backend m record
    -- the row after the change, or KeyNotFound
    """  #547 (line in Coconut source)
    await update(key, updates)  #548 (line in Coconut source)
    found = await get(key)  #549 (line in Coconut source)
    return withBackend(lambda _: maybe(throwIO(KeyNotFound(repr(key))), IO.__pure__, found))  #550 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateGet)  #542 (line in Coconut source)


_coconut_typevar_R_31 = _coconut.typing.TypeVar("_coconut_typevar_R_31", infer_variance=True)  #553 (line in Coconut source)

@_coconut_tco  #553 (line in Coconut source)
def updateWhere(  #553 (line in Coconut source)
    entity: type[_coconut_typevar_R_31],  #554 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_31]],  #555 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_31]]  #556 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #557 (line in Coconut source)
    """
    updateWhere :: [Filter record] -> [Update record] -> ReaderT backend m ()
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(updateWhereCount(entity, filters, updates).__fmap__)(const(()))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhere)  #553 (line in Coconut source)


_coconut_typevar_R_32 = _coconut.typing.TypeVar("_coconut_typevar_R_32", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #564 (line in Coconut source)
def updateWhereCount(  #564 (line in Coconut source)
    entity: type[_coconut_typevar_R_32],  #565 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_32]],  #566 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_32]]  #567 (line in Coconut source)
    ) -> SqlPersistT[int]:  #568 (line in Coconut source)
    """
    updateWhereCount :: [Filter val] -> [Update val] -> ReaderT backend m Int64
    -- how many rows were changed
    """  #572 (line in Coconut source)

    @_coconut_tco  #574 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #574 (line in Coconut source)
        changes, new_values = updateClause(conn, updates)  #575 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #576 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #577 (line in Coconut source)
            conn,  #578 (line in Coconut source)
            f"UPDATE {_table(conn, entity)} SET {changes}{where_sql}",  #579 (line in Coconut source)
            new_values + values)  #580 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #574 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run if updates else lambda _: IO.__pure__(0))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhereCount)  #564 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def delete(key: Key[T.Any]) -> SqlPersistT[Unit]:  #586 (line in Coconut source)
    """
    delete :: Key record -> ReaderT backend m ()
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key(  #590 (line in Coconut source)
        lambda conn: (f"DELETE FROM {_table(conn, key.entity)}", []), key  #591 (line in Coconut source)
        ).__fmap__)(const(()))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #586 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def deleteBy(key: Unique[T.Any]) -> SqlPersistT[Unit]:  #595 (line in Coconut source)
    """
    deleteBy :: Unique record -> ReaderT backend m ()
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(lambda conn: _execute(  #599 (line in Coconut source)
        conn,  #600 (line in Coconut source)
        f"DELETE FROM {_table(conn, key.entity)}{_by_unique(conn, key)}",  #601 (line in Coconut source)
        persistUniqueToValues(key)  #602 (line in Coconut source)
        )).__fmap__)(const(()))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #595 (line in Coconut source)


_coconut_typevar_R_33 = _coconut.typing.TypeVar("_coconut_typevar_R_33", infer_variance=True)  #606 (line in Coconut source)

@_coconut_tco  #606 (line in Coconut source)
def deleteWhere(entity: type[_coconut_typevar_R_33], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_33]]) -> SqlPersistT[Unit]:  #606 (line in Coconut source)
    """
    deleteWhere :: [Filter record] -> ReaderT backend m ()
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(deleteWhereCount(entity, filters).__fmap__)(const(()))  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhere)  #606 (line in Coconut source)


_coconut_typevar_R_34 = _coconut.typing.TypeVar("_coconut_typevar_R_34", infer_variance=True)  #613 (line in Coconut source)

@_coconut_tco  #613 (line in Coconut source)
def deleteWhereCount(entity: type[_coconut_typevar_R_34], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_34]]) -> SqlPersistT[int]:  #613 (line in Coconut source)
    """
    deleteWhereCount :: [Filter val] -> ReaderT backend m Int64
    -- how many rows were deleted
    """  #617 (line in Coconut source)

    @_coconut_tco  #619 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #619 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #620 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, f"DELETE FROM {_table(conn, entity)}{where_sql}", values)  #621 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #619 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #623 (line in Coconut source)


# Changing or inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhereCount)  #613 (line in Coconut source)


_coconut_typevar_R_35 = _coconut.typing.TypeVar("_coconut_typevar_R_35", infer_variance=True)  #629 (line in Coconut source)

@do  #629 (line in Coconut source)
async def repsert(key: Key[_coconut_typevar_R_35], record: _coconut_typevar_R_35) -> SqlPersistT[Unit]:  #630 (line in Coconut source)
    """
    repsert :: Key record -> record -> ReaderT backend m ()
    -- replaces a row, or inserts it if it isn't there
    """  #634 (line in Coconut source)
    changed = await _replaced(key, record)  #635 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(())) if changed else insertKey(key, record)  #636 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsert)  #629 (line in Coconut source)


_coconut_typevar_R_36 = _coconut.typing.TypeVar("_coconut_typevar_R_36", infer_variance=True)  #639 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def repsertMany(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[Key[_coconut_typevar_R_36], _coconut_typevar_R_36])]) -> SqlPersistT[Unit]:  #639 (line in Coconut source)
    """
    repsertMany :: [(Key record, record)] -> ReaderT backend m ()
    """  #642 (line in Coconut source)
    if TYPE_CHECKING:  #643 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(repsert(key, record)) for [key, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #643 (line in Coconut source)
    else:  #643 (line in Coconut source)
        @_coconut_tco  #643 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #643 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #643 (line in Coconut source)
            _coconut_match_check_2 = False  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_set_name_record = _coconut_sentinel  #643 (line in Coconut source)
                key = _coconut_sentinel  #643 (line in Coconut source)
                record = _coconut_sentinel  #643 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #643 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #643 (line in Coconut source)
            if _coconut_match_args_len == 1:  #643 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #643 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #643 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_6[0]  #643 (line in Coconut source)
                    _coconut_match_set_name_record = _coconut_match_temp_6[1]  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_2 = True  #643 (line in Coconut source)
            if _coconut_match_check_2:  #643 (line in Coconut source)
                key = _coconut_match_set_name_key  #643 (line in Coconut source)
                record = _coconut_match_set_name_record  #643 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #643 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((key, record)) => repsert(key, record)), list(rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #643 (line in Coconut source)
            if _coconut_match_check_2 is False:  #643 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((key, record)) => repsert(key, record)), list(rows))', _coconut_match_args, _coconut_match_kwargs)  #643 (line in Coconut source)
            return _coconut_tail_call_of(repsert)(key, record)  #643 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([(repsert(key, record)) for [key, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), list(rows))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsertMany)  #639 (line in Coconut source)


_coconut_typevar_R_37 = _coconut.typing.TypeVar("_coconut_typevar_R_37", infer_variance=True)  #646 (line in Coconut source)

@_coconut_tco  #646 (line in Coconut source)
def upsert(record: _coconut_typevar_R_37, updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_37]]) -> SqlPersistT[Entity[_coconut_typevar_R_37]]:  #646 (line in Coconut source)
    """
    upsert :: OnlyOneUniqueKey record => record -> [Update record] -> ReaderT backend m (Entity record)
    -- inserts a record, or else updates the row that has its unique key (and
    --  replaces it, if there aren't any updates)
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertBy(key, record, updates))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #646 (line in Coconut source)


_coconut_typevar_R_38 = _coconut.typing.TypeVar("_coconut_typevar_R_38", infer_variance=True)  #655 (line in Coconut source)

@do  #655 (line in Coconut source)
async def upsertBy(  #656 (line in Coconut source)
    key: Unique[_coconut_typevar_R_38],  #657 (line in Coconut source)
    record: _coconut_typevar_R_38,  #658 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_38]]  #659 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_38]]:  #660 (line in Coconut source)
    """
    upsertBy :: Unique record -> record -> [Update record] -> ReaderT backend m (Entity record)
    """  #663 (line in Coconut source)
    _coconut_case_match_to_3 = (await getBy(key))  #664 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #665 (line in Coconut source)
    if TYPE_CHECKING:  #665 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #665 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #665 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #665 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #665 (line in Coconut source)
            _coconut_case_match_check_3 = True  #665 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #665 (line in Coconut source)
        return insertEntity(record)  #666 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #667 (line in Coconut source)
        if TYPE_CHECKING:  #667 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #667 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #667 (line in Coconut source)
            row = _coconut_sentinel  #667 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #667 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #667 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #667 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_temp_8[0]  #667 (line in Coconut source)
                _coconut_case_match_check_3 = True  #667 (line in Coconut source)
        if _coconut_case_match_check_3:  #667 (line in Coconut source)
            row = _coconut_match_set_name_row  #667 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #667 (line in Coconut source)
            if not updates:  #668 (line in Coconut source)
                await replace(row.entityKey, record)  #669 (line in Coconut source)
            return updateGet(row.entityKey, updates).__fmap__(  #670 (line in Coconut source)
                lambda new: Entity(row.entityKey, new))  #671 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #664 (line in Coconut source)
        if TYPE_CHECKING:  #664 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #664 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #664 (line in Coconut source)
                _coconut.match_already_handled()  #664 (line in Coconut source)
            else:  #664 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #664 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertBy)  #655 (line in Coconut source)


_coconut_typevar_R_39 = _coconut.typing.TypeVar("_coconut_typevar_R_39", infer_variance=True)  #675 (line in Coconut source)

@_coconut_tco  #675 (line in Coconut source)
def putMany(records: _coconut.typing.Sequence[_coconut_typevar_R_39]) -> SqlPersistT[Unit]:  #675 (line in Coconut source)
    """
    putMany :: [record] -> ReaderT backend m ()
    -- inserts each record, or replaces the row that has one of its unique keys
    """  #679 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def _coconut_lambda_5(record: _coconut_typevar_R_39):  #680 (line in Coconut source)
        return _coconut_tail_call_of(getByValue(record).__bind__)(lambda found: maybe(  #680 (line in Coconut source)
            insert_(record), lambda row: replace(row.entityKey, record), found))  #681 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"_coconut_typevar_R_39": lambda: _coconut_typevar_R_39})  #680 (line in Coconut source)



    return _coconut_tail_call_of(mapM_)((_coconut_lambda_5)  #680 (line in Coconut source)
        , list(records))  #682 (line in Coconut source)


# Unique keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMany)  #675 (line in Coconut source)


_coconut_typevar_R_40 = _coconut.typing.TypeVar("_coconut_typevar_R_40", infer_variance=True)  #688 (line in Coconut source)

@_coconut_tco  #688 (line in Coconut source)
def onlyUnique(record: _coconut_typevar_R_40) -> SqlPersistT[Unique[_coconut_typevar_R_40]]:  #688 (line in Coconut source)
    """
    onlyUnique :: OnlyOneUniqueKey record => record -> ReaderT backend m (Unique record)
    """  #691 (line in Coconut source)
    keys = persistUniqueKeys(record)  #692 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(keys[0]) if len(keys) == 1 else throwIO(OnlyUniqueException(  #693 (line in Coconut source)
        f"{type(record).__name__} should have one unique key, but has {len(keys)}")))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onlyUnique)  #688 (line in Coconut source)


_coconut_typevar_R_41 = _coconut.typing.TypeVar("_coconut_typevar_R_41", infer_variance=True)  #698 (line in Coconut source)

@do  #698 (line in Coconut source)
async def _first_conflict(  #699 (line in Coconut source)
    own: Maybe[Key[_coconut_typevar_R_41]],  #700 (line in Coconut source)
    keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_41]]  #701 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_41]]]:  #702 (line in Coconut source)
    """The first of some unique keys that a row other than own has."""  #703 (line in Coconut source)
    if not keys:  #704 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #705 (line in Coconut source)
    found = await getBy(keys[0])  #706 (line in Coconut source)
    is_other = (isinstance)(found, Just) and Just(found.x.entityKey) != own  #707 (line in Coconut source)
    return (  #708 (line in Coconut source)
        withBackend(lambda _: IO.__pure__(Just(keys[0])))  #709 (line in Coconut source)
        if is_other  #710 (line in Coconut source)
        else _first_conflict(own, keys[1:]))  #711 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_conflict)  #698 (line in Coconut source)


_coconut_typevar_R_42 = _coconut.typing.TypeVar("_coconut_typevar_R_42", infer_variance=True)  #715 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def checkUnique(record: _coconut_typevar_R_42) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_42]]]:  #715 (line in Coconut source)
    """
    checkUnique :: record -> ReaderT backend m (Maybe (Unique record))
    -- a unique key of the record that a row already has, which would keep it
    --  from being inserted
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(nothing, persistUniqueKeys(record))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUnique)  #715 (line in Coconut source)


_coconut_typevar_R_43 = _coconut.typing.TypeVar("_coconut_typevar_R_43", infer_variance=True)  #724 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def checkUniqueUpdateable(row: Entity[_coconut_typevar_R_43]) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_43]]]:  #724 (line in Coconut source)
    """
    checkUniqueUpdateable :: Entity record -> ReaderT backend m (Maybe (Unique record))
    -- one that another row has, which would keep this one from being replaced
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(Just(row.entityKey), persistUniqueKeys(row.entityVal))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUniqueUpdateable)  #724 (line in Coconut source)


_coconut_typevar_R_44 = _coconut.typing.TypeVar("_coconut_typevar_R_44", infer_variance=True)  #732 (line in Coconut source)

@do  #732 (line in Coconut source)
async def replaceUnique(key: Key[_coconut_typevar_R_44], record: _coconut_typevar_R_44) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_44]]]:  #733 (line in Coconut source)
    """
    replaceUnique :: Key record -> record -> ReaderT backend m (Maybe (Unique record))
    -- replaces a row, unless another has one of the new unique keys, which is
    --  then the result
    """  #738 (line in Coconut source)
    conflict = await checkUniqueUpdateable(Entity(key, record))  #739 (line in Coconut source)
    if (isinstance)(conflict, Nothing):  #740 (line in Coconut source)
        await replace(key, record)  #741 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(conflict))  #742 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceUnique)  #732 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def fieldLens(field: EntityField[T.Any, T.Any]) -> T.Any:  #745 (line in Coconut source)
    """
    fieldLens :: EntityField record field -> Lens' (Entity record) field
    -- a lens to a field, or to the key if it's Id, of an Entity
    """  #749 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens  #750 (line in Coconut source)

    return _coconut_tail_call_of(lens)(  #752 (line in Coconut source)
        lambda row: row.entityKey if field.name == "Id" else getattr(  #753 (line in Coconut source)
            row.entityVal, field.name),  #754 (line in Coconut source)
        lambda row, x: row._replace(**(  #756 (line in Coconut source)
                {"entityKey": x}  #758 (line in Coconut source)
                if field.name == "Id"  #759 (line in Coconut source)
                else {"entityVal": row.entityVal._replace(**{field.name: x})})))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLens)  #745 (line in Coconut source)


__all__ = [  #766 (line in Coconut source)
    "fieldLens",  #767 (line in Coconut source)
    "get",  #768 (line in Coconut source)
    "getEntity",  #769 (line in Coconut source)
    "getJust",  #770 (line in Coconut source)
    "getJustEntity",  #771 (line in Coconut source)
    "getMany",  #772 (line in Coconut source)
    "getBy",  #773 (line in Coconut source)
    "existsBy",  #774 (line in Coconut source)
    "getByValue",  #775 (line in Coconut source)
    "selectList",  #776 (line in Coconut source)
    "selectFirst",  #777 (line in Coconut source)
    "selectSource",  #778 (line in Coconut source)
    "selectKeysList",  #779 (line in Coconut source)
    "selectKeys",  #780 (line in Coconut source)
    "count",  #781 (line in Coconut source)
    "exists",  #782 (line in Coconut source)
    "belongsTo",  #783 (line in Coconut source)
    "belongsToJust",  #784 (line in Coconut source)
    "insert",  #785 (line in Coconut source)
    "insert_",  #786 (line in Coconut source)
    "insertMany",  #787 (line in Coconut source)
    "insertMany_",  #788 (line in Coconut source)
    "insertEntityMany",  #789 (line in Coconut source)
    "insertKey",  #790 (line in Coconut source)
    "insertEntity",  #791 (line in Coconut source)
    "insertRecord",  #792 (line in Coconut source)
    "insertUnique",  #793 (line in Coconut source)
    "insertUnique_",  #794 (line in Coconut source)
    "insertUniqueEntity",  #795 (line in Coconut source)
    "insertBy",  #796 (line in Coconut source)
    "replace",  #797 (line in Coconut source)
    "update",  #798 (line in Coconut source)
    "updateGet",  #799 (line in Coconut source)
    "updateWhere",  #800 (line in Coconut source)
    "updateWhereCount",  #801 (line in Coconut source)
    "delete",  #802 (line in Coconut source)
    "deleteBy",  #803 (line in Coconut source)
    "deleteWhere",  #804 (line in Coconut source)
    "deleteWhereCount",  #805 (line in Coconut source)
    "repsert",  #806 (line in Coconut source)
    "repsertMany",  #807 (line in Coconut source)
    "upsert",  #808 (line in Coconut source)
    "upsertBy",  #809 (line in Coconut source)
    "putMany",  #810 (line in Coconut source)
    "onlyUnique",  #811 (line in Coconut source)
    "checkUnique",  #812 (line in Coconut source)
    "checkUniqueUpdateable",  #813 (line in Coconut source)
    "replaceUnique"]  #814 (line in Coconut source)
