#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87fe5711

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
        (conn.connEscape(field.fieldDB) for field in fields))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #94 (line in Coconut source)


def _by_key(conn: SqlBackend, definition: EntityDef) -> str:  #99 (line in Coconut source)
    return " WHERE " + " AND ".join(  #100 (line in Coconut source)
        (f"{conn.connEscape(field.fieldDB)}=?" for field in getEntityKeyFields(definition)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_key)  #99 (line in Coconut source)


def _insert_sql(  #105 (line in Coconut source)
    conn: SqlBackend,  #106 (line in Coconut source)
    definition: EntityDef,  #107 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #108 (line in Coconut source)
    rows: int=1  #109 (line in Coconut source)
    ) -> str:  #110 (line in Coconut source)
    """INSERT, with a ? for each field of each row."""  #111 (line in Coconut source)
    start = f"INSERT INTO {conn.connEscape(definition.entityDB)}"  #112 (line in Coconut source)
    marks = ",".join(("?" for _ in fields))  #113 (line in Coconut source)
    return f"{start}({_names(conn, fields)}) VALUES " + ",".join((f"({marks})" for _ in range(rows))) if fields else (  #114 (line in Coconut source)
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
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #177 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #177 (line in Coconut source)
        _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #177 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = withBackend(_ => IO.__pure__(frozendict()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(frozendict()))  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #178 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #178 (line in Coconut source)
            key = _coconut_sentinel  #178 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #178 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_case_match_to_0[0]  #178 (line in Coconut source)
            _coconut_case_match_check_0 = True  #178 (line in Coconut source)
        if _coconut_case_match_check_0:  #178 (line in Coconut source)
            key = _coconut_match_set_name_key  #178 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #178 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [key] + _ = selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In())], []).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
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
        (f"{conn.connEscape(name)}=?" for _, name in persistUniqueToFieldNames(key)))  #197 (line in Coconut source)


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
async def _first_match(keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_7]]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_7]]]:  #212 (line in Coconut source)
    """The first row that has any of some unique keys."""  #213 (line in Coconut source)
    if not keys:  #214 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #215 (line in Coconut source)
    found = await getBy(keys[0])  #216 (line in Coconut source)
    return (  #217 (line in Coconut source)
        _first_match(keys[1:])  #218 (line in Coconut source)
        if (isinstance)(found, Nothing)  #219 (line in Coconut source)
        else withBackend(lambda _: IO.__pure__(found)))  #220 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_match)  #211 (line in Coconut source)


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
        _coconut_match_set_name_key = _coconut_sentinel  #336 (line in Coconut source)
        key = _coconut_sentinel  #336 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #336 (line in Coconut source)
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
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #337 (line in Coconut source)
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
        _coconut_match_set_name_returning = _coconut_sentinel  #366 (line in Coconut source)
        returning = _coconut_sentinel  #366 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ISRSingle):  #366 (line in Coconut source)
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
            _coconut_match_set_name_first = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_query = _coconut_sentinel  #367 (line in Coconut source)
            first = _coconut_sentinel  #367 (line in Coconut source)
            query = _coconut_sentinel  #367 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ISRInsertGet):  #367 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, ISRInsertGet, 'ISRInsertGet', 2)  # type: _coconut_matched_fields  #367 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #367 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_3[0]  #367 (line in Coconut source)
                _coconut_match_set_name_query = _coconut_match_temp_3[1]  #367 (line in Coconut source)
                _coconut_case_match_check_2 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_2:  #367 (line in Coconut source)
            first = _coconut_match_set_name_first  #367 (line in Coconut source)
            query = _coconut_match_set_name_query  #367 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #367 (line in Coconut source)
            rows = _execute(conn, first, values).__bind__(lambda _: _rows(conn, query, []))  #367 (line in Coconut source)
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

    return _coconut_tail_call_of(rows.__bind__)(lambda found: _key_from(entity, found[0]))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted)  #358 (line in Coconut source)


_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def _key_from(entity: type[_coconut_typevar_R_20], row: T.List[PersistValue]) -> IO[Key[_coconut_typevar_R_20]]:  #371 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(keyFromValues(entity, row), row)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_from)  #371 (line in Coconut source)


_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def _natural_key(record: _coconut_typevar_R_21) -> Key[_coconut_typevar_R_21]:  #375 (line in Coconut source)
    """The key of a record whose key is some of its fields."""  #376 (line in Coconut source)
    values: T.Tuple[T.Any, ...] = tuple(  #377 (line in Coconut source)
        (getattr(record, field.fieldHaskell)  #378 (line in Coconut source)
        for field in entityDef(type(record)).entityPrimary))  #379 (line in Coconut source)
    return _coconut_tail_call_of(Key)(type(record), values if len(values) > 1 else next(iter(values)))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_key)  #375 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def insert_(record: T.Any) -> SqlPersistT[Unit]:  #384 (line in Coconut source)
    """
    insert_ :: record -> ReaderT backend m ()
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(const(()))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #384 (line in Coconut source)


_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def insertMany(records: _coconut.typing.Sequence[_coconut_typevar_R_22]) -> SqlPersistT[T.List[Key[_coconut_typevar_R_22]]]:  #391 (line in Coconut source)
    """
    insertMany :: [record] -> ReaderT backend m [Key record]
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: mapM(  #395 (line in Coconut source)
        lambda chunk: _inserted_many(conn, chunk), [  #396 (line in Coconut source)
            *_chunks(  #398 (line in Coconut source)
                _rows_at_once(conn, len(entityDef(type(records[0])).entityFields)),  #399 (line in Coconut source)
                list(records)),]  #400 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(flatten, (list, 0, False))) if records else IO.__pure__([]))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #391 (line in Coconut source)


_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def _inserted_many(conn: SqlBackend, records: T.List[_coconut_typevar_R_23]) -> IO[T.List[Key[_coconut_typevar_R_23]]]:  #406 (line in Coconut source)
    """In one statement, if the keys can come back in the order of the rows."""  #407 (line in Coconut source)
    entity: type[_coconut_typevar_R_23] = type(records[0])  #408 (line in Coconut source)
    definition = entityDef(entity)  #409 (line in Coconut source)
    fields = definition.entityFields  #410 (line in Coconut source)
    _coconut_case_match_to_3 = conn.connInsertSql(definition, _insert_sql(conn, definition, fields, len(records)))  #411 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #412 (line in Coconut source)
    if TYPE_CHECKING:  #412 (line in Coconut source)
        _coconut_match_set_name_sql = _coconut_sentinel  #412 (line in Coconut source)
        sql = _coconut_sentinel  #412 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ISRSingle):  #412 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, ISRSingle, 'ISRSingle', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #412 (line in Coconut source)
            _coconut_match_set_name_sql = _coconut_match_temp_4[0]  #412 (line in Coconut source)
            _coconut_case_match_check_3 = True  #412 (line in Coconut source)
    if _coconut_case_match_check_3:  #412 (line in Coconut source)
        sql = _coconut_match_set_name_sql  #412 (line in Coconut source)
    if _coconut_case_match_check_3 and not ((fields  #412 (line in Coconut source)
        and not definition.entityPrimary  #414 (line in Coconut source)
        and all((type(record) is entity for record in records)))):  #415 (line in Coconut source)
        _coconut_case_match_check_3 = False  #412 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            assert (fields  #413 (line in Coconut source)
                and not definition.entityPrimary  #414 (line in Coconut source)
                and all((type(record) is entity for record in records)))  #415 (line in Coconut source)
        values = (  #417 (line in Coconut source)
            (list)(  #421 (line in Coconut source)
            (flatten)(  #420 (line in Coconut source)
            (map)(toPersistFields, records))))  #419 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, values).__bind__)(_coconut_partial(mapM, _coconut_partial(_key_from, entity)))  #423 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #424 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(_coconut_partial(_inserted, conn), records)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted_many)  #406 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _insert_all(  #428 (line in Coconut source)
    entity: T.Any,  #429 (line in Coconut source)
    fields: _coconut.typing.Sequence[FieldDef],  #430 (line in Coconut source)
    rows: T.List[T.List[PersistValue]],  #431 (line in Coconut source)
    ending: _coconut.typing.Callable[[SqlBackend], str]=const("")  #432 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #433 (line in Coconut source)
    """Several rows of the same table, in as few statements as there can be, each with ending after it."""  #434 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #435 (line in Coconut source)
        if TYPE_CHECKING:  #435 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #435 (line in Coconut source)
        else:  #435 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #435 (line in Coconut source)
            except _coconut.NameError: pass  #435 (line in Coconut source)
        @_coconut_tco  #435 (line in Coconut source)
        def _coconut_lambda_1(chunk: T.Any):  #437 (line in Coconut source)
            return _coconut_tail_call_of(_execute)(  #437 (line in Coconut source)
                        conn,  #438 (line in Coconut source)
                        _insert_sql(conn, entityDef(entity), fields, len(chunk)) + ending(conn),  #439 (line in Coconut source)
                        (list)((flatten)(chunk)))  #440 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #435 (line in Coconut source)
                lambda: {"T": lambda: T})  #437 (line in Coconut source)




        return _coconut_lambda_1  #435 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (  #435 (line in Coconut source)
        mapM_(  #436 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))),  #437 (line in Coconut source)
            _chunks(_rows_at_once(conn, len(fields)), rows))))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_all)  #428 (line in Coconut source)


def _rows_at_once(conn: SqlBackend, fields: int) -> int:  #447 (line in Coconut source)
    return max(1, conn.connMaxParams // fields) if fields else 1  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_at_once)  #447 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #451 (line in Coconut source)

def _chunks(size: int, xs: T.List[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #451 (line in Coconut source)
    return [xs[i:i + size] for i in range(0, len(xs), size)]  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #451 (line in Coconut source)


def _same_type(records: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #456 (line in Coconut source)
    """The records of each type, together."""  #457 (line in Coconut source)
    return (  #458 (line in Coconut source)
        (list)(  #462 (line in Coconut source)
        ((collectby)(type, records))  #460 (line in Coconut source)
        .items()))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_type)  #456 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def insertMany_(records: _coconut.typing.Sequence[T.Any]) -> SqlPersistT[Unit]:  #466 (line in Coconut source)
    """
    insertMany_ :: [record] -> ReaderT backend m ()
    -- the quickest way to insert many rows
    """  #470 (line in Coconut source)
    if TYPE_CHECKING:  #471 (line in Coconut source)
        _coconut_lambda_2 = (  #472 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #471 (line in Coconut source)
            _insert_all(  #472 (line in Coconut source)
                entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #473 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #471 (line in Coconut source)
    else:  #471 (line in Coconut source)
        @_coconut_tco  #471 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #471 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #471 (line in Coconut source)
                entity = _coconut_sentinel  #471 (line in Coconut source)
                group = _coconut_sentinel  #471 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #471 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #471 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #471 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #471 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #471 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_5[0]  #471 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_5[1]  #471 (line in Coconut source)
            if _coconut_match_kwargs:  #471 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #471 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #471 (line in Coconut source)
            group = _coconut_match_set_name_group  #471 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #471 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #471 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #472 (line in Coconut source)
                    entity, entityDef(entity).entityFields, list(map(toPersistFields, group)))  #473 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #471 (line in Coconut source)
        _insert_all(  #472 (line in Coconut source)
            entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #473 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #471 (line in Coconut source)
        , _same_type(records))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany_)  #466 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def insertEntityMany(rows: _coconut.typing.Sequence[Entity[T.Any]]) -> SqlPersistT[Unit]:  #478 (line in Coconut source)
    """
    insertEntityMany :: [Entity record] -> ReaderT backend m ()
    -- rows whose keys are already known
    """  #482 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_lambda_3 = (  #484 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #483 (line in Coconut source)
            _insert_all(  #484 (line in Coconut source)
                entity,  #485 (line in Coconut source)
                keyAndEntityFields(entityDef(entity)),  #486 (line in Coconut source)
                list(map(_entity_values, group))))) for  #487 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #483 (line in Coconut source)
    else:  #483 (line in Coconut source)
        @_coconut_tco  #483 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #483 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #483 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #483 (line in Coconut source)
                entity = _coconut_sentinel  #483 (line in Coconut source)
                group = _coconut_sentinel  #483 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #484 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #483 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_6[0]  #483 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_6[1]  #483 (line in Coconut source)
            if _coconut_match_kwargs:  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #483 (line in Coconut source)
            group = _coconut_match_set_name_group  #483 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #483 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #484 (line in Coconut source)
                    entity,  #485 (line in Coconut source)
                    keyAndEntityFields(entityDef(entity)),  #486 (line in Coconut source)
                    list(map(_entity_values, group)))  #487 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #483 (line in Coconut source)
        _insert_all(  #484 (line in Coconut source)
            entity,  #485 (line in Coconut source)
            keyAndEntityFields(entityDef(entity)),  #486 (line in Coconut source)
            list(map(_entity_values, group))))) for  #487 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #483 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntityMany)  #478 (line in Coconut source)


def _entity_values(row: Entity[T.Any]) -> T.List[PersistValue]:  #492 (line in Coconut source)
    values = toPersistFields(row.entityVal)  #493 (line in Coconut source)
    return (  #494 (line in Coconut source)
        values  #495 (line in Coconut source)
        if entityDef(row.entityKey.entity).entityPrimary  #496 (line in Coconut source)
        else [*keyToValues(row.entityKey), *values])  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entity_values)  #492 (line in Coconut source)


_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #501 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def insertKey(key: Key[_coconut_typevar_R_24], record: _coconut_typevar_R_24) -> SqlPersistT[Unit]:  #501 (line in Coconut source)
    """
    insertKey :: Key record -> record -> ReaderT backend m ()
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(insertEntityMany)([Entity(key, record),])  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertKey)  #501 (line in Coconut source)


_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #508 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def insertEntity(record: _coconut_typevar_R_25) -> SqlPersistT[Entity[_coconut_typevar_R_25]]:  #508 (line in Coconut source)
    """
    insertEntity :: record -> ReaderT backend m (Entity record)
    -- insert, with the record in the result too
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda key: Entity(key, record))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntity)  #508 (line in Coconut source)


_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #519 (line in Coconut source)
def insertRecord(record: _coconut_typevar_R_26) -> SqlPersistT[_coconut_typevar_R_26]:  #516 (line in Coconut source)
    """
    insertRecord :: record -> ReaderT backend m record
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda _: record)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRecord)  #516 (line in Coconut source)


_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #527 (line in Coconut source)
def insertUnique(record: _coconut_typevar_R_27) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_27]]]:  #523 (line in Coconut source)
    """
    insertUnique :: record -> ReaderT backend m (Maybe (Key record))
    -- Nothing if there's already a row with one of its unique keys
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: _inserted_unless_there(record) if conn.connOnConflict else (  #528 (line in Coconut source)
        insertBy(record).__fmap__(lambda result: either(const(nothing), Just, result))))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique)  #523 (line in Coconut source)


_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #533 (line in Coconut source)

@_coconut_tco  #534 (line in Coconut source)
def _inserted_unless_there(record: _coconut_typevar_R_28) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_28]]]:  #533 (line in Coconut source)
    entity: type[_coconut_typevar_R_28] = type(record)  #534 (line in Coconut source)
    definition = entityDef(entity)  #535 (line in Coconut source)

    @_coconut_tco  #537 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[Maybe[Key[_coconut_typevar_R_28]]]:  #537 (line in Coconut source)
        sql = _insert_sql(conn, definition, definition.entityFields) + (  #538 (line in Coconut source)
            " ON CONFLICT DO NOTHING RETURNING "  #539 (line in Coconut source)
            + _names(conn, getEntityKeyFields(definition)))  #540 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, toPersistFields(record)).__bind__)(  #542 (line in Coconut source)
            lambda rows: _key_from(entity, rows[0]).__fmap__(Just) if rows else IO.__pure__(  #543 (line in Coconut source)
                nothing))  #544 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "Maybe": lambda: Maybe, "Key": lambda: Key, "_coconut_typevar_R_28": lambda: _coconut_typevar_R_28})  #537 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted_unless_there)  #533 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def insertUnique_(record: T.Any) -> SqlPersistT[Maybe[Unit]]:  #551 (line in Coconut source)
    """
    insertUnique_ :: record -> ReaderT backend m (Maybe ())
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(  #555 (line in Coconut source)
        lambda result: Just(()) if (isinstance)(result, Just) else nothing)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique_)  #551 (line in Coconut source)


_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #560 (line in Coconut source)

@_coconut_tco  #563 (line in Coconut source)
def insertUniqueEntity(record: _coconut_typevar_R_29) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_29]]]:  #560 (line in Coconut source)
    """
    insertUniqueEntity :: record -> ReaderT backend m (Maybe (Entity record))
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(lambda found: found.__fmap__(lambda key: Entity(key, record)))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUniqueEntity)  #560 (line in Coconut source)


_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #568 (line in Coconut source)

@do  #567 (line in Coconut source)
async def insertBy(record: _coconut_typevar_R_30) -> SqlPersistT[Either[Entity[_coconut_typevar_R_30], Key[_coconut_typevar_R_30]]]:  #568 (line in Coconut source)
    """
    insertBy :: record -> ReaderT backend m (Either (Entity record) (Key record))
    -- the key of a new row, or else the one that has one of its unique keys
    """  #572 (line in Coconut source)
    _coconut_case_match_to_4 = (await getByValue(record))  #573 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #574 (line in Coconut source)
    if TYPE_CHECKING:  #574 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #574 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #574 (line in Coconut source)
        row = _coconut_sentinel  #574 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #574 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #574 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #574 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_7[0]  #574 (line in Coconut source)
            _coconut_case_match_check_4 = True  #574 (line in Coconut source)
    if _coconut_case_match_check_4:  #574 (line in Coconut source)
        row = _coconut_match_set_name_row  #574 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #574 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(Left(row)))  #575 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #576 (line in Coconut source)
        if TYPE_CHECKING:  #576 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #576 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #576 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #576 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #576 (line in Coconut source)
                _coconut_case_match_check_4 = True  #576 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #576 (line in Coconut source)
            return insert(record).__fmap__(Right)  #577 (line in Coconut source)


# Changing:


    if _coconut_case_match_check_4 is False:  #573 (line in Coconut source)
        if TYPE_CHECKING:  #573 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #573 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #573 (line in Coconut source)
                _coconut.match_already_handled()  #573 (line in Coconut source)
            else:  #573 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #573 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #567 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def _change_by_key(  #583 (line in Coconut source)
    start: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, T.List[PersistValue]])],  #584 (line in Coconut source)
    key: Key[T.Any]  #585 (line in Coconut source)
    ) -> SqlPersistT[int]:  #586 (line in Coconut source)
    """How many rows (0 or 1) a statement about the one with a key changed."""  #587 (line in Coconut source)

    @_coconut_tco  #589 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #589 (line in Coconut source)
        sql, values = start(conn)  #590 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #591 (line in Coconut source)
            conn, sql + _by_key(conn, entityDef(key.entity)), values + keyToValues(key))  #592 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #589 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_by_key)  #583 (line in Coconut source)


_coconut_typevar_R_31 = _coconut.typing.TypeVar("_coconut_typevar_R_31", infer_variance=True)  #598 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def replace(key: Key[_coconut_typevar_R_31], record: _coconut_typevar_R_31) -> SqlPersistT[Unit]:  #598 (line in Coconut source)
    """
    replace :: Key record -> record -> ReaderT backend m ()
    -- does nothing if the row isn't there
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(_replaced(key, record).__fmap__)(const(()))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #598 (line in Coconut source)


_coconut_typevar_R_32 = _coconut.typing.TypeVar("_coconut_typevar_R_32", infer_variance=True)  #606 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def _replaced(key: Key[_coconut_typevar_R_32], record: _coconut_typevar_R_32) -> SqlPersistT[int]:  #606 (line in Coconut source)
    definition = entityDef(key.entity)  #607 (line in Coconut source)
# (a record with no fields still has to say whether its row is there)
    fields = definition.entityFields or getEntityKeyFields(definition)  #609 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key)(lambda conn: (  #610 (line in Coconut source)
        f"UPDATE {_table(conn, key.entity)} SET " + ",".join(  #611 (line in Coconut source)
            (f"{conn.connEscape(field.fieldDB)}=?" for field in fields)),  #612 (line in Coconut source)
        toPersistFields(record) or keyToValues(key))  #614 (line in Coconut source)
        , key)  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #606 (line in Coconut source)


_coconut_typevar_R_33 = _coconut.typing.TypeVar("_coconut_typevar_R_33", infer_variance=True)  #618 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def update(key: Key[_coconut_typevar_R_33], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_33]]) -> SqlPersistT[Unit]:  #618 (line in Coconut source)
    """
    update :: Key record -> [Update record] -> ReaderT backend m ()
    """  #621 (line in Coconut source)

    def start(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #623 (line in Coconut source)
        sql, values = updateClause(nothing, conn, updates)  #624 (line in Coconut source)
        return (f"UPDATE {_table(conn, key.entity)} SET {sql}", values)  #625 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #623 (line in Coconut source)


    if updates:  #629 (line in Coconut source)
        return _coconut_tail_call_of(_change_by_key(start, key).__fmap__)(const(()))  #628 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #618 (line in Coconut source)


_coconut_typevar_R_34 = _coconut.typing.TypeVar("_coconut_typevar_R_34", infer_variance=True)  #635 (line in Coconut source)

@do  #634 (line in Coconut source)
async def updateGet(key: Key[_coconut_typevar_R_34], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_34]]) -> SqlPersistT[_coconut_typevar_R_34]:  #635 (line in Coconut source)
    """
    updateGet :: Key record -> [Update record] -> ReaderT backend m record
    -- the row after the change, or KeyNotFound
    """  #639 (line in Coconut source)
    await update(key, updates)  #640 (line in Coconut source)
    found = await get(key)  #641 (line in Coconut source)
    return withBackend(lambda _: maybe(throwIO(KeyNotFound(repr(key))), IO.__pure__, found))  #642 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateGet)  #634 (line in Coconut source)


_coconut_typevar_R_35 = _coconut.typing.TypeVar("_coconut_typevar_R_35", infer_variance=True)  #645 (line in Coconut source)

@_coconut_tco  #652 (line in Coconut source)
def updateWhere(  #645 (line in Coconut source)
    entity: type[_coconut_typevar_R_35],  #646 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_35]],  #647 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_35]]  #648 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #649 (line in Coconut source)
    """
    updateWhere :: [Filter record] -> [Update record] -> ReaderT backend m ()
    """  #652 (line in Coconut source)
    return _coconut_tail_call_of(updateWhereCount(entity, filters, updates).__fmap__)(const(()))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhere)  #645 (line in Coconut source)


_coconut_typevar_R_36 = _coconut.typing.TypeVar("_coconut_typevar_R_36", infer_variance=True)  #656 (line in Coconut source)

@_coconut_tco  #664 (line in Coconut source)
def updateWhereCount(  #656 (line in Coconut source)
    entity: type[_coconut_typevar_R_36],  #657 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_36]],  #658 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_36]]  #659 (line in Coconut source)
    ) -> SqlPersistT[int]:  #660 (line in Coconut source)
    """
    updateWhereCount :: [Filter val] -> [Update val] -> ReaderT backend m Int64
    -- how many rows were changed
    """  #664 (line in Coconut source)

    @_coconut_tco  #666 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #666 (line in Coconut source)
        changes, new_values = updateClause(nothing, conn, updates)  #667 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #668 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(  #669 (line in Coconut source)
            conn,  #670 (line in Coconut source)
            f"UPDATE {_table(conn, entity)} SET {changes}{where_sql}",  #671 (line in Coconut source)
            new_values + values)  #672 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #666 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run if updates else lambda _: IO.__pure__(0))  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhereCount)  #656 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def delete(key: Key[T.Any]) -> SqlPersistT[Unit]:  #678 (line in Coconut source)
    """
    delete :: Key record -> ReaderT backend m ()
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key(  #682 (line in Coconut source)
        lambda conn: (f"DELETE FROM {_table(conn, key.entity)}", []), key  #683 (line in Coconut source)
        ).__fmap__)(const(()))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #678 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def deleteBy(key: Unique[T.Any]) -> SqlPersistT[Unit]:  #687 (line in Coconut source)
    """
    deleteBy :: Unique record -> ReaderT backend m ()
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(lambda conn: _execute(  #691 (line in Coconut source)
        conn,  #692 (line in Coconut source)
        f"DELETE FROM {_table(conn, key.entity)}{_by_unique(conn, key)}",  #693 (line in Coconut source)
        persistUniqueToValues(key)  #694 (line in Coconut source)
        )).__fmap__)(const(()))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #687 (line in Coconut source)


_coconut_typevar_R_37 = _coconut.typing.TypeVar("_coconut_typevar_R_37", infer_variance=True)  #698 (line in Coconut source)

@_coconut_tco  #701 (line in Coconut source)
def deleteWhere(entity: type[_coconut_typevar_R_37], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_37]]) -> SqlPersistT[Unit]:  #698 (line in Coconut source)
    """
    deleteWhere :: [Filter record] -> ReaderT backend m ()
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(deleteWhereCount(entity, filters).__fmap__)(const(()))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhere)  #698 (line in Coconut source)


_coconut_typevar_R_38 = _coconut.typing.TypeVar("_coconut_typevar_R_38", infer_variance=True)  #705 (line in Coconut source)

@_coconut_tco  #709 (line in Coconut source)
def deleteWhereCount(entity: type[_coconut_typevar_R_38], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_38]]) -> SqlPersistT[int]:  #705 (line in Coconut source)
    """
    deleteWhereCount :: [Filter val] -> ReaderT backend m Int64
    -- how many rows were deleted
    """  #709 (line in Coconut source)

    @_coconut_tco  #711 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #711 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #712 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, f"DELETE FROM {_table(conn, entity)}{where_sql}", values)  #713 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #711 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #715 (line in Coconut source)


# Changing or inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhereCount)  #705 (line in Coconut source)


def _replacing(  #721 (line in Coconut source)
    conn: SqlBackend,  #722 (line in Coconut source)
    keys: _coconut.typing.Iterable[FieldDef],  #723 (line in Coconut source)
    fields: _coconut.typing.Iterable[FieldDef]  #724 (line in Coconut source)
    ) -> str:  #725 (line in Coconut source)
    """What makes an INSERT replace the fields of the rows that have the same keys."""  #726 (line in Coconut source)
    _coconut_where_names_0 = [conn.connEscape(field.fieldDB) for field in fields]  #728 (line in Coconut source)
    changes = ",".join((f"{name}=EXCLUDED.{name}" for name in _coconut_where_names_0))  #727 (line in Coconut source)

    return f" ON CONFLICT ({_names(conn, keys)}) DO " + (  #729 (line in Coconut source)
        f"UPDATE SET {changes}" if changes else "NOTHING")  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replacing)  #721 (line in Coconut source)


_coconut_typevar_R_39 = _coconut.typing.TypeVar("_coconut_typevar_R_39", infer_variance=True)  #734 (line in Coconut source)

@_coconut_tco  #738 (line in Coconut source)
def repsert(key: Key[_coconut_typevar_R_39], record: _coconut_typevar_R_39) -> SqlPersistT[Unit]:  #734 (line in Coconut source)
    """
    repsert :: Key record -> record -> ReaderT backend m ()
    -- replaces a row, or inserts it if it isn't there
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(repsertMany)([(key, record),])  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsert)  #734 (line in Coconut source)


_coconut_typevar_R_40 = _coconut.typing.TypeVar("_coconut_typevar_R_40", infer_variance=True)  #742 (line in Coconut source)

@_coconut_tco  #745 (line in Coconut source)
def repsertMany(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[Key[_coconut_typevar_R_40], _coconut_typevar_R_40])]) -> SqlPersistT[Unit]:  #742 (line in Coconut source)
    """
    repsertMany :: [(Key record, record)] -> ReaderT backend m ()
    """  #745 (line in Coconut source)
# (a statement can't replace a row twice)
    last = [*{key: Entity(key, record) for key, record in rows}.values(),]  #747 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #748 (line in Coconut source)
        _repsert_all(last) if conn.connOnConflict else mapM_(_repsert_one, last)))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsertMany)  #742 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def _repsert_all(rows: T.List[Entity[T.Any]]) -> SqlPersistT[Unit]:  #753 (line in Coconut source)
    if TYPE_CHECKING:  #754 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((_insert_all(  #754 (line in Coconut source)
            entity,  #755 (line in Coconut source)
            keyAndEntityFields(entityDef(entity)),  #756 (line in Coconut source)
            list(map(_entity_values, group)),  #757 (line in Coconut source)
            lambda conn: _replacing(  #758 (line in Coconut source)
                conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields)))) for  #759 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #754 (line in Coconut source)
    else:  #754 (line in Coconut source)
        @_coconut_tco  #754 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #754 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #754 (line in Coconut source)
            if TYPE_CHECKING:  #754 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #754 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #754 (line in Coconut source)
                entity = _coconut_sentinel  #754 (line in Coconut source)
                group = _coconut_sentinel  #754 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #754 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #754 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #754 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #754 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #754 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #754 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #754 (line in Coconut source)
            _coconut_match_set_name_entity = _coconut_match_temp_9[0]  #754 (line in Coconut source)
            _coconut_match_set_name_group = _coconut_match_temp_9[1]  #754 (line in Coconut source)
            if _coconut_match_kwargs:  #754 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #754 (line in Coconut source)
            entity = _coconut_match_set_name_entity  #754 (line in Coconut source)
            group = _coconut_match_set_name_group  #754 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #754 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #754 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(  #754 (line in Coconut source)
                entity,  #755 (line in Coconut source)
                keyAndEntityFields(entityDef(entity)),  #756 (line in Coconut source)
                list(map(_entity_values, group)),  #757 (line in Coconut source)
                lambda conn: _replacing(  #758 (line in Coconut source)
                    conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields))  #759 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((_insert_all(  #754 (line in Coconut source)
        entity,  #755 (line in Coconut source)
        keyAndEntityFields(entityDef(entity)),  #756 (line in Coconut source)
        list(map(_entity_values, group)),  #757 (line in Coconut source)
        lambda conn: _replacing(  #758 (line in Coconut source)
            conn, getEntityKeyFields(entityDef(entity)), entityDef(entity).entityFields)))) for  #759 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #754 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repsert_all)  #753 (line in Coconut source)


@do  #764 (line in Coconut source)
async def _repsert_one(row: Entity[T.Any]) -> SqlPersistT[Unit]:  #765 (line in Coconut source)
    changed = await _replaced(row.entityKey, row.entityVal)  #766 (line in Coconut source)
    return (  #767 (line in Coconut source)
        withBackend(lambda _: IO.__pure__(()))  #768 (line in Coconut source)
        if changed  #769 (line in Coconut source)
        else insertKey(row.entityKey, row.entityVal))  #770 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repsert_one)  #764 (line in Coconut source)


_coconut_typevar_R_41 = _coconut.typing.TypeVar("_coconut_typevar_R_41", infer_variance=True)  #774 (line in Coconut source)

@_coconut_tco  #779 (line in Coconut source)
def upsert(record: _coconut_typevar_R_41, updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_41]]) -> SqlPersistT[Entity[_coconut_typevar_R_41]]:  #774 (line in Coconut source)
    """
    upsert :: OnlyOneUniqueKey record => record -> [Update record] -> ReaderT backend m (Entity record)
    -- inserts a record, or else updates the row that has its unique key (and
    --  replaces it, if there aren't any updates)
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertBy(key, record, updates))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #774 (line in Coconut source)


_coconut_typevar_R_42 = _coconut.typing.TypeVar("_coconut_typevar_R_42", infer_variance=True)  #783 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def upsertBy(  #783 (line in Coconut source)
    key: Unique[_coconut_typevar_R_42],  #784 (line in Coconut source)
    record: _coconut_typevar_R_42,  #785 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_42]]  #786 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_42]]:  #787 (line in Coconut source)
    """
    upsertBy :: Unique record -> record -> [Update record] -> ReaderT backend m (Entity record)
    """  #790 (line in Coconut source)
# (whose record can have another unique key than the one to look for)
    in_one = key in persistUniqueKeys(record)  #792 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #793 (line in Coconut source)
        _upsert_in_one if conn.connOnConflict and in_one else _upsert_in_steps  #794 (line in Coconut source)
        )(key, record, updates))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertBy)  #783 (line in Coconut source)


_coconut_typevar_R_43 = _coconut.typing.TypeVar("_coconut_typevar_R_43", infer_variance=True)  #798 (line in Coconut source)

@_coconut_tco  #803 (line in Coconut source)
def _upsert_in_one(  #798 (line in Coconut source)
    key: Unique[_coconut_typevar_R_43],  #799 (line in Coconut source)
    record: _coconut_typevar_R_43,  #800 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_43]]  #801 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_43]]:  #802 (line in Coconut source)
    entity: type[_coconut_typevar_R_43] = type(record)  #803 (line in Coconut source)
    definition = entityDef(entity)  #804 (line in Coconut source)

    @_coconut_tco  #806 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[Entity[_coconut_typevar_R_43]]:  #806 (line in Coconut source)
        keys = ",".join(  #807 (line in Coconut source)
            (conn.connEscape(name) for _, name in persistUniqueToFieldNames(key)))  #808 (line in Coconut source)
        _coconut_where_names_1 = [conn.connEscape(field.fieldDB) for field in definition.entityFields]  #814 (line in Coconut source)
        changes, new_values = (  #810 (line in Coconut source)
            updateClause(Just(PrefixTableName()), conn, updates) if updates  #811 (line in Coconut source)
            else (",".join((f"{name}=EXCLUDED.{name}" for name in _coconut_where_names_1)), []))  #812 (line in Coconut source)

        sql = (  #815 (line in Coconut source)
            _insert_sql(conn, definition, definition.entityFields)  #816 (line in Coconut source)
            + f" ON CONFLICT ({keys}) DO UPDATE SET {changes} RETURNING "  #817 (line in Coconut source)
            + _names(conn, keyAndEntityFields(definition)))  #818 (line in Coconut source)
        return _coconut_tail_call_of(_rows(conn, sql, toPersistFields(record) + new_values).__bind__)(  #820 (line in Coconut source)
            lambda rows: _parsed(fromEntityValues(entity, rows[0]), rows[0]))  #821 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "Entity": lambda: Entity, "_coconut_typevar_R_43": lambda: _coconut_typevar_R_43})  #806 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upsert_in_one)  #798 (line in Coconut source)


_coconut_typevar_R_44 = _coconut.typing.TypeVar("_coconut_typevar_R_44", infer_variance=True)  #828 (line in Coconut source)

@do  #827 (line in Coconut source)
async def _upsert_in_steps(  #828 (line in Coconut source)
    key: Unique[_coconut_typevar_R_44],  #829 (line in Coconut source)
    record: _coconut_typevar_R_44,  #830 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_44]]  #831 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_44]]:  #832 (line in Coconut source)
    _coconut_case_match_to_5 = (await getBy(key))  #833 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #834 (line in Coconut source)
    if TYPE_CHECKING:  #834 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #834 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #834 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #834 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #834 (line in Coconut source)
            _coconut_case_match_check_5 = True  #834 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #834 (line in Coconut source)
        return insertEntity(record)  #835 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #836 (line in Coconut source)
        if TYPE_CHECKING:  #836 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #836 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #836 (line in Coconut source)
            row = _coconut_sentinel  #836 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just):  #836 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #836 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #836 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_temp_11[0]  #836 (line in Coconut source)
                _coconut_case_match_check_5 = True  #836 (line in Coconut source)
        if _coconut_case_match_check_5:  #836 (line in Coconut source)
            row = _coconut_match_set_name_row  #836 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #836 (line in Coconut source)
            if not updates:  #837 (line in Coconut source)
                await replace(row.entityKey, record)  #838 (line in Coconut source)
            return updateGet(row.entityKey, updates).__fmap__(  #839 (line in Coconut source)
                lambda new: Entity(row.entityKey, new))  #840 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #833 (line in Coconut source)
        if TYPE_CHECKING:  #833 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #833 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #833 (line in Coconut source)
                _coconut.match_already_handled()  #833 (line in Coconut source)
            else:  #833 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #833 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upsert_in_steps)  #827 (line in Coconut source)


_coconut_typevar_R_45 = _coconut.typing.TypeVar("_coconut_typevar_R_45", infer_variance=True)  #844 (line in Coconut source)

@_coconut_tco  #848 (line in Coconut source)
def putMany(records: _coconut.typing.Sequence[_coconut_typevar_R_45]) -> SqlPersistT[Unit]:  #844 (line in Coconut source)
    """
    putMany :: [record] -> ReaderT backend m ()
    -- inserts each record, or replaces the row that has one of its unique keys
    """  #848 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #849 (line in Coconut source)
        if TYPE_CHECKING:  #849 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #849 (line in Coconut source)
        else:  #849 (line in Coconut source)
            try: conn = _coconut_lambda_locals_1['conn'] if 'conn' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #849 (line in Coconut source)
            except _coconut.NameError: pass  #849 (line in Coconut source)
        if TYPE_CHECKING:  #849 (line in Coconut source)
            _coconut_lambda_5 = (  #851 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #850 (line in Coconut source)
                    _put_all(entity, group)  #851 (line in Coconut source)
                    if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1  #852 (line in Coconut source)
                    else mapM_(_put_one, group))) for  #853 (line in Coconut source)
                [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #850 (line in Coconut source)
        else:  #849 (line in Coconut source)
            @_coconut_tco  #849 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #849 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #849 (line in Coconut source)
                if TYPE_CHECKING:  #849 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut_sentinel  #849 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_sentinel  #849 (line in Coconut source)
                    entity = _coconut_sentinel  #849 (line in Coconut source)
                    group = _coconut_sentinel  #849 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #852 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #849 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #849 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #849 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #849 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #849 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #849 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_match_temp_12[0]  #849 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_match_temp_12[1]  #849 (line in Coconut source)
                if _coconut_match_kwargs:  #849 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((entity, group))', _coconut_match_args, _coconut_match_kwargs)  #849 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #849 (line in Coconut source)
                group = _coconut_match_set_name_group  #849 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #849 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entity, group))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #849 (line in Coconut source)
                if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1:  #852 (line in Coconut source)
                    return _coconut_tail_call_of(_put_all)(entity, group)  #851 (line in Coconut source)
                return _coconut_tail_call_of(mapM_)(_put_one, group)  #853 (line in Coconut source)

        return _coconut_lambda_5  #849 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(IO.__pure__).__bind__)(lambda conn: (  #849 (line in Coconut source)
        mapM_((((lambda _coconut_lambda_arg_0: ([((  #850 (line in Coconut source)
            _put_all(entity, group)  #851 (line in Coconut source)
            if conn.connOnConflict and len(entityDef(entity).entityUniques) == 1  #852 (line in Coconut source)
            else mapM_(_put_one, group))) for  #853 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))))  #850 (line in Coconut source)
        , _same_type(records))))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMany)  #844 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def _put_all(entity: T.Any, records: T.List[T.Any]) -> SqlPersistT[Unit]:  #858 (line in Coconut source)
    """Of an entity with one unique key, whose rows can each be replaced only once."""  #859 (line in Coconut source)
    fields = entityDef(entity).entityFields  #860 (line in Coconut source)
    names = {name for _, name in entityDef(entity).entityUniques[0].uniqueFields}  #861 (line in Coconut source)
# (NULL isn't the same as another NULL)
    last = {  #863 (line in Coconut source)
        tuple(  #864 (line in Coconut source)
            (i if x == PersistNull() else x  #865 (line in Coconut source)
            for x in persistUniqueToValues(persistUniqueKeys(record)[0])))  #866 (line in Coconut source)
        : record  #867 (line in Coconut source)
        for i, record in enumerate(records)}  #868 (line in Coconut source)
    return _coconut_tail_call_of(_insert_all)(  #870 (line in Coconut source)
        entity,  #871 (line in Coconut source)
        fields,  #872 (line in Coconut source)
        [toPersistFields(record) for record in last.values()],  #873 (line in Coconut source)
        lambda conn: _replacing(  #874 (line in Coconut source)
            conn, [field for field in fields if field.fieldDB in names], fields))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #858 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def _put_one(record: T.Any) -> SqlPersistT[Unit]:  #880 (line in Coconut source)
    return _coconut_tail_call_of(getByValue(record).__bind__)(lambda found: maybe(  #881 (line in Coconut source)
        insert_(record), lambda row: replace(row.entityKey, record), found))  #882 (line in Coconut source)


# Unique keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_one)  #880 (line in Coconut source)


_coconut_typevar_R_46 = _coconut.typing.TypeVar("_coconut_typevar_R_46", infer_variance=True)  #889 (line in Coconut source)

@_coconut_tco  #892 (line in Coconut source)
def onlyUnique(record: _coconut_typevar_R_46) -> SqlPersistT[Unique[_coconut_typevar_R_46]]:  #889 (line in Coconut source)
    """
    onlyUnique :: OnlyOneUniqueKey record => record -> ReaderT backend m (Unique record)
    """  #892 (line in Coconut source)
    keys = persistUniqueKeys(record)  #893 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(keys[0]) if len(keys) == 1 else throwIO(OnlyUniqueException(  #894 (line in Coconut source)
        f"{type(record).__name__} should have one unique key, but has {len(keys)}")))  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onlyUnique)  #889 (line in Coconut source)


_coconut_typevar_R_47 = _coconut.typing.TypeVar("_coconut_typevar_R_47", infer_variance=True)  #900 (line in Coconut source)

@do  #899 (line in Coconut source)
async def _first_conflict(  #900 (line in Coconut source)
    own: Maybe[Key[_coconut_typevar_R_47]],  #901 (line in Coconut source)
    keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_47]]  #902 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_47]]]:  #903 (line in Coconut source)
    """The first of some unique keys that a row other than own has."""  #904 (line in Coconut source)
    if not keys:  #905 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #906 (line in Coconut source)
    found = await getBy(keys[0])  #907 (line in Coconut source)
    is_other = (isinstance)(found, Just) and Just(found.x.entityKey) != own  #908 (line in Coconut source)
    return (  #909 (line in Coconut source)
        withBackend(lambda _: IO.__pure__(Just(keys[0])))  #910 (line in Coconut source)
        if is_other  #911 (line in Coconut source)
        else _first_conflict(own, keys[1:]))  #912 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_conflict)  #899 (line in Coconut source)


_coconut_typevar_R_48 = _coconut.typing.TypeVar("_coconut_typevar_R_48", infer_variance=True)  #916 (line in Coconut source)

@_coconut_tco  #921 (line in Coconut source)
def checkUnique(record: _coconut_typevar_R_48) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_48]]]:  #916 (line in Coconut source)
    """
    checkUnique :: record -> ReaderT backend m (Maybe (Unique record))
    -- a unique key of the record that a row already has, which would keep it
    --  from being inserted
    """  #921 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(nothing, persistUniqueKeys(record))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUnique)  #916 (line in Coconut source)


_coconut_typevar_R_49 = _coconut.typing.TypeVar("_coconut_typevar_R_49", infer_variance=True)  #925 (line in Coconut source)

@_coconut_tco  #929 (line in Coconut source)
def checkUniqueUpdateable(row: Entity[_coconut_typevar_R_49]) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_49]]]:  #925 (line in Coconut source)
    """
    checkUniqueUpdateable :: Entity record -> ReaderT backend m (Maybe (Unique record))
    -- one that another row has, which would keep this one from being replaced
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(Just(row.entityKey), persistUniqueKeys(row.entityVal))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUniqueUpdateable)  #925 (line in Coconut source)


_coconut_typevar_R_50 = _coconut.typing.TypeVar("_coconut_typevar_R_50", infer_variance=True)  #934 (line in Coconut source)

@do  #933 (line in Coconut source)
async def replaceUnique(key: Key[_coconut_typevar_R_50], record: _coconut_typevar_R_50) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_50]]]:  #934 (line in Coconut source)
    """
    replaceUnique :: Key record -> record -> ReaderT backend m (Maybe (Unique record))
    -- replaces a row, unless another has one of the new unique keys, which is
    --  then the result
    """  #939 (line in Coconut source)
    conflict = await checkUniqueUpdateable(Entity(key, record))  #940 (line in Coconut source)
    if (isinstance)(conflict, Nothing):  #941 (line in Coconut source)
        await replace(key, record)  #942 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(conflict))  #943 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceUnique)  #933 (line in Coconut source)


@_coconut_tco  #946 (line in Coconut source)
def fieldLens(field: EntityField[T.Any, T.Any]) -> T.Any:  #946 (line in Coconut source)
    """
    fieldLens :: EntityField record field -> Lens' (Entity record) field
    -- a lens to a field, or to the key if it's Id, of an Entity
    """  #950 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens  #951 (line in Coconut source)

    return _coconut_tail_call_of(lens)(  #953 (line in Coconut source)
        lambda row: row.entityKey if field.name == "Id" else getattr(  #954 (line in Coconut source)
            row.entityVal, field.name),  #955 (line in Coconut source)
        lambda row, x: row._replace(**(  #957 (line in Coconut source)
                {"entityKey": x}  #959 (line in Coconut source)
                if field.name == "Id"  #960 (line in Coconut source)
                else {"entityVal": row.entityVal._replace(**{field.name: x})})))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLens)  #946 (line in Coconut source)


__all__ = [  #967 (line in Coconut source)
    "fieldLens",  #968 (line in Coconut source)
    "get",  #969 (line in Coconut source)
    "getEntity",  #970 (line in Coconut source)
    "getJust",  #971 (line in Coconut source)
    "getJustEntity",  #972 (line in Coconut source)
    "getMany",  #973 (line in Coconut source)
    "getBy",  #974 (line in Coconut source)
    "existsBy",  #975 (line in Coconut source)
    "getByValue",  #976 (line in Coconut source)
    "selectList",  #977 (line in Coconut source)
    "selectFirst",  #978 (line in Coconut source)
    "selectSource",  #979 (line in Coconut source)
    "selectKeysList",  #980 (line in Coconut source)
    "selectKeys",  #981 (line in Coconut source)
    "count",  #982 (line in Coconut source)
    "exists",  #983 (line in Coconut source)
    "belongsTo",  #984 (line in Coconut source)
    "belongsToJust",  #985 (line in Coconut source)
    "insert",  #986 (line in Coconut source)
    "insert_",  #987 (line in Coconut source)
    "insertMany",  #988 (line in Coconut source)
    "insertMany_",  #989 (line in Coconut source)
    "insertEntityMany",  #990 (line in Coconut source)
    "insertKey",  #991 (line in Coconut source)
    "insertEntity",  #992 (line in Coconut source)
    "insertRecord",  #993 (line in Coconut source)
    "insertUnique",  #994 (line in Coconut source)
    "insertUnique_",  #995 (line in Coconut source)
    "insertUniqueEntity",  #996 (line in Coconut source)
    "insertBy",  #997 (line in Coconut source)
    "replace",  #998 (line in Coconut source)
    "update",  #999 (line in Coconut source)
    "updateGet",  #1000 (line in Coconut source)
    "updateWhere",  #1001 (line in Coconut source)
    "updateWhereCount",  #1002 (line in Coconut source)
    "delete",  #1003 (line in Coconut source)
    "deleteBy",  #1004 (line in Coconut source)
    "deleteWhere",  #1005 (line in Coconut source)
    "deleteWhereCount",  #1006 (line in Coconut source)
    "repsert",  #1007 (line in Coconut source)
    "repsertMany",  #1008 (line in Coconut source)
    "upsert",  #1009 (line in Coconut source)
    "upsertBy",  #1010 (line in Coconut source)
    "putMany",  #1011 (line in Coconut source)
    "onlyUnique",  #1012 (line in Coconut source)
    "checkUnique",  #1013 (line in Coconut source)
    "checkUniqueUpdateable",  #1014 (line in Coconut source)
    "replaceUnique"]  #1015 (line in Coconut source)
