#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x69467f0a

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Monad import mapM  #14 (line in Coconut source)
from prelude.Control.Monad import mapM_  #14 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #15 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #16 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #16 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import decorateSQLWithLimitOffset  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import filterClauseWithVals  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import orderClause  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import updateClause  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #23 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _parsed  #23 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _rows  #23 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #23 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #23 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #23 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #24 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #24 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #25 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #25 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  #25 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  #25 (line in Coconut source)
from prelude.Database.Persist.Types import In  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #25 (line in Coconut source)
from prelude.Database.Persist.Types import KeyNotFound  #25 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #25 (line in Coconut source)
from prelude.Database.Persist.Types import OnlyUniqueException  #25 (line in Coconut source)
from prelude.Database.Persist.Types import PersistForeignConstraintUnmet  #25 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  #25 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #25 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #25 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #25 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #25 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #25 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #25 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  #25 (line in Coconut source)
from prelude.Database.Persist.Types import keyToValues  #25 (line in Coconut source)
from prelude.Database.Persist.Types import limitOffsetOrder  #25 (line in Coconut source)
from prelude.Database.Persist.Types import persistIdField  #25 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueKeys  #25 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  #25 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToValues  #25 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  #25 (line in Coconut source)


# SQL:


@_coconut_tco  #60 (line in Coconut source)
def _table(conn: SqlBackend, entity: T.Any) -> str:  #60 (line in Coconut source)
    return _coconut_tail_call_of(conn.connEscape)(entityDef(entity).entityDB)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #60 (line in Coconut source)


def _names(conn: SqlBackend, fields: _coconut.typing.Iterable[FieldDef]) -> str:  #63 (line in Coconut source)
    return ",".join((conn.connEscape(field.fieldDB) for field in fields))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #63 (line in Coconut source)


def _by_key(conn: SqlBackend, definition: EntityDef) -> str:  #66 (line in Coconut source)
    return " WHERE " + " AND ".join((f"{conn.connEscape(field.fieldDB)}=?" for field in getEntityKeyFields(definition)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_key)  #66 (line in Coconut source)


def _insert_sql(conn: SqlBackend, definition: EntityDef, fields: _coconut.typing.Sequence[FieldDef], rows: int=1) -> str:  #70 (line in Coconut source)
    """INSERT, with a ? for each field of each row."""  #71 (line in Coconut source)
    start = f"INSERT INTO {conn.connEscape(definition.entityDB)}"  #72 (line in Coconut source)
    marks = ",".join(("?" for _ in fields))  #73 (line in Coconut source)
    return f"{start}({_names(conn, fields)}) VALUES " + ",".join((f"({marks})" for _ in range(rows))) if fields else (  #74 (line in Coconut source)
        start + " DEFAULT VALUES")  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #70 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #79 (line in Coconut source)

def _select(  #79 (line in Coconut source)
    entity: type[_coconut_typevar_R_0], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_0]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_0]], columns: _coconut.typing.Callable[[EntityDef], _coconut.typing.Iterable[FieldDef]], conn: SqlBackend  #80 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #81 (line in Coconut source)
    limit, offset, orders = limitOffsetOrder(opts)  #82 (line in Coconut source)
    where_sql, values = filterClauseWithVals(nothing, conn, filters)  #83 (line in Coconut source)
    order_sql = orderClause(nothing, conn, orders)  #84 (line in Coconut source)
    sql = f"SELECT {_names(conn, columns(entityDef(entity)))} FROM {_table(conn, entity)}{where_sql}{order_sql}"  #85 (line in Coconut source)
    return (decorateSQLWithLimitOffset(conn.connNoLimit, limit, offset, sql), values)  #86 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #79 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def get(key: Key[_coconut_typevar_R_1]) -> SqlPersistT[Maybe[_coconut_typevar_R_1]]:  #92 (line in Coconut source)
    """
    get :: Key record -> ReaderT backend m (Maybe record)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__fmap__)(lambda found: found.__fmap__(((lambda _coconut_obj: _coconut_obj.entityVal) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal"))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #92 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def getEntity(key: Key[_coconut_typevar_R_2]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_2]]]:  #99 (line in Coconut source)
    """
    getEntity :: Key e -> ReaderT backend m (Maybe (Entity e))
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(selectFirst)(key.entity, [FieldFilter(persistIdField(key.entity), key, Eq()),], [])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntity)  #99 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def _found(what: str, found: Maybe[_coconut_typevar_A_0]) -> SqlPersistT[_coconut_typevar_A_0]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: maybe(throwIO(PersistForeignConstraintUnmet(what)), IO.__pure__, found))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #106 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def getJust(key: Key[_coconut_typevar_R_3]) -> SqlPersistT[_coconut_typevar_R_3]:  #110 (line in Coconut source)
    """
    getJust :: Key record -> ReaderT backend m record
    -- a PersistForeignConstraintUnmet if it isn't there
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(get(key).__bind__)(_coconut_partial(_found, repr(key)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJust)  #110 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def getJustEntity(key: Key[_coconut_typevar_R_4]) -> SqlPersistT[Entity[_coconut_typevar_R_4]]:  #118 (line in Coconut source)
    """
    getJustEntity :: Key record -> ReaderT backend m (Entity record)
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(getEntity(key).__bind__)(_coconut_partial(_found, repr(key)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getJustEntity)  #118 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def getMany(keys: _coconut.typing.Sequence[Key[_coconut_typevar_R_5]]) -> SqlPersistT[T.Mapping[Key[_coconut_typevar_R_5], _coconut_typevar_R_5]]:  #125 (line in Coconut source)
    """
    getMany :: [Key record] -> ReaderT backend m (Map (Key record) record)
    -- those that are there
    """  #129 (line in Coconut source)
    _coconut_case_match_to_0 = list(keys)  #130 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #131 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #131 (line in Coconut source)
        _coconut_case_match_check_0 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #131 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = withBackend(_ => IO.__pure__(frozendict()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
        return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(frozendict()))  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #132 (line in Coconut source)
            key = _coconut_sentinel  #132 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #132 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_case_match_to_0[0]  #132 (line in Coconut source)
            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            key = _coconut_match_set_name_key  #132 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #132 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [key] + _ = selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In())], []).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return _coconut_tail_call_of(selectList(key.entity, [FieldFilter(persistIdField(key.entity), keys, In()),], []).__fmap__)(  #132 (line in Coconut source)
                lambda rows: frozendict(((row.entityKey, row.entityVal) for row in rows)))  #133 (line in Coconut source)


    raise _coconut_MatchError('match list(keys):', _coconut_case_match_to_0)  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMany)  #125 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def getBy(key: Unique[_coconut_typevar_R_6]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_6]]]:  #137 (line in Coconut source)
    """
    getBy :: Unique record -> ReaderT backend m (Maybe (Entity record))
    -- the row with a unique key: getBy(unique(Person, name="ann"))
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(queryRows(_coconut_partial(fromEntityValues, key.entity), lambda conn: (  #142 (line in Coconut source)
        f"SELECT {_names(conn, keyAndEntityFields(entityDef(key.entity)))} FROM {_table(conn, key.entity)}"  #143 (line in Coconut source)
        + _by_unique(conn, key),  #144 (line in Coconut source)
        persistUniqueToValues(key)  #145 (line in Coconut source)
        )).__fmap__)(_first)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBy)  #137 (line in Coconut source)


def _by_unique(conn: SqlBackend, key: Unique[T.Any]) -> str:  #149 (line in Coconut source)
    return " WHERE " + " AND ".join((f"{conn.connEscape(name)}=?" for _, name in persistUniqueToFieldNames(key)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_unique)  #149 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def _first(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #153 (line in Coconut source)
    if xs:  #153 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #153 (line in Coconut source)
    return nothing  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #153 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def existsBy(key: Unique[T.Any]) -> SqlPersistT[bool]:  #156 (line in Coconut source)
    """
    existsBy :: Unique record -> ReaderT backend m Bool
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(getBy(key).__fmap__)(_coconut_complex_partial(isinstance, {1: Just}, 2, ()))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsBy)  #156 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #163 (line in Coconut source)

@do  #163 (line in Coconut source)
async def _first_match(keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_7]]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_7]]]:  #164 (line in Coconut source)
    """The first row that has any of some unique keys."""  #165 (line in Coconut source)
    if not keys:  #166 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #167 (line in Coconut source)
    found = await getBy(keys[0])  #168 (line in Coconut source)
    return _first_match(keys[1:]) if (isinstance)(found, Nothing) else withBackend(lambda _: IO.__pure__(found))  #169 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_match)  #163 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def getByValue(record: _coconut_typevar_R_8) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_8]]]:  #172 (line in Coconut source)
    """
    getByValue :: AtLeastOneUniqueKey record => record -> ReaderT backend m (Maybe (Entity record))
    -- a row with one of the unique keys that the record has
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_first_match)(persistUniqueKeys(record))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getByValue)  #172 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def selectList(entity: type[_coconut_typevar_R_9], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_9]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_9]]) -> SqlPersistT[T.List[Entity[_coconut_typevar_R_9]]]:  #180 (line in Coconut source)
    """
    selectList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Entity record]
    -- all of the rows that every filter is true of
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectList)  #180 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def selectFirst(entity: type[_coconut_typevar_R_10], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_10]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_10]]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_10]]]:  #188 (line in Coconut source)
    """
    selectFirst :: [Filter record] -> [SelectOpt record] -> ReaderT backend m (Maybe (Entity record))
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(selectList(entity, filters, [LimitTo(1), *opts]).__fmap__)(_first)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFirst)  #188 (line in Coconut source)


_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def selectSource(  #195 (line in Coconut source)
    entity: type[_coconut_typevar_R_11], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_11]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_11]]  #196 (line in Coconut source)
    ) -> ConduitT[T.Any, Entity[_coconut_typevar_R_11], Unit]:  #197 (line in Coconut source)
    """
    selectSource :: [Filter record] -> [SelectOpt record] -> ConduitM () (Entity record) (ReaderT backend m) ()
    -- selectList, but each row is only read when it's needed
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(fromEntityValues, entity), _coconut_partial(_select, entity, filters, opts, keyAndEntityFields))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #195 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def selectKeysList(entity: type[_coconut_typevar_R_12], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_12]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_12]]) -> SqlPersistT[T.List[Key[_coconut_typevar_R_12]]]:  #205 (line in Coconut source)
    """
    selectKeysList :: [Filter record] -> [SelectOpt record] -> ReaderT backend m [Key record]
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(_coconut_partial(keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeysList)  #205 (line in Coconut source)


_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def selectKeys(entity: type[_coconut_typevar_R_13], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_13]], opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_13]]) -> ConduitT[T.Any, Key[_coconut_typevar_R_13], Unit]:  #212 (line in Coconut source)
    """
    selectKeys :: [Filter record] -> [SelectOpt record] -> ConduitT () (Key record) (ReaderT backend m) ()
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(_coconut_partial(keyFromValues, entity), _coconut_partial(_select, entity, filters, opts, getEntityKeyFields))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectKeys)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _number(sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]) -> SqlPersistT[int]:  #219 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _coconut_lambda_0(row: T.List[PersistValue]) -> Either[str, int]:  #220 (line in Coconut source)
        if (isinstance)(row[0], PersistInt64):  #221 (line in Coconut source)
            return _coconut_tail_call_of(Right)(row[0].int64)  #221 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a number")  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "PersistValue": lambda: PersistValue, "Either": lambda: Either, "str": lambda: str, "int": lambda: int})  #220 (line in Coconut source)



    return _coconut_tail_call_of(queryRows((_coconut_lambda_0)  #220 (line in Coconut source)
        , sql).__fmap__)(_coconut.operator.itemgetter((0)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #219 (line in Coconut source)


_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def count(entity: type[_coconut_typevar_R_14], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_14]]) -> SqlPersistT[int]:  #225 (line in Coconut source)
    """
    count :: [Filter record] -> ReaderT backend m Int
    """  #228 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #230 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #231 (line in Coconut source)
        return (f"SELECT COUNT(*) FROM {_table(conn, entity)}{where_sql}", values)  #232 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #230 (line in Coconut source)


    return _coconut_tail_call_of(_number)(sql)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #225 (line in Coconut source)


_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def exists(entity: type[_coconut_typevar_R_15], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_15]]) -> SqlPersistT[bool]:  #237 (line in Coconut source)
    """
    exists :: [Filter record] -> ReaderT backend m Bool
    """  #240 (line in Coconut source)

    def sql(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #242 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #243 (line in Coconut source)
        return (f"SELECT EXISTS(SELECT 1 FROM {_table(conn, entity)}{where_sql})", values)  #244 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #242 (line in Coconut source)


    return _coconut_tail_call_of(_number(sql).__fmap__)(bool)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #237 (line in Coconut source)


_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #249 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def belongsTo(foreign: _coconut.typing.Callable[[_coconut_typevar_R_16], Maybe[Key[_coconut_typevar_S_0]]], record: _coconut_typevar_R_16) -> SqlPersistT[Maybe[_coconut_typevar_S_0]]:  #249 (line in Coconut source)
    """
    belongsTo :: (ent1 -> Maybe (Key ent2)) -> ent1 -> ReaderT backend m (Maybe ent2)
    -- what a field that may be a key refers to: belongsTo(.editor, post)
    """  #253 (line in Coconut source)
    _coconut_case_match_to_1 = foreign(record)  #254 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #255 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #255 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #255 (line in Coconut source)
        key = _coconut_sentinel  #255 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #255 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #255 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #255 (line in Coconut source)
            _coconut_case_match_check_1 = True  #255 (line in Coconut source)
    if _coconut_case_match_check_1:  #255 (line in Coconut source)
        key = _coconut_match_set_name_key  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #255 (line in Coconut source)
        return _coconut_tail_call_of(get)(key)  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #256 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #256 (line in Coconut source)
                _coconut_case_match_check_1 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
            return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(nothing))  #256 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #254 (line in Coconut source)
                _coconut.match_already_handled()  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #254 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #254 (line in Coconut source)

    raise _coconut_MatchError('match foreign(record):', _coconut_case_match_to_1)  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsTo)  #249 (line in Coconut source)


_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def belongsToJust(foreign: _coconut.typing.Callable[[_coconut_typevar_R_17], Key[_coconut_typevar_S_1]], record: _coconut_typevar_R_17) -> SqlPersistT[_coconut_typevar_S_1]:  #259 (line in Coconut source)
    """
    belongsToJust :: (ent1 -> Key ent2) -> ent1 -> ReaderT backend m ent2
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(getJust)(foreign(record))  #263 (line in Coconut source)


# Inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(belongsToJust)  #259 (line in Coconut source)


_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def insert(record: _coconut_typevar_R_18) -> SqlPersistT[Key[_coconut_typevar_R_18]]:  #269 (line in Coconut source)
    """
    insert :: record -> ReaderT backend m (Key record)
    -- a new row, whose key is the result
    """  #273 (line in Coconut source)
    entity: type[_coconut_typevar_R_18] = type(record)  #274 (line in Coconut source)
    definition = entityDef(entity)  #275 (line in Coconut source)
    values = toPersistFields(record)  #276 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _execute(conn, _insert_sql(conn, definition, definition.entityFields), values).__bind__(  #277 (line in Coconut source)
        lambda _: IO.__pure__(_natural_key(record)) if definition.entityPrimary else _rows(  #278 (line in Coconut source)
            conn, conn.connInsertedId(definition), []  #279 (line in Coconut source)
        ).__bind__(lambda rows: _parsed(keyFromValues(entity, rows[0]), rows[0]))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #269 (line in Coconut source)


_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def _natural_key(record: _coconut_typevar_R_19) -> Key[_coconut_typevar_R_19]:  #284 (line in Coconut source)
    """The key of a record whose key is some of its fields."""  #285 (line in Coconut source)
    values: T.Tuple[T.Any, ...] = tuple(  #286 (line in Coconut source)
        (getattr(record, field.fieldHaskell) for field in entityDef(type(record)).entityPrimary))  #287 (line in Coconut source)
    return _coconut_tail_call_of(Key)(type(record), values if len(values) > 1 else next(iter(values)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_natural_key)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def insert_(record: T.Any) -> SqlPersistT[Unit]:  #292 (line in Coconut source)
    """
    insert_ :: record -> ReaderT backend m ()
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(const(()))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #292 (line in Coconut source)


_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def insertMany(records: _coconut.typing.Sequence[_coconut_typevar_R_20]) -> SqlPersistT[T.List[Key[_coconut_typevar_R_20]]]:  #299 (line in Coconut source)
    """
    insertMany :: [record] -> ReaderT backend m [Key record]
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(insert, list(records))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _insert_all(entity: T.Any, fields: _coconut.typing.Sequence[FieldDef], rows: T.List[T.List[PersistValue]]) -> SqlPersistT[Unit]:  #306 (line in Coconut source)
    """Several rows of the same table, in as few statements as there can be."""  #307 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #308 (line in Coconut source)
        else:  #308 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #308 (line in Coconut source)
            except _coconut.NameError: pass  #308 (line in Coconut source)
        @_coconut_tco  #308 (line in Coconut source)
        def _coconut_lambda_1(chunk: T.Any):  #310 (line in Coconut source)
            return _coconut_tail_call_of(_execute)(  #310 (line in Coconut source)
                        conn, _insert_sql(conn, entityDef(entity), fields, len(chunk)), (list)((flatten)(chunk)))  #311 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #308 (line in Coconut source)
                lambda: {"T": lambda: T})  #310 (line in Coconut source)



        return _coconut_lambda_1  #316 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (  #308 (line in Coconut source)
        mapM_(  #309 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #310 (line in Coconut source)
                (lambda: (lambda: conn, )))),  #311 (line in Coconut source)
            _chunks(max(1, conn.connMaxParams // len(fields)) if fields else 1, rows))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_all)  #306 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #318 (line in Coconut source)

def _chunks(size: int, xs: T.List[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #318 (line in Coconut source)
    return [xs[i:i + size] for i in range(0, len(xs), size)]  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #318 (line in Coconut source)


def _same_type(records: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #321 (line in Coconut source)
    """The records of each type, together."""  #322 (line in Coconut source)
    return (  #323 (line in Coconut source)
        (list)(  #327 (line in Coconut source)
        ((collectby)(type, records))  #325 (line in Coconut source)
        .items()))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_type)  #321 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def insertMany_(records: _coconut.typing.Sequence[T.Any]) -> SqlPersistT[Unit]:  #331 (line in Coconut source)
    """
    insertMany_ :: [record] -> ReaderT backend m ()
    -- the quickest way to insert many rows
    """  #335 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_lambda_2 = (  #337 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #336 (line in Coconut source)
            _insert_all(entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #337 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #336 (line in Coconut source)
    else:  #336 (line in Coconut source)
        @_coconut_tco  #336 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #336 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
            _coconut_match_check_0 = False  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #336 (line in Coconut source)
                entity = _coconut_sentinel  #336 (line in Coconut source)
                group = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #336 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #336 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut_match_temp_2[0]  #336 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_match_temp_2[1]  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_0 = True  #336 (line in Coconut source)
            if _coconut_match_check_0:  #336 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #336 (line in Coconut source)
                group = _coconut_match_set_name_group  #336 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #336 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((entity, group)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)
            if _coconut_match_check_0 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((entity, group)) => (', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(entity, entityDef(entity).entityFields, list(map(toPersistFields, group)))  #337 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #336 (line in Coconut source)
        _insert_all(entity, entityDef(entity).entityFields, list(map(toPersistFields, group))))) for  #337 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #336 (line in Coconut source)
        , _same_type(records))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany_)  #331 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def insertEntityMany(rows: _coconut.typing.Sequence[Entity[T.Any]]) -> SqlPersistT[Unit]:  #341 (line in Coconut source)
    """
    insertEntityMany :: [Entity record] -> ReaderT backend m ()
    -- rows whose keys are already known
    """  #345 (line in Coconut source)
    if TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_lambda_3 = (  #347 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #346 (line in Coconut source)
            _insert_all(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group))))) for  #347 (line in Coconut source)
            [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #346 (line in Coconut source)
    else:  #346 (line in Coconut source)
        @_coconut_tco  #346 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #346 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)
            _coconut_match_check_1 = False  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_match_set_name_entity = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #346 (line in Coconut source)
                entity = _coconut_sentinel  #346 (line in Coconut source)
                group = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #346 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #346 (line in Coconut source)
                    _coconut_match_set_name_entity = _coconut_match_temp_3[0]  #346 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_match_temp_3[1]  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_1 = True  #346 (line in Coconut source)
            if _coconut_match_check_1:  #346 (line in Coconut source)
                entity = _coconut_match_set_name_entity  #346 (line in Coconut source)
                group = _coconut_match_set_name_group  #346 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #346 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((entity, group)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
            if _coconut_match_check_1 is False:  #346 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((entity, group)) => (', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)
            return _coconut_tail_call_of(_insert_all)(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group)))  #347 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([((  #346 (line in Coconut source)
        _insert_all(entity, keyAndEntityFields(entityDef(entity)), list(map(_entity_values, group))))) for  #347 (line in Coconut source)
        [entity, group] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #346 (line in Coconut source)
        (list)(((collectby)(((lambda _coconut_obj: _coconut_obj.entityKey.entity) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey.entity")), rows)).items()))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntityMany)  #341 (line in Coconut source)


def _entity_values(row: Entity[T.Any]) -> T.List[PersistValue]:  #351 (line in Coconut source)
    values = toPersistFields(row.entityVal)  #352 (line in Coconut source)
    return values if entityDef(row.entityKey.entity).entityPrimary else [*keyToValues(row.entityKey), *values]  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entity_values)  #351 (line in Coconut source)


_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def insertKey(key: Key[_coconut_typevar_R_21], record: _coconut_typevar_R_21) -> SqlPersistT[Unit]:  #356 (line in Coconut source)
    """
    insertKey :: Key record -> record -> ReaderT backend m ()
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(insertEntityMany)([Entity(key, record),])  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertKey)  #356 (line in Coconut source)


_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def insertEntity(record: _coconut_typevar_R_22) -> SqlPersistT[Entity[_coconut_typevar_R_22]]:  #363 (line in Coconut source)
    """
    insertEntity :: record -> ReaderT backend m (Entity record)
    -- insert, with the record in the result too
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda key: Entity(key, record))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertEntity)  #363 (line in Coconut source)


_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def insertRecord(record: _coconut_typevar_R_23) -> SqlPersistT[_coconut_typevar_R_23]:  #371 (line in Coconut source)
    """
    insertRecord :: record -> ReaderT backend m record
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(insert(record).__fmap__)(lambda _: record)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRecord)  #371 (line in Coconut source)


_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def insertUnique(record: _coconut_typevar_R_24) -> SqlPersistT[Maybe[Key[_coconut_typevar_R_24]]]:  #378 (line in Coconut source)
    """
    insertUnique :: record -> ReaderT backend m (Maybe (Key record))
    -- Nothing if there's already a row with one of its unique keys
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(insertBy(record).__fmap__)(lambda result: either(const(nothing), Just, result))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def insertUnique_(record: T.Any) -> SqlPersistT[Maybe[Unit]]:  #386 (line in Coconut source)
    """
    insertUnique_ :: record -> ReaderT backend m (Maybe ())
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(lambda result: Just(()) if (isinstance)(result, Just) else nothing)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnique_)  #386 (line in Coconut source)


_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def insertUniqueEntity(record: _coconut_typevar_R_25) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_25]]]:  #393 (line in Coconut source)
    """
    insertUniqueEntity :: record -> ReaderT backend m (Maybe (Entity record))
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(insertUnique(record).__fmap__)(lambda found: found.__fmap__(lambda key: Entity(key, record)))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUniqueEntity)  #393 (line in Coconut source)


_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #400 (line in Coconut source)

@do  #400 (line in Coconut source)
async def insertBy(record: _coconut_typevar_R_26) -> SqlPersistT[Either[Entity[_coconut_typevar_R_26], Key[_coconut_typevar_R_26]]]:  #401 (line in Coconut source)
    """
    insertBy :: record -> ReaderT backend m (Either (Entity record) (Key record))
    -- the key of a new row, or else the one that has one of its unique keys
    """  #405 (line in Coconut source)
    _coconut_case_match_to_2 = (await getByValue(record))  #406 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #407 (line in Coconut source)
    if TYPE_CHECKING:  #407 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #407 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #407 (line in Coconut source)
        row = _coconut_sentinel  #407 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #407 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #407 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_4[0]  #407 (line in Coconut source)
            _coconut_case_match_check_2 = True  #407 (line in Coconut source)
    if _coconut_case_match_check_2:  #407 (line in Coconut source)
        row = _coconut_match_set_name_row  #407 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #407 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(Left(row)))  #408 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #409 (line in Coconut source)
        if TYPE_CHECKING:  #409 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #409 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #409 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #409 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #409 (line in Coconut source)
                _coconut_case_match_check_2 = True  #409 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #409 (line in Coconut source)
            return insert(record).__fmap__(Right)  #410 (line in Coconut source)


# Changing:


    if _coconut_case_match_check_2 is False:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #406 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #406 (line in Coconut source)
                _coconut.match_already_handled()  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #406 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #400 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _change_by_key(start: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, T.List[PersistValue]])], key: Key[T.Any]) -> SqlPersistT[int]:  #416 (line in Coconut source)
    """How many rows (0 or 1) a statement about the one with a key changed."""  #417 (line in Coconut source)

    @_coconut_tco  #419 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #419 (line in Coconut source)
        sql, values = start(conn)  #420 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, sql + _by_key(conn, entityDef(key.entity)), values + keyToValues(key))  #421 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #419 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_by_key)  #416 (line in Coconut source)


_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #426 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def replace(key: Key[_coconut_typevar_R_27], record: _coconut_typevar_R_27) -> SqlPersistT[Unit]:  #426 (line in Coconut source)
    """
    replace :: Key record -> record -> ReaderT backend m ()
    -- does nothing if the row isn't there
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_replaced(key, record).__fmap__)(const(()))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #426 (line in Coconut source)


_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def _replaced(key: Key[_coconut_typevar_R_28], record: _coconut_typevar_R_28) -> SqlPersistT[int]:  #434 (line in Coconut source)
    definition = entityDef(key.entity)  #435 (line in Coconut source)
# (a record with no fields still has to say whether its row is there)
    fields = definition.entityFields or getEntityKeyFields(definition)  #437 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key)(lambda conn: (  #438 (line in Coconut source)
        f"UPDATE {_table(conn, key.entity)} SET " + ",".join(  #439 (line in Coconut source)
            (f"{conn.connEscape(field.fieldDB)}=?" for field in fields)),  #440 (line in Coconut source)
        toPersistFields(record) or keyToValues(key))  #442 (line in Coconut source)
        , key)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #434 (line in Coconut source)


_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def update(key: Key[_coconut_typevar_R_29], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_29]]) -> SqlPersistT[Unit]:  #446 (line in Coconut source)
    """
    update :: Key record -> [Update record] -> ReaderT backend m ()
    """  #449 (line in Coconut source)

    def start(conn: SqlBackend) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #451 (line in Coconut source)
        sql, values = updateClause(conn, updates)  #452 (line in Coconut source)
        return (f"UPDATE {_table(conn, key.entity)} SET {sql}", values)  #453 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"SqlBackend": lambda: SqlBackend, "_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T, "PersistValue": lambda: PersistValue})  #451 (line in Coconut source)


    if updates:  #455 (line in Coconut source)
        return _coconut_tail_call_of(_change_by_key(start, key).__fmap__)(const(()))  #455 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #446 (line in Coconut source)


_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #458 (line in Coconut source)

@do  #458 (line in Coconut source)
async def updateGet(key: Key[_coconut_typevar_R_30], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_30]]) -> SqlPersistT[_coconut_typevar_R_30]:  #459 (line in Coconut source)
    """
    updateGet :: Key record -> [Update record] -> ReaderT backend m record
    -- the row after the change, or KeyNotFound
    """  #463 (line in Coconut source)
    await update(key, updates)  #464 (line in Coconut source)
    found = await get(key)  #465 (line in Coconut source)
    return withBackend(lambda _: maybe(throwIO(KeyNotFound(repr(key))), IO.__pure__, found))  #466 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateGet)  #458 (line in Coconut source)


_coconut_typevar_R_31 = _coconut.typing.TypeVar("_coconut_typevar_R_31", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def updateWhere(entity: type[_coconut_typevar_R_31], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_31]], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_31]]) -> SqlPersistT[Unit]:  #469 (line in Coconut source)
    """
    updateWhere :: [Filter record] -> [Update record] -> ReaderT backend m ()
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(updateWhereCount(entity, filters, updates).__fmap__)(const(()))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhere)  #469 (line in Coconut source)


_coconut_typevar_R_32 = _coconut.typing.TypeVar("_coconut_typevar_R_32", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def updateWhereCount(entity: type[_coconut_typevar_R_32], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_32]], updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_32]]) -> SqlPersistT[int]:  #476 (line in Coconut source)
    """
    updateWhereCount :: [Filter val] -> [Update val] -> ReaderT backend m Int64
    -- how many rows were changed
    """  #480 (line in Coconut source)

    @_coconut_tco  #482 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #482 (line in Coconut source)
        changes, new_values = updateClause(conn, updates)  #483 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #484 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, f"UPDATE {_table(conn, entity)} SET {changes}{where_sql}", new_values + values)  #485 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #482 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run if updates else lambda _: IO.__pure__(0))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWhereCount)  #476 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def delete(key: Key[T.Any]) -> SqlPersistT[Unit]:  #490 (line in Coconut source)
    """
    delete :: Key record -> ReaderT backend m ()
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(_change_by_key(lambda conn: (f"DELETE FROM {_table(conn, key.entity)}", []), key).__fmap__)(const(()))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def deleteBy(key: Unique[T.Any]) -> SqlPersistT[Unit]:  #497 (line in Coconut source)
    """
    deleteBy :: Unique record -> ReaderT backend m ()
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(withBackend(lambda conn: _execute(  #501 (line in Coconut source)
        conn, f"DELETE FROM {_table(conn, key.entity)}{_by_unique(conn, key)}", persistUniqueToValues(key)  #502 (line in Coconut source)
        )).__fmap__)(const(()))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #497 (line in Coconut source)


_coconut_typevar_R_33 = _coconut.typing.TypeVar("_coconut_typevar_R_33", infer_variance=True)  #506 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def deleteWhere(entity: type[_coconut_typevar_R_33], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_33]]) -> SqlPersistT[Unit]:  #506 (line in Coconut source)
    """
    deleteWhere :: [Filter record] -> ReaderT backend m ()
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(deleteWhereCount(entity, filters).__fmap__)(const(()))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhere)  #506 (line in Coconut source)


_coconut_typevar_R_34 = _coconut.typing.TypeVar("_coconut_typevar_R_34", infer_variance=True)  #513 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def deleteWhereCount(entity: type[_coconut_typevar_R_34], filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_34]]) -> SqlPersistT[int]:  #513 (line in Coconut source)
    """
    deleteWhereCount :: [Filter val] -> ReaderT backend m Int64
    -- how many rows were deleted
    """  #517 (line in Coconut source)

    @_coconut_tco  #519 (line in Coconut source)
    def run(conn: SqlBackend) -> IO[int]:  #519 (line in Coconut source)
        where_sql, values = filterClauseWithVals(nothing, conn, filters)  #520 (line in Coconut source)
        return _coconut_tail_call_of(_execute)(conn, f"DELETE FROM {_table(conn, entity)}{where_sql}", values)  #521 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"SqlBackend": lambda: SqlBackend, "IO": lambda: IO, "int": lambda: int})  #519 (line in Coconut source)


    return _coconut_tail_call_of(withBackend)(run)  #523 (line in Coconut source)


# Changing or inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWhereCount)  #513 (line in Coconut source)


_coconut_typevar_R_35 = _coconut.typing.TypeVar("_coconut_typevar_R_35", infer_variance=True)  #529 (line in Coconut source)

@do  #529 (line in Coconut source)
async def repsert(key: Key[_coconut_typevar_R_35], record: _coconut_typevar_R_35) -> SqlPersistT[Unit]:  #530 (line in Coconut source)
    """
    repsert :: Key record -> record -> ReaderT backend m ()
    -- replaces a row, or inserts it if it isn't there
    """  #534 (line in Coconut source)
    changed = await _replaced(key, record)  #535 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(())) if changed else insertKey(key, record)  #536 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsert)  #529 (line in Coconut source)


_coconut_typevar_R_36 = _coconut.typing.TypeVar("_coconut_typevar_R_36", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #539 (line in Coconut source)
def repsertMany(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[Key[_coconut_typevar_R_36], _coconut_typevar_R_36])]) -> SqlPersistT[Unit]:  #539 (line in Coconut source)
    """
    repsertMany :: [(Key record, record)] -> ReaderT backend m ()
    """  #542 (line in Coconut source)
    if TYPE_CHECKING:  #543 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(repsert(key, record)) for [key, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #543 (line in Coconut source)
    else:  #543 (line in Coconut source)
        @_coconut_tco  #543 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #543 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #543 (line in Coconut source)
            _coconut_match_check_2 = False  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #543 (line in Coconut source)
                _coconut_match_set_name_record = _coconut_sentinel  #543 (line in Coconut source)
                key = _coconut_sentinel  #543 (line in Coconut source)
                record = _coconut_sentinel  #543 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #543 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #543 (line in Coconut source)
            if _coconut_match_args_len == 1:  #543 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #543 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #543 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_6[0]  #543 (line in Coconut source)
                    _coconut_match_set_name_record = _coconut_match_temp_6[1]  #543 (line in Coconut source)
                    if not _coconut_match_kwargs:  #543 (line in Coconut source)
                        _coconut_match_check_2 = True  #543 (line in Coconut source)
            if _coconut_match_check_2:  #543 (line in Coconut source)
                key = _coconut_match_set_name_key  #543 (line in Coconut source)
                record = _coconut_match_set_name_record  #543 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #543 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((key, record)) => repsert(key, record)), list(rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #543 (line in Coconut source)
            if _coconut_match_check_2 is False:  #543 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((key, record)) => repsert(key, record)), list(rows))', _coconut_match_args, _coconut_match_kwargs)  #543 (line in Coconut source)
            return _coconut_tail_call_of(repsert)(key, record)  #543 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([(repsert(key, record)) for [key, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), list(rows))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repsertMany)  #539 (line in Coconut source)


_coconut_typevar_R_37 = _coconut.typing.TypeVar("_coconut_typevar_R_37", infer_variance=True)  #546 (line in Coconut source)

@_coconut_tco  #546 (line in Coconut source)
def upsert(record: _coconut_typevar_R_37, updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_37]]) -> SqlPersistT[Entity[_coconut_typevar_R_37]]:  #546 (line in Coconut source)
    """
    upsert :: OnlyOneUniqueKey record => record -> [Update record] -> ReaderT backend m (Entity record)
    -- inserts a record, or else updates the row that has its unique key (and
    --  replaces it, if there aren't any updates)
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertBy(key, record, updates))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #546 (line in Coconut source)


_coconut_typevar_R_38 = _coconut.typing.TypeVar("_coconut_typevar_R_38", infer_variance=True)  #555 (line in Coconut source)

@do  #555 (line in Coconut source)
async def upsertBy(key: Unique[_coconut_typevar_R_38], record: _coconut_typevar_R_38, updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_38]]) -> SqlPersistT[Entity[_coconut_typevar_R_38]]:  #556 (line in Coconut source)
    """
    upsertBy :: Unique record -> record -> [Update record] -> ReaderT backend m (Entity record)
    """  #559 (line in Coconut source)
    _coconut_case_match_to_3 = (await getBy(key))  #560 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #561 (line in Coconut source)
    if TYPE_CHECKING:  #561 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #561 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #561 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #561 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #561 (line in Coconut source)
            _coconut_case_match_check_3 = True  #561 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #561 (line in Coconut source)
        return insertEntity(record)  #562 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #563 (line in Coconut source)
        if TYPE_CHECKING:  #563 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #563 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #563 (line in Coconut source)
            row = _coconut_sentinel  #563 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #563 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #563 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_temp_8[0]  #563 (line in Coconut source)
                _coconut_case_match_check_3 = True  #563 (line in Coconut source)
        if _coconut_case_match_check_3:  #563 (line in Coconut source)
            row = _coconut_match_set_name_row  #563 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #563 (line in Coconut source)
            if not updates:  #564 (line in Coconut source)
                await replace(row.entityKey, record)  #565 (line in Coconut source)
            return updateGet(row.entityKey, updates).__fmap__(lambda new: Entity(row.entityKey, new))  #566 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #560 (line in Coconut source)
        if TYPE_CHECKING:  #560 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #560 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #560 (line in Coconut source)
                _coconut.match_already_handled()  #560 (line in Coconut source)
            else:  #560 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #560 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertBy)  #555 (line in Coconut source)


_coconut_typevar_R_39 = _coconut.typing.TypeVar("_coconut_typevar_R_39", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def putMany(records: _coconut.typing.Sequence[_coconut_typevar_R_39]) -> SqlPersistT[Unit]:  #569 (line in Coconut source)
    """
    putMany :: [record] -> ReaderT backend m ()
    -- inserts each record, or replaces the row that has one of its unique keys
    """  #573 (line in Coconut source)
    @_coconut_tco  #574 (line in Coconut source)
    def _coconut_lambda_5(record: _coconut_typevar_R_39):  #574 (line in Coconut source)
        return _coconut_tail_call_of(getByValue(record).__bind__)(lambda found: maybe(  #574 (line in Coconut source)
            insert_(record), lambda row: replace(row.entityKey, record), found))  #575 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"_coconut_typevar_R_39": lambda: _coconut_typevar_R_39})  #574 (line in Coconut source)



    return _coconut_tail_call_of(mapM_)((_coconut_lambda_5)  #574 (line in Coconut source)
        , list(records))  #576 (line in Coconut source)


# Unique keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMany)  #569 (line in Coconut source)


_coconut_typevar_R_40 = _coconut.typing.TypeVar("_coconut_typevar_R_40", infer_variance=True)  #582 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def onlyUnique(record: _coconut_typevar_R_40) -> SqlPersistT[Unique[_coconut_typevar_R_40]]:  #582 (line in Coconut source)
    """
    onlyUnique :: OnlyOneUniqueKey record => record -> ReaderT backend m (Unique record)
    """  #585 (line in Coconut source)
    keys = persistUniqueKeys(record)  #586 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(keys[0]) if len(keys) == 1 else throwIO(OnlyUniqueException(  #587 (line in Coconut source)
        f"{type(record).__name__} should have one unique key, but has {len(keys)}")))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onlyUnique)  #582 (line in Coconut source)


_coconut_typevar_R_41 = _coconut.typing.TypeVar("_coconut_typevar_R_41", infer_variance=True)  #592 (line in Coconut source)

@do  #592 (line in Coconut source)
async def _first_conflict(own: Maybe[Key[_coconut_typevar_R_41]], keys: _coconut.typing.Sequence[Unique[_coconut_typevar_R_41]]) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_41]]]:  #593 (line in Coconut source)
    """The first of some unique keys that a row other than own has."""  #594 (line in Coconut source)
    if not keys:  #595 (line in Coconut source)
        return withBackend(lambda _: IO.__pure__(nothing))  #596 (line in Coconut source)
    found = await getBy(keys[0])  #597 (line in Coconut source)
    is_other = (isinstance)(found, Just) and Just(found.x.entityKey) != own  #598 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(Just(keys[0]))) if is_other else _first_conflict(own, keys[1:])  #599 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_conflict)  #592 (line in Coconut source)


_coconut_typevar_R_42 = _coconut.typing.TypeVar("_coconut_typevar_R_42", infer_variance=True)  #602 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def checkUnique(record: _coconut_typevar_R_42) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_42]]]:  #602 (line in Coconut source)
    """
    checkUnique :: record -> ReaderT backend m (Maybe (Unique record))
    -- a unique key of the record that a row already has, which would keep it
    --  from being inserted
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(nothing, persistUniqueKeys(record))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUnique)  #602 (line in Coconut source)


_coconut_typevar_R_43 = _coconut.typing.TypeVar("_coconut_typevar_R_43", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def checkUniqueUpdateable(row: Entity[_coconut_typevar_R_43]) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_43]]]:  #611 (line in Coconut source)
    """
    checkUniqueUpdateable :: Entity record -> ReaderT backend m (Maybe (Unique record))
    -- one that another row has, which would keep this one from being replaced
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(_first_conflict)(Just(row.entityKey), persistUniqueKeys(row.entityVal))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUniqueUpdateable)  #611 (line in Coconut source)


_coconut_typevar_R_44 = _coconut.typing.TypeVar("_coconut_typevar_R_44", infer_variance=True)  #619 (line in Coconut source)

@do  #619 (line in Coconut source)
async def replaceUnique(key: Key[_coconut_typevar_R_44], record: _coconut_typevar_R_44) -> SqlPersistT[Maybe[Unique[_coconut_typevar_R_44]]]:  #620 (line in Coconut source)
    """
    replaceUnique :: Key record -> record -> ReaderT backend m (Maybe (Unique record))
    -- replaces a row, unless another has one of the new unique keys, which is
    --  then the result
    """  #625 (line in Coconut source)
    conflict = await checkUniqueUpdateable(Entity(key, record))  #626 (line in Coconut source)
    if (isinstance)(conflict, Nothing):  #627 (line in Coconut source)
        await replace(key, record)  #628 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(conflict))  #629 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceUnique)  #619 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def fieldLens(field: EntityField[T.Any, T.Any]) -> T.Any:  #632 (line in Coconut source)
    """
    fieldLens :: EntityField record field -> Lens' (Entity record) field
    -- a lens to a field, or to the key if it's Id, of an Entity
    """  #636 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens  #637 (line in Coconut source)

    return _coconut_tail_call_of(lens)(  #639 (line in Coconut source)
        lambda row: row.entityKey if field.name == "Id" else getattr(row.entityVal, field.name),  #640 (line in Coconut source)
        lambda row, x: row._replace(  #641 (line in Coconut source)
            **({"entityKey": x} if field.name == "Id" else {"entityVal": row.entityVal._replace(**{field.name: x})})))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLens)  #632 (line in Coconut source)


__all__ = [  #647 (line in Coconut source)
    "fieldLens",  #648 (line in Coconut source)
    "get",  #649 (line in Coconut source)
    "getEntity",  #650 (line in Coconut source)
    "getJust",  #651 (line in Coconut source)
    "getJustEntity",  #652 (line in Coconut source)
    "getMany",  #653 (line in Coconut source)
    "getBy",  #654 (line in Coconut source)
    "existsBy",  #655 (line in Coconut source)
    "getByValue",  #656 (line in Coconut source)
    "selectList",  #657 (line in Coconut source)
    "selectFirst",  #658 (line in Coconut source)
    "selectSource",  #659 (line in Coconut source)
    "selectKeysList",  #660 (line in Coconut source)
    "selectKeys",  #661 (line in Coconut source)
    "count",  #662 (line in Coconut source)
    "exists",  #663 (line in Coconut source)
    "belongsTo",  #664 (line in Coconut source)
    "belongsToJust",  #665 (line in Coconut source)
    "insert",  #666 (line in Coconut source)
    "insert_",  #667 (line in Coconut source)
    "insertMany",  #668 (line in Coconut source)
    "insertMany_",  #669 (line in Coconut source)
    "insertEntityMany",  #670 (line in Coconut source)
    "insertKey",  #671 (line in Coconut source)
    "insertEntity",  #672 (line in Coconut source)
    "insertRecord",  #673 (line in Coconut source)
    "insertUnique",  #674 (line in Coconut source)
    "insertUnique_",  #675 (line in Coconut source)
    "insertUniqueEntity",  #676 (line in Coconut source)
    "insertBy",  #677 (line in Coconut source)
    "replace",  #678 (line in Coconut source)
    "update",  #679 (line in Coconut source)
    "updateGet",  #680 (line in Coconut source)
    "updateWhere",  #681 (line in Coconut source)
    "updateWhereCount",  #682 (line in Coconut source)
    "delete",  #683 (line in Coconut source)
    "deleteBy",  #684 (line in Coconut source)
    "deleteWhere",  #685 (line in Coconut source)
    "deleteWhereCount",  #686 (line in Coconut source)
    "repsert",  #687 (line in Coconut source)
    "repsertMany",  #688 (line in Coconut source)
    "upsert",  #689 (line in Coconut source)
    "upsertBy",  #690 (line in Coconut source)
    "putMany",  #691 (line in Coconut source)
    "onlyUnique",  #692 (line in Coconut source)
    "checkUnique",  #693 (line in Coconut source)
    "checkUniqueUpdateable",  #694 (line in Coconut source)
    "replaceUnique"]  #695 (line in Coconut source)
