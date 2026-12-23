#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc54acd02

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Database/Persist/Sql/Filter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Sql's filterClause and orderClause: the conditions, orders,
and changes of queries, as SQL.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #9 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #10 (line in Coconut source)
from prelude.Database.Persist.Types import Add  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  #11 (line in Coconut source)
from prelude.Database.Persist.Types import BackendSpecificFilter  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  #11 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #11 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  #11 (line in Coconut source)
from prelude.Database.Persist.Types import FilterAnd  #11 (line in Coconut source)
from prelude.Database.Persist.Types import FilterOr  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Ge  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Gt  #11 (line in Coconut source)
from prelude.Database.Persist.Types import In  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Le  #11 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Lt  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  #11 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  #11 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  #11 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  #11 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  #11 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #11 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #11 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  #11 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    Clause = _coconut.TypeAliasType("Clause", '(_coconut.typing.Tuple[str, T.List[PersistValue]])')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Clause = _coconut_type_alias('Clause', '(_coconut.typing.Tuple[str, T.List[PersistValue]])', _coconut.globals())  #42 (line in Coconut source)



class _coconut_union_FilterTablePrefix(_coconut.union_base):  #45 (line in Coconut source)
    """
    data FilterTablePrefix = PrefixTableName | PrefixExcluded
    -- what goes before the names of columns: their table's name, or EXCLUDED
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrefixTableName], _coconut.typing.Type[PrefixExcluded]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FilterTablePrefix]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('PrefixTableName', 'PrefixExcluded')  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FilterTablePrefix'))(_coconut_union_FilterTablePrefix)  #45 (line in Coconut source)
class PrefixTableName(_coconut_union_FilterTablePrefix, _coconut.collections.namedtuple("PrefixTableName", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class PrefixExcluded(_coconut_union_FilterTablePrefix, _coconut.collections.namedtuple("PrefixExcluded", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    FilterTablePrefix = PrefixTableName | PrefixExcluded  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_FilterTablePrefix.__union_variants__ = (PrefixTableName, PrefixExcluded)  #45 (line in Coconut source)
    _coconut_union_FilterTablePrefix.__union__ = _coconut_union_FilterTablePrefix  #45 (line in Coconut source)
    FilterTablePrefix = _coconut_union_FilterTablePrefix  #45 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _column(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], field: EntityField[T.Any, T.Any], name: str) -> str:  #54 (line in Coconut source)
    _coconut_case_match_to_0 = prefix  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #56 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #56 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, PrefixTableName):  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is PrefixTableName and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, PrefixTableName, 'PrefixTableName', 0)  #56 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        return f"{conn.connEscape(entityDef(field.entity).entityDB)}.{conn.connEscape(name)}"  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #57 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PrefixExcluded):  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PrefixExcluded and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, PrefixExcluded, 'PrefixExcluded', 0)  #57 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            return f"EXCLUDED.{conn.connEscape(name)}"  #57 (line in Coconut source)
    return _coconut_tail_call_of(conn.connEscape)(name)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #54 (line in Coconut source)


def _joined(sep: str, clauses: T.List[Clause]) -> Clause:  #61 (line in Coconut source)
    return (sep.join((f"({sql})" for sql, _ in clauses)), [x for _, values in clauses for x in values])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #61 (line in Coconut source)


def filterClause(prefix: Maybe[FilterTablePrefix], conn: SqlBackend, filters: _coconut.typing.Sequence[Filter[T.Any]]) -> str:  #65 (line in Coconut source)
    """
    filterClause :: PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [Filter val] -> Text
    -- " WHERE " and conditions, or nothing if there aren't any
    """  #69 (line in Coconut source)
    return filterClauseWithVals(prefix, conn, filters)[0]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterClause)  #65 (line in Coconut source)


def filterClauseWithVals(prefix: Maybe[FilterTablePrefix], conn: SqlBackend, filters: _coconut.typing.Sequence[Filter[T.Any]]) -> Clause:  #73 (line in Coconut source)
    """
    filterClauseWithVals ::
        PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [Filter val] -> (Text, [PersistValue])
    """  #77 (line in Coconut source)
    _coconut_where_sql_0, _coconut_where_values_0 = _joined(" AND ", [_condition(conn, prefix, f) for f in filters])  #79 (line in Coconut source)


    return (" WHERE " + _coconut_where_sql_0 if _coconut_where_sql_0 else "", _coconut_where_values_0)  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterClauseWithVals)  #73 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _condition(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], f: Filter[T.Any]) -> Clause:  #82 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, FieldFilter, 'FieldFilter', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut.isinstance(f, FilterAnd) and _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(FilterAnd)(f)[0]  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #84 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #84 (line in Coconut source)
            return ("1=1", [])  #84 (line in Coconut source)
        if _coconut.isinstance(f, FilterAnd):  #85 (line in Coconut source)
            _coconut_case_fs_0 = _coconut.fields_of(FilterAnd)(f)[0]  #85 (line in Coconut source)
            return _joined(" AND ", [_condition(conn, prefix, f) for f in _coconut_case_fs_0])  #85 (line in Coconut source)
        if _coconut.isinstance(f, FilterOr) and _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(FilterOr)(f)[0]  #86 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #86 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #86 (line in Coconut source)
            return ("1=0", [])  #86 (line in Coconut source)
        if _coconut.isinstance(f, FilterOr):  #87 (line in Coconut source)
            _coconut_case_fs_1 = _coconut.fields_of(FilterOr)(f)[0]  #87 (line in Coconut source)
            return _joined(" OR ", [_condition(conn, prefix, f) for f in _coconut_case_fs_1])  #87 (line in Coconut source)
        if _coconut.isinstance(f, FieldFilter):  #88 (line in Coconut source)
            field = _coconut.fields_of(FieldFilter)(f)[0]  #88 (line in Coconut source)
            value = _coconut.fields_of(FieldFilter)(f)[1]  #88 (line in Coconut source)
            op = _coconut.fields_of(FieldFilter)(f)[2]  #88 (line in Coconut source)
            definition = entityDef(field.entity)  #89 (line in Coconut source)
            values = list(map(toPersistValue, value if (isinstance)(op, (In, NotIn)) else [value,]))  #90 (line in Coconut source)
            if field.name == "Id" and len(definition.entityPrimary) > 1:  #91 (line in Coconut source)
                names = [_column(conn, prefix, field, key.fieldDB) for key in definition.entityPrimary]  #92 (line in Coconut source)
                return _composite(names, op, [list(x.values) if (isinstance)(x, PersistList) else [x,] for x in values])  #93 (line in Coconut source)
            name = (  #94 (line in Coconut source)
                definition.entityPrimary[0].fieldDB if field.name == "Id" and definition.entityPrimary  #95 (line in Coconut source)
                else persistFieldDef(field).fieldDB)  #96 (line in Coconut source)
            return _simple(_column(conn, prefix, field, name), op, values)  #98 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], f: Filter[T.Any]) -> None:  #82 (line in Coconut source)
        if _coconut.isinstance(f, _coconut.unhandled_data_type(FilterAnd, 1)[0] or FilterAnd) or _coconut.isinstance(f, _coconut.unhandled_data_type(FilterOr, 1)[0] or FilterOr) or _coconut.isinstance(f, _coconut.unhandled_data_type(FieldFilter, 3)[0] or FieldFilter):  #82 (line in Coconut source)
            pass  #82 (line in Coconut source)
        else:  #82 (line in Coconut source)
            _coconut.match_must_be_total(f)  #82 (line in Coconut source)

else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('3 conn, prefix, f', {"conn": 'SqlBackend', "prefix": 'Maybe[FilterTablePrefix]', "f": 'Filter[T.Any]', "return": 'Clause'})  #83 (line in Coconut source)
    def _condition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 3:  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FilterAnd):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #84 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #84 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _condition:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                return ("1=1", [])  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #85 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, FilterAnd):  #85 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_10[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #85 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #85 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #85 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(" AND ", [_condition(conn, prefix, f) for f in fs])  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3:  #86 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FilterOr):  #86 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #86 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #86 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 0):  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #86 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _condition:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)

                return ("1=0", [])  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, FilterOr):  #87 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #87 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #87 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #87 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(" OR ", [_condition(conn, prefix, f) for f in fs])  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #88 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, FieldFilter):  #88 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FieldFilter, 'FieldFilter', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_17[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_17[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_17[2]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #88 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #88 (line in Coconut source)
                field = _coconut_match_set_name_field  #88 (line in Coconut source)
                value = _coconut_match_set_name_value  #88 (line in Coconut source)
                op = _coconut_match_set_name_op  #88 (line in Coconut source)

                definition = entityDef(field.entity)  #89 (line in Coconut source)
                values = list(map(toPersistValue, value if (isinstance)(op, (In, NotIn)) else [value,]))  #90 (line in Coconut source)
                if field.name == "Id" and len(definition.entityPrimary) > 1:  #91 (line in Coconut source)
                    names = [_column(conn, prefix, field, key.fieldDB) for key in definition.entityPrimary]  #92 (line in Coconut source)
                    return _coconut_tail_call_of(_composite)(names, op, [list(x.values) if (isinstance)(x, PersistList) else [x,] for x in values])  #93 (line in Coconut source)
                name = (  #94 (line in Coconut source)
                    definition.entityPrimary[0].fieldDB if field.name == "Id" and definition.entityPrimary  #95 (line in Coconut source)
                    else persistFieldDef(field).fieldDB)  #96 (line in Coconut source)
                return _coconut_tail_call_of(_simple)(_column(conn, prefix, field, name), op, values)  #98 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _condition:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




def _marks(values: _coconut.typing.Sequence[PersistValue]) -> str:  #101 (line in Coconut source)
    return "(" + ",".join(("?" for _ in values)) + ")"  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #101 (line in Coconut source)


def _simple(name: str, op: PersistFilter, values: T.List[PersistValue]) -> Clause:  #104 (line in Coconut source)
    """A condition about one column. NULL isn't equal to anything in SQL, but Nothing is."""  #105 (line in Coconut source)
    _coconut_where_present_0 = [x for x in values if x != PersistNull()]  #121 (line in Coconut source)


    _coconut_case_match_to_1 = (op, PersistNull() in values)  #106 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #107 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #107 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_case_match_to_1[0]  #107 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_18, Eq):  #107 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #107 (line in Coconut source)
                _coconut_case_match_check_1 = True  #107 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #107 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Eq(), True) = (f"{name} IS NULL", [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #107 (line in Coconut source)
        return (f"{name} IS NULL", [])  #107 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #108 (line in Coconut source)
        if not TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence)) else -1  #108 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #108 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #108 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_1[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Ne):  #108 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #108 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #108 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Ne(), True) = (f"{name} IS NOT NULL", [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #108 (line in Coconut source)
            return (f"{name} IS NOT NULL", [])  #108 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #109 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #109 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_1[0]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Ne):  #109 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #109 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #109 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Ne(), False) = (f"({name} IS NULL OR {name} <> ?)", values)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #109 (line in Coconut source)
            return (f"({name} IS NULL OR {name} <> ?)", values)  #109 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #110 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #110 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_1[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, In):  #110 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, In, 'In', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #110 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #110 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (In(), False) = (f"{name} IN {_marks(values)}", values) if values else ("1=2", [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #110 (line in Coconut source)
            return (f"{name} IN {_marks(values)}", values) if values else ("1=2", [])  #110 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #111 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #111 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_case_match_to_1[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, In):  #111 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, In, 'In', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #111 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #111 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (In(), True) = (f"({name} IS NULL OR {name} IN {_marks(present)})", present)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #111 (line in Coconut source)
            return (f"({name} IS NULL OR {name} IN {_marks(_coconut_where_present_0)})", _coconut_where_present_0)  #111 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #112 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, NotIn):  #112 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #112 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (NotIn(), False) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
            return ((f"({name} IS NULL OR {name} NOT IN {_marks(values)})", values) if values else ("1=1", []))  #113 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #115 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #115 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_1[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NotIn):  #115 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #115 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #115 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (NotIn(), True) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #115 (line in Coconut source)
            return ((f"({name} IS NOT NULL AND {name} NOT IN {_marks(_coconut_where_present_0)})", _coconut_where_present_0) if  #116 (line in Coconut source)
                _coconut_where_present_0 else (f"{name} IS NOT NULL", []))  #117 (line in Coconut source)
    return (f"{name}{showSqlFilter(op)}?", values)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #104 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _composite(names: T.List[str], op: PersistFilter, values: T.List[T.List[PersistValue]]) -> Clause:  #124 (line in Coconut source)
    """A condition about a key that's several columns, in the order of tuples."""  #125 (line in Coconut source)
    _coconut_case_match_to_2 = op  #126 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #127 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Eq):  #127 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #127 (line in Coconut source)
            _coconut_case_match_check_2 = True  #127 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(" AND ", [(f"{name}=?", [x,]) for name, x in zip(names, values[0])])  #127 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #128 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Ne):  #128 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_2, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #128 (line in Coconut source)
                _coconut_case_match_check_2 = True  #128 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #128 (line in Coconut source)
            return _coconut_tail_call_of(_joined)(" OR ", [(f"{name}<>?", [x,]) for name, x in zip(names, values[0])])  #128 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, In):  #129 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_2, In, 'In', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #129 (line in Coconut source)
                _coconut_case_match_check_2 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #129 (line in Coconut source)
            if values:  #129 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(" OR ", [_composite(names, Eq(), [x,]) for x in values])  #129 (line in Coconut source)
            return ("1=2", [])  #129 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #130 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, NotIn):  #130 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #130 (line in Coconut source)
                _coconut_case_match_check_2 = True  #130 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #130 (line in Coconut source)
            if values:  #130 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(" AND ", [_composite(names, Ne(), [x,]) for x in values])  #130 (line in Coconut source)
            return ("1=1", [])  #130 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        try: assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(Eq, 0)[0] or Eq, _coconut.unhandled_data_type(Ne, 0)[0] or Ne, _coconut.unhandled_data_type(In, 0)[0] or In, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn))  #131 (line in Coconut source)
        finally: pass  #131 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(" OR ", [  #131 (line in Coconut source)
        _joined(" AND ", [  #132 (line in Coconut source)
            *((f"{name}=?", [x,]) for name, x in zip(names[:i], values[0])),  #133 (line in Coconut source)
            (f"{names[i]}{showSqlFilter(op if i == len(names) - 1 else _strict(op))}?", [values[0][i],])])  #134 (line in Coconut source)
        for i in range(len(names))])  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_composite)  #124 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _strict(op: PersistFilter) -> PersistFilter:  #140 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Le, 'Le', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Le, _coconut.typing.cast(Le, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_0):  #142 (line in Coconut source)
            return Lt()  #142 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Ge, _coconut.typing.cast(Ge, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_1):  #143 (line in Coconut source)
            return Gt()  #143 (line in Coconut source)
        return op  #144 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": 'PersistFilter', "return": 'PersistFilter'})  #141 (line in Coconut source)
    def _strict(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Le):  #142 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Le, 'Le', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)

                return _coconut_tail_call_of(Lt)()  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Ge):  #143 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)

                return _coconut_tail_call_of(Gt)()  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #144 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_40  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                op = _coconut_match_set_name_op  #144 (line in Coconut source)

                return op  #144 (line in Coconut source)



        if _coconut_match_check_1 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strict:', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




if TYPE_CHECKING:  #147 (line in Coconut source)
    def showSqlFilter(op: PersistFilter) -> str:  #147 (line in Coconut source)
        """
    showSqlFilter :: PersistFilter -> Text
    """  #147 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Gt, 'Gt', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Lt, 'Lt', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Le, 'Le', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, In, 'In', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, BackendSpecificFilter, 'BackendSpecificFilter', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Eq, _coconut.typing.cast(Eq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_2):  #152 (line in Coconut source)
            return "="  #152 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Ne, _coconut.typing.cast(Ne, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_3):  #153 (line in Coconut source)
            return "<>"  #153 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Gt, _coconut.typing.cast(Gt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_4):  #154 (line in Coconut source)
            return ">"  #154 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Lt, _coconut.typing.cast(Lt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_5):  #155 (line in Coconut source)
            return "<"  #155 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Ge, _coconut.typing.cast(Ge, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_6):  #156 (line in Coconut source)
            return ">="  #156 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Le, _coconut.typing.cast(Le, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #157 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_7):  #157 (line in Coconut source)
            return "<="  #157 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(In, _coconut.typing.cast(In, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_8):  #158 (line in Coconut source)
            return " IN "  #158 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(NotIn, _coconut.typing.cast(NotIn, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #159 (line in Coconut source)
            return " NOT IN "  #159 (line in Coconut source)
        if _coconut.isinstance(op, BackendSpecificFilter):  #160 (line in Coconut source)
            _coconut_case_op_0 = _coconut.fields_of(BackendSpecificFilter)(op)[0]  #160 (line in Coconut source)
            return f" {_coconut_case_op_0} "  #160 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(op: PersistFilter) -> None:  #147 (line in Coconut source)
        if _coconut.isinstance(op, _coconut.unhandled_data_type(Eq, 0)[0] or Eq) or _coconut.isinstance(op, _coconut.unhandled_data_type(Ne, 0)[0] or Ne) or _coconut.isinstance(op, _coconut.unhandled_data_type(Gt, 0)[0] or Gt) or _coconut.isinstance(op, _coconut.unhandled_data_type(Lt, 0)[0] or Lt) or _coconut.isinstance(op, _coconut.unhandled_data_type(Ge, 0)[0] or Ge) or _coconut.isinstance(op, _coconut.unhandled_data_type(Le, 0)[0] or Le) or _coconut.isinstance(op, _coconut.unhandled_data_type(In, 0)[0] or In) or _coconut.isinstance(op, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn) or _coconut.isinstance(op, _coconut.unhandled_data_type(BackendSpecificFilter, 1)[0] or BackendSpecificFilter):  #147 (line in Coconut source)
            pass  #147 (line in Coconut source)
        else:  #147 (line in Coconut source)
            _coconut.match_must_be_total(op)  #147 (line in Coconut source)

else:  #147 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'PersistFilter', "return": 'str'})  #147 (line in Coconut source)
    def showSqlFilter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    showSqlFilter :: PersistFilter -> Text
    """  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Eq):  #152 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)

                return "="  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Ne):  #153 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)

                return "<>"  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Gt):  #154 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Gt, 'Gt', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)

                return ">"  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Lt):  #155 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Lt, 'Lt', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)

                return "<"  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Ge):  #156 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)

                return ">="  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Le):  #157 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Le, 'Le', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)

                return "<="  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, In):  #158 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, In, 'In', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)

                return " IN "  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, NotIn):  #159 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                return " NOT IN "  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, BackendSpecificFilter):  #160 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, BackendSpecificFilter, 'BackendSpecificFilter', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_58[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                op = _coconut_match_set_name_op  #160 (line in Coconut source)

                return f" {op} "  #160 (line in Coconut source)



        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlFilter:', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




def orderClause(prefix: Maybe[FilterTablePrefix], conn: SqlBackend, orders: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> str:  #163 (line in Coconut source)
    """
    orderClause :: PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [SelectOpt val] -> Text
    """  #166 (line in Coconut source)
    return " ORDER BY " + ",".join((clause for order in orders for clause in _order(conn, prefix, order))) if orders else ""  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderClause)  #163 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _order(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], order: SelectOpt[T.Any]) -> T.List[str]:  #170 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, Asc, 'Asc', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Desc, 'Desc', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, LimitTo, 'LimitTo', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, OffsetBy, 'OffsetBy', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut.isinstance(order, Asc):  #172 (line in Coconut source)
            _coconut_case_field_0 = _coconut.fields_of(Asc)(order)[0]  #172 (line in Coconut source)
            return _names(conn, prefix, _coconut_case_field_0)  #172 (line in Coconut source)
        if _coconut.isinstance(order, Desc):  #173 (line in Coconut source)
            _coconut_case_field_1 = _coconut.fields_of(Desc)(order)[0]  #173 (line in Coconut source)
            return [name + " DESC" for name in _names(conn, prefix, _coconut_case_field_1)]  #173 (line in Coconut source)
        if _coconut.isinstance(order, LimitTo):  #174 (line in Coconut source)
            return _not_order()  #174 (line in Coconut source)
        if _coconut.isinstance(order, OffsetBy):  #175 (line in Coconut source)
            return _not_order()  #175 (line in Coconut source)


        raise _coconut.NotImplementedError  #170 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], order: SelectOpt[T.Any]) -> None:  #170 (line in Coconut source)
        if _coconut.isinstance(order, _coconut.unhandled_data_type(Asc, 1)[0] or Asc) or _coconut.isinstance(order, _coconut.unhandled_data_type(Desc, 1)[0] or Desc) or _coconut.isinstance(order, _coconut.unhandled_data_type(LimitTo, 1)[0] or LimitTo) or _coconut.isinstance(order, _coconut.unhandled_data_type(OffsetBy, 1)[0] or OffsetBy):  #170 (line in Coconut source)
            pass  #170 (line in Coconut source)
        else:  #170 (line in Coconut source)
            _coconut.match_must_be_total(order)  #170 (line in Coconut source)

else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('3 conn, prefix, order', {"conn": 'SqlBackend', "prefix": 'Maybe[FilterTablePrefix]', "order": 'SelectOpt[T.Any]', "return": 'T.List[str]'})  #171 (line in Coconut source)
    def _order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Asc):  #172 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Asc, 'Asc', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_60[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #172 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #172 (line in Coconut source)
                field = _coconut_match_set_name_field  #172 (line in Coconut source)

                return _coconut_tail_call_of(_names)(conn, prefix, field)  #172 (line in Coconut source)

        if not _coconut_match_check_3:  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #173 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Desc):  #173 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Desc, 'Desc', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_62[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #173 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #173 (line in Coconut source)
                field = _coconut_match_set_name_field  #173 (line in Coconut source)

                return [name + " DESC" for name in _names(conn, prefix, field)]  #173 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            if _coconut_match_args_len == 3:  #174 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, LimitTo):  #174 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, LimitTo, 'LimitTo', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)

                return _coconut_tail_call_of(_not_order)()  #174 (line in Coconut source)

        if not _coconut_match_check_3:  #175 (line in Coconut source)
            if _coconut_match_args_len == 3:  #175 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, OffsetBy):  #175 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, OffsetBy, 'OffsetBy', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_3 = True  #175 (line in Coconut source)
            if _coconut_match_check_3:  #175 (line in Coconut source)

                return _coconut_tail_call_of(_not_order)()  #175 (line in Coconut source)



        if _coconut_match_check_3 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _order:', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




def _not_order() -> T.NoReturn:  #178 (line in Coconut source)
    raise ValueError("orderClause: expected Asc or Desc, not limit or offset")  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_order)  #178 (line in Coconut source)


def _names(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], field: EntityField[T.Any, T.Any]) -> T.List[str]:  #182 (line in Coconut source)
    primary = entityDef(field.entity).entityPrimary  #183 (line in Coconut source)
    fields = primary if field.name == "Id" and primary else (persistFieldDef(field),)  #184 (line in Coconut source)
    return [_column(conn, prefix, field, found.fieldDB) for found in fields]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #182 (line in Coconut source)


def updateClause(conn: SqlBackend, updates: _coconut.typing.Sequence[Update[T.Any]]) -> Clause:  #188 (line in Coconut source)
    """
    mkUpdateText :: PersistEntity record => SqlBackend -> Update record -> Text
    -- the changes of UPDATE's SET
    """  #192 (line in Coconut source)
    return (",".join((_change(conn, update) for update in updates)), [toPersistValue(update.updateValue) for update in updates])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateClause)  #188 (line in Coconut source)


def _change(conn: SqlBackend, update: Update[T.Any]) -> str:  #196 (line in Coconut source)
    _coconut_where_name_0 = conn.connEscape(persistFieldDef(update.updateField).fieldDB)  #204 (line in Coconut source)


    _coconut_case_match_to_3 = update.updateUpdate  #197 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Assign):  #198 (line in Coconut source)
        _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_3, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_67 is not None:  #198 (line in Coconut source)
            _coconut_case_match_check_3 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #198 (line in Coconut source)
        return f"{_coconut_where_name_0}=?"  #198 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Add):  #199 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_3, Add, 'Add', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_68 is not None:  #199 (line in Coconut source)
                _coconut_case_match_check_3 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #199 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_name_0}+?"  #199 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #200 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Subtract):  #200 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_3, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #200 (line in Coconut source)
                _coconut_case_match_check_3 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #200 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_name_0}-?"  #200 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #201 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Multiply):  #201 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_3, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #201 (line in Coconut source)
                _coconut_case_match_check_3 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #201 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_name_0}*?"  #201 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Divide):  #202 (line in Coconut source)
            _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_3, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
            if _coconut_match_temp_71 is not None:  #202 (line in Coconut source)
                _coconut_case_match_check_3 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #202 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_name_0}/?"  #202 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #197 (line in Coconut source)

    raise _coconut_MatchError('match update.updateUpdate:', _coconut_case_match_to_3)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #196 (line in Coconut source)


def decorateSQLWithLimitOffset(nolimit: str, limit: int, offset: int, sql: str) -> str:  #207 (line in Coconut source)
    """
    decorateSQLWithLimitOffset :: Text -> (Int, Int) -> Text -> Text
    -- no limit or offset, if they're 0
    """  #211 (line in Coconut source)
    return sql + (f" LIMIT {limit}" if limit else f" {nolimit}" if offset else "") + (f" OFFSET {offset}" if offset else "")  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorateSQLWithLimitOffset)  #207 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "FilterTablePrefix",  #216 (line in Coconut source)
    "filterClause",  #217 (line in Coconut source)
    "filterClauseWithVals",  #218 (line in Coconut source)
    "showSqlFilter",  #219 (line in Coconut source)
    "orderClause",  #220 (line in Coconut source)
    "updateClause",  #221 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #222 (line in Coconut source)
    "Clause",  #223 (line in Coconut source)
    "PrefixTableName",  #224 (line in Coconut source)
    "PrefixExcluded"]  #225 (line in Coconut source)
