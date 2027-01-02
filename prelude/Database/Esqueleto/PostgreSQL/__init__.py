#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe9255d14

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Esqueleto/PostgreSQL/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Esqueleto.PostgreSQL: what only PostgreSQL has: more aggregate
functions, INSERT that changes what's already there, DISTINCT ON, tables of
values, and locks. Database.Esqueleto.PostgreSQL.JSON has the operators of
JSON.

    @do
    async def titles() -> SqlQuery[T.Any]:
        p, b = await from_(table(Person) `innerJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.author))
        await groupBy(p.name)
        return pure((p.name, arrayAgg(b.title)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Time import UTCTime  #17 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import Clause  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import Context  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import EntityRef  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import From  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import LockingKind  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import NoWait  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import OnLockedBehavior  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import OrderBy  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import Render  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import SkipLocked  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import SqlExpr  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import SqlQuery  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import Wait  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _add  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _affected  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _all_of  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _around  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _columns  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _expr  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _group_key  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _in_parens  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _insert_sql  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _labels  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _leaves  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _new_name  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _on_locked  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _refs_to  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _set_sql  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import _with  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import coalesceDefault  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import orderBy  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import unsafeSqlFunction  #18 (line in Coconut source)
from prelude.Database.Esqueleto.Internal import unsafeSqlValue  #18 (line in Coconut source)
from prelude.Database.Persist.Class import _insert_sql as _insert_row  #53 (line in Coconut source)
from prelude.Database.Persist.Class import onlyUnique  #54 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #55 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #56 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #56 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #57 (line in Coconut source)
from prelude.Database.Persist.Types import _checked_field  #57 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  #57 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #57 (line in Coconut source)
from prelude.Database.Persist.Types import Unique  #57 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #57 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #57 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #57 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #57 (line in Coconut source)
from prelude.Database.Persist.Types import persistUniqueToFieldNames  #57 (line in Coconut source)
from prelude.Database.Persist.Types import toPersistFields  #57 (line in Coconut source)
from prelude.util import type_parts  #70 (line in Coconut source)


# Functions:


@_coconut_tco  #76 (line in Coconut source)
def random_() -> SqlExpr[float]:  #76 (line in Coconut source)
    """
    random_ :: (PersistField a, Num a) => SqlExpr (Value a)
    -- from 0 up to 1, and another for each row
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlValue)("RANDOM()", float)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def now_() -> SqlExpr[UTCTime]:  #84 (line in Coconut source)
    """
    now_ :: SqlExpr (Value UTCTime)
    -- when the transaction started
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("NOW", tp=UTCTime)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(now_)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def chr(x: T.Any) -> SqlExpr[str]:  #92 (line in Coconut source)
    """
    chr :: SqlString s => SqlExpr (Value Int) -> SqlExpr (Value s)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("chr", x, tp=str)  #96 (line in Coconut source)


# Aggregates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chr)  #92 (line in Coconut source)


class _coconut_union_AggMode(_coconut.union_base):  #102 (line in Coconut source)
    """
    data AggMode = AggModeAll | AggModeDistinct
    -- whether an aggregate has values that are the same once or as often as they are there
    """  #106 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AggModeAll], _coconut.typing.Type[AggModeDistinct]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AggMode]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('AggModeAll', 'AggModeDistinct')  #102 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AggMode = _coconut.class_named(_coconut_py_str('AggMode'))(_coconut_union_AggMode)  #102 (line in Coconut source)
class AggModeAll(_coconut_union_AggMode, _coconut.collections.namedtuple("AggModeAll", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class AggModeDistinct(_coconut_union_AggMode, _coconut.collections.namedtuple("AggModeDistinct", ()), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)



if TYPE_CHECKING:  #102 (line in Coconut source)
    AggMode: _coconut.typing.TypeAlias = AggModeAll | AggModeDistinct  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_AggMode.__union_variants__ = (AggModeAll, AggModeDistinct)  #102 (line in Coconut source)
    _coconut_union_AggMode.__union__ = _coconut_union_AggMode  #102 (line in Coconut source)
    AggMode = _coconut_union_AggMode  #102 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def unsafeSqlAggregateFunction(  #111 (line in Coconut source)
    name: str,  #112 (line in Coconut source)
    mode: AggMode,  #113 (line in Coconut source)
    args: _coconut.typing.Sequence[T.Any],  #114 (line in Coconut source)
    orders: _coconut.typing.Sequence[OrderBy],  #115 (line in Coconut source)
    tp: T.Any=T.Any  #116 (line in Coconut source)
    ) -> SqlExpr[T.Any]:  #117 (line in Coconut source)
    """
    unsafeSqlAggregateFunction :: UnsafeSqlFunctionArgument a => Builder -> AggMode -> a -> [OrderByClause] -> SqlExpr (Value b)
    -- one of the database's aggregate functions, and the type of what it gives
    """  #121 (line in Coconut source)
    distinct = "DISTINCT " if (_coconut.isinstance)(mode, AggModeDistinct) else ""  #122 (line in Coconut source)
    arguments = _all_of(", ", [_expr(x).render for x in args])  #123 (line in Coconut source)
    ordering = _all_of(", ", [order.render for order in orders])  #124 (line in Coconut source)
    return _coconut_tail_call_of(SqlExpr)(  #125 (line in Coconut source)
        lambda ctx: _around(  #126 (line in Coconut source)
            f"{name}({distinct}",  #127 (line in Coconut source)
            _all_of(" ORDER BY ", [arguments, ordering] if orders else [arguments,])(ctx),  #128 (line in Coconut source)
            ")"),  #129 (line in Coconut source)
        tp)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlAggregateFunction)  #111 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def arrayAggWith(  #135 (line in Coconut source)
    mode: AggMode,  #136 (line in Coconut source)
    x: T.Any,  #137 (line in Coconut source)
    orders: _coconut.typing.Sequence[OrderBy]  #138 (line in Coconut source)
    ) -> SqlExpr[Maybe[T.List[T.Any]]]:  #139 (line in Coconut source)
    """
    arrayAggWith :: AggMode -> SqlExpr (Value a) -> [OrderByClause] -> SqlExpr (Value (Maybe [a]))
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlAggregateFunction)(  #143 (line in Coconut source)
        "array_agg", mode, [x,], orders, Maybe[T.List[_expr(x).tp]])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayAggWith)  #135 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def arrayAgg(x: T.Any) -> SqlExpr[Maybe[T.List[T.Any]]]:  #148 (line in Coconut source)
    """
    arrayAgg :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe [a]))
    -- a list of a group's values
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(arrayAggWith)(AggModeAll(), x, [])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayAgg)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def arrayAggDistinct(x: T.Any) -> SqlExpr[Maybe[T.List[T.Any]]]:  #156 (line in Coconut source)
    """
    arrayAggDistinct :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe [a]))
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(arrayAggWith)(AggModeDistinct(), x, [])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayAggDistinct)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def maybeArray(xs: SqlExpr[T.Any]) -> SqlExpr[T.List[T.Any]]:  #163 (line in Coconut source)
    """
    maybeArray :: SqlExpr (Value (Maybe [a])) -> SqlExpr (Value [a])
    -- an empty list for Nothing
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(coalesceDefault)([xs,], unsafeSqlValue("'{}'", _without_maybe(xs.tp)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeArray)  #163 (line in Coconut source)


def _without_maybe(tp: T.Any) -> T.Any:  #171 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #173 (line in Coconut source)


    return _coconut_where_args_0[0] if _coconut_where_origin_0 is Maybe and _coconut_where_args_0 else tp  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_maybe)  #171 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def arrayRemove(xs: SqlExpr[T.Any], x: T.Any) -> SqlExpr[T.List[T.Any]]:  #176 (line in Coconut source)
    """
    arrayRemove :: SqlExpr (Value [a]) -> SqlExpr (Value a) -> SqlExpr (Value [a])
    -- a list without the values that are x
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("array_remove", xs, x, tp=xs.tp)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayRemove)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def arrayRemoveNull(xs: SqlExpr[T.Any]) -> SqlExpr[T.List[T.Any]]:  #184 (line in Coconut source)
    """
    arrayRemoveNull :: SqlExpr (Value [Maybe a]) -> SqlExpr (Value [a])
    """  #187 (line in Coconut source)
    (_, args) = type_parts(xs.tp)  #188 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)(  #189 (line in Coconut source)
        "array_remove",  #190 (line in Coconut source)
        xs,  #191 (line in Coconut source)
        unsafeSqlValue("NULL"),  #192 (line in Coconut source)
        tp=T.List[_without_maybe(args[0]) if args else T.Any])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayRemoveNull)  #184 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def stringAggWith(  #197 (line in Coconut source)
    mode: AggMode,  #198 (line in Coconut source)
    x: T.Any,  #199 (line in Coconut source)
    delimiter: T.Any,  #200 (line in Coconut source)
    orders: _coconut.typing.Sequence[OrderBy]  #201 (line in Coconut source)
    ) -> SqlExpr[Maybe[str]]:  #202 (line in Coconut source)
    """
    stringAggWith :: SqlString s => AggMode -> SqlExpr (Value s) -> SqlExpr (Value s) -> [OrderByClause] -> SqlExpr (Value (Maybe s))
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlAggregateFunction)("string_agg", mode, [x, delimiter], orders, Maybe[str])  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringAggWith)  #197 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def stringAgg(x: T.Any, delimiter: T.Any) -> SqlExpr[Maybe[str]]:  #209 (line in Coconut source)
    """
    stringAgg :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value (Maybe s))
    -- a group's texts, with delimiter between them
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(stringAggWith)(AggModeAll(), x, delimiter, [])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringAgg)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def filterWhere(aggregate: SqlExpr[T.Any], cond: SqlExpr[bool]) -> SqlExpr[T.Any]:  #217 (line in Coconut source)
    """
    filterWhere :: SqlExpr (Value a) -> SqlExpr (Value Bool) -> SqlExpr (Value a)
    -- an aggregate of only the rows that cond is true of
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(SqlExpr)(  #222 (line in Coconut source)
        _all_of(  #223 (line in Coconut source)
            "", [  #224 (line in Coconut source)
                aggregate.render,  #226 (line in Coconut source)
                (lambda ctx: _around(" FILTER (WHERE ", cond.render(ctx), ")"))]),  #227 (line in Coconut source)
        aggregate.tp)  #230 (line in Coconut source)


# Orders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWhere)  #217 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _order(direction: str, x: T.Any) -> OrderBy:  #237 (line in Coconut source)
    return _coconut_tail_call_of(OrderBy)(lambda ctx: _around("", _in_parens(_expr(x))(ctx), direction))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_order)  #237 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def ascNullsFirst(x: T.Any) -> OrderBy:  #241 (line in Coconut source)
    """
    ascNullsFirst :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_order)(" ASC NULLS FIRST", x)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ascNullsFirst)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def ascNullsLast(x: T.Any) -> OrderBy:  #248 (line in Coconut source)
    """
    ascNullsLast :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    -- which is what asc is in PostgreSQL
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_order)(" ASC NULLS LAST", x)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ascNullsLast)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def descNullsFirst(x: T.Any) -> OrderBy:  #256 (line in Coconut source)
    """
    descNullsFirst :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    -- which is what desc is in PostgreSQL
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_order)(" DESC NULLS FIRST", x)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descNullsFirst)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def descNullsLast(x: T.Any) -> OrderBy:  #264 (line in Coconut source)
    """
    descNullsLast :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(_order)(" DESC NULLS LAST", x)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descNullsLast)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def distinctOn(exprs: _coconut.typing.Sequence[T.Any]) -> SqlQuery[Unit]:  #271 (line in Coconut source)
    """
    distinctOn :: [SqlExpr DistinctOn] -> SqlQuery ()
    -- only the first row for each value of exprs, which the order has to start with
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_add)(distinct_on=tuple(map(_group_key, exprs)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctOn)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def distinctOnOrderBy(orders: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], OrderBy], T.Any])]) -> SqlQuery[Unit]:  #279 (line in Coconut source)
    """
    distinctOnOrderBy :: [SqlExpr OrderBy] -> SqlQuery ()
    -- both distinctOn and orderBy. Each order is a pair here:
    --  distinctOnOrderBy([(asc, p.name), (desc, p.age)])
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(distinctOn([x for _, x in orders]).__bind__)(  #285 (line in Coconut source)
        lambda _: orderBy([order(x) for order, x in orders]))  #286 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctOnOrderBy)  #279 (line in Coconut source)


if TYPE_CHECKING:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    def values(rows: _coconut.typing.Sequence[T.Any]) -> From:  #293 (line in Coconut source)
        """
    values :: (ToSomeValues a, ToAliasReference a, ToAlias a) => NonEmpty a -> From a
    -- a table that's in the query: from_(values([("a", 1), ("b", 2)])),
    --  whose values can be expressions too
    """  #293 (line in Coconut source)

        if not rows:  #300 (line in Coconut source)
            raise ValueError("values needs at least one row")  #301 (line in Coconut source)
        return From(_new_name("vq").__fmap__(lambda name: (  #302 (line in Coconut source)
            (_refs_to(name, rows[0]),),  #303 (line in Coconut source)
            _table_of(name, rows))))  #304 (line in Coconut source)


else:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    @_coconut_match_params('0 rows', {"rows": '_coconut.typing.Sequence[T.Any]', "return": 'From'})  #293 (line in Coconut source)
    def values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)
        """
    values :: (ToSomeValues a, ToAliasReference a, ToAlias a) => NonEmpty a -> From a
    -- a table that's in the query: from_(values([("a", 1), ("b", 2)])),
    --  whose values can be expressions too
    """  #293 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #293 (line in Coconut source)
        if not _coconut_match_check_0:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("rows" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rows")  #300 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_0  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_match_check_0:  #300 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #300 (line in Coconut source)
                if not rows:  #300 (line in Coconut source)

                    raise ValueError("values needs at least one row")  #301 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    _coconut_match_check_0 = False  #300 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("rows" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rows")  #302 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_1  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #302 (line in Coconut source)

                return _coconut_tail_call_of(From)(_new_name("vq").__fmap__(lambda name: (  #302 (line in Coconut source)
                    (_refs_to(name, rows[0]),),  #303 (line in Coconut source)
                    _table_of(name, rows))))  #304 (line in Coconut source)



        if _coconut_match_check_0 is False:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def values', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)




def _table_of(name: str, rows: _coconut.typing.Sequence[T.Any]) -> Render:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def _coconut_lambda_0(ctx: Context):  #309 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #309 (line in Coconut source)
                "(VALUES ",  #310 (line in Coconut source)
                _all_of(", ", [_row(row) for row in rows])(ctx),  #311 (line in Coconut source)
                f") AS {ctx.conn.connEscape(name)}({_labels_of(rows[0], ctx)})")  #312 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #308 (line in Coconut source)
        lambda: {"Context": lambda: Context})  #309 (line in Coconut source)



    return (_coconut_lambda_0)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_of)  #308 (line in Coconut source)


def _labels_of(row: T.Any, ctx: Context) -> str:  #317 (line in Coconut source)
    return ", ".join(  #317 (line in Coconut source)
        [ctx.conn.connEscape(label) for label, _ in _labels(row)])  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels_of)  #317 (line in Coconut source)


def _row(row: T.Any) -> Render:  #322 (line in Coconut source)
    columns = _all_of(", ", [column for _, column in _columns(row)])  #323 (line in Coconut source)
    return lambda ctx: _around("(", columns(ctx), ")")  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #322 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def withMaterialized(query: T.Any) -> SqlQuery[From]:  #327 (line in Coconut source)
    """
    withMaterialized :: (ToAlias a, ToAliasReference a, SqlSelect a r) => SqlQuery a -> SqlQuery (From a)
    -- with_, but the query is certainly run once, by itself
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_with)(query, "MATERIALIZED ")  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaterialized)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def withNotMaterialized(query: T.Any) -> SqlQuery[From]:  #335 (line in Coconut source)
    """
    withNotMaterialized :: (ToAlias a, ToAliasReference a, SqlSelect a r) => SqlQuery a -> SqlQuery (From a)
    -- with_, but the query is made part of the ones that use it
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_with)(query, "NOT MATERIALIZED ")  #340 (line in Coconut source)


# Changing what's already there:


#: the changes of a row that's already there, or a function from the row to them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNotMaterialized)  #335 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #347 (line in Coconut source)
if TYPE_CHECKING:  #347 (line in Coconut source)
    Changes = _coconut.TypeAliasType("Changes", '_coconut.typing.Union[_coconut.typing.Sequence[Update[_coconut_typevar_R_0]], (_coconut.typing.Callable[[EntityRef[_coconut_typevar_R_0]], _coconut.typing.Sequence[Update[_coconut_typevar_R_0]]])]', type_params=(_coconut_typevar_R_0,))  # type: _coconut.typing.TypeAlias  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    Changes = _coconut_type_alias('Changes', '_coconut.typing.Union[_coconut.typing.Sequence[Update[_coconut_typevar_R_0]], (_coconut.typing.Callable[[EntityRef[_coconut_typevar_R_0]], _coconut.typing.Sequence[Update[_coconut_typevar_R_0]]])]', _coconut.globals(), None, None, (_coconut_typevar_R_0,))  #347 (line in Coconut source)



def _set_all(entity: T.Any, updates: _coconut.typing.Sequence[Update[T.Any]]) -> Render:  #350 (line in Coconut source)
    """What ON CONFLICT does."""  #351 (line in Coconut source)
    return lambda ctx: _around("UPDATE SET ", _all_of(", ", [  #352 (line in Coconut source)
        _set_sql(change, entityDef(entity).entityDB) for change in updates  #353 (line in Coconut source)
        ])(ctx), "") if updates else ("NOTHING", [])  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #350 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def upsert(record: _coconut_typevar_R_1, updates: Changes[_coconut_typevar_R_1]) -> SqlPersistT[Entity[_coconut_typevar_R_1]]:  #357 (line in Coconut source)
    """
    upsert :: OnlyOneUniqueKey record => record -> NonEmpty (SqlExpr (Entity record) -> SqlExpr Update) -> ReaderT SqlBackend m (Entity record)
    -- inserts a record, or updates the row that has its unique key, with
    --  changes that can use the old values:
    --  upsert(ann, p => [P.age =. (p.age *. 2)])
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertBy(key, record, updates))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #357 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def upsertBy(  #367 (line in Coconut source)
    key: Unique[_coconut_typevar_R_2],  #368 (line in Coconut source)
    record: _coconut_typevar_R_2,  #369 (line in Coconut source)
    updates: Changes[_coconut_typevar_R_2]  #370 (line in Coconut source)
    ) -> SqlPersistT[Entity[_coconut_typevar_R_2]]:  #371 (line in Coconut source)
    """
    upsertBy :: Unique record -> record -> NonEmpty (SqlExpr (Entity record) -> SqlExpr Update) -> ReaderT SqlBackend m (Entity record)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(upsertMaybeBy(key, record, updates).__fmap__)(_changed)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertBy)  #367 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #378 (line in Coconut source)
    def _changed(found: Maybe[Entity[_coconut_typevar_R_3]]) -> Entity[_coconut_typevar_R_3]:  #378 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #378 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #378 (line in Coconut source)
                pass  #378 (line in Coconut source)
            else:  #378 (line in Coconut source)
                _coconut.match_must_be_total(found)  #378 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #380 (line in Coconut source)
            row = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #380 (line in Coconut source)
            return row  #380 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #381 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #381 (line in Coconut source)
            raise ValueError("upsert needs at least one update (or use upsertMaybe)")  #382 (line in Coconut source)


        raise _coconut.NotImplementedError  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    @_coconut_match_params('1 found')  #378 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_1:  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #380 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_3[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_1 = True  #380 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #380 (line in Coconut source)
                        _coconut_match_check_1 = None  #380 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                row = _coconut_match_set_name_row  #380 (line in Coconut source)

                return row  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #381 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_1 = True  #381 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #381 (line in Coconut source)
                        _coconut_match_check_1 = None  #381 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)

                raise ValueError("upsert needs at least one update (or use upsertMaybe)")  #382 (line in Coconut source)



        if not _coconut_match_check_1:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed[R]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #378 (line in Coconut source)




_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #385 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def upsertMaybe(record: _coconut_typevar_R_4, updates: Changes[_coconut_typevar_R_4]) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_4]]]:  #385 (line in Coconut source)
    """
    upsertMaybe :: OnlyOneUniqueKey record => record -> [SqlExpr (Entity record) -> SqlExpr Update] -> ReaderT SqlBackend m (Maybe (Entity record))
    -- without any updates, it's Nothing if there's already a row
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(onlyUnique(record).__bind__)(lambda key: upsertMaybeBy(key, record, updates))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertMaybe)  #385 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def upsertMaybeBy(  #393 (line in Coconut source)
    key: Unique[_coconut_typevar_R_5],  #394 (line in Coconut source)
    record: _coconut_typevar_R_5,  #395 (line in Coconut source)
    updates: Changes[_coconut_typevar_R_5]  #396 (line in Coconut source)
    ) -> SqlPersistT[Maybe[Entity[_coconut_typevar_R_5]]]:  #397 (line in Coconut source)
    """
    upsertMaybeBy :: Unique record -> record -> [SqlExpr (Entity record) -> SqlExpr Update] -> ReaderT SqlBackend m (Maybe (Entity record))
    """  #400 (line in Coconut source)
    entity = type(record)  #401 (line in Coconut source)
    definition = entityDef(entity)  #402 (line in Coconut source)

    @_coconut_tco  #404 (line in Coconut source)
    def sql(conn: SqlBackend) -> Clause:  #404 (line in Coconut source)
        ctx = Context(conn, frozenset([definition.entityDB,]))  #405 (line in Coconut source)
        current = EntityRef(entity, definition.entityDB)  #406 (line in Coconut source)
        changes = updates(current) if callable(updates) else updates  #407 (line in Coconut source)
        keys = [name for _, name in persistUniqueToFieldNames(key)]  #408 (line in Coconut source)
        new_row = (  #409 (line in Coconut source)
            _insert_row(conn, definition, definition.entityFields),  #410 (line in Coconut source)
            toPersistFields(record))  #411 (line in Coconut source)
        all_names = _names(  #413 (line in Coconut source)
            conn, [field.fieldDB for field in keyAndEntityFields(definition)])  #414 (line in Coconut source)
        return _coconut_tail_call_of(_all_of("", [  #416 (line in Coconut source)
            lambda _: new_row,  #417 (line in Coconut source)
            _on_conflict(entity, keys, changes),  #418 (line in Coconut source)
            lambda _: (f" RETURNING {all_names}", [])])  #419 (line in Coconut source)
            )(ctx)  #420 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql, None, lambda: {"SqlBackend": lambda: SqlBackend, "Clause": lambda: Clause})  #404 (line in Coconut source)


    return _coconut_tail_call_of(queryRows(_coconut_partial(fromEntityValues, entity), sql).__fmap__)(  #422 (line in Coconut source)
        lambda rows: Just(rows[0]) if rows else nothing)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertMaybeBy)  #393 (line in Coconut source)


def _names(conn: SqlBackend, names: _coconut.typing.Sequence[str]) -> str:  #427 (line in Coconut source)
    return ",".join(map(conn.connEscape, names))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #427 (line in Coconut source)


def _on_conflict(entity: T.Any, keys: _coconut.typing.Sequence[str], updates: _coconut.typing.Sequence[Update[T.Any]]) -> Render:  #430 (line in Coconut source)
    changes = _set_all(entity, updates)  #431 (line in Coconut source)
    return lambda ctx: _around(f" ON CONFLICT ({_names(ctx.conn, keys)}) DO ", changes(ctx), "")  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_conflict)  #430 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def insertSelectWithConflict(  #435 (line in Coconut source)
    entity: type[_coconut_typevar_R_6],  #436 (line in Coconut source)
    key: _coconut.typing.Sequence[str],  #437 (line in Coconut source)
    query: SqlQuery[T.Any],  #438 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_6], EntityRef[_coconut_typevar_R_6]], _coconut.typing.Sequence[Update[_coconut_typevar_R_6]]]  #439 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #440 (line in Coconut source)
    """
    insertSelectWithConflict ::
        a -> SqlQuery (SqlExpr (Insertion val)) -> (SqlExpr (Entity val) -> SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update]) -> ReaderT backend m ()
    -- insertSelect, but where there's already a row with the same key (the
    --  names of a unique key's fields), it changes, by a function of it and of
    --  the row that would be new:
    --  insertSelectWithConflict(Score, ["name"], query, (old, new) => [S.points =. (old.points +. new.points)])
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(insertSelectWithConflictCount(entity, key, query, changes).__fmap__)(const(()))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectWithConflict)  #435 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #461 (line in Coconut source)
def insertSelectWithConflictCount(  #452 (line in Coconut source)
    entity: type[_coconut_typevar_R_7],  #453 (line in Coconut source)
    key: _coconut.typing.Sequence[str],  #454 (line in Coconut source)
    query: SqlQuery[T.Any],  #455 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_7], EntityRef[_coconut_typevar_R_7]], _coconut.typing.Sequence[Update[_coconut_typevar_R_7]]]  #456 (line in Coconut source)
    ) -> SqlPersistT[int]:  #457 (line in Coconut source)
    """
    insertSelectWithConflictCount ::
        a -> SqlQuery (SqlExpr (Insertion val)) -> (SqlExpr (Entity val) -> SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update]) -> ReaderT backend m Int64
    """  #461 (line in Coconut source)
    definition = entityDef(entity)  #462 (line in Coconut source)
    columns = [  #463 (line in Coconut source)
        persistFieldDef(EntityField(entity, _checked_field(entity, name))).fieldDB  #464 (line in Coconut source)
        for name in key]  #465 (line in Coconut source)
    current, excluded = (  #467 (line in Coconut source)
        EntityRef(entity, definition.entityDB), EntityRef(entity, "excluded"))  #468 (line in Coconut source)
    ending = _on_conflict(entity, columns, changes(current, excluded))  #470 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(lambda conn: _all_of("", [lambda _: _insert_sql(entity, query, conn), ending])(  #471 (line in Coconut source)
        Context(conn, frozenset())))  #472 (line in Coconut source)


# Locks:


#: noWait :: OnLockedBehavior
#: -- it's an error if a row is locked
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectWithConflictCount)  #452 (line in Coconut source)


noWait = NoWait()  #481 (line in Coconut source)

#: skipLocked :: OnLockedBehavior
#: -- leaves out the rows that are locked
skipLocked = SkipLocked()  #485 (line in Coconut source)

#: wait :: OnLockedBehavior
wait = Wait()  #488 (line in Coconut source)

#: forShare :: LockingKind
#: -- for `locking`, which locks the rows of every table
forShare = LockingKind("FOR SHARE")  #492 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def _lock(strength: str, tables: T.Any, behavior: OnLockedBehavior) -> SqlQuery[Unit]:  #495 (line in Coconut source)
    refs = _leaves(tables)  #496 (line in Coconut source)
    def _coconut_lambda_1(ctx: Context):  #499 (line in Coconut source)
        return (f"{strength} OF {', '.join([ctx.conn.connEscape(ref._alias) for ref in refs])}{_on_locked(behavior)}", [])  #500 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #497 (line in Coconut source)
            lambda: {"Context": lambda: Context})  #499 (line in Coconut source)



    return _coconut_tail_call_of(_add)(locks=(  #497 (line in Coconut source)
        (_coconut_lambda_1),))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lock)  #495 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def forUpdateOf(tables: T.Any, behavior: OnLockedBehavior) -> SqlQuery[Unit]:  #507 (line in Coconut source)
    """
    forUpdateOf :: LockableEntity a => a -> OnLockedBehavior -> SqlQuery ()
    -- locks the rows of a table (or of a tuple of them) that the query gives,
    --  so that nothing else can change them before the transaction ends:
    --  forUpdateOf(job, skipLocked)
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(_lock)("FOR UPDATE", tables, behavior)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forUpdateOf)  #507 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def forNoKeyUpdateOf(tables: T.Any, behavior: OnLockedBehavior) -> SqlQuery[Unit]:  #517 (line in Coconut source)
    """
    forNoKeyUpdateOf :: LockableEntity a => a -> OnLockedBehavior -> SqlQuery ()
    -- others can still refer to the rows
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(_lock)("FOR NO KEY UPDATE", tables, behavior)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forNoKeyUpdateOf)  #517 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def forShareOf(tables: T.Any, behavior: OnLockedBehavior) -> SqlQuery[Unit]:  #525 (line in Coconut source)
    """
    forShareOf :: LockableEntity a => a -> OnLockedBehavior -> SqlQuery ()
    -- others can have the same lock, but not change the rows
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(_lock)("FOR SHARE", tables, behavior)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forShareOf)  #525 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def forKeyShareOf(tables: T.Any, behavior: OnLockedBehavior) -> SqlQuery[Unit]:  #533 (line in Coconut source)
    """
    forKeyShareOf :: LockableEntity a => a -> OnLockedBehavior -> SqlQuery ()
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(_lock)("FOR KEY SHARE", tables, behavior)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forKeyShareOf)  #533 (line in Coconut source)


__all__ = [  #540 (line in Coconut source)
    "random_",  #541 (line in Coconut source)
    "now_",  #542 (line in Coconut source)
    "chr",  #543 (line in Coconut source)
    "AggMode",  #544 (line in Coconut source)
    "AggModeAll",  #545 (line in Coconut source)
    "AggModeDistinct",  #546 (line in Coconut source)
    "unsafeSqlAggregateFunction",  #547 (line in Coconut source)
    "arrayAggWith",  #548 (line in Coconut source)
    "arrayAgg",  #549 (line in Coconut source)
    "arrayAggDistinct",  #550 (line in Coconut source)
    "maybeArray",  #551 (line in Coconut source)
    "arrayRemove",  #552 (line in Coconut source)
    "arrayRemoveNull",  #553 (line in Coconut source)
    "stringAggWith",  #554 (line in Coconut source)
    "stringAgg",  #555 (line in Coconut source)
    "filterWhere",  #556 (line in Coconut source)
    "ascNullsFirst",  #557 (line in Coconut source)
    "ascNullsLast",  #558 (line in Coconut source)
    "descNullsFirst",  #559 (line in Coconut source)
    "descNullsLast",  #560 (line in Coconut source)
    "distinctOn",  #561 (line in Coconut source)
    "distinctOnOrderBy",  #562 (line in Coconut source)
    "values",  #563 (line in Coconut source)
    "withMaterialized",  #564 (line in Coconut source)
    "withNotMaterialized",  #565 (line in Coconut source)
    "Changes",  #566 (line in Coconut source)
    "upsert",  #567 (line in Coconut source)
    "upsertBy",  #568 (line in Coconut source)
    "upsertMaybe",  #569 (line in Coconut source)
    "upsertMaybeBy",  #570 (line in Coconut source)
    "insertSelectWithConflict",  #571 (line in Coconut source)
    "insertSelectWithConflictCount",  #572 (line in Coconut source)
    "noWait",  #573 (line in Coconut source)
    "skipLocked",  #574 (line in Coconut source)
    "wait",  #575 (line in Coconut source)
    "forShare",  #576 (line in Coconut source)
    "forUpdateOf",  #577 (line in Coconut source)
    "forNoKeyUpdateOf",  #578 (line in Coconut source)
    "forShareOf",  #579 (line in Coconut source)
    "forKeyShareOf"]  #580 (line in Coconut source)
