#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad644f8d

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Database/Esqueleto/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Esqueleto.Internal: queries, as actions of a State whose results are
expressions, and how they're written in SQL.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
from functools import partial as _partial  #7 (line in Coconut source)

from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad.State import State  #12 (line in Coconut source)
from prelude.Control.Monad.State import asState  #12 (line in Coconut source)
from prelude.Control.Monad.State import modify  #12 (line in Coconut source)
from prelude.Control.Monad.State import runState  #12 (line in Coconut source)
from prelude.Control.Monad.State import state  #12 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #13 (line in Coconut source)
from prelude.Database.Persist.Class import delete as _persistent_delete  #14 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #15 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #15 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #15 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import decorateSQLWithLimitOffset  #16 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import showSqlFilter  #16 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import RowType  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _tuple_type  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import rowType  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #17 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #26 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #26 (line in Coconut source)
from prelude.Database.Persist.Types import Add  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #27 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #27 (line in Coconut source)
from prelude.Database.Persist.Types import In  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  #27 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  #27 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  #27 (line in Coconut source)
from prelude.Database.Persist.Types import PersistUpdate  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  #27 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #27 (line in Coconut source)
from prelude.Database.Persist.Types import _checked_field  #27 (line in Coconut source)
from prelude.Database.Persist.Types import _not_null  #27 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #27 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #27 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #27 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  #27 (line in Coconut source)



# Expressions:


if TYPE_CHECKING:  #63 (line in Coconut source)
    Clause = _coconut.TypeAliasType("Clause", '(_coconut.typing.Tuple[str, T.List[PersistValue]])')  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Clause = _coconut_type_alias('Clause', '(_coconut.typing.Tuple[str, T.List[PersistValue]])', _coconut.globals())  #63 (line in Coconut source)



class Context(_coconut.typing.NamedTuple("Context", [("conn", 'SqlBackend'), ("used", 'frozenset[str]')])):  #66 (line in Coconut source)
    """
    -- what an expression can depend on when it's written: the connection,
    --  and the names of tables around it, which a subquery can't use again
    """  #70 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('conn', 'used')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        conn: SqlBackend  #66 (line in Coconut source)
        used: frozenset[str]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conn, used,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conn', 'used'))  #66 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    Render = _coconut.TypeAliasType("Render", '_coconut.typing.Callable[[Context], Clause]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    Render = _coconut_type_alias('Render', '_coconut.typing.Callable[[Context], Clause]', _coconut.globals())  #73 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_SqlExpr(_coconut.typing.Tuple['Render', 'T.Any', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
        __match_args__ = ('render', 'tp', 'simple')  #76 (line in Coconut source)
        def __new__(cls, render: 'Render', tp: 'T.Any', simple: 'bool') -> 'SqlExpr[_coconut.typing.Any]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def render(self) -> 'Render':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def tp(self) -> 'T.Any':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def simple(self) -> 'bool':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_SqlExpr(_coconut.typing.NamedTuple("SqlExpr", [("render", 'Render'), ("tp", 'T.Any'), ("simple", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class SqlExpr(_coconut_data_fields_SqlExpr[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
    """
    data SqlExpr a
    -- part of a query, and the type of what it gives. If it isn't simple, it
    --  needs parentheses in another. Comparisons and arithmetic are the
    --  operators with dots, whose other side can be a plain value:
    --  (p.age >=. 18) &&. (p.name !=. "Ann")
    """  #83 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('render', 'tp', 'simple')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        render: Render  #76 (line in Coconut source)
        tp: T.Any  #76 (line in Coconut source)
        simple: bool  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, tp, simple,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    def __new__(cls, render: Render, tp: T.Any, simple: bool=True) -> 'SqlExpr[_coconut.typing.Any]':  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (render, tp, simple))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #76 (line in Coconut source)
        _field_defaults = {"simple": __new__.__defaults__[0]}  #76 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __sqlCompare__(self, op: PersistFilter, other: T.Any) -> SqlExpr[bool]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, op, other)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __sqlOr__(self, other: T.Any) -> SqlExpr[bool]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlBinOp)(" OR ", self, other, bool)  #86 (line in Coconut source)


    def __bool__(self) -> T.NoReturn:  #88 (line in Coconut source)
        raise TypeError(  #89 (line in Coconut source)
            "an SqlExpr is only known by the database: use &&., ||., and not_ rather than and, or, and not")  #90 (line in Coconut source)


    def __repr__(self) -> str:  #93 (line in Coconut source)
        return "<SqlExpr>"  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'tp', 'simple'))  #93 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #96 (line in Coconut source)
class EntityRef(_coconut.typing.Generic[_coconut_typevar_R_0]):  #96 (line in Coconut source)
    """
    type SqlEntity ent = SqlExpr (Entity ent)
    -- a table of a query, whose fields are its attributes (and its key is
    --  Id): p.name is Haskell's p ^. PersonName. With an outer join it may
    --  be null, and then so may they, as with Haskell's ?.
    """  #102 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_0], alias: str, prefix: str="", nullable: bool=False):  #104 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #105 (line in Coconut source)
        self._alias = alias  # NOQA (setting a new object's fields)  #106 (line in Coconut source)
        self._prefix = prefix  # NOQA (setting a new object's fields)  #107 (line in Coconut source)
        self._nullable = nullable  # NOQA (setting a new object's fields)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __getattr__(self, name: str) -> SqlExpr[T.Any]:  #110 (line in Coconut source)
        if name.startswith("__"):  #111 (line in Coconut source)
            raise AttributeError(name)  #112 (line in Coconut source)
        return _coconut_tail_call_of(_field_of)(self, _checked_field(self._entity, name))  #113 (line in Coconut source)


    def __repr__(self) -> str:  #115 (line in Coconut source)
        return f"<EntityRef {self._entity.__name__}>"  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

def _field_of(ref: EntityRef[T.Any], name: str) -> SqlExpr[T.Any]:  #118 (line in Coconut source)
    definition = entityDef(ref._entity)  #119 (line in Coconut source)
    if name == "Id" and len(definition.entityPrimary) > 1:  #120 (line in Coconut source)
        raise TypeError(f"the key of {ref._entity.__name__} is several columns: use its fields")  #121 (line in Coconut source)
    found = definition.entityPrimary[0] if name == "Id" and definition.entityPrimary else (  #122 (line in Coconut source)
        persistFieldDef(EntityField(ref._entity, name)))  #123 (line in Coconut source)
    tp: T.Any = Key[ref._entity] if name == "Id" else found.fieldType  #125 (line in Coconut source)
    return SqlExpr(_column(ref._alias, ref._prefix + found.fieldDB), _maybe_type(tp) if ref._nullable else tp)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_of)  #118 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _coconut_op_U5e_U2e(ref: EntityRef[T.Any], field: EntityField[T.Any, T.Any]) -> SqlExpr[T.Any]:  #129 (line in Coconut source)
    """
    (^.) :: SqlExpr (Entity val) -> EntityField val typ -> SqlExpr (Value typ)
    -- the same as an attribute: p ^. P.name is p.name
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(ref, field.name)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #129 (line in Coconut source)


def _column(alias: str, name: str) -> Render:  #137 (line in Coconut source)
    return lambda ctx: (f"{ctx.conn.connEscape(alias)}.{ctx.conn.connEscape(name)}", [])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #137 (line in Coconut source)


def _maybe_type(tp: T.Any) -> T.Any:  #140 (line in Coconut source)
    """The type of something that can also be NULL."""  #141 (line in Coconut source)
    return tp if _not_null(tp) is not tp else Maybe[tp]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_type)  #140 (line in Coconut source)


def _raw(text: str) -> Render:  #145 (line in Coconut source)
    return lambda _: (text, [])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #145 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _expr(x: T.Any) -> SqlExpr[T.Any]:  #148 (line in Coconut source)
        """An expression, from one or a plain value."""  #148 (line in Coconut source)

        if _coconut.isinstance(x, SqlExpr):  #151 (line in Coconut source)
            _coconut_case_x_0 = x  #151 (line in Coconut source)
            return _coconut_case_x_0  #151 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #152 (line in Coconut source)
            _coconut_case_x_1 = x  #152 (line in Coconut source)
            raise TypeError(f"{_coconut_case_x_1!r} is a whole table: use one of its fields")  #153 (line in Coconut source)
        return val(x)  #154 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SqlExpr[T.Any]'})  #149 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """An expression, from one or a plain value."""  #148 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, SqlExpr):  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                return x  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, EntityRef):  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)

                raise TypeError(f"{x!r} is a whole table: use one of its fields")  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return _coconut_tail_call_of(val)(x)  #154 (line in Coconut source)



        if _coconut_match_check_0 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expr:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




def _in_parens(x: SqlExpr[T.Any]) -> Render:  #157 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _coconut_lambda_0(ctx: Context) -> Clause:  #158 (line in Coconut source)
        return _coconut_tail_call_of(_around)("(", x.render(ctx), ")")  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #158 (line in Coconut source)



    return x.render if x.simple else (_coconut_lambda_0)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_parens)  #157 (line in Coconut source)


def _around(before: str, clause: Clause, after: str) -> Clause:  #161 (line in Coconut source)
    return (before + clause[0] + after, clause[1])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #161 (line in Coconut source)


def _joined(sep: str, clauses: _coconut.typing.Sequence[Clause]) -> Clause:  #164 (line in Coconut source)
    return (sep.join((sql for sql, _ in clauses)), [x for _, xs in clauses for x in xs])  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #164 (line in Coconut source)


def _all_of(sep: str, renders: _coconut.typing.Sequence[Render]) -> Render:  #169 (line in Coconut source)
    return lambda ctx: _joined(sep, [render(ctx) for render in renders])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #169 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #172 (line in Coconut source)

def val(x: _coconut_typevar_A_1) -> SqlExpr[_coconut_typevar_A_1]:  #172 (line in Coconut source)
    """
    val :: PersistField typ => typ -> SqlExpr (Value typ)
    -- a value of the program's. It isn't often needed, since operators and
    --  functions take plain values too
    """  #177 (line in Coconut source)
    return SqlExpr(lambda _: ("?", [toPersistValue(x),]), _type_of(x))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(val)  #172 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _type_of(x: T.Any) -> T.Any:  #181 (line in Coconut source)
        """The type to read a value back as."""  #181 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #184 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Just)(x)[0]  #184 (line in Coconut source)
            return _maybe_type(_type_of(_coconut_case_x_2))  #184 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #185 (line in Coconut source)
            _coconut_case_x_3 = x  #185 (line in Coconut source)
            return Maybe[T.Any]  #185 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Key, _coconut.typing.cast(Key, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #186 (line in Coconut source)
            _coconut_case_x_4 = x  #186 (line in Coconut source)
            return Key[_coconut_case_x_4.entity]  #186 (line in Coconut source)
        _coconut_case_item_0 = x  #187 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #187 (line in Coconut source)
            return type(_coconut_case_x_5)  #187 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #188 (line in Coconut source)
        if _coconut_case_x_6 is None or (isinstance)(_coconut_case_x_6, (list, dict)):  #188 (line in Coconut source)
            return T.Any  #188 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #189 (line in Coconut source)
        return type(_coconut_case_x_7)  #189 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #182 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """The type to read a value back as."""  #181 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_1:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just):  #184 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return _coconut_tail_call_of(_maybe_type)(_type_of(x))  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, Nothing):  #185 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                x = _coconut_match_set_name_x  #185 (line in Coconut source)

                return Maybe[T.Any]  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Key):  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                x = _coconut_match_set_name_x  #186 (line in Coconut source)

                return Key[x.entity]  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, (bool, int, float, str, bytes)):  #187 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)

                return type(x)  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #188 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                x = _coconut_match_set_name_x  #188 (line in Coconut source)
                if x is None or (isinstance)(x, (list, dict)):  #188 (line in Coconut source)

                    return T.Any  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return type(x)  #189 (line in Coconut source)



        if _coconut_match_check_1 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def valkey(entity: type[_coconut_typevar_R_1], n: int) -> SqlExpr[Key[_coconut_typevar_R_1]]:  #192 (line in Coconut source)
    """
    valkey :: (ToBackendKey SqlBackend entity) => Int64 -> SqlExpr (Value (Key entity))
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(val)(Key(entity, n))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valkey)  #192 (line in Coconut source)


def unsafeSqlValue(text: str, tp: T.Any=T.Any) -> SqlExpr[T.Any]:  #199 (line in Coconut source)
    """
    unsafeSqlValue :: Builder -> SqlExpr (Value a)
    -- SQL of your own, and the type of what it gives
    """  #203 (line in Coconut source)
    return SqlExpr(_raw(text), tp)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlValue)  #199 (line in Coconut source)


def unsafeSqlFunction(name: str, *args: T.Any, tp: T.Any=T.Any) -> SqlExpr[T.Any]:  #207 (line in Coconut source)
    """
    unsafeSqlFunction :: UnsafeSqlFunctionArgument a => Builder -> a -> SqlExpr (Value b)
    -- a call of one of the database's functions:
    --  unsafeSqlFunction("hex", p.photo, tp=str)
    """  #212 (line in Coconut source)
    arguments = _all_of(", ", [_expr(x).render for x in args])  #213 (line in Coconut source)
    return SqlExpr(lambda ctx: _around(name + "(", arguments(ctx), ")"), tp)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlFunction)  #207 (line in Coconut source)


def unsafeSqlBinOp(op: str, a: T.Any, b: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #217 (line in Coconut source)
    """
    unsafeSqlBinOp :: Builder -> SqlExpr (Value a) -> SqlExpr (Value b) -> SqlExpr (Value c)
    -- one of the database's operators, with spaces around it
    """  #221 (line in Coconut source)
    return SqlExpr(_all_of(op, [_in_parens(_expr(a)), _in_parens(_expr(b))]), tp, False)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlBinOp)  #217 (line in Coconut source)


def unsafeSqlCastAs(sql_type: str, x: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #225 (line in Coconut source)
    """
    unsafeSqlCastAs :: Text -> SqlExpr (Value a) -> SqlExpr (Value b)
    """  #228 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("CAST(", _expr(x).render(ctx), f" AS {sql_type})"), tp)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlCastAs)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _compared(x: SqlExpr[T.Any], op: PersistFilter, y: T.Any) -> SqlExpr[bool]:  #232 (line in Coconut source)
    _coconut_case_match_to_0 = op  #233 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, In):  #234 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, In, 'In', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #234 (line in Coconut source)
            _coconut_case_match_check_0 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
        return _coconut_tail_call_of(in_)(x, y)  #234 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #235 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NotIn):  #235 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #235 (line in Coconut source)
                _coconut_case_match_check_0 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #235 (line in Coconut source)
            return _coconut_tail_call_of(notIn)(x, y)  #235 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Eq):  #236 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #236 (line in Coconut source)
                _coconut_case_match_check_0 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(y, Nothing)):  #236 (line in Coconut source)
            _coconut_case_match_check_0 = False  #236 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                assert (isinstance)(y, Nothing)  #236 (line in Coconut source)
            return _coconut_tail_call_of(isNothing)(x)  #236 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ne):  #237 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #237 (line in Coconut source)
                _coconut_case_match_check_0 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(y, Nothing)):  #237 (line in Coconut source)
            _coconut_case_match_check_0 = False  #237 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                assert (isinstance)(y, Nothing)  #237 (line in Coconut source)
            return _coconut_tail_call_of(not_)(isNothing(x))  #237 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #238 (line in Coconut source)
        if TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #238 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ne):  #238 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #238 (line in Coconut source)
                _coconut_case_match_check_0 = True  #238 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #238 (line in Coconut source)
            return _coconut_tail_call_of(unsafeSqlBinOp)(" != ", x, y, bool)  #238 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        try: assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(In, 0)[0] or In, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn, _coconut.unhandled_data_type(Ne, 0)[0] or Ne))  #239 (line in Coconut source)
        finally: pass  #239 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(f" {showSqlFilter(op)} ", x, y, bool)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared)  #232 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _coconut_op_U26_U26_U2e(a: T.Any, b: T.Any) -> SqlExpr[bool]:  #242 (line in Coconut source)
    """
    (&&.) :: SqlExpr (Value Bool) -> SqlExpr (Value Bool) -> SqlExpr (Value Bool)
    -- (all of these operators have the same precedence, unlike Haskell's, so
    --  the comparisons on each side need parentheses)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" AND ", a, b, bool)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U2e)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _arithmetic(op: str, a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(op, a, b, _expr(a).tp)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #251 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _coconut_op_U2b_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #254 (line in Coconut source)
    """
    (+.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" + ", a, b)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2e)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _coconut_op_U2d_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #261 (line in Coconut source)
    """
    (-.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" - ", a, b)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U2e)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _coconut_op_U2a_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #268 (line in Coconut source)
    """
    (*.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" * ", a, b)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2e)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _coconut_op_U2f_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #275 (line in Coconut source)
    """
    (/.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    -- of integers, an integer
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" / ", a, b)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2e)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _coconut_op_U2b_U2b_U2e(a: T.Any, b: T.Any) -> SqlExpr[str]:  #283 (line in Coconut source)
    """
    (++.) :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value s)
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" || ", a, b, _expr(a).tp if (isinstance)(a, SqlExpr) else str)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2b_U2e)  #283 (line in Coconut source)


def not_(x: T.Any) -> SqlExpr[bool]:  #290 (line in Coconut source)
    """
    not_ :: SqlExpr (Value Bool) -> SqlExpr (Value Bool)
    """  #293 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("NOT ", _in_parens(_expr(x))(ctx), ""), bool, False)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #290 (line in Coconut source)


def between(x: T.Any, bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> SqlExpr[bool]:  #297 (line in Coconut source)
    """
    between :: PersistField a => SqlExpr (Value a) -> (SqlExpr (Value a), SqlExpr (Value a)) -> SqlExpr (Value Bool)
    """  #300 (line in Coconut source)
    low, high = bounds  #301 (line in Coconut source)
    render = _all_of(  #302 (line in Coconut source)
        " ", [_in_parens(_expr(x)), _raw("BETWEEN"), _in_parens(_expr(low)), _raw("AND"), _in_parens(_expr(high))])  #303 (line in Coconut source)
    return SqlExpr(render, bool, False)  #305 (line in Coconut source)


# NULL:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #297 (line in Coconut source)


def isNothing(x: T.Any) -> SqlExpr[bool]:  #311 (line in Coconut source)
    """
    isNothing :: PersistField typ => SqlExpr (Value (Maybe typ)) -> SqlExpr (Value Bool)
    -- x ==. nothing is the same
    """  #315 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " IS NULL"), bool, False)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNothing)  #311 (line in Coconut source)


isNothing_ = isNothing  #319 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def just(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #322 (line in Coconut source)
    """
    just :: SqlExpr (Value typ) -> SqlExpr (Value (Maybe typ))
    -- changes only the type
    """  #326 (line in Coconut source)
    found = _expr(x)  #327 (line in Coconut source)
    return _coconut_tail_call_of(found._replace)(tp=_maybe_type(found.tp))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #322 (line in Coconut source)


def joinV(x: SqlExpr[T.Any]) -> SqlExpr[T.Any]:  #331 (line in Coconut source)
    """
    joinV :: SqlExpr (Value (Maybe (Maybe typ))) -> SqlExpr (Value (Maybe typ))
    """  #334 (line in Coconut source)
    return x  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinV)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def withNonNull(x: SqlExpr[T.Any], func: _coconut.typing.Callable[[SqlExpr[T.Any]], SqlQuery[T.Any]]) -> SqlQuery[T.Any]:  #338 (line in Coconut source)
    """
    withNonNull :: SqlExpr (Value (Maybe typ)) -> (SqlExpr (Value typ) -> SqlQuery a) -> SqlQuery a
    -- only the rows where x isn't null, for which it has a type without a Maybe
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(where_(not_(isNothing(x))), func(x._replace(tp=_not_null(x.tp))))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonNull)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def coalesce(xs: _coconut.typing.Sequence[T.Any]) -> SqlExpr[T.Any]:  #346 (line in Coconut source)
    """
    coalesce :: PersistField a => [SqlExpr (Value (Maybe a))] -> SqlExpr (Value (Maybe a))
    -- the first that isn't null
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COALESCE", *xs, tp=_expr(xs[0]).tp)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coalesce)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def coalesceDefault(xs: _coconut.typing.Sequence[T.Any], default: T.Any) -> SqlExpr[T.Any]:  #354 (line in Coconut source)
    """
    coalesceDefault :: PersistField a => [SqlExpr (Value (Maybe a))] -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COALESCE", *xs, default, tp=_not_null(_expr(xs[0]).tp))  #358 (line in Coconut source)


# Functions:


#: countRows :: Num a => SqlExpr (Value a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(coalesceDefault)  #354 (line in Coconut source)


countRows: SqlExpr[int] = SqlExpr(_raw("COUNT(*)"), int)  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def count(x: T.Any) -> SqlExpr[int]:  #368 (line in Coconut source)
    """
    count :: Num a => SqlExpr (Value typ) -> SqlExpr (Value a)
    -- how many aren't null
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COUNT", x, tp=int)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #368 (line in Coconut source)


def countDistinct(x: T.Any) -> SqlExpr[int]:  #376 (line in Coconut source)
    """
    countDistinct :: Num a => SqlExpr (Value typ) -> SqlExpr (Value a)
    """  #379 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("COUNT(DISTINCT ", _expr(x).render(ctx), ")"), int)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countDistinct)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _aggregate(name: str, x: T.Any) -> SqlExpr[T.Any]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)(name, x, tp=_maybe_type(_expr(x).tp))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aggregate)  #383 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def sum_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #386 (line in Coconut source)
    """
    sum_ :: (PersistField a, PersistField b) => SqlExpr (Value a) -> SqlExpr (Value (Maybe b))
    -- Nothing if there aren't any rows
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("SUM", x)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def min_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #394 (line in Coconut source)
    """
    min_ :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe a))
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("MIN", x)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min_)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def max_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #401 (line in Coconut source)
    """
    max_ :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe a))
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("MAX", x)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max_)  #401 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def avg_(x: T.Any) -> SqlExpr[Maybe[float]]:  #408 (line in Coconut source)
    """
    avg_ :: (PersistField a, PersistField b) => SqlExpr (Value a) -> SqlExpr (Value (Maybe b))
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("AVG", x, tp=Maybe[float])  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avg_)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def round_(x: T.Any) -> SqlExpr[float]:  #415 (line in Coconut source)
    """
    round_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("ROUND", x, tp=float)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round_)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def ceiling_(x: T.Any) -> SqlExpr[float]:  #422 (line in Coconut source)
    """
    ceiling_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("CEILING", x, tp=float)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling_)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def floor_(x: T.Any) -> SqlExpr[float]:  #429 (line in Coconut source)
    """
    floor_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("FLOOR", x, tp=float)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor_)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def castNum(x: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #436 (line in Coconut source)
    """
    castNum :: (Num a, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    -- changes only the type, to int or float
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(_expr(x)._replace)(tp=tp)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castNum)  #436 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def castString(x: T.Any, tp: T.Any=str) -> SqlExpr[T.Any]:  #444 (line in Coconut source)
    """
    castString :: (SqlString s, SqlString r) => SqlExpr (Value s) -> SqlExpr (Value r)
    -- changes only the type
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(_expr(x)._replace)(tp=tp)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castString)  #444 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _of_text(name: str, x: T.Any) -> SqlExpr[str]:  #452 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)(name, x, tp=_expr(x).tp)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_text)  #452 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def lower_(x: T.Any) -> SqlExpr[str]:  #455 (line in Coconut source)
    """
    lower_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("LOWER", x)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lower_)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def upper_(x: T.Any) -> SqlExpr[str]:  #462 (line in Coconut source)
    """
    upper_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("UPPER", x)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upper_)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def trim_(x: T.Any) -> SqlExpr[str]:  #469 (line in Coconut source)
    """
    trim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("TRIM", x)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim_)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def ltrim_(x: T.Any) -> SqlExpr[str]:  #476 (line in Coconut source)
    """
    ltrim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("LTRIM", x)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ltrim_)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def rtrim_(x: T.Any) -> SqlExpr[str]:  #483 (line in Coconut source)
    """
    rtrim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("RTRIM", x)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rtrim_)  #483 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def length_(x: T.Any) -> SqlExpr[int]:  #490 (line in Coconut source)
    """
    length_ :: (SqlString s, Num a) => SqlExpr (Value s) -> SqlExpr (Value a)
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("LENGTH", x, tp=int)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length_)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def like(x: T.Any, pattern: T.Any) -> SqlExpr[bool]:  #497 (line in Coconut source)
    """
    like :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value Bool)
    -- like(p.name, wild ++. "ohn" ++. wild), or like(p.name, "%ohn%")
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" LIKE ", x, pattern, bool)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(like)  #497 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def ilike(x: T.Any, pattern: T.Any) -> SqlExpr[bool]:  #505 (line in Coconut source)
    """
    ilike :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value Bool)
    -- like, but ignoring case
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(like)(lower_(x), lower_(pattern))  #510 (line in Coconut source)


#: (%) :: SqlString s => SqlExpr (Value s)
#: -- anything, in a pattern for like
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ilike)  #505 (line in Coconut source)


wild: SqlExpr[str] = SqlExpr(_raw("'%'"), str)  #515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)


def concat_(xs: _coconut.typing.Sequence[T.Any]) -> SqlExpr[str]:  #518 (line in Coconut source)
    """
    concat_ :: SqlString s => [SqlExpr (Value s)] -> SqlExpr (Value s)
    """  #521 (line in Coconut source)
    return reduce((_coconut_op_U2b_U2b_U2e), xs)  #522 (line in Coconut source)


# CASE:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat_)  #518 (line in Coconut source)


def when_(cond: T.Any, result: T.Any) -> (_coconut.typing.Tuple[SqlExpr[bool], SqlExpr[T.Any]]):  #528 (line in Coconut source)
    """
    when_ :: SqlExpr (Value Bool) -> () -> SqlExpr a -> (SqlExpr (Value Bool), SqlExpr a)
    -- (its then_ isn't needed)
    """  #532 (line in Coconut source)
    return (_expr(cond), _expr(result))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(when_)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def else_(x: T.Any) -> SqlExpr[T.Any]:  #536 (line in Coconut source)
    """
    else_ :: expr a -> expr a
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(_expr)(x)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(else_)  #536 (line in Coconut source)


def case_(cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])], otherwise: T.Any) -> SqlExpr[T.Any]:  #543 (line in Coconut source)
    """
    case_ :: PersistField a => [(SqlExpr (Value Bool), SqlExpr (Value a))] -> SqlExpr (Value a) -> SqlExpr (Value a)
    -- case_([(p.age <. 18, "child")], "adult")
    """  #547 (line in Coconut source)
    parts = [part for cond, result in cases for part in (  #548 (line in Coconut source)
        _raw("WHEN"), _in_parens(_expr(cond)), _raw("THEN"), _in_parens(_expr(result)))]  #549 (line in Coconut source)
    return SqlExpr(  #551 (line in Coconut source)
        _all_of(" ", [_raw("CASE"), *parts, _raw("ELSE"), _in_parens(_expr(otherwise)), _raw("END")]),  #552 (line in Coconut source)
        _expr(cases[0][1]).tp if cases else _expr(otherwise).tp)  #553 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_)  #543 (line in Coconut source)


class _Parts(_coconut.typing.NamedTuple("_Parts", [("from_", 'T.Tuple[Render, ...]'), ("where_", 'T.Tuple[SqlExpr[bool], ...]'), ("group_by", 'T.Tuple[Render, ...]'), ("having", 'T.Tuple[SqlExpr[bool], ...]'), ("order_by", 'T.Tuple[Render, ...]'), ("limit", 'int'), ("offset", 'int'), ("distinct", 'bool'), ("sets", 'T.Tuple[Update[T.Any], ...]'), ("ctes", 'T.Tuple[Render, ...]'), ("recursive", 'bool'), ("used", 'frozenset[str]')])):  #560 (line in Coconut source)
    """The clauses of a query so far, and the names that its tables have."""  #574 (line in Coconut source)


#: newtype SqlQuery a
#: -- a Monad, whose actions add clauses to a query
    __slots__ = ()  #560 (line in Coconut source)
    _coconut_is_data = True  #560 (line in Coconut source)
    __match_args__ = ('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'used')  #560 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #560 (line in Coconut source)
    def __eq__(self, other):  #560 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #560 (line in Coconut source)
    def __hash__(self):  #560 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        from_: T.Tuple[Render, ...]  #560 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]  #560 (line in Coconut source)
        group_by: T.Tuple[Render, ...]  #560 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]  #560 (line in Coconut source)
        order_by: T.Tuple[Render, ...]  #560 (line in Coconut source)
        limit: int  #560 (line in Coconut source)
        offset: int  #560 (line in Coconut source)
        distinct: bool  #560 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]  #560 (line in Coconut source)
        ctes: T.Tuple[Render, ...]  #560 (line in Coconut source)
        recursive: bool  #560 (line in Coconut source)
        used: frozenset[str]  #560 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #560 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #560 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #560 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #560 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #560 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, used,) = _coconut.data_field_getters(12)  #560 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #560 (line in Coconut source)
    def __new__(cls,  #560 (line in Coconut source)
        from_: T.Tuple[Render, ...]=(),  #561 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]=(),  #562 (line in Coconut source)
        group_by: T.Tuple[Render, ...]=(),  #563 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]=(),  #564 (line in Coconut source)
        order_by: T.Tuple[Render, ...]=(),  #565 (line in Coconut source)
        limit: int=0,  #566 (line in Coconut source)
        offset: int=0,  #567 (line in Coconut source)
        distinct: bool=False,  #568 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]=(),  #569 (line in Coconut source)
        ctes: T.Tuple[Render, ...]=(),  #570 (line in Coconut source)
        recursive: bool=False,  #571 (line in Coconut source)
        used: frozenset[str]=frozenset()):  #572 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, used))  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #560 (line in Coconut source)
        _field_defaults = {"from_": __new__.__defaults__[0], "where_": __new__.__defaults__[1], "group_by": __new__.__defaults__[2], "having": __new__.__defaults__[3], "order_by": __new__.__defaults__[4], "limit": __new__.__defaults__[5], "offset": __new__.__defaults__[6], "distinct": __new__.__defaults__[7], "sets": __new__.__defaults__[8], "ctes": __new__.__defaults__[9], "recursive": __new__.__defaults__[10], "used": __new__.__defaults__[11]}  #560 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'used'))  #560 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #579 (line in Coconut source)
if TYPE_CHECKING:  #579 (line in Coconut source)
    SqlQuery = _coconut.TypeAliasType("SqlQuery", 'State[_Parts, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #579 (line in Coconut source)
else:  #579 (line in Coconut source)
    SqlQuery = _coconut_type_alias('SqlQuery', 'State[_Parts, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #579 (line in Coconut source)



# (a query that's only pure(...) isn't a State until it's used)
_QUERIES = (State, Pure)  #583 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _add(**new: T.Tuple[T.Any, ...]) -> SqlQuery[Unit]:  #586 (line in Coconut source)
    """Adds to some of the clauses."""  #587 (line in Coconut source)
    @_coconut_tco  #588 (line in Coconut source)
    def _coconut_lambda_1(parts: _Parts):  #588 (line in Coconut source)
        return _coconut_tail_call_of(parts._replace)(**{name: getattr(parts, name) + xs for name, xs in new.items()})  #588 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_Parts": lambda: _Parts})  #588 (line in Coconut source)



    return _coconut_tail_call_of(modify)((_coconut_lambda_1))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #586 (line in Coconut source)


def _condition(x: T.Any) -> SqlExpr[bool]:  #591 (line in Coconut source)
    if not (isinstance)(x, SqlExpr):  #592 (line in Coconut source)
        raise TypeError(f"a condition of a query should be an SqlExpr, not {x!r} (compare with ==., rather than ==)")  #593 (line in Coconut source)
    return x  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condition)  #591 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def where_(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #597 (line in Coconut source)
    """
    where_ :: SqlExpr (Value Bool) -> SqlQuery ()
    -- only the rows that every condition is true of
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(_add)(where_=tuple(map(_condition, conds)))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_)  #597 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def groupBy(*exprs: T.Any) -> SqlQuery[Unit]:  #605 (line in Coconut source)
    """
    groupBy :: ToSomeValues a => a -> SqlQuery ()
    -- one result for all the rows with the same values (or tables' keys)
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(_add)(group_by=tuple((_group_key(x) for x in exprs)))  #610 (line in Coconut source)


#: groupBy_ :: ToSomeValues a => a -> SqlQuery ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #605 (line in Coconut source)


groupBy_ = groupBy  #614 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _group_key(x: T.Any) -> Render:  #617 (line in Coconut source)
    if (isinstance)(x, EntityRef):  #620 (line in Coconut source)
        return _coconut_tail_call_of(_all_of)(", ", [  #618 (line in Coconut source)
            _column(x._alias, x._prefix + field.fieldDB) for field in getEntityKeyFields(entityDef(x._entity))])  #619 (line in Coconut source)
    return _expr(x).render  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_key)  #617 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def having(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #623 (line in Coconut source)
    """
    having :: SqlExpr (Value Bool) -> SqlQuery ()
    -- where_, but of the groups that groupBy makes
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(_add)(having=tuple(map(_condition, conds)))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(having)  #623 (line in Coconut source)


class OrderBy(_coconut.typing.NamedTuple("OrderBy", [("render", 'Render')])):  #631 (line in Coconut source)
    """
    type OrderBy
    """  #634 (line in Coconut source)


    __slots__ = ()  #631 (line in Coconut source)
    _coconut_is_data = True  #631 (line in Coconut source)
    __match_args__ = ('render',)  #631 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #631 (line in Coconut source)
    def __eq__(self, other):  #631 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #631 (line in Coconut source)
    def __hash__(self):  #631 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #631 (line in Coconut source)
    if not TYPE_CHECKING:  #631 (line in Coconut source)
        render: Render  #631 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #631 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #631 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #631 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #631 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #631 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render,) = _coconut.data_field_getters(1)  #631 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #631 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render',))  #631 (line in Coconut source)

def asc(x: T.Any) -> OrderBy:  #637 (line in Coconut source)
    """
    asc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #640 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " ASC"))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asc)  #637 (line in Coconut source)


def desc(x: T.Any) -> OrderBy:  #644 (line in Coconut source)
    """
    desc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #647 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " DESC"))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def orderBy(orders: _coconut.typing.Sequence[OrderBy]) -> SqlQuery[Unit]:  #651 (line in Coconut source)
    """
    orderBy :: [SqlExpr OrderBy] -> SqlQuery ()
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(_add)(order_by=tuple(map((((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render"))), orders)))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderBy)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def limit(n: int) -> SqlQuery[Unit]:  #658 (line in Coconut source)
    """
    limit :: Int64 -> SqlQuery ()
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", limit=n))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #658 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def offset(n: int) -> SqlQuery[Unit]:  #665 (line in Coconut source)
    """
    offset :: Int64 -> SqlQuery ()
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", offset=n))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offset)  #665 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #672 (line in Coconut source)

@_coconut_tco  #672 (line in Coconut source)
def distinct(query: SqlQuery[_coconut_typevar_A_3]) -> SqlQuery[_coconut_typevar_A_3]:  #672 (line in Coconut source)
    """
    distinct :: SqlQuery a -> SqlQuery a
    -- without results that are the same as another
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(query.__bind__)(lambda result: modify(((lambda _coconut_obj: _coconut_obj._replace(distinct=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", distinct=True))).__fmap__(const(result)))  #677 (line in Coconut source)


# Tables, and joining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #672 (line in Coconut source)


class From(_coconut.typing.NamedTuple("From", [("run", 'SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]'), ("is_join", 'bool')])):  #683 (line in Coconut source)
    """
    newtype From a
    -- what a query's rows are from: what each of its tables or subqueries is
    --  to the rest of the query, and how it's written
    """  #688 (line in Coconut source)


    __slots__ = ()  #683 (line in Coconut source)
    _coconut_is_data = True  #683 (line in Coconut source)
    __match_args__ = ('run', 'is_join')  #683 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #683 (line in Coconut source)
    def __eq__(self, other):  #683 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #683 (line in Coconut source)
    def __hash__(self):  #683 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #683 (line in Coconut source)
    if not TYPE_CHECKING:  #683 (line in Coconut source)
        run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]  #683 (line in Coconut source)
        is_join: bool  #683 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #683 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #683 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #683 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #683 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #683 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, is_join,) = _coconut.data_field_getters(2)  #683 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #683 (line in Coconut source)
    def __new__(cls, run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])], is_join: bool=False):  #683 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, is_join))  #683 (line in Coconut source)
    if not TYPE_CHECKING:  #683 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #683 (line in Coconut source)
        _field_defaults = {"is_join": __new__.__defaults__[0]}  #683 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'is_join'))  #683 (line in Coconut source)

class Join(_coconut.typing.NamedTuple("Join", [("kind", 'str'), ("left", 'From'), ("right", 'From'), ("left_null", 'bool'), ("right_null", 'bool')])):  #691 (line in Coconut source)
    """
    data InnerJoin a b, data LeftOuterJoin a b, …
    -- a join, which needs `on` to be a From
    """  #695 (line in Coconut source)


    __slots__ = ()  #691 (line in Coconut source)
    _coconut_is_data = True  #691 (line in Coconut source)
    __match_args__ = ('kind', 'left', 'right', 'left_null', 'right_null')  #691 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #691 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #691 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #691 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #691 (line in Coconut source)
    def __eq__(self, other):  #691 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #691 (line in Coconut source)
    def __hash__(self):  #691 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #691 (line in Coconut source)
    if not TYPE_CHECKING:  #691 (line in Coconut source)
        kind: str  #691 (line in Coconut source)
        left: From  #691 (line in Coconut source)
        right: From  #691 (line in Coconut source)
        left_null: bool  #691 (line in Coconut source)
        right_null: bool  #691 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #691 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #691 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #691 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #691 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #691 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, left, right, left_null, right_null,) = _coconut.data_field_getters(5)  #691 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #691 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'left', 'right', 'left_null', 'right_null'))  #691 (line in Coconut source)

class OnClauseWithoutMatchingJoinException(Exception):  #698 (line in Coconut source)
    """
    data OnClauseWithoutMatchingJoinException = OnClauseWithoutMatchingJoinException String
    """  #701 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def _new_name(base: str) -> SqlQuery[str]:  #704 (line in Coconut source)
    """A name that no other table of the query has: person, then person2, person3, ..."""  #705 (line in Coconut source)

    def pick(parts: _Parts) -> (_coconut.typing.Tuple[str, _Parts]):  #707 (line in Coconut source)
        name = next((name for name in _names_like(base) if name not in parts.used))  #708 (line in Coconut source)
        return (name, parts._replace(used=parts.used | {name}))  #709 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"_Parts": lambda: _Parts, "_coconut": lambda: _coconut, "str": lambda: str})  #707 (line in Coconut source)


    return _coconut_tail_call_of(state)(pick)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #704 (line in Coconut source)


def _names_like(base: str) -> _coconut.typing.Iterable[str]:  #714 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (base,), lambda: map((lambda n: base + str(n)), iterate((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2)))))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_like)  #714 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #717 (line in Coconut source)

def table(entity: type[_coconut_typevar_R_2]) -> From:  #717 (line in Coconut source)
    """
    table :: PersistEntity ent => From (SqlExpr (Entity ent))
    """  #720 (line in Coconut source)
    name = entityDef(entity).entityDB  #721 (line in Coconut source)

    def written(alias: str) -> Render:  #723 (line in Coconut source)
        return (lambda ctx: (ctx.conn.connEscape(name) + ("" if alias == name else f" AS {ctx.conn.connEscape(alias)}"), []))  #724 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(written, None, lambda: {"str": lambda: str, "Render": lambda: Render})  #723 (line in Coconut source)


    return From(_new_name(name).__fmap__(lambda alias: ((EntityRef(entity, alias),), written(alias))))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #717 (line in Coconut source)


if TYPE_CHECKING:  #730 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def _as_from(source: T.Any) -> From:  #730 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #730 (line in Coconut source)

        if _coconut.isinstance(source, From):  #733 (line in Coconut source)
            _coconut_case_source_0 = source  #733 (line in Coconut source)
            return _coconut_case_source_0  #733 (line in Coconut source)
        if _coconut.isinstance(source, Join):  #734 (line in Coconut source)
            kind = source.kind  #734 (line in Coconut source)
            raise OnClauseWithoutMatchingJoinException(f"a {kind} needs a condition: use `on`")  #735 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #736 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_3):  #736 (line in Coconut source)
            _coconut_case_source_1 = source  #736 (line in Coconut source)
            return table(_coconut_case_source_1)  #736 (line in Coconut source)
        _coconut_case_item_1 = source  #737 (line in Coconut source)
        if _coconut.bool():  #737 (line in Coconut source)
            _coconut_case_source_2 = _coconut_sentinel  #737 (line in Coconut source)
            return selectQuery(_coconut_case_source_2)  #737 (line in Coconut source)
        _coconut_case_source_3 = _coconut_sentinel  #738 (line in Coconut source)
        raise TypeError(f"not something to select from: {_coconut_case_source_3!r}")  #739 (line in Coconut source)


else:  #730 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'From'})  #731 (line in Coconut source)
    def _as_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #730 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #730 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #730 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #730 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #730 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #730 (line in Coconut source)
        if not _coconut_match_check_2:  #733 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #733 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #733 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #733 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, From):  #733 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_15  #733 (line in Coconut source)
                    if not _coconut_match_kwargs:  #733 (line in Coconut source)
                        _coconut_match_check_2 = True  #733 (line in Coconut source)
            if _coconut_match_check_2:  #733 (line in Coconut source)
                source = _coconut_match_set_name_source  #733 (line in Coconut source)

                return source  #733 (line in Coconut source)

        if not _coconut_match_check_2:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #734 (line in Coconut source)
            if _coconut_match_args_len == 1:  #734 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #734 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Join):  #734 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Join and _coconut.len(_coconut_match_temp_16) == 5 else _coconut_match_data_fields(_coconut_match_temp_16, Join, 'Join', 5)  #734 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #734 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_17[0]  #734 (line in Coconut source)
                        if not _coconut_match_kwargs:  #734 (line in Coconut source)
                            _coconut_match_check_2 = True  #734 (line in Coconut source)
            if _coconut_match_check_2:  #734 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #734 (line in Coconut source)

                raise OnClauseWithoutMatchingJoinException(f"a {kind} needs a condition: use `on`")  #735 (line in Coconut source)

        if not _coconut_match_check_2:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #736 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #736 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #736 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, type):  #736 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_18  #736 (line in Coconut source)
                    if not _coconut_match_kwargs:  #736 (line in Coconut source)
                        _coconut_match_check_2 = True  #736 (line in Coconut source)
            if _coconut_match_check_2:  #736 (line in Coconut source)
                source = _coconut_match_set_name_source  #736 (line in Coconut source)

                return _coconut_tail_call_of(table)(source)  #736 (line in Coconut source)

        if not _coconut_match_check_2:  #737 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #737 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #737 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, (*_QUERIES, SetOperation)):  #737 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_19  #737 (line in Coconut source)
                    if not _coconut_match_kwargs:  #737 (line in Coconut source)
                        _coconut_match_check_2 = True  #737 (line in Coconut source)
            if _coconut_match_check_2:  #737 (line in Coconut source)
                source = _coconut_match_set_name_source  #737 (line in Coconut source)

                return _coconut_tail_call_of(selectQuery)(source)  #737 (line in Coconut source)

        if not _coconut_match_check_2:  #738 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #738 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #738 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_20  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_2 = True  #738 (line in Coconut source)
            if _coconut_match_check_2:  #738 (line in Coconut source)
                source = _coconut_match_set_name_source  #738 (line in Coconut source)

                raise TypeError(f"not something to select from: {source!r}")  #739 (line in Coconut source)



        if _coconut_match_check_2 is False:  #730 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_from:', _coconut_match_args, _coconut_match_kwargs)  #730 (line in Coconut source)




@_coconut_tco  #742 (line in Coconut source)
def from_(source: T.Any) -> SqlQuery[T.Any]:  #742 (line in Coconut source)
    """
    from :: ToFrom a a' => a -> SqlQuery a'
    -- from_(table(Person)), or from_(Person), is the table; from_ of a join
    --  is a tuple of the tables; and a query can be from another query. It
    --  can be used more than once, for every combination of their rows
    """  #748 (line in Coconut source)
    if TYPE_CHECKING:  #749 (line in Coconut source)
        _coconut_lambda_2 = (  #750 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #749 (line in Coconut source)
            _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #750 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #749 (line in Coconut source)
    else:  #749 (line in Coconut source)
        @_coconut_tco  #749 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #749 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #749 (line in Coconut source)
            _coconut_match_check_3 = False  #749 (line in Coconut source)
            if TYPE_CHECKING:  #749 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #749 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #749 (line in Coconut source)
                refs = _coconut_sentinel  #749 (line in Coconut source)
                render = _coconut_sentinel  #749 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #750 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #749 (line in Coconut source)
            if _coconut_match_args_len == 1:  #749 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #749 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #749 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_21[0]  #749 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_21[1]  #749 (line in Coconut source)
                    if not _coconut_match_kwargs:  #749 (line in Coconut source)
                        _coconut_match_check_3 = True  #749 (line in Coconut source)
            if _coconut_match_check_3:  #749 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #749 (line in Coconut source)
                render = _coconut_match_set_name_render  #749 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #749 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_as_from(source).run.__bind__(def ((refs, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #749 (line in Coconut source)
            if _coconut_match_check_3 is False:  #749 (line in Coconut source)
                raise _coconut_FunctionMatchError('_as_from(source).run.__bind__(def ((refs, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #749 (line in Coconut source)
            return _coconut_tail_call_of(_add(from_=(render,)).__fmap__)(const(refs[0] if len(refs) == 1 else refs))  #750 (line in Coconut source)

    return _coconut_tail_call_of(_as_from(source).run.__bind__)(((lambda _coconut_lambda_arg_0: ([((  #749 (line in Coconut source)
        _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #750 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_)  #742 (line in Coconut source)


def _joined_with(kind: str, left_null: bool=False, right_null: bool=False) -> _coconut.typing.Callable[[T.Any, T.Any], Join]:  #754 (line in Coconut source)
    return lambda a, b: Join(kind, _as_from(a), _as_from(b), left_null, right_null)  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_with)  #754 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def innerJoin(a: T.Any, b: T.Any) -> Join:  #758 (line in Coconut source)
    """
    innerJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& b') -> SqlExpr (Value Bool)) -> From (a' :& b')
    -- table(Person) `innerJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId)
    -- to join more, go on in the same way, and each `on` gets all of the tables so far
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("INNER JOIN"))(a, b)  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoin)  #758 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def leftJoin(a: T.Any, b: T.Any) -> Join:  #767 (line in Coconut source)
    """
    leftJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (a' :& Maybe b')
    -- also has the rows of a with no match in b, for which b is Nothing
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("LEFT OUTER JOIN", right_null=True))(a, b)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoin)  #767 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def rightJoin(a: T.Any, b: T.Any) -> Join:  #775 (line in Coconut source)
    """
    rightJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& b')
    -- (SQLite has this and fullOuterJoin from 3.39 on)
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("RIGHT OUTER JOIN", left_null=True))(a, b)  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightJoin)  #775 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def fullOuterJoin(a: T.Any, b: T.Any) -> Join:  #783 (line in Coconut source)
    """
    fullOuterJoin ::
        (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& Maybe b')
    """  #787 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("FULL OUTER JOIN", left_null=True, right_null=True))(a, b)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOuterJoin)  #783 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def crossJoin(a: T.Any, b: T.Any) -> From:  #791 (line in Coconut source)
    """
    crossJoin :: (ToFrom a a', ToFrom b b') => a -> b -> From (a' :& b')
    -- every combination of their rows, so it doesn't need `on`
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(_join)(_joined_with("CROSS JOIN")(a, b), const(nothing))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoin)  #791 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def on(join: Join, cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> From:  #799 (line in Coconut source)
    """
    on :: ToFrom a a' => a -> (b -> SqlExpr (Value Bool)) -> (a, b -> SqlExpr (Value Bool))
    -- which rows go together: a function of a tuple of the tables
    """  #803 (line in Coconut source)
    if not (isinstance)(join, Join):  #804 (line in Coconut source)
        raise OnClauseWithoutMatchingJoinException(f"on needs a join before it, not {join!r}")  #805 (line in Coconut source)
    return _coconut_tail_call_of(_join)(join, lambda refs: Just(_condition(cond(refs))))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #799 (line in Coconut source)


def _join(join: Join, cond: _coconut.typing.Callable[[T.Any], Maybe[SqlExpr[bool]]]) -> From:  #809 (line in Coconut source)
    def both(  #810 (line in Coconut source)
        left: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]), right: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])) -> (  #811 (line in Coconut source)
        _coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]):  #812 (line in Coconut source)
        refs = tuple(map(_nullable, left[0])) if join.left_null else left[0]  #813 (line in Coconut source)
        other_refs = tuple(map(_nullable, right[0])) if join.right_null else right[0]  #814 (line in Coconut source)
        found = cond(refs + other_refs)  #815 (line in Coconut source)

        @_coconut_tco  #817 (line in Coconut source)
        def render(ctx: Context) -> Clause:  #817 (line in Coconut source)
            return _coconut_tail_call_of(_joined)("", [  #817 (line in Coconut source)
                left[1](ctx),  #818 (line in Coconut source)
                (f" {join.kind} ", []),  #819 (line in Coconut source)
                _around("(", right[1](ctx), ")") if join.right.is_join else right[1](ctx),  #820 (line in Coconut source)
                *([_around(" ON ", found.x.render(ctx), ""),] if (isinstance)(found, Just) else [])])  #821 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #817 (line in Coconut source)


        return (refs + other_refs, render)  #824 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Render": lambda: Render})  #810 (line in Coconut source)


    return From(join.left.run.__bind__(lambda left: join.right.run.__fmap__(lambda right: both(left, right))), True)  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #809 (line in Coconut source)


if TYPE_CHECKING:  #829 (line in Coconut source)
    @_coconut_tco  #829 (line in Coconut source)
    def _nullable(x: T.Any) -> T.Any:  #829 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #829 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #832 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #832 (line in Coconut source)
            _coconut_case_x_8 = x  #832 (line in Coconut source)
            return EntityRef(_coconut_case_x_8._entity, _coconut_case_x_8._alias, _coconut_case_x_8._prefix, True)  #832 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #833 (line in Coconut source)
            _coconut_case_x_9 = x  #833 (line in Coconut source)
            return just(_coconut_case_x_9)  #833 (line in Coconut source)
        return tuple(map(_nullable, x))  #834 (line in Coconut source)


# Results:


else:  #829 (line in Coconut source)
    @_coconut_tco  #829 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #830 (line in Coconut source)
    def _nullable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #829 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #829 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #829 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #829 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #829 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #829 (line in Coconut source)
        if not _coconut_match_check_4:  #832 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #832 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #832 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #832 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, EntityRef):  #832 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #832 (line in Coconut source)
                    if not _coconut_match_kwargs:  #832 (line in Coconut source)
                        _coconut_match_check_4 = True  #832 (line in Coconut source)
            if _coconut_match_check_4:  #832 (line in Coconut source)
                x = _coconut_match_set_name_x  #832 (line in Coconut source)

                return EntityRef(x._entity, x._alias, x._prefix, True)  #832 (line in Coconut source)

        if not _coconut_match_check_4:  #833 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #833 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #833 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #833 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, SqlExpr):  #833 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #833 (line in Coconut source)
                    if not _coconut_match_kwargs:  #833 (line in Coconut source)
                        _coconut_match_check_4 = True  #833 (line in Coconut source)
            if _coconut_match_check_4:  #833 (line in Coconut source)
                x = _coconut_match_set_name_x  #833 (line in Coconut source)

                return _coconut_tail_call_of(just)(x)  #833 (line in Coconut source)

        if not _coconut_match_check_4:  #834 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #834 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #834 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #834 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #834 (line in Coconut source)
                if not _coconut_match_kwargs:  #834 (line in Coconut source)
                    _coconut_match_check_4 = True  #834 (line in Coconut source)
            if _coconut_match_check_4:  #834 (line in Coconut source)
                x = _coconut_match_set_name_x  #834 (line in Coconut source)

                return tuple(map(_nullable, x))  #834 (line in Coconut source)






        if _coconut_match_check_4 is False:  #829 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nullable:', _coconut_match_args, _coconut_match_kwargs)  #829 (line in Coconut source)




if TYPE_CHECKING:  #840 (line in Coconut source)
    @_coconut_tco  #840 (line in Coconut source)
    def _columns(x: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #840 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #840 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #843 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #844 (line in Coconut source)
            _coconut_case_x_10 = x  #844 (line in Coconut source)
            return [(field.fieldDB, _column(_coconut_case_x_10._alias, _coconut_case_x_10._prefix + field.fieldDB))  #844 (line in Coconut source)
                for field in keyAndEntityFields(entityDef(_coconut_case_x_10._entity))]  #845 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #847 (line in Coconut source)
            _coconut_case_x_11 = x  #847 (line in Coconut source)
            return [("", _coconut_case_x_11.render),]  #847 (line in Coconut source)
        _coconut_case_x_12 = x  #848 (line in Coconut source)
        if type(_coconut_case_x_12) in (tuple, list):  #848 (line in Coconut source)
            return [column for y in _coconut_case_x_12 for column in _columns(y)]  #848 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #849 (line in Coconut source)
        return _columns(val(_coconut_case_x_13))  #849 (line in Coconut source)


else:  #840 (line in Coconut source)
    @_coconut_tco  #840 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[str, Render])]'})  #841 (line in Coconut source)
    def _columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #840 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #840 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #840 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #840 (line in Coconut source)
        while True:  #840 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #840 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #840 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #840 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #840 (line in Coconut source)
            if not _coconut_match_check_5:  #843 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #843 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #843 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #843 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, EntityRef):  #843 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #843 (line in Coconut source)
                        if not _coconut_match_kwargs:  #843 (line in Coconut source)
                            _coconut_match_check_5 = True  #843 (line in Coconut source)
                if _coconut_match_check_5:  #843 (line in Coconut source)
                    x = _coconut_match_set_name_x  #843 (line in Coconut source)

                    return [(field.fieldDB, _column(x._alias, x._prefix + field.fieldDB))  #844 (line in Coconut source)
                        for field in keyAndEntityFields(entityDef(x._entity))]  #845 (line in Coconut source)

            if not _coconut_match_check_5:  #847 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #847 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #847 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #847 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, SqlExpr):  #847 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #847 (line in Coconut source)
                        if not _coconut_match_kwargs:  #847 (line in Coconut source)
                            _coconut_match_check_5 = True  #847 (line in Coconut source)
                if _coconut_match_check_5:  #847 (line in Coconut source)
                    x = _coconut_match_set_name_x  #847 (line in Coconut source)

                    return [("", x.render),]  #847 (line in Coconut source)

            if not _coconut_match_check_5:  #848 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #848 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #848 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #848 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #848 (line in Coconut source)
                    if not _coconut_match_kwargs:  #848 (line in Coconut source)
                        _coconut_match_check_5 = True  #848 (line in Coconut source)
                if _coconut_match_check_5:  #848 (line in Coconut source)
                    x = _coconut_match_set_name_x  #848 (line in Coconut source)
                    if type(x) in (tuple, list):  #848 (line in Coconut source)

                        return [column for y in x for column in _columns(y)]  #848 (line in Coconut source)
                    else:  #848 (line in Coconut source)
                        _coconut_match_check_5 = False  #848 (line in Coconut source)

            if not _coconut_match_check_5:  #849 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #849 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #849 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #849 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #849 (line in Coconut source)
                    if not _coconut_match_kwargs:  #849 (line in Coconut source)
                        _coconut_match_check_5 = True  #849 (line in Coconut source)
                if _coconut_match_check_5:  #849 (line in Coconut source)
                    x = _coconut_match_set_name_x  #849 (line in Coconut source)

                    try:  #849 (line in Coconut source)
                        _coconut_tre_check_0 = _columns is _coconut_recursive_func_0  #849 (line in Coconut source)
                    except _coconut.NameError:  #849 (line in Coconut source)
                        _coconut_tre_check_0 = False  #849 (line in Coconut source)
                    if _coconut_tre_check_0:  #849 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(val(x))  #849 (line in Coconut source)
                        continue  #849 (line in Coconut source)
                    else:  #849 (line in Coconut source)
                        return _coconut_tail_call_of(_columns)(val(x))  #849 (line in Coconut source)




            if _coconut_match_check_5 is False:  #840 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _columns:', _coconut_match_args, _coconut_match_kwargs)  #840 (line in Coconut source)
            return None  #840 (line in Coconut source)

    _coconut_recursive_func_0 = _columns  #840 (line in Coconut source)



if TYPE_CHECKING:  #852 (line in Coconut source)
    @_coconut_tco  #852 (line in Coconut source)
    def _row_type(x: T.Any) -> RowType:  #852 (line in Coconut source)
        """How the columns of a query's result are read back."""  #852 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #855 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #855 (line in Coconut source)
            _coconut_case_x_14 = x  #855 (line in Coconut source)
            return rowType(Maybe[Entity[_coconut_case_x_14._entity]] if _coconut_case_x_14._nullable else Entity[_coconut_case_x_14._entity])  #855 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #856 (line in Coconut source)
            _coconut_case_x_15 = x  #856 (line in Coconut source)
            parser = persistParser(_coconut_case_x_15.tp)  #857 (line in Coconut source)
            return RowType(1, (), lambda row: parser(row[0]))  #858 (line in Coconut source)
        _coconut_case_x_16 = x  #859 (line in Coconut source)
        if type(_coconut_case_x_16) in (tuple, list):  #859 (line in Coconut source)
            return _tuple_type(list(map(_row_type, _coconut_case_x_16)))  #859 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #860 (line in Coconut source)
        return _row_type(val(_coconut_case_x_17))  #860 (line in Coconut source)


else:  #852 (line in Coconut source)
    @_coconut_tco  #852 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'RowType'})  #853 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #852 (line in Coconut source)
        """How the columns of a query's result are read back."""  #852 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #852 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #852 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #852 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #852 (line in Coconut source)
        if not _coconut_match_check_6:  #855 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #855 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #855 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #855 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, EntityRef):  #855 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #855 (line in Coconut source)
                    if not _coconut_match_kwargs:  #855 (line in Coconut source)
                        _coconut_match_check_6 = True  #855 (line in Coconut source)
            if _coconut_match_check_6:  #855 (line in Coconut source)
                x = _coconut_match_set_name_x  #855 (line in Coconut source)

                return _coconut_tail_call_of(rowType)(Maybe[Entity[x._entity]] if x._nullable else Entity[x._entity])  #855 (line in Coconut source)

        if not _coconut_match_check_6:  #856 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #856 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #856 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #856 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, SqlExpr):  #856 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #856 (line in Coconut source)
                    if not _coconut_match_kwargs:  #856 (line in Coconut source)
                        _coconut_match_check_6 = True  #856 (line in Coconut source)
            if _coconut_match_check_6:  #856 (line in Coconut source)
                x = _coconut_match_set_name_x  #856 (line in Coconut source)

                parser = persistParser(x.tp)  #857 (line in Coconut source)
                return _coconut_tail_call_of(RowType)(1, (), lambda row: parser(row[0]))  #858 (line in Coconut source)

        if not _coconut_match_check_6:  #859 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #859 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #859 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #859 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #859 (line in Coconut source)
                if not _coconut_match_kwargs:  #859 (line in Coconut source)
                    _coconut_match_check_6 = True  #859 (line in Coconut source)
            if _coconut_match_check_6:  #859 (line in Coconut source)
                x = _coconut_match_set_name_x  #859 (line in Coconut source)
                if type(x) in (tuple, list):  #859 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(_row_type, x)))  #859 (line in Coconut source)
                else:  #859 (line in Coconut source)
                    _coconut_match_check_6 = False  #859 (line in Coconut source)

        if not _coconut_match_check_6:  #860 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #860 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #860 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #860 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #860 (line in Coconut source)
                if not _coconut_match_kwargs:  #860 (line in Coconut source)
                    _coconut_match_check_6 = True  #860 (line in Coconut source)
            if _coconut_match_check_6:  #860 (line in Coconut source)
                x = _coconut_match_set_name_x  #860 (line in Coconut source)

                return _coconut_tail_call_of(_row_type)(val(x))  #860 (line in Coconut source)



        if _coconut_match_check_6 is False:  #852 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type:', _coconut_match_args, _coconut_match_kwargs)  #852 (line in Coconut source)




def _select_sql(parts: _Parts, columns: _coconut.typing.Sequence[Render], ctx: Context) -> Clause:  #863 (line in Coconut source)
    """A whole query, whose results are these columns."""  #864 (line in Coconut source)
    inner = Context(ctx.conn, ctx.used | parts.used)  #865 (line in Coconut source)

    def clause(name: str, sep: str, renders: _coconut.typing.Sequence[Render]) -> T.List[Clause]:  #867 (line in Coconut source)
        return [_around(name, _all_of(sep, renders)(inner), ""),] if renders else []  #868 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clause, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Render": lambda: Render, "T": lambda: T, "Clause": lambda: Clause})  #867 (line in Coconut source)


    sql, values = _joined("", [  #870 (line in Coconut source)
        *clause("WITH RECURSIVE " if parts.recursive else "WITH ", ", ", parts.ctes),  #871 (line in Coconut source)
        *([(" ", []),] if parts.ctes else []),  #872 (line in Coconut source)
        _around(  #873 (line in Coconut source)
            "SELECT DISTINCT " if parts.distinct else "SELECT ", _all_of(", ", columns or [_raw("NULL"),])(inner), ""),  #874 (line in Coconut source)
        *clause(" FROM ", ", ", parts.from_),  #876 (line in Coconut source)
        *clause(" WHERE ", " AND ", _conditions(parts.where_)),  #877 (line in Coconut source)
        *clause(" GROUP BY ", ", ", parts.group_by),  #878 (line in Coconut source)
        *clause(" HAVING ", " AND ", _conditions(parts.having)),  #879 (line in Coconut source)
        *clause(" ORDER BY ", ", ", parts.order_by)])  #880 (line in Coconut source)
    return (decorateSQLWithLimitOffset(ctx.conn.connNoLimit, parts.limit, parts.offset, sql), values)  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select_sql)  #863 (line in Coconut source)


def _conditions(conds: _coconut.typing.Sequence[SqlExpr[bool]]) -> T.List[Render]:  #885 (line in Coconut source)
    return [conds[0].render,] if len(conds) == 1 else list(map(_in_parens, conds))  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditions)  #885 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #889 (line in Coconut source)

@_coconut_tco  #889 (line in Coconut source)
def _run_query(query: SqlQuery[_coconut_typevar_A_4], used: frozenset[str]=frozenset()) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _Parts]):  #889 (line in Coconut source)
    return _coconut_tail_call_of(runState)(asState(query), _Parts(used=used))  #889 (line in Coconut source)


# Queries in queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_query)  #889 (line in Coconut source)


def _leaves(x: T.Any) -> T.List[T.Any]:  #895 (line in Coconut source)
    return [leaf for y in x for leaf in _leaves(y)] if type(x) in (tuple, list) else [x,]  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #895 (line in Coconut source)


def _labels(result: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #898 (line in Coconut source)
    """The columns of a query that's a table of another, and what they're called there."""  #899 (line in Coconut source)
    return [  #900 (line in Coconut source)
        (f"v{i}_{name}" if name else f"v{i}", render)  #901 (line in Coconut source)
        for i, leaf in enumerate(_leaves(result), 1)  #902 (line in Coconut source)
        for name, render in _columns(leaf)]  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #898 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def _refs_to(table_name: str, x: T.Any, start: int=1) -> T.Any:  #907 (line in Coconut source)
    """The results of a query that's a table, to the one around it."""  #908 (line in Coconut source)
    while True:  #907 (line in Coconut source)
        _coconut_case_match_to_1 = x  #908 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #910 (line in Coconut source)
        if TYPE_CHECKING:  #910 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #910 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_sentinel  #910 (line in Coconut source)
            ref = _coconut_sentinel  #910 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_1, EntityRef):  #910 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_case_match_to_1  #910 (line in Coconut source)
            _coconut_case_match_check_1 = True  #910 (line in Coconut source)
        if _coconut_case_match_check_1:  #910 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #910 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #910 (line in Coconut source)
            return EntityRef(ref._entity, table_name, f"v{start}_", ref._nullable)  #910 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #911 (line in Coconut source)
            if TYPE_CHECKING:  #911 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #911 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_sentinel  #911 (line in Coconut source)
                expr = _coconut_sentinel  #911 (line in Coconut source)
            if (isinstance)(_coconut_case_match_to_1, SqlExpr):  #911 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_case_match_to_1  #911 (line in Coconut source)
                _coconut_case_match_check_1 = True  #911 (line in Coconut source)
            if _coconut_case_match_check_1:  #911 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #911 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #911 (line in Coconut source)
                return SqlExpr(_column(table_name, f"v{start}"), expr.tp)  #911 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #912 (line in Coconut source)
            if TYPE_CHECKING:  #912 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #912 (line in Coconut source)
            _coconut_case_match_check_1 = True  #912 (line in Coconut source)
            if _coconut_case_match_check_1 and not (type(x) in (tuple, list)):  #912 (line in Coconut source)
                _coconut_case_match_check_1 = False  #912 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #912 (line in Coconut source)
                if TYPE_CHECKING:  #912 (line in Coconut source)
                    assert type(x) in (tuple, list)  #912 (line in Coconut source)
                return tuple(  #912 (line in Coconut source)
                    (_refs_to(table_name, y, n) for n, y in zip(scan((_coconut.operator.add), [len(_leaves(y)) for y in x], start), x)))  #913 (line in Coconut source)
        try:  #915 (line in Coconut source)
            _coconut_tre_check_0 = _refs_to is _coconut_recursive_func_1  #915 (line in Coconut source)
        except _coconut.NameError:  #915 (line in Coconut source)
            _coconut_tre_check_0 = False  #915 (line in Coconut source)
        if _coconut_tre_check_0:  #915 (line in Coconut source)
            (table_name, x, start,) = (table_name, val(x), start,)  #915 (line in Coconut source)
            continue  #915 (line in Coconut source)
        else:  #915 (line in Coconut source)
            return _coconut_tail_call_of(_refs_to)(table_name, val(x), start)  #915 (line in Coconut source)
        return None  #907 (line in Coconut source)


_coconut_recursive_func_1 = _refs_to  #907 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs_to)  #907 (line in Coconut source)


def _named(columns: T.List[(_coconut.typing.Tuple[str, Render])]) -> T.List[Render]:  #918 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #919 (line in Coconut source)
        if TYPE_CHECKING:  #919 (line in Coconut source)
            label = render = _coconut.typing.cast(_coconut.typing.Any, None)  #921 (line in Coconut source)
        else:  #919 (line in Coconut source)
            try: label = _coconut_lambda_locals_0['label'] if 'label' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #919 (line in Coconut source)
            except _coconut.NameError: pass  #919 (line in Coconut source)
            try: render = _coconut_lambda_locals_0['render'] if 'render' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #919 (line in Coconut source)
            except _coconut.NameError: pass  #919 (line in Coconut source)
        @_coconut_tco  #919 (line in Coconut source)
        def _coconut_lambda_3(ctx: Context) -> Clause:  #920 (line in Coconut source)
            return _coconut_tail_call_of(_around)("", render(ctx), f" AS {ctx.conn.connEscape(label)}")  #920 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #919 (line in Coconut source)
            lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #920 (line in Coconut source)



        return _coconut_lambda_3  #923 (line in Coconut source)
    return [(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #919 (line in Coconut source)
        (lambda: (lambda: label, lambda: render, )))) for label, render in columns]  #921 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #918 (line in Coconut source)


class SetOperation(_coconut.typing.NamedTuple("SetOperation", [("op", 'str'), ("left", 'T.Any'), ("right", 'T.Any')])):  #925 (line in Coconut source)
    """
    data SqlSetOperation a
    -- the results of two queries, together
    """  #929 (line in Coconut source)


    __slots__ = ()  #925 (line in Coconut source)
    _coconut_is_data = True  #925 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #925 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #925 (line in Coconut source)
    def __eq__(self, other):  #925 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #925 (line in Coconut source)
    def __hash__(self):  #925 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #925 (line in Coconut source)
    if not TYPE_CHECKING:  #925 (line in Coconut source)
        op: str  #925 (line in Coconut source)
        left: T.Any  #925 (line in Coconut source)
        right: T.Any  #925 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #925 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #925 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #925 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #925 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #925 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #925 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #925 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #925 (line in Coconut source)

def union_(a: T.Any, b: T.Any) -> SetOperation:  #932 (line in Coconut source)
    """
    union_ :: Union_ a => a
    -- from_(union_(query1, query2)): the results of either, each of them once
    """  #936 (line in Coconut source)
    return SetOperation("UNION", a, b)  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #932 (line in Coconut source)


def unionAll_(a: T.Any, b: T.Any) -> SetOperation:  #940 (line in Coconut source)
    """
    unionAll_ :: UnionAll_ a => a
    -- the results of both, even those that are the same
    """  #944 (line in Coconut source)
    return SetOperation("UNION ALL", a, b)  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll_)  #940 (line in Coconut source)


def except_(a: T.Any, b: T.Any) -> SetOperation:  #948 (line in Coconut source)
    """
    except_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    -- the results of the first that aren't results of the second
    """  #952 (line in Coconut source)
    return SetOperation("EXCEPT", a, b)  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #948 (line in Coconut source)


def intersect_(a: T.Any, b: T.Any) -> SetOperation:  #956 (line in Coconut source)
    """
    intersect_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    """  #959 (line in Coconut source)
    return SetOperation("INTERSECT", a, b)  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect_)  #956 (line in Coconut source)


if TYPE_CHECKING:  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    def _inner_query(source: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #963 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #963 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #966 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_7):  #966 (line in Coconut source)
            _coconut_case_source_4 = source  #966 (line in Coconut source)
            return state(lambda outer: _inner_select(_coconut_case_source_4, outer))  #966 (line in Coconut source)
        if _coconut.isinstance(source, SetOperation):  #967 (line in Coconut source)
            op = source.op  #967 (line in Coconut source)
            a = source.left  #967 (line in Coconut source)
            b = source.right  #968 (line in Coconut source)
            @_coconut_tco  #970 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #970 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #970 (line in Coconut source)
                _coconut_match_check_7 = False  #970 (line in Coconut source)
                if TYPE_CHECKING:  #970 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #970 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #970 (line in Coconut source)
                    result = _coconut_sentinel  #970 (line in Coconut source)
                    left = _coconut_sentinel  #970 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #970 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #970 (line in Coconut source)
                if _coconut_match_args_len == 1:  #970 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #970 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #970 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_33[0]  #970 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_33[1]  #970 (line in Coconut source)
                        if not _coconut_match_kwargs:  #970 (line in Coconut source)
                            _coconut_match_check_7 = True  #970 (line in Coconut source)
                if _coconut_match_check_7:  #970 (line in Coconut source)
                    result = _coconut_match_set_name_result  #970 (line in Coconut source)
                    left = _coconut_match_set_name_left  #970 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #970 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #970 (line in Coconut source)
                if _coconut_match_check_7 is False:  #970 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #970 (line in Coconut source)
                if TYPE_CHECKING:  #970 (line in Coconut source)
                    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #970 (line in Coconut source)
                else:  #970 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #970 (line in Coconut source)
                    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #970 (line in Coconut source)
                        _coconut_match_check_8 = False  #970 (line in Coconut source)
                        if TYPE_CHECKING:  #970 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #970 (line in Coconut source)
                            right = _coconut_sentinel  #970 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #970 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #970 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #970 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_args[0]  #970 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #970 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_34[1]  #970 (line in Coconut source)
                                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                                    _coconut_match_check_8 = True  #970 (line in Coconut source)
                        if _coconut_match_check_8:  #970 (line in Coconut source)
                            right = _coconut_match_set_name_right  #970 (line in Coconut source)
                        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #970 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #970 (line in Coconut source)
                        if _coconut_match_check_8 is False:  #970 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #970 (line in Coconut source)
                        return (result, _all_of(f" {op} ", [left, right]))  #970 (line in Coconut source)

                return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #970 (line in Coconut source)

            return _operand(a).__bind__(_coconut_lambda_4)  #967 (line in Coconut source)
        raise TypeError(f"not a query: {source!r}")  #971 (line in Coconut source)


else:  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]'})  #964 (line in Coconut source)
    def _inner_query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #963 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #963 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #963 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #963 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #963 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #963 (line in Coconut source)
        if not _coconut_match_check_9:  #966 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #966 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #966 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #966 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, _QUERIES):  #966 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_35  #966 (line in Coconut source)
                    if not _coconut_match_kwargs:  #966 (line in Coconut source)
                        _coconut_match_check_9 = True  #966 (line in Coconut source)
            if _coconut_match_check_9:  #966 (line in Coconut source)
                source = _coconut_match_set_name_source  #966 (line in Coconut source)

                return _coconut_tail_call_of(state)(lambda outer: _inner_select(source, outer))  #966 (line in Coconut source)

        if not _coconut_match_check_9:  #967 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #967 (line in Coconut source)
            if _coconut_match_args_len == 1:  #967 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #967 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SetOperation):  #967 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is SetOperation and _coconut.len(_coconut_match_temp_36) == 3 else _coconut_match_data_fields(_coconut_match_temp_36, SetOperation, 'SetOperation', 3)  #967 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #967 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_37[0]  #967 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_37[1]  #967 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_37[2]  #967 (line in Coconut source)
                        if not _coconut_match_kwargs:  #967 (line in Coconut source)
                            _coconut_match_check_9 = True  #967 (line in Coconut source)
            if _coconut_match_check_9:  #967 (line in Coconut source)
                op = _coconut_match_set_name_op  #967 (line in Coconut source)
                a = _coconut_match_set_name_a  #967 (line in Coconut source)
                b = _coconut_match_set_name_b  #967 (line in Coconut source)

                @_coconut_tco  #970 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #970 (line in Coconut source)
                def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #970 (line in Coconut source)
                    _coconut_match_check_7 = False  #970 (line in Coconut source)
                    if TYPE_CHECKING:  #970 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #970 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #970 (line in Coconut source)
                        result = _coconut_sentinel  #970 (line in Coconut source)
                        left = _coconut_sentinel  #970 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #970 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #970 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #970 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[0]  #970 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #970 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_33[0]  #970 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_33[1]  #970 (line in Coconut source)
                            if not _coconut_match_kwargs:  #970 (line in Coconut source)
                                _coconut_match_check_7 = True  #970 (line in Coconut source)
                    if _coconut_match_check_7:  #970 (line in Coconut source)
                        result = _coconut_match_set_name_result  #970 (line in Coconut source)
                        left = _coconut_match_set_name_left  #970 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #970 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #970 (line in Coconut source)
                    if _coconut_match_check_7 is False:  #970 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #970 (line in Coconut source)
                    if TYPE_CHECKING:  #970 (line in Coconut source)
                        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #970 (line in Coconut source)
                    else:  #970 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #970 (line in Coconut source)
                        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #970 (line in Coconut source)
                            _coconut_match_check_8 = False  #970 (line in Coconut source)
                            if TYPE_CHECKING:  #970 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_sentinel  #970 (line in Coconut source)
                                right = _coconut_sentinel  #970 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #970 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #970 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #970 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_args[0]  #970 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #970 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_34[1]  #970 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #970 (line in Coconut source)
                                        _coconut_match_check_8 = True  #970 (line in Coconut source)
                            if _coconut_match_check_8:  #970 (line in Coconut source)
                                right = _coconut_match_set_name_right  #970 (line in Coconut source)
                            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #970 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #970 (line in Coconut source)
                            if _coconut_match_check_8 is False:  #970 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #970 (line in Coconut source)
                            return (result, _all_of(f" {op} ", [left, right]))  #970 (line in Coconut source)

                    return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #970 (line in Coconut source)

                return _coconut_tail_call_of(_operand(a).__bind__)(_coconut_lambda_4)  #967 (line in Coconut source)

        if not _coconut_match_check_9:  #970 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #970 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #970 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #970 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_38  #970 (line in Coconut source)
                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                    _coconut_match_check_9 = True  #970 (line in Coconut source)
            if _coconut_match_check_9:  #970 (line in Coconut source)
                source = _coconut_match_set_name_source  #970 (line in Coconut source)

                raise TypeError(f"not a query: {source!r}")  #971 (line in Coconut source)



        if _coconut_match_check_9 is False:  #963 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inner_query:', _coconut_match_args, _coconut_match_kwargs)  #963 (line in Coconut source)




def _inner_select(query: SqlQuery[T.Any], outer: _Parts) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, Render]), _Parts]):  #974 (line in Coconut source)
    result, parts = _run_query(query, outer.used)  #975 (line in Coconut source)
    return ((result, _partial(_select_sql, parts, _named(_labels(result)))), outer._replace(used=parts.used))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner_select)  #974 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def _operand(query: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #979 (line in Coconut source)
    """Part of a compound query, which in SQLite can't be compound, or have an order or a limit, unless it's in another."""  #980 (line in Coconut source)
    if TYPE_CHECKING:  #981 (line in Coconut source)
        _coconut_lambda_6 = (  #982 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #981 (line in Coconut source)
            (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #982 (line in Coconut source)
            [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #981 (line in Coconut source)
    else:  #981 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #981 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #981 (line in Coconut source)
            _coconut_match_check_10 = False  #981 (line in Coconut source)
            if TYPE_CHECKING:  #981 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #981 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #981 (line in Coconut source)
                result = _coconut_sentinel  #981 (line in Coconut source)
                render = _coconut_sentinel  #981 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #982 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #981 (line in Coconut source)
            if _coconut_match_args_len == 1:  #981 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #981 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #981 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_39[0]  #981 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_39[1]  #981 (line in Coconut source)
                    if not _coconut_match_kwargs:  #981 (line in Coconut source)
                        _coconut_match_check_10 = True  #981 (line in Coconut source)
            if _coconut_match_check_10:  #981 (line in Coconut source)
                result = _coconut_match_set_name_result  #981 (line in Coconut source)
                render = _coconut_match_set_name_render  #981 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #981 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #981 (line in Coconut source)
            if _coconut_match_check_10 is False:  #981 (line in Coconut source)
                raise _coconut_FunctionMatchError('_inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #981 (line in Coconut source)
            return ((result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))  #982 (line in Coconut source)

    return _coconut_tail_call_of(_inner_query(query).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #981 (line in Coconut source)
        (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #982 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand)  #979 (line in Coconut source)


def _is_simple(query: T.Any) -> bool:  #986 (line in Coconut source)
    if (isinstance)(query, SetOperation):  #987 (line in Coconut source)
        return False  #988 (line in Coconut source)
    parts = _run_query(query)[1]  #989 (line in Coconut source)
    return not (parts.order_by or parts.limit or parts.offset or parts.ctes)  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple)  #986 (line in Coconut source)


def selectQuery(query: T.Any) -> From:  #993 (line in Coconut source)
    """
    selectQuery :: SqlSelect a r => SqlQuery a -> From a
    -- a query (or several, with union_) as something to select from, which
    --  from_ does by itself
    """  #998 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #999 (line in Coconut source)
        if TYPE_CHECKING:  #999 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #999 (line in Coconut source)
        else:  #999 (line in Coconut source)
            try: name = _coconut_lambda_locals_1['name'] if 'name' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #999 (line in Coconut source)
            except _coconut.NameError: pass  #999 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #999 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #999 (line in Coconut source)
            _coconut_match_check_11 = False  #999 (line in Coconut source)
            if TYPE_CHECKING:  #999 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #999 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #999 (line in Coconut source)
                result = _coconut_sentinel  #999 (line in Coconut source)
                render = _coconut_sentinel  #999 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #999 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #999 (line in Coconut source)
            if _coconut_match_args_len == 1:  #999 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #999 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #999 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_40[0]  #999 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_40[1]  #999 (line in Coconut source)
                    if not _coconut_match_kwargs:  #999 (line in Coconut source)
                        _coconut_match_check_11 = True  #999 (line in Coconut source)
            if _coconut_match_check_11:  #999 (line in Coconut source)
                result = _coconut_match_set_name_result  #999 (line in Coconut source)
                render = _coconut_match_set_name_render  #999 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #999 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #999 (line in Coconut source)
            if _coconut_match_check_11 is False:  #999 (line in Coconut source)
                raise _coconut_FunctionMatchError('From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #999 (line in Coconut source)
            def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #999 (line in Coconut source)
                if TYPE_CHECKING:  #999 (line in Coconut source)
                    name = _coconut.typing.cast(_coconut.typing.Any, None)  #999 (line in Coconut source)
                else:  #999 (line in Coconut source)
                    try: name = _coconut_lambda_locals_2['name'] if 'name' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #999 (line in Coconut source)
                    except _coconut.NameError: pass  #999 (line in Coconut source)
                @_coconut_tco  #999 (line in Coconut source)
                def _coconut_lambda_8(ctx: Context):  #1000 (line in Coconut source)
                    return _coconut_tail_call_of(_around)("(", render(ctx), f") AS {ctx.conn.connEscape(name)}")  #1000 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None,  #999 (line in Coconut source)
                    lambda: {"Context": lambda: Context})  #1000 (line in Coconut source)



                return _coconut_lambda_8  #1002 (line in Coconut source)
            return (((_refs_to(name, result),), (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1002 (line in Coconut source)

        return _coconut_lambda_7  #1002 (line in Coconut source)
    return From(_new_name("q").__bind__(lambda name: _inner_query(query).__fmap__(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #999 (line in Coconut source)
        (lambda: (lambda: name, ))))))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectQuery)  #993 (line in Coconut source)


def _cte(name: str, result: T.Any) -> From:  #1004 (line in Coconut source)
    """A table that's defined with WITH, each use of which has a name of its own."""  #1005 (line in Coconut source)
    return From(_new_name(name).__fmap__(lambda alias: (  #1006 (line in Coconut source)
        (_refs_to(alias, result),), (lambda ctx: (f"{ctx.conn.connEscape(name)} AS {ctx.conn.connEscape(alias)}", [])))))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cte)  #1004 (line in Coconut source)


@_coconut_tco  #1011 (line in Coconut source)
def _define(name: str, render: Render) -> SqlQuery[Unit]:  #1011 (line in Coconut source)
    @_coconut_tco  #1012 (line in Coconut source)
    def _coconut_lambda_9(ctx: Context):  #1012 (line in Coconut source)
        return _coconut_tail_call_of(_around)(f"{ctx.conn.connEscape(name)} AS (", render(ctx), ")")  #1012 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"Context": lambda: Context})  #1012 (line in Coconut source)



    return _coconut_tail_call_of(_add)(ctes=((_coconut_lambda_9),))  #1012 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define)  #1011 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def with_(query: T.Any) -> SqlQuery[From]:  #1015 (line in Coconut source)
    """
    with :: SqlQuery a -> SqlQuery (From a)
    -- a query whose results can be used several times:
    --  adults = await with_(adults_query)
    --  p, q = await from_(adults `crossJoin` adults)
    """  #1021 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #1022 (line in Coconut source)
        if TYPE_CHECKING:  #1022 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1022 (line in Coconut source)
        else:  #1022 (line in Coconut source)
            try: name = _coconut_lambda_locals_3['name'] if 'name' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #1022 (line in Coconut source)
            except _coconut.NameError: pass  #1022 (line in Coconut source)
        if TYPE_CHECKING:  #1022 (line in Coconut source)
            _coconut_lambda_10 = (  #1023 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #1022 (line in Coconut source)
                _define(name, render).__fmap__(lambda _: _cte(name, result)))) for  #1023 (line in Coconut source)
                [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1022 (line in Coconut source)
        else:  #1022 (line in Coconut source)
            @_coconut_tco  #1022 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1022 (line in Coconut source)
            def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1022 (line in Coconut source)
                _coconut_match_check_12 = False  #1022 (line in Coconut source)
                if TYPE_CHECKING:  #1022 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #1022 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_sentinel  #1022 (line in Coconut source)
                    result = _coconut_sentinel  #1022 (line in Coconut source)
                    render = _coconut_sentinel  #1022 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1023 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1022 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1022 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #1022 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #1022 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_41[0]  #1022 (line in Coconut source)
                        _coconut_match_set_name_render = _coconut_match_temp_41[1]  #1022 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1022 (line in Coconut source)
                            _coconut_match_check_12 = True  #1022 (line in Coconut source)
                if _coconut_match_check_12:  #1022 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1022 (line in Coconut source)
                    render = _coconut_match_set_name_render  #1022 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1022 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1022 (line in Coconut source)
                if _coconut_match_check_12 is False:  #1022 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1022 (line in Coconut source)
                return _coconut_tail_call_of(_define(name, render).__fmap__)(lambda _: _cte(name, result))  #1023 (line in Coconut source)

        return _coconut_lambda_10  #1022 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: _inner_query(query).__bind__(((lambda _coconut_lambda_arg_0: ([((  #1022 (line in Coconut source)
        _define(name, render).__fmap__(lambda _: _cte(name, result)))) for  #1023 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #1015 (line in Coconut source)


@_coconut_tco  #1027 (line in Coconut source)
def withRecursive(  #1027 (line in Coconut source)
    base: SqlQuery[T.Any], combine: _coconut.typing.Callable[[T.Any, T.Any], SetOperation], step: _coconut.typing.Callable[[From], SqlQuery[T.Any]]  #1028 (line in Coconut source)
    ) -> SqlQuery[From]:  #1029 (line in Coconut source)
    """
    withRecursive :: UnionKind kind => SqlQuery a -> kind -> (From a -> SqlQuery a) -> SqlQuery (From a)
    -- a query that also uses its own results:
    --  numbers = await withRecursive(one, unionAll_, numbers => ...)
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: (  #1035 (line in Coconut source)
        _inner_query(combine(base, step(_cte(name, _run_query(base)[0])))).__bind__(_coconut_partial(_define_recursive, name))))  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecursive)  #1027 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def _define_recursive(name: str, query: (_coconut.typing.Tuple[T.Any, Render])) -> SqlQuery[From]:  #1040 (line in Coconut source)
    result, render = query  #1041 (line in Coconut source)
    mark: SqlQuery[Unit] = modify(((lambda _coconut_obj: _coconut_obj._replace(recursive=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", recursive=True)))  #1042 (line in Coconut source)
    return _coconut_tail_call_of(((seqM)(_define(name, render), mark)).__fmap__)(lambda _: _cte(name, result))  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define_recursive)  #1040 (line in Coconut source)


def _subquery(query: SqlQuery[T.Any], tp: T.Any, change: _coconut.typing.Callable[[_Parts], _Parts]=ident) -> SqlExpr[T.Any]:  #1046 (line in Coconut source)
    """A query as a value."""  #1047 (line in Coconut source)

    @_coconut_tco  #1049 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1049 (line in Coconut source)
        result, parts = _run_query(query, ctx.used)  #1050 (line in Coconut source)
        return _coconut_tail_call_of(_around)("(", _select_sql(change(parts), [column for _, column in _columns(result)], ctx), ")")  #1051 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1049 (line in Coconut source)


    return SqlExpr(render, tp)  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subquery)  #1046 (line in Coconut source)


def _result_type(query: SqlQuery[T.Any]) -> T.Any:  #1056 (line in Coconut source)
    result = _run_query(query)[0]  #1057 (line in Coconut source)
    return result.tp if (isinstance)(result, SqlExpr) else T.Any  #1058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_type)  #1056 (line in Coconut source)


@_coconut_tco  #1061 (line in Coconut source)
def subSelect(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[Maybe[T.Any]]:  #1061 (line in Coconut source)
    """
    subSelect :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value (Maybe a))
    -- the first result of a query, as a value
    """  #1065 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _maybe_type(_result_type(query)), ((lambda _coconut_obj: _coconut_obj._replace(limit=1)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", limit=1)))  #1066 (line in Coconut source)


#: subSelectMaybe :: PersistField a => SqlQuery (SqlExpr (Value (Maybe a))) -> SqlExpr (Value (Maybe a))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelect)  #1061 (line in Coconut source)


subSelectMaybe = subSelect  #1070 (line in Coconut source)


@_coconut_tco  #1073 (line in Coconut source)
def subSelectCount(query: SqlQuery[T.Any]) -> SqlExpr[int]:  #1073 (line in Coconut source)
    """
    subSelectCount :: (Num a, PersistField a) => SqlQuery ignored -> SqlExpr (Value a)
    -- how many results a query has
    """  #1077 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query.__fmap__(const(countRows)), int)  #1078 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectCount)  #1073 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def subSelectUnsafe(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[T.Any]:  #1081 (line in Coconut source)
    """
    subSelectUnsafe :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value a)
    -- subSelect of a query that has exactly one result
    """  #1085 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _result_type(query))  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectUnsafe)  #1081 (line in Coconut source)


def exists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1089 (line in Coconut source)
    """
    exists :: SqlQuery () -> SqlExpr (Value Bool)
    -- whether a query has any results
    """  #1093 (line in Coconut source)
    found = _subquery(query.__fmap__(const(unsafeSqlValue("1"))), bool)  #1094 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("EXISTS ", found.render(ctx), ""), bool)  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #1089 (line in Coconut source)


@_coconut_tco  #1098 (line in Coconut source)
def notExists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1098 (line in Coconut source)
    """
    notExists :: SqlQuery () -> SqlExpr (Value Bool)
    """  #1101 (line in Coconut source)
    return _coconut_tail_call_of(not_)(exists(query))  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notExists)  #1098 (line in Coconut source)


class ValueList(_coconut.typing.NamedTuple("ValueList", [("render", 'Render'), ("is_empty", 'bool')])):  #1105 (line in Coconut source)
    """
    newtype ValueList a
    -- what can be on the right of in_: a list, or a query
    """  #1109 (line in Coconut source)


    __slots__ = ()  #1105 (line in Coconut source)
    _coconut_is_data = True  #1105 (line in Coconut source)
    __match_args__ = ('render', 'is_empty')  #1105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1105 (line in Coconut source)
    def __eq__(self, other):  #1105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1105 (line in Coconut source)
    def __hash__(self):  #1105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1105 (line in Coconut source)
    if not TYPE_CHECKING:  #1105 (line in Coconut source)
        render: Render  #1105 (line in Coconut source)
        is_empty: bool  #1105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, is_empty,) = _coconut.data_field_getters(2)  #1105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'is_empty'))  #1105 (line in Coconut source)

def valList(xs: _coconut.typing.Sequence[T.Any]) -> ValueList:  #1112 (line in Coconut source)
    """
    valList :: PersistField typ => [typ] -> SqlExpr (ValueList typ)
    -- (in_ also takes a list itself)
    """  #1116 (line in Coconut source)
    values = list(map(toPersistValue, xs))  #1117 (line in Coconut source)
    return ValueList(lambda _: (f"({', '.join(('?' for _ in values))})", values), not values)  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valList)  #1112 (line in Coconut source)


def justList(xs: ValueList) -> ValueList:  #1121 (line in Coconut source)
    """
    justList :: SqlExpr (ValueList typ) -> SqlExpr (ValueList (Maybe typ))
    """  #1124 (line in Coconut source)
    return xs  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justList)  #1121 (line in Coconut source)


def subList_select(query: SqlQuery[SqlExpr[T.Any]]) -> ValueList:  #1128 (line in Coconut source)
    """
    subList_select :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (ValueList a)
    -- the results of a query (in_ also takes a query itself)
    """  #1132 (line in Coconut source)
    return ValueList(_subquery(query, T.Any).render, False)  #1133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subList_select)  #1128 (line in Coconut source)


if TYPE_CHECKING:  #1136 (line in Coconut source)
    @_coconut_tco  #1136 (line in Coconut source)
    def _value_list(xs: T.Any) -> ValueList:  #1136 (line in Coconut source)

        if _coconut.isinstance(xs, ValueList):  #1138 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1138 (line in Coconut source)
            return _coconut_case_xs_0  #1138 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1139 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_8):  #1139 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1139 (line in Coconut source)
            return subList_select(_coconut_case_xs_1)  #1139 (line in Coconut source)
        return valList(list(xs))  #1140 (line in Coconut source)


else:  #1136 (line in Coconut source)
    @_coconut_tco  #1136 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'ValueList'})  #1137 (line in Coconut source)
    def _value_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1136 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1136 (line in Coconut source)
        if not _coconut_match_check_13:  #1138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1138 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1138 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, ValueList):  #1138 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_42  #1138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1138 (line in Coconut source)
                        _coconut_match_check_13 = True  #1138 (line in Coconut source)
            if _coconut_match_check_13:  #1138 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1138 (line in Coconut source)

                return xs  #1138 (line in Coconut source)

        if not _coconut_match_check_13:  #1139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1139 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1139 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _QUERIES):  #1139 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_43  #1139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1139 (line in Coconut source)
                        _coconut_match_check_13 = True  #1139 (line in Coconut source)
            if _coconut_match_check_13:  #1139 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1139 (line in Coconut source)

                return _coconut_tail_call_of(subList_select)(xs)  #1139 (line in Coconut source)

        if not _coconut_match_check_13:  #1140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1140 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1140 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_44  #1140 (line in Coconut source)
                if not _coconut_match_kwargs:  #1140 (line in Coconut source)
                    _coconut_match_check_13 = True  #1140 (line in Coconut source)
            if _coconut_match_check_13:  #1140 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1140 (line in Coconut source)

                return _coconut_tail_call_of(valList)(list(xs))  #1140 (line in Coconut source)



        if _coconut_match_check_13 is False:  #1136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_list:', _coconut_match_args, _coconut_match_kwargs)  #1136 (line in Coconut source)




@_coconut_tco  #1143 (line in Coconut source)
def _membership(op: str, x: T.Any, xs: T.Any, if_empty: str) -> SqlExpr[bool]:  #1143 (line in Coconut source)
    found = _value_list(xs)  #1144 (line in Coconut source)
    if found.is_empty:  #1145 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlValue)(if_empty, bool)  #1145 (line in Coconut source)
    return (SqlExpr(_all_of("", [_in_parens(_expr(x)), _raw(op), found.render]), bool, False))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_membership)  #1143 (line in Coconut source)


@_coconut_tco  #1150 (line in Coconut source)
def in_(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1150 (line in Coconut source)
    """
    in_ :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x <-. xs is the same
    """  #1154 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" IN ", x, xs, "(0=1)")  #1155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_)  #1150 (line in Coconut source)


@_coconut_tco  #1158 (line in Coconut source)
def notIn(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1158 (line in Coconut source)
    """
    notIn :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x /<-. xs is the same
    """  #1162 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" NOT IN ", x, xs, "(1=1)")  #1163 (line in Coconut source)


# Running queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notIn)  #1158 (line in Coconut source)


def _select(query: SqlQuery[T.Any]) -> (_coconut.typing.Tuple[RowType, _coconut.typing.Callable[[SqlBackend], Clause]]):  #1169 (line in Coconut source)
    """How to read a query's results, and its SQL."""  #1170 (line in Coconut source)
    result, parts = _run_query(query)  #1171 (line in Coconut source)
    columns = [column for _, column in _columns(result)]  #1172 (line in Coconut source)
# (nothing, a unit, has no columns, but there's still a row for each)
    rows = _row_type(result) if columns else RowType(1, (), const(Right(())))  #1174 (line in Coconut source)
    return (rows, lambda conn: _select_sql(parts, columns, Context(conn, frozenset())))  #1175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #1169 (line in Coconut source)


@_coconut_tco  #1178 (line in Coconut source)
def select(query: SqlQuery[T.Any]) -> SqlPersistT[T.List[T.Any]]:  #1178 (line in Coconut source)
    """
    select :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m [r]
    -- the results of a query, where a table is an Entity, and an expression
    --  is its value (without Haskell's Value around it)
    """  #1183 (line in Coconut source)
    rows, sql = _select(query)  #1184 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(rows.parser, sql)  #1185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #1178 (line in Coconut source)


@_coconut_tco  #1188 (line in Coconut source)
def selectOne(query: SqlQuery[T.Any]) -> SqlPersistT[Maybe[T.Any]]:  #1188 (line in Coconut source)
    """
    selectOne :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m (Maybe r)
    -- the first result
    """  #1192 (line in Coconut source)
    return _coconut_tail_call_of(select(query.__bind__(lambda result: limit(1).__fmap__(const(result)))).__fmap__)(  #1193 (line in Coconut source)
        lambda rows: Just(rows[0]) if rows else nothing)  #1194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectOne)  #1188 (line in Coconut source)


@_coconut_tco  #1198 (line in Coconut source)
def selectSource(query: SqlQuery[T.Any]) -> ConduitT[T.Any, T.Any, Unit]:  #1198 (line in Coconut source)
    """
    selectSource :: (SqlSelect a r, MonadResource m) => SqlQuery a -> ConduitT () r (ReaderT SqlBackend m) ()
    -- each result, as it's needed
    """  #1202 (line in Coconut source)
    rows, sql = _select(query)  #1203 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(rows.parser, sql)  #1204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #1198 (line in Coconut source)


@_coconut_tco  #1207 (line in Coconut source)
def renderQuerySelect(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1207 (line in Coconut source)
    """
    renderQuerySelect :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    -- the SQL of a query, and its parameters
    """  #1211 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_select(query)[1](conn)))  #1212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQuerySelect)  #1207 (line in Coconut source)


@_coconut_tco  #1215 (line in Coconut source)
def _affected(sql: _coconut.typing.Callable[[SqlBackend], Clause]) -> SqlPersistT[int]:  #1215 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _execute(conn, *sql(conn)))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_affected)  #1215 (line in Coconut source)


@_coconut_tco  #1218 (line in Coconut source)
def _changed_table(render: Render, parts: _Parts, conn: SqlBackend) -> Clause:  #1218 (line in Coconut source)
    """The table and conditions of a DELETE or UPDATE."""  #1219 (line in Coconut source)
    ctx = Context(conn, parts.used)  #1220 (line in Coconut source)
    conds = [_around(" WHERE ", _all_of(" AND ", _conditions(parts.where_))(ctx), ""),] if parts.where_ else []  #1221 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [render(ctx), *conds])  #1222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_table)  #1218 (line in Coconut source)


@_coconut_tco  #1225 (line in Coconut source)
def delete(query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1225 (line in Coconut source)
    """
    delete :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m ()
    -- the rows of the one table that the query is from, which where_ is true of
    """  #1229 (line in Coconut source)
    return _coconut_tail_call_of(deleteCount(query).__fmap__)(const(()))  #1230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #1225 (line in Coconut source)


@_coconut_tco  #1233 (line in Coconut source)
def deleteCount(query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1233 (line in Coconut source)
    """
    deleteCount :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m Int64
    """  #1236 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_delete_sql, query))  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCount)  #1233 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def _delete_sql(query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1240 (line in Coconut source)
    parts = _run_query(query)[1]  #1241 (line in Coconut source)
    if len(parts.from_) != 1:  #1242 (line in Coconut source)
        raise ValueError(f"delete needs a query from one table, not {len(parts.from_)}")  #1243 (line in Coconut source)
    return _coconut_tail_call_of(_around)("DELETE FROM ", _changed_table(parts.from_[0], parts, conn), "")  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_sql)  #1240 (line in Coconut source)


@_coconut_tco  #1247 (line in Coconut source)
def renderQueryDelete(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1247 (line in Coconut source)
    """
    renderQueryDelete :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1250 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_delete_sql(query, conn)))  #1251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryDelete)  #1247 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def set_(ref: EntityRef[T.Any], updates: _coconut.typing.Sequence[Update[T.Any]]) -> SqlQuery[Unit]:  #1254 (line in Coconut source)
    """
    set :: PersistEntity val => SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update] -> SqlQuery ()
    -- the changes of update: set_(p, [P.name =. "Ann", P.age +=. 1]), whose
    --  values can be expressions too
    """  #1259 (line in Coconut source)
    return _coconut_tail_call_of(_add)(sets=tuple(updates))  #1260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #1254 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #1263 (line in Coconut source)

@_coconut_tco  #1263 (line in Coconut source)
def update(entity: type[_coconut_typevar_R_3], changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_3]], SqlQuery[T.Any]]) -> SqlPersistT[Unit]:  #1263 (line in Coconut source)
    """
    update :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m ()
    -- update(Person, p => set_(p, [P.age =. 18]) `seqM` where_(p.age <. 18))
    """  #1267 (line in Coconut source)
    return _coconut_tail_call_of(updateCount(entity, changes).__fmap__)(const(()))  #1268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1263 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #1271 (line in Coconut source)

@_coconut_tco  #1271 (line in Coconut source)
def updateCount(entity: type[_coconut_typevar_R_4], changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_4]], SqlQuery[T.Any]]) -> SqlPersistT[int]:  #1271 (line in Coconut source)
    """
    updateCount :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m Int64
    """  #1274 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_update_sql, entity, changes))  #1275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCount)  #1271 (line in Coconut source)


@_coconut_tco  #1278 (line in Coconut source)
def _update_sql(entity: T.Any, changes: _coconut.typing.Callable[[EntityRef[T.Any]], SqlQuery[T.Any]], conn: SqlBackend) -> Clause:  #1278 (line in Coconut source)
    name = entityDef(entity).entityDB  #1279 (line in Coconut source)
    parts = _run_query(changes(EntityRef(entity, name)), frozenset([name,]))[1]  #1280 (line in Coconut source)
    if not parts.sets:  #1281 (line in Coconut source)
        raise ValueError("update needs a set_, which says what changes")  #1282 (line in Coconut source)
    sets = _all_of(", ", [_set_sql(change) for change in parts.sets])  #1283 (line in Coconut source)
    @_coconut_tco  #1284 (line in Coconut source)
    def _coconut_lambda_11(ctx: Context):  #1284 (line in Coconut source)
        return _coconut_tail_call_of(_around)(f"UPDATE {conn.connEscape(name)} SET ", sets(ctx), "")  #1284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"Context": lambda: Context})  #1284 (line in Coconut source)



    table_and_sets = (_coconut_lambda_11)  #1284 (line in Coconut source)
    return _coconut_tail_call_of(_changed_table)(table_and_sets, parts, conn)  #1285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_sql)  #1278 (line in Coconut source)


def _set_sql(change: Update[T.Any]) -> Render:  #1288 (line in Coconut source)
    name = persistFieldDef(change.updateField).fieldDB  #1289 (line in Coconut source)

    @_coconut_tco  #1291 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1291 (line in Coconut source)
        column = ctx.conn.connEscape(name)  #1292 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1293 (line in Coconut source)
            f"{column} = {_operator_before(change.updateUpdate, column)}",  #1294 (line in Coconut source)
            _in_parens(_expr(change.updateValue))(ctx),  #1295 (line in Coconut source)
            "")  #1296 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1291 (line in Coconut source)


    return render  #1299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_sql)  #1288 (line in Coconut source)


if TYPE_CHECKING:  #1302 (line in Coconut source)
    def _operator_before(op: PersistUpdate, column: str) -> str:  #1302 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1304 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Add, 'Add', 0)  # type: _coconut_matched_fields  #1305 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1306 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1307 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1308 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Assign, _coconut.typing.cast(Assign, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1304 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #1304 (line in Coconut source)
            return ""  #1304 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Add, _coconut.typing.cast(Add, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1305 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_10):  #1305 (line in Coconut source)
            return column + " + "  #1305 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Subtract, _coconut.typing.cast(Subtract, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1306 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_11):  #1306 (line in Coconut source)
            return column + " - "  #1306 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Multiply, _coconut.typing.cast(Multiply, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1307 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_12):  #1307 (line in Coconut source)
            return column + " * "  #1307 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Divide, _coconut.typing.cast(Divide, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1308 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_13):  #1308 (line in Coconut source)
            return column + " / "  #1308 (line in Coconut source)


        raise _coconut.NotImplementedError  #1302 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(op: PersistUpdate, column: str) -> None:  #1302 (line in Coconut source)
        if _coconut.isinstance(op, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(op, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(op, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(op, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(op, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #1302 (line in Coconut source)
            pass  #1302 (line in Coconut source)
        else:  #1302 (line in Coconut source)
            _coconut.match_must_be_total(op)  #1302 (line in Coconut source)

else:  #1302 (line in Coconut source)
    @_coconut_match_params('1 op, column', {"op": 'PersistUpdate', "column": 'str', "return": 'str'})  #1302 (line in Coconut source)
    def _operator_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1302 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1302 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1302 (line in Coconut source)
        if not _coconut_match_check_14:  #1304 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1304 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #1304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Assign):  #1304 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1304 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #1304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1304 (line in Coconut source)
                            _coconut_match_check_14 = True  #1304 (line in Coconut source)
            if _coconut_match_check_14:  #1304 (line in Coconut source)

                return ""  #1304 (line in Coconut source)

        if not _coconut_match_check_14:  #1305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1305 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1305 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #1305 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Add):  #1305 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Add, 'Add', 0)  # type: _coconut_matched_fields  #1305 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_48  #1305 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #1305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1305 (line in Coconut source)
                            _coconut_match_check_14 = True  #1305 (line in Coconut source)
            if _coconut_match_check_14:  #1305 (line in Coconut source)
                column = _coconut_match_set_name_column  #1305 (line in Coconut source)

                return column + " + "  #1305 (line in Coconut source)

        if not _coconut_match_check_14:  #1306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1306 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1306 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #1306 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Subtract):  #1306 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1306 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_51  #1306 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #1306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1306 (line in Coconut source)
                            _coconut_match_check_14 = True  #1306 (line in Coconut source)
            if _coconut_match_check_14:  #1306 (line in Coconut source)
                column = _coconut_match_set_name_column  #1306 (line in Coconut source)

                return column + " - "  #1306 (line in Coconut source)

        if not _coconut_match_check_14:  #1307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1307 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1307 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #1307 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Multiply):  #1307 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1307 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_54  #1307 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #1307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1307 (line in Coconut source)
                            _coconut_match_check_14 = True  #1307 (line in Coconut source)
            if _coconut_match_check_14:  #1307 (line in Coconut source)
                column = _coconut_match_set_name_column  #1307 (line in Coconut source)

                return column + " * "  #1307 (line in Coconut source)

        if not _coconut_match_check_14:  #1308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1308 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #1308 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Divide):  #1308 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1308 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_57  #1308 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #1308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1308 (line in Coconut source)
                            _coconut_match_check_14 = True  #1308 (line in Coconut source)
            if _coconut_match_check_14:  #1308 (line in Coconut source)
                column = _coconut_match_set_name_column  #1308 (line in Coconut source)

                return column + " / "  #1308 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operator_before:', _coconut_match_args, _coconut_match_kwargs)  #1302 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #1311 (line in Coconut source)

@_coconut_tco  #1311 (line in Coconut source)
def renderQueryUpdate(entity: type[_coconut_typevar_R_5], changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_5]], SqlQuery[T.Any]]) -> SqlPersistT[Clause]:  #1311 (line in Coconut source)
    """
    renderQueryUpdate :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1314 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_update_sql(entity, changes, conn)))  #1315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryUpdate)  #1311 (line in Coconut source)


@_coconut_tco  #1318 (line in Coconut source)
def insertSelect(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1318 (line in Coconut source)
    """
    insertSelect :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m ()
    -- a row for each result of a query, which has a value for each field:
    --  a query with "return pure((p.name, 0))", where Haskell has
    --  return (Score <# (p ^. PersonName) <&> val 0)
    """  #1324 (line in Coconut source)
    return _coconut_tail_call_of(insertSelectCount(entity, query).__fmap__)(const(()))  #1325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelect)  #1318 (line in Coconut source)


@_coconut_tco  #1328 (line in Coconut source)
def insertSelectCount(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1328 (line in Coconut source)
    """
    insertSelectCount :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m Int64
    """  #1331 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_insert_sql, entity, query))  #1332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectCount)  #1328 (line in Coconut source)


@_coconut_tco  #1335 (line in Coconut source)
def _insert_sql(entity: T.Any, query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1335 (line in Coconut source)
    definition = entityDef(entity)  #1336 (line in Coconut source)
    rows, sql = _select(query)  #1337 (line in Coconut source)
    if rows.columns != len(definition.entityFields):  #1338 (line in Coconut source)
        raise ValueError(  #1339 (line in Coconut source)
            f"{entity.__name__} has {len(definition.entityFields)} fields, but the query has {rows.columns} columns")  #1340 (line in Coconut source)
    names = ", ".join((conn.connEscape(field.fieldDB) for field in definition.entityFields))  #1342 (line in Coconut source)
    return _coconut_tail_call_of(_around)(f"INSERT INTO {conn.connEscape(definition.entityDB)}({names}) ", sql(conn), "")  #1343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #1335 (line in Coconut source)


@_coconut_tco  #1346 (line in Coconut source)
def renderQueryInsertInto(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1346 (line in Coconut source)
    """
    renderQueryInsertInto :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1349 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_insert_sql(entity, query, conn)))  #1350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryInsertInto)  #1346 (line in Coconut source)


@_coconut_tco  #1353 (line in Coconut source)
def deleteKey(key: Key[T.Any]) -> SqlPersistT[Unit]:  #1353 (line in Coconut source)
    """
    deleteKey :: Key record -> ReaderT backend m ()
    -- persistent's delete
    """  #1357 (line in Coconut source)
    return _coconut_tail_call_of(_persistent_delete)(key)  #1358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteKey)  #1353 (line in Coconut source)


__all__ = [  #1361 (line in Coconut source)
    "Context",  #1362 (line in Coconut source)
    "SqlExpr",  #1363 (line in Coconut source)
    "EntityRef",  #1364 (line in Coconut source)
    "val",  #1365 (line in Coconut source)
    "valkey",  #1366 (line in Coconut source)
    "unsafeSqlValue",  #1367 (line in Coconut source)
    "unsafeSqlFunction",  #1368 (line in Coconut source)
    "unsafeSqlBinOp",  #1369 (line in Coconut source)
    "unsafeSqlCastAs",  #1370 (line in Coconut source)
    "not_",  #1371 (line in Coconut source)
    "between",  #1372 (line in Coconut source)
    "isNothing",  #1373 (line in Coconut source)
    "isNothing_",  #1374 (line in Coconut source)
    "just",  #1375 (line in Coconut source)
    "joinV",  #1376 (line in Coconut source)
    "withNonNull",  #1377 (line in Coconut source)
    "coalesce",  #1378 (line in Coconut source)
    "coalesceDefault",  #1379 (line in Coconut source)
    "countRows",  #1380 (line in Coconut source)
    "count",  #1381 (line in Coconut source)
    "countDistinct",  #1382 (line in Coconut source)
    "sum_",  #1383 (line in Coconut source)
    "min_",  #1384 (line in Coconut source)
    "max_",  #1385 (line in Coconut source)
    "avg_",  #1386 (line in Coconut source)
    "round_",  #1387 (line in Coconut source)
    "ceiling_",  #1388 (line in Coconut source)
    "floor_",  #1389 (line in Coconut source)
    "castNum",  #1390 (line in Coconut source)
    "castString",  #1391 (line in Coconut source)
    "lower_",  #1392 (line in Coconut source)
    "upper_",  #1393 (line in Coconut source)
    "trim_",  #1394 (line in Coconut source)
    "ltrim_",  #1395 (line in Coconut source)
    "rtrim_",  #1396 (line in Coconut source)
    "length_",  #1397 (line in Coconut source)
    "like",  #1398 (line in Coconut source)
    "ilike",  #1399 (line in Coconut source)
    "wild",  #1400 (line in Coconut source)
    "concat_",  #1401 (line in Coconut source)
    "when_",  #1402 (line in Coconut source)
    "else_",  #1403 (line in Coconut source)
    "case_",  #1404 (line in Coconut source)
    "where_",  #1405 (line in Coconut source)
    "groupBy",  #1406 (line in Coconut source)
    "groupBy_",  #1407 (line in Coconut source)
    "having",  #1408 (line in Coconut source)
    "OrderBy",  #1409 (line in Coconut source)
    "asc",  #1410 (line in Coconut source)
    "desc",  #1411 (line in Coconut source)
    "orderBy",  #1412 (line in Coconut source)
    "limit",  #1413 (line in Coconut source)
    "offset",  #1414 (line in Coconut source)
    "distinct",  #1415 (line in Coconut source)
    "From",  #1416 (line in Coconut source)
    "Join",  #1417 (line in Coconut source)
    "OnClauseWithoutMatchingJoinException",  #1418 (line in Coconut source)
    "table",  #1419 (line in Coconut source)
    "from_",  #1420 (line in Coconut source)
    "innerJoin",  #1421 (line in Coconut source)
    "leftJoin",  #1422 (line in Coconut source)
    "rightJoin",  #1423 (line in Coconut source)
    "fullOuterJoin",  #1424 (line in Coconut source)
    "crossJoin",  #1425 (line in Coconut source)
    "on",  #1426 (line in Coconut source)
    "SetOperation",  #1427 (line in Coconut source)
    "union_",  #1428 (line in Coconut source)
    "unionAll_",  #1429 (line in Coconut source)
    "except_",  #1430 (line in Coconut source)
    "intersect_",  #1431 (line in Coconut source)
    "selectQuery",  #1432 (line in Coconut source)
    "with_",  #1433 (line in Coconut source)
    "withRecursive",  #1434 (line in Coconut source)
    "subSelect",  #1435 (line in Coconut source)
    "subSelectMaybe",  #1436 (line in Coconut source)
    "subSelectCount",  #1437 (line in Coconut source)
    "subSelectUnsafe",  #1438 (line in Coconut source)
    "exists",  #1439 (line in Coconut source)
    "notExists",  #1440 (line in Coconut source)
    "ValueList",  #1441 (line in Coconut source)
    "valList",  #1442 (line in Coconut source)
    "justList",  #1443 (line in Coconut source)
    "subList_select",  #1444 (line in Coconut source)
    "in_",  #1445 (line in Coconut source)
    "notIn",  #1446 (line in Coconut source)
    "select",  #1447 (line in Coconut source)
    "selectOne",  #1448 (line in Coconut source)
    "selectSource",  #1449 (line in Coconut source)
    "renderQuerySelect",  #1450 (line in Coconut source)
    "delete",  #1451 (line in Coconut source)
    "deleteCount",  #1452 (line in Coconut source)
    "renderQueryDelete",  #1453 (line in Coconut source)
    "set_",  #1454 (line in Coconut source)
    "update",  #1455 (line in Coconut source)
    "updateCount",  #1456 (line in Coconut source)
    "renderQueryUpdate",  #1457 (line in Coconut source)
    "insertSelect",  #1458 (line in Coconut source)
    "insertSelectCount",  #1459 (line in Coconut source)
    "renderQueryInsertInto",  #1460 (line in Coconut source)
    "deleteKey", "_coconut_op_U5e_U2e", "_coconut_op_U26_U26_U2e", "_coconut_op_U2b_U2e", "_coconut_op_U2d_U2e", "_coconut_op_U2a_U2e", "_coconut_op_U2f_U2e", "_coconut_op_U2b_U2b_U2e",  #1461 (line in Coconut source)
    "Clause",  #1469 (line in Coconut source)
    "Render",  #1470 (line in Coconut source)
    "SqlQuery"]  #1471 (line in Coconut source)
