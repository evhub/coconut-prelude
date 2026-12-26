#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa676f991

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #9 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #9 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #15 (line in Coconut source)
from prelude.Database.Persist.Types import Add  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  #16 (line in Coconut source)
from prelude.Database.Persist.Types import BackendSpecificFilter  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  #16 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #16 (line in Coconut source)
from prelude.Database.Persist.Types import FieldFilter  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Filter  #16 (line in Coconut source)
from prelude.Database.Persist.Types import FilterAnd  #16 (line in Coconut source)
from prelude.Database.Persist.Types import FilterOr  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Ge  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Gt  #16 (line in Coconut source)
from prelude.Database.Persist.Types import In  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Le  #16 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Lt  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  #16 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  #16 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  #16 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  #16 (line in Coconut source)
from prelude.Database.Persist.Types import SelectOpt  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  #16 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #16 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #16 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  #16 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    Clause = _coconut.TypeAliasType("Clause", '(_coconut.typing.Tuple[str, T.List[PersistValue]])')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Clause = _coconut_type_alias('Clause', '(_coconut.typing.Tuple[str, T.List[PersistValue]])', _coconut.globals())  #47 (line in Coconut source)



class _coconut_union_FilterTablePrefix(_coconut.union_base):  #50 (line in Coconut source)
    """
    data FilterTablePrefix = PrefixTableName | PrefixExcluded
    -- what goes before the names of columns: their table's name, or EXCLUDED
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrefixTableName], _coconut.typing.Type[PrefixExcluded]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FilterTablePrefix]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('PrefixTableName', 'PrefixExcluded')  #50 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FilterTablePrefix = _coconut.class_named(_coconut_py_str('FilterTablePrefix'))(_coconut_union_FilterTablePrefix)  #50 (line in Coconut source)
class PrefixTableName(_coconut_union_FilterTablePrefix, _coconut.collections.namedtuple("PrefixTableName", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class PrefixExcluded(_coconut_union_FilterTablePrefix, _coconut.collections.namedtuple("PrefixExcluded", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    FilterTablePrefix = PrefixTableName | PrefixExcluded  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_FilterTablePrefix.__union_variants__ = (PrefixTableName, PrefixExcluded)  #50 (line in Coconut source)
    _coconut_union_FilterTablePrefix.__union__ = _coconut_union_FilterTablePrefix  #50 (line in Coconut source)
    FilterTablePrefix = _coconut_union_FilterTablePrefix  #50 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def _column(  #59 (line in Coconut source)
    conn: SqlBackend,  #60 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #61 (line in Coconut source)
    field: EntityField[T.Any, T.Any],  #62 (line in Coconut source)
    name: str  #63 (line in Coconut source)
    ) -> str:  #64 (line in Coconut source)
    _coconut_case_match_to_0 = prefix  #65 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #66 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #66 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, PrefixTableName):  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is PrefixTableName and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, PrefixTableName, 'PrefixTableName', 0)  #66 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #66 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
        return f"{conn.connEscape(entityDef(field.entity).entityDB)}.{conn.connEscape(name)}"  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #69 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #69 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PrefixExcluded):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PrefixExcluded and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, PrefixExcluded, 'PrefixExcluded', 0)  #69 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #69 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return f"EXCLUDED.{conn.connEscape(name)}"  #69 (line in Coconut source)
    return _coconut_tail_call_of(conn.connEscape)(name)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #59 (line in Coconut source)


def _joined(sep: str, clauses: T.List[Clause]) -> Clause:  #73 (line in Coconut source)
    return (  #74 (line in Coconut source)
        sep.join((f"({sql})" for sql, _ in clauses)),  #75 (line in Coconut source)
        [x for _, values in clauses for x in values])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #73 (line in Coconut source)


def filterClause(  #80 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #81 (line in Coconut source)
    conn: SqlBackend,  #82 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[T.Any]]  #83 (line in Coconut source)
    ) -> str:  #84 (line in Coconut source)
    """
    filterClause :: PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [Filter val] -> Text
    -- " WHERE " and conditions, or nothing if there aren't any
    """  #88 (line in Coconut source)
    return filterClauseWithVals(prefix, conn, filters)[0]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterClause)  #80 (line in Coconut source)


def filterClauseWithVals(  #92 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #93 (line in Coconut source)
    conn: SqlBackend,  #94 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[T.Any]]  #95 (line in Coconut source)
    ) -> Clause:  #96 (line in Coconut source)
    """
    filterClauseWithVals ::
        PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [Filter val] -> (Text, [PersistValue])
    """  #100 (line in Coconut source)
    _coconut_where_sql_0, _coconut_where_values_0 = _joined(" AND ", [_condition(conn, prefix, f) for f in filters])  #102 (line in Coconut source)


    return (" WHERE " + _coconut_where_sql_0 if _coconut_where_sql_0 else "", _coconut_where_values_0)  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterClauseWithVals)  #92 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _condition(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], f: Filter[T.Any]) -> Clause:  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(f, _coconut.unhandled_data_type(FilterAnd, 1)[0] or FilterAnd) or _coconut.isinstance(f, _coconut.unhandled_data_type(FilterOr, 1)[0] or FilterOr) or _coconut.isinstance(f, _coconut.unhandled_data_type(FieldFilter, 3)[0] or FieldFilter):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(f)  #105 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, FieldFilter, 'FieldFilter', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut.isinstance(f, FilterAnd) and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(FilterAnd)(f))[0]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #107 (line in Coconut source)
            return ("1=1", [])  #107 (line in Coconut source)
        if _coconut.isinstance(f, FilterAnd):  #109 (line in Coconut source)
            _coconut_case_fs_0 = _coconut.data_fields_tuple(_coconut.fields_of(FilterAnd)(  #108 (line in Coconut source)
                f))[0]  #109 (line in Coconut source)
            return _joined(  #108 (line in Coconut source)
                " AND ", [_condition(conn, prefix, f) for f in _coconut_case_fs_0])  #109 (line in Coconut source)
        if _coconut.isinstance(f, FilterOr) and _coconut.bool():  #111 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(FilterOr)(f))[0]  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #111 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #111 (line in Coconut source)
            return ("1=0", [])  #111 (line in Coconut source)
        if _coconut.isinstance(f, FilterOr):  #113 (line in Coconut source)
            _coconut_case_fs_1 = _coconut_sentinel  #112 (line in Coconut source)
            return _joined(  #112 (line in Coconut source)
                " OR ", [_condition(conn, prefix, f) for f in _coconut_case_fs_1])  #113 (line in Coconut source)
        if _coconut.isinstance(f, FieldFilter):  #115 (line in Coconut source)
            field = _coconut_sentinel  #115 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(FieldFilter)(f))[1]  #115 (line in Coconut source)
            op = _coconut.data_fields_tuple(_coconut.fields_of(FieldFilter)(f))[2]  #115 (line in Coconut source)
            definition = entityDef(field.entity)  #116 (line in Coconut source)
            values = list(  #117 (line in Coconut source)
                map(toPersistValue, value if (isinstance)(op, (In, NotIn)) else [value,]))  #118 (line in Coconut source)
            if field.name == "Id" and len(definition.entityPrimary) > 1:  #120 (line in Coconut source)
                names = [  #121 (line in Coconut source)
                    _column(conn, prefix, field, key.fieldDB)  #122 (line in Coconut source)
                    for key in definition.entityPrimary]  #123 (line in Coconut source)
                return _composite(  #125 (line in Coconut source)
                    names,  #126 (line in Coconut source)
                    op,  #127 (line in Coconut source)
                    [list(x.values) if (isinstance)(x, PersistList) else [x,] for x in values])  #128 (line in Coconut source)
            name = (  #130 (line in Coconut source)
                definition.entityPrimary[0].fieldDB  #131 (line in Coconut source)
                if field.name == "Id" and definition.entityPrimary  #132 (line in Coconut source)
                else persistFieldDef(field).fieldDB)  #133 (line in Coconut source)
            return _simple(_column(conn, prefix, field, name), op, values)  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('3 conn, prefix, f', {"conn": 'SqlBackend', "prefix": 'Maybe[FilterTablePrefix]', "f": 'Filter[T.Any]', "return": 'Clause'})  #105 (line in Coconut source)
    def _condition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 3:  #107 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FilterAnd):  #107 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #107 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #107 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #107 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, FilterAnd([]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                return ("1=1", [])  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #108 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, FilterAnd):  #108 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, FilterAnd, 'FilterAnd', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_10[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #108 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #108 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #108 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(  #108 (line in Coconut source)
                    " AND ", [_condition(conn, prefix, f) for f in fs])  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3:  #111 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FilterOr):  #111 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #111 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #111 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 0):  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #111 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, FilterOr([]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)

                return ("1=0", [])  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, FilterOr):  #112 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, FilterOr, 'FilterOr', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #112 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #112 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #112 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(  #112 (line in Coconut source)
                    " OR ", [_condition(conn, prefix, f) for f in fs])  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, FieldFilter):  #115 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FieldFilter, 'FieldFilter', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_17[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_17[1]  #115 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_17[2]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #115 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #115 (line in Coconut source)
                field = _coconut_match_set_name_field  #115 (line in Coconut source)
                value = _coconut_match_set_name_value  #115 (line in Coconut source)
                op = _coconut_match_set_name_op  #115 (line in Coconut source)

                definition = entityDef(field.entity)  #116 (line in Coconut source)
                values = list(  #117 (line in Coconut source)
                    map(toPersistValue, value if (isinstance)(op, (In, NotIn)) else [value,]))  #118 (line in Coconut source)
                if field.name == "Id" and len(definition.entityPrimary) > 1:  #120 (line in Coconut source)
                    names = [  #121 (line in Coconut source)
                        _column(conn, prefix, field, key.fieldDB)  #122 (line in Coconut source)
                        for key in definition.entityPrimary]  #123 (line in Coconut source)
                    return _coconut_tail_call_of(_composite)(  #125 (line in Coconut source)
                        names,  #126 (line in Coconut source)
                        op,  #127 (line in Coconut source)
                        [list(x.values) if (isinstance)(x, PersistList) else [x,] for x in values])  #128 (line in Coconut source)
                name = (  #130 (line in Coconut source)
                    definition.entityPrimary[0].fieldDB  #131 (line in Coconut source)
                    if field.name == "Id" and definition.entityPrimary  #132 (line in Coconut source)
                    else persistFieldDef(field).fieldDB)  #133 (line in Coconut source)
                return _coconut_tail_call_of(_simple)(_column(conn, prefix, field, name), op, values)  #135 (line in Coconut source)



        if _coconut_match_check_0 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _condition', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




def _marks(values: _coconut.typing.Sequence[PersistValue]) -> str:  #138 (line in Coconut source)
    return "(" + ",".join(("?" for _ in values)) + ")"  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #138 (line in Coconut source)


def _simple(name: str, op: PersistFilter, values: T.List[PersistValue]) -> Clause:  #141 (line in Coconut source)
    """A condition about one column. NULL isn't equal to anything in SQL, but Nothing is."""  #142 (line in Coconut source)
    _coconut_where_present_0 = [x for x in values if x != PersistNull()]  #166 (line in Coconut source)


    _coconut_case_match_to_1 = (op, PersistNull() in values)  #143 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #144 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #144 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_case_match_to_1[0]  #144 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_18, Eq):  #144 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #144 (line in Coconut source)
                _coconut_case_match_check_1 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #144 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Eq(), True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
        return (f"{name} IS NULL", [])  #144 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
        if not TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence)) else -1  #145 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #145 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_1[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Ne):  #145 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #145 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #145 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Ne(), True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
            return (f"{name} IS NOT NULL", [])  #145 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #146 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #146 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_1[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Ne):  #146 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #146 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Ne(), False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #146 (line in Coconut source)
            return (f"({name} IS NULL OR {name} <> ?)", values)  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #147 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_1[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, In):  #147 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, In, 'In', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #147 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (In(), False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return ((f"{name} IN {_marks(values)}", values) if values else ("1=2", []))  #148 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #150 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #150 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #150 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_case_match_to_1[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, In):  #150 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, In, 'In', 0)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #150 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (In(), True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #150 (line in Coconut source)
            return ((f"({name} IS NULL OR {name} IN {_marks(_coconut_where_present_0)})", _coconut_where_present_0) if  #151 (line in Coconut source)
                _coconut_where_present_0 else (f"{name} IS NULL", []))  #152 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is False):  #154 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, NotIn):  #154 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #154 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (NotIn(), False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
            return ((f"({name} IS NULL OR {name} NOT IN {_marks(values)})", values)  #155 (line in Coconut source)
                if values  #156 (line in Coconut source)
                else ("1=1", []))  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] is True):  #159 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_1[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NotIn):  #159 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #159 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #159 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (NotIn(), True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            return ((f"({name} IS NOT NULL AND {name} NOT IN {_marks(_coconut_where_present_0)})", _coconut_where_present_0) if  #160 (line in Coconut source)
                _coconut_where_present_0 else (f"{name} IS NOT NULL", []))  #162 (line in Coconut source)
    return (f"{name}{showSqlFilter(op)}?", values)  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #141 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _composite(  #169 (line in Coconut source)
    names: T.List[str],  #170 (line in Coconut source)
    op: PersistFilter,  #171 (line in Coconut source)
    values: T.List[T.List[PersistValue]]  #172 (line in Coconut source)
    ) -> Clause:  #173 (line in Coconut source)
    """A condition about a key that's several columns, in the order of tuples."""  #174 (line in Coconut source)
    _coconut_case_match_to_2 = op  #175 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #176 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Eq):  #176 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #176 (line in Coconut source)
            _coconut_case_match_check_2 = True  #176 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #176 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(  #176 (line in Coconut source)
            " AND ", [(f"{name}=?", [x,]) for name, x in zip(names, values[0])])  #177 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Ne):  #179 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_2, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #179 (line in Coconut source)
                _coconut_case_match_check_2 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #179 (line in Coconut source)
            return _coconut_tail_call_of(_joined)(  #179 (line in Coconut source)
                " OR ", [(f"{name}<>?", [x,]) for name, x in zip(names, values[0])])  #180 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #182 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, In):  #182 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_2, In, 'In', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #182 (line in Coconut source)
                _coconut_case_match_check_2 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #182 (line in Coconut source)
            if values:  #184 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(" OR ", [_composite(names, Eq(), [x,]) for x in values])  #183 (line in Coconut source)
            return ("1=2", [])  #185 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #187 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, NotIn):  #187 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #187 (line in Coconut source)
                _coconut_case_match_check_2 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
            if values:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(" AND ", [_composite(names, Ne(), [x,]) for x in values])  #188 (line in Coconut source)
            return ("1=1", [])  #190 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        try: assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(Eq, 0)[0] or Eq, _coconut.unhandled_data_type(Ne, 0)[0] or Ne, _coconut.unhandled_data_type(In, 0)[0] or In, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn))  #192 (line in Coconut source)
        finally: pass  #192 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(" OR ", [  #192 (line in Coconut source)
        _joined(" AND ", [  #193 (line in Coconut source)
            *((f"{name}=?", [x,]) for name, x in zip(names[:i], values[0])), (  #194 (line in Coconut source)
                f"{names[i]}{showSqlFilter(op if i == len(names) - 1 else _strict(op))}?",  #196 (line in Coconut source)
                [values[0][i],])])  #197 (line in Coconut source)
        for i in range(len(names))])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_composite)  #169 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _strict(op: PersistFilter) -> PersistFilter:  #204 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Le, 'Le', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Le, _coconut.typing.cast(Le, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_0):  #206 (line in Coconut source)
            return Lt()  #206 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Ge, _coconut.typing.cast(Ge, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #207 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_1):  #207 (line in Coconut source)
            return Gt()  #207 (line in Coconut source)
        return op  #208 (line in Coconut source)


else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": 'PersistFilter', "return": 'PersistFilter'})  #204 (line in Coconut source)
    def _strict(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        if not _coconut_match_check_1:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Le):  #206 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Le, 'Le', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)

                return _coconut_tail_call_of(Lt)()  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Ge):  #207 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)

                return _coconut_tail_call_of(Gt)()  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #208 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_40  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                op = _coconut_match_set_name_op  #208 (line in Coconut source)

                return op  #208 (line in Coconut source)



        if _coconut_match_check_1 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strict', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




if TYPE_CHECKING:  #211 (line in Coconut source)
    def showSqlFilter(op: PersistFilter) -> str:  #211 (line in Coconut source)
        """
    showSqlFilter :: PersistFilter -> Text
    """  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Eq, 0)[0] or Eq) or _coconut.isinstance(op, _coconut.unhandled_data_type(Ne, 0)[0] or Ne) or _coconut.isinstance(op, _coconut.unhandled_data_type(Gt, 0)[0] or Gt) or _coconut.isinstance(op, _coconut.unhandled_data_type(Lt, 0)[0] or Lt) or _coconut.isinstance(op, _coconut.unhandled_data_type(Ge, 0)[0] or Ge) or _coconut.isinstance(op, _coconut.unhandled_data_type(Le, 0)[0] or Le) or _coconut.isinstance(op, _coconut.unhandled_data_type(In, 0)[0] or In) or _coconut.isinstance(op, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn) or _coconut.isinstance(op, _coconut.unhandled_data_type(BackendSpecificFilter, 1)[0] or BackendSpecificFilter):  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(op)  #211 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Gt, 'Gt', 0)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Lt, 'Lt', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Le, 'Le', 0)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, In, 'In', 0)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, BackendSpecificFilter, 'BackendSpecificFilter', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Eq, _coconut.typing.cast(Eq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #216 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_2):  #216 (line in Coconut source)
            return "="  #216 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Ne, _coconut.typing.cast(Ne, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_3):  #217 (line in Coconut source)
            return "<>"  #217 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Gt, _coconut.typing.cast(Gt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #218 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_4):  #218 (line in Coconut source)
            return ">"  #218 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Lt, _coconut.typing.cast(Lt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #219 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_5):  #219 (line in Coconut source)
            return "<"  #219 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Ge, _coconut.typing.cast(Ge, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #220 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_6):  #220 (line in Coconut source)
            return ">="  #220 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Le, _coconut.typing.cast(Le, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #221 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_7):  #221 (line in Coconut source)
            return "<="  #221 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(In, _coconut.typing.cast(In, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #222 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_8):  #222 (line in Coconut source)
            return " IN "  #222 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(NotIn, _coconut.typing.cast(NotIn, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #223 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #223 (line in Coconut source)
            return " NOT IN "  #223 (line in Coconut source)
        if _coconut.isinstance(op, BackendSpecificFilter):  #224 (line in Coconut source)
            _coconut_case_op_0 = _coconut.data_fields_tuple(_coconut.fields_of(BackendSpecificFilter)(op))[0]  #224 (line in Coconut source)
            return f" {_coconut_case_op_0} "  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'PersistFilter', "return": 'str'})  #211 (line in Coconut source)
    def showSqlFilter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    showSqlFilter :: PersistFilter -> Text
    """  #211 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_2:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Eq):  #216 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)

                return "="  #216 (line in Coconut source)

        if not _coconut_match_check_2:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Ne):  #217 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_2 = True  #217 (line in Coconut source)
            if _coconut_match_check_2:  #217 (line in Coconut source)

                return "<>"  #217 (line in Coconut source)

        if not _coconut_match_check_2:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Gt):  #218 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Gt, 'Gt', 0)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_2 = True  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)

                return ">"  #218 (line in Coconut source)

        if not _coconut_match_check_2:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Lt):  #219 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Lt, 'Lt', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_2 = True  #219 (line in Coconut source)
            if _coconut_match_check_2:  #219 (line in Coconut source)

                return "<"  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Ge):  #220 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Ge, 'Ge', 0)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_2 = True  #220 (line in Coconut source)
            if _coconut_match_check_2:  #220 (line in Coconut source)

                return ">="  #220 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Le):  #221 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Le, 'Le', 0)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)

                return "<="  #221 (line in Coconut source)

        if not _coconut_match_check_2:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, In):  #222 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, In, 'In', 0)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_match_check_2:  #222 (line in Coconut source)

                return " IN "  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, NotIn):  #223 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)

                return " NOT IN "  #223 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, BackendSpecificFilter):  #224 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, BackendSpecificFilter, 'BackendSpecificFilter', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_58[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                op = _coconut_match_set_name_op  #224 (line in Coconut source)

                return f" {op} "  #224 (line in Coconut source)



        if _coconut_match_check_2 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlFilter', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




def orderClause(  #227 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #228 (line in Coconut source)
    conn: SqlBackend,  #229 (line in Coconut source)
    orders: _coconut.typing.Sequence[SelectOpt[T.Any]]  #230 (line in Coconut source)
    ) -> str:  #231 (line in Coconut source)
    """
    orderClause :: PersistEntity val => Maybe FilterTablePrefix -> SqlBackend -> [SelectOpt val] -> Text
    """  #234 (line in Coconut source)
    return (  #235 (line in Coconut source)
        " ORDER BY "  #236 (line in Coconut source)
        + ",".join((clause for order in orders for clause in _order(conn, prefix, order)))  #237 (line in Coconut source)
        if orders  #238 (line in Coconut source)
        else "")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderClause)  #227 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _order(conn: SqlBackend, prefix: Maybe[FilterTablePrefix], order: SelectOpt[T.Any]) -> T.List[str]:  #243 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #243 (line in Coconut source)
            if _coconut.isinstance(order, _coconut.unhandled_data_type(Asc, 1)[0] or Asc) or _coconut.isinstance(order, _coconut.unhandled_data_type(Desc, 1)[0] or Desc) or _coconut.isinstance(order, _coconut.unhandled_data_type(LimitTo, 1)[0] or LimitTo) or _coconut.isinstance(order, _coconut.unhandled_data_type(OffsetBy, 1)[0] or OffsetBy):  #243 (line in Coconut source)
                pass  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                _coconut.match_must_be_total(order)  #243 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Asc, 'Asc', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Desc, 'Desc', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, LimitTo, 'LimitTo', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, OffsetBy, 'OffsetBy', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        if _coconut.isinstance(order, Asc):  #249 (line in Coconut source)
            _coconut_case_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Asc)(order))[0]  #249 (line in Coconut source)
            return _names(conn, prefix, _coconut_case_field_0)  #249 (line in Coconut source)
        if _coconut.isinstance(order, Desc):  #250 (line in Coconut source)
            _coconut_case_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Desc)(order))[0]  #250 (line in Coconut source)
            return [name + " DESC" for name in _names(conn, prefix, _coconut_case_field_1)]  #251 (line in Coconut source)
        if _coconut.isinstance(order, LimitTo):  #253 (line in Coconut source)
            return _not_order()  #253 (line in Coconut source)
        if _coconut.isinstance(order, OffsetBy):  #254 (line in Coconut source)
            return _not_order()  #254 (line in Coconut source)


        raise _coconut.NotImplementedError  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('3 conn, prefix, order', {"conn": 'SqlBackend', "prefix": 'Maybe[FilterTablePrefix]', "order": 'SelectOpt[T.Any]', "return": 'T.List[str]'})  #243 (line in Coconut source)
    def _order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        if not _coconut_match_check_3:  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #249 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #249 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Asc):  #249 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Asc, 'Asc', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_60[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_3 = True  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #249 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #249 (line in Coconut source)
                field = _coconut_match_set_name_field  #249 (line in Coconut source)

                return _coconut_tail_call_of(_names)(conn, prefix, field)  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conn" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[1]  #250 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Desc):  #250 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Desc, 'Desc', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_62[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #250 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #250 (line in Coconut source)
                field = _coconut_match_set_name_field  #250 (line in Coconut source)

                return [name + " DESC" for name in _names(conn, prefix, field)]  #251 (line in Coconut source)

        if not _coconut_match_check_3:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3:  #253 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, LimitTo):  #253 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, LimitTo, 'LimitTo', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)

                return _coconut_tail_call_of(_not_order)()  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            if _coconut_match_args_len == 3:  #254 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, OffsetBy):  #254 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, OffsetBy, 'OffsetBy', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)

                return _coconut_tail_call_of(_not_order)()  #254 (line in Coconut source)



        if _coconut_match_check_3 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _order', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




def _not_order() -> T.NoReturn:  #257 (line in Coconut source)
    raise ValueError("orderClause: expected Asc or Desc, not limit or offset")  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_order)  #257 (line in Coconut source)


def _names(  #261 (line in Coconut source)
    conn: SqlBackend,  #262 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #263 (line in Coconut source)
    field: EntityField[T.Any, T.Any]  #264 (line in Coconut source)
    ) -> T.List[str]:  #265 (line in Coconut source)
    primary = entityDef(field.entity).entityPrimary  #266 (line in Coconut source)
    fields = primary if field.name == "Id" and primary else (persistFieldDef(field),)  #267 (line in Coconut source)
    return [_column(conn, prefix, field, found.fieldDB) for found in fields]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #261 (line in Coconut source)


def updateClause(  #271 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #272 (line in Coconut source)
    conn: SqlBackend,  #273 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[T.Any]]  #274 (line in Coconut source)
    ) -> Clause:  #275 (line in Coconut source)
    """
    mkUpdateText :: PersistEntity record => SqlBackend -> Update record -> Text
    -- the changes of UPDATE's SET, in which prefix goes before the old values
    """  #279 (line in Coconut source)
    return (  #280 (line in Coconut source)
        ",".join((_change(prefix, conn, update) for update in updates)),  #281 (line in Coconut source)
        [toPersistValue(update.updateValue) for update in updates])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateClause)  #271 (line in Coconut source)


def _change(  #286 (line in Coconut source)
    prefix: Maybe[FilterTablePrefix],  #287 (line in Coconut source)
    conn: SqlBackend,  #288 (line in Coconut source)
    update: Update[T.Any]  #289 (line in Coconut source)
    ) -> str:  #290 (line in Coconut source)
    _coconut_where_column_0 = persistFieldDef(update.updateField).fieldDB  #298 (line in Coconut source)
    _coconut_where_name_0 = conn.connEscape(_coconut_where_column_0)  #299 (line in Coconut source)
    _coconut_where_old_0 = _column(conn, prefix, update.updateField, _coconut_where_column_0)  #300 (line in Coconut source)


    _coconut_case_match_to_3 = update.updateUpdate  #291 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #292 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #292 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Assign):  #292 (line in Coconut source)
        _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_3, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        if _coconut_match_temp_67 is not None:  #292 (line in Coconut source)
            _coconut_case_match_check_3 = True  #292 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #292 (line in Coconut source)
        return f"{_coconut_where_name_0}=?"  #292 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #293 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Add):  #293 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_3, Add, 'Add', 0)  # type: _coconut_matched_fields  #293 (line in Coconut source)
            if _coconut_match_temp_68 is not None:  #293 (line in Coconut source)
                _coconut_case_match_check_3 = True  #293 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #293 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_old_0}+?"  #293 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #294 (line in Coconut source)
        if TYPE_CHECKING:  #294 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #294 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Subtract):  #294 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_3, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #294 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #294 (line in Coconut source)
                _coconut_case_match_check_3 = True  #294 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #294 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_old_0}-?"  #294 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #295 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Multiply):  #295 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_3, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #295 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #295 (line in Coconut source)
                _coconut_case_match_check_3 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_old_0}*?"  #295 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #296 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Divide):  #296 (line in Coconut source)
            _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_3, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #296 (line in Coconut source)
            if _coconut_match_temp_71 is not None:  #296 (line in Coconut source)
                _coconut_case_match_check_3 = True  #296 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #296 (line in Coconut source)
            return f"{_coconut_where_name_0}={_coconut_where_old_0}/?"  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #291 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #291 (line in Coconut source)
                _coconut.match_already_handled()  #291 (line in Coconut source)
            else:  #291 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #291 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #291 (line in Coconut source)

    raise _coconut_MatchError('match update.updateUpdate:', _coconut_case_match_to_3)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #286 (line in Coconut source)


def decorateSQLWithLimitOffset(nolimit: str, limit: int, offset: int, sql: str) -> str:  #303 (line in Coconut source)
    """
    decorateSQLWithLimitOffset :: Text -> (Int, Int) -> Text -> Text
    -- no limit or offset, if they're 0
    """  #307 (line in Coconut source)
    return (  #308 (line in Coconut source)
        sql  #309 (line in Coconut source)
        + (f" LIMIT {limit}" if limit else f" {nolimit}" if offset else "")  #310 (line in Coconut source)
        + (f" OFFSET {offset}" if offset else ""))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorateSQLWithLimitOffset)  #303 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "FilterTablePrefix",  #316 (line in Coconut source)
    "filterClause",  #317 (line in Coconut source)
    "filterClauseWithVals",  #318 (line in Coconut source)
    "showSqlFilter",  #319 (line in Coconut source)
    "orderClause",  #320 (line in Coconut source)
    "updateClause",  #321 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #322 (line in Coconut source)
    "Clause",  #323 (line in Coconut source)
    "PrefixTableName",  #324 (line in Coconut source)
    "PrefixExcluded"]  #325 (line in Coconut source)
