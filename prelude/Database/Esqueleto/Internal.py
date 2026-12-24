#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3277a62e

# Compiled with Coconut version 3.4.0-post_dev38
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
from prelude.Database.Persist.Sql.Filter import decorateSQLWithLimitOffset  #20 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import showSqlFilter  #20 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import RowType  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _tuple_type  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import queryRows  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import rowType  #21 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #21 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #30 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #30 (line in Coconut source)
from prelude.Database.Persist.Types import Add  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Assign  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Divide  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #31 (line in Coconut source)
from prelude.Database.Persist.Types import EntityField  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Eq  #31 (line in Coconut source)
from prelude.Database.Persist.Types import In  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Multiply  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Ne  #31 (line in Coconut source)
from prelude.Database.Persist.Types import NotIn  #31 (line in Coconut source)
from prelude.Database.Persist.Types import PersistFilter  #31 (line in Coconut source)
from prelude.Database.Persist.Types import PersistUpdate  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Subtract  #31 (line in Coconut source)
from prelude.Database.Persist.Types import Update  #31 (line in Coconut source)
from prelude.Database.Persist.Types import _checked_field  #31 (line in Coconut source)
from prelude.Database.Persist.Types import _not_null  #31 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #31 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #31 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #31 (line in Coconut source)
from prelude.Database.Persist.Types import persistFieldDef  #31 (line in Coconut source)



# Expressions:


if TYPE_CHECKING:  #67 (line in Coconut source)
    Clause = _coconut.TypeAliasType("Clause", '(_coconut.typing.Tuple[str, T.List[PersistValue]])')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    Clause = _coconut_type_alias('Clause', '(_coconut.typing.Tuple[str, T.List[PersistValue]])', _coconut.globals())  #67 (line in Coconut source)



class Context(_coconut.typing.NamedTuple("Context", [("conn", 'SqlBackend'), ("used", 'frozenset[str]')])):  #70 (line in Coconut source)
    """
    -- what an expression can depend on when it's written: the connection,
    --  and the names of tables around it, which a subquery can't use again
    """  #74 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('conn', 'used')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        conn: SqlBackend  #70 (line in Coconut source)
        used: frozenset[str]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conn, used,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conn', 'used'))  #70 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    Render = _coconut.TypeAliasType("Render", '_coconut.typing.Callable[[Context], Clause]')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    Render = _coconut_type_alias('Render', '_coconut.typing.Callable[[Context], Clause]', _coconut.globals())  #77 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_SqlExpr(_coconut.typing.Tuple['Render', 'T.Any', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
        __match_args__ = ('render', 'tp', 'simple')  #80 (line in Coconut source)
        def __new__(cls, render: 'Render', tp: 'T.Any', simple: 'bool') -> 'SqlExpr[_coconut.typing.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def render(self) -> 'Render':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def tp(self) -> 'T.Any':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def simple(self) -> 'bool':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_SqlExpr(_coconut.typing.NamedTuple("SqlExpr", [("render", 'Render'), ("tp", 'T.Any'), ("simple", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class SqlExpr(_coconut_data_fields_SqlExpr[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
    """
    data SqlExpr a
    -- part of a query, and the type of what it gives. If it isn't simple, it
    --  needs parentheses in another. Comparisons and arithmetic are the
    --  operators with dots, whose other side can be a plain value:
    --  (p.age >=. 18) &&. (p.name !=. "Ann")
    """  #87 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('render', 'tp', 'simple')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        render: Render  #80 (line in Coconut source)
        tp: T.Any  #80 (line in Coconut source)
        simple: bool  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, tp, simple,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls, render: Render, tp: T.Any, simple: bool=True) -> 'SqlExpr[_coconut.typing.Any]':  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (render, tp, simple))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #80 (line in Coconut source)
        _field_defaults = {"simple": __new__.__defaults__[0]}  #80 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def __sqlCompare__(  #88 (line in Coconut source)
        self,  #89 (line in Coconut source)
        op: PersistFilter,  #90 (line in Coconut source)
        other: T.Any  #91 (line in Coconut source)
        ) -> SqlExpr[bool]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, op, other)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __sqlOr__(self, other: T.Any) -> SqlExpr[bool]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlBinOp)(  #94 (line in Coconut source)
            " OR ", self, other, bool)  #95 (line in Coconut source)


    def __bool__(self) -> T.NoReturn:  #98 (line in Coconut source)
        raise TypeError(  #99 (line in Coconut source)
            "an SqlExpr is only known by the database: use &&., ||., and not_ rather than and, or, and not")  #100 (line in Coconut source)


    def __repr__(self) -> str:  #103 (line in Coconut source)
        return "<SqlExpr>"  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'tp', 'simple'))  #103 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #106 (line in Coconut source)
class EntityRef(_coconut.typing.Generic[_coconut_typevar_R_0]):  #106 (line in Coconut source)
    """
    type SqlEntity ent = SqlExpr (Entity ent)
    -- a table of a query, whose fields are its attributes (and its key is
    --  Id): p.name is Haskell's p ^. PersonName. With an outer join it may
    --  be null, and then so may they, as with Haskell's ?.
    """  #112 (line in Coconut source)

    def __init__(  #114 (line in Coconut source)
        self,  #115 (line in Coconut source)
        entity: type[_coconut_typevar_R_0],  #116 (line in Coconut source)
        alias: str,  #117 (line in Coconut source)
        prefix: str="",  #118 (line in Coconut source)
        nullable: bool=False):  #119 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #121 (line in Coconut source)
        self._alias = alias  # NOQA (setting a new object's fields)  #122 (line in Coconut source)
        self._prefix = prefix  # NOQA (setting a new object's fields)  #123 (line in Coconut source)
        self._nullable = nullable  # NOQA (setting a new object's fields)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __getattr__(self, name: str) -> SqlExpr[T.Any]:  #126 (line in Coconut source)
        if name.startswith("__"):  #127 (line in Coconut source)
            raise AttributeError(name)  #128 (line in Coconut source)
        return _coconut_tail_call_of(_field_of)(self, _checked_field(self._entity, name))  #129 (line in Coconut source)


    def __repr__(self) -> str:  #131 (line in Coconut source)
        return f"<EntityRef {self._entity.__name__}>"  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

def _field_of(ref: EntityRef[T.Any], name: str) -> SqlExpr[T.Any]:  #134 (line in Coconut source)
    definition = entityDef(ref._entity)  #135 (line in Coconut source)
    if name == "Id" and len(definition.entityPrimary) > 1:  #136 (line in Coconut source)
        raise TypeError(  #137 (line in Coconut source)
            f"the key of {ref._entity.__name__} is several columns: use its fields")  #138 (line in Coconut source)
    found = definition.entityPrimary[0] if name == "Id" and definition.entityPrimary else (  #140 (line in Coconut source)
        persistFieldDef(EntityField(ref._entity, name)))  #141 (line in Coconut source)
    tp: T.Any = Key[ref._entity] if name == "Id" else found.fieldType  #143 (line in Coconut source)
    return SqlExpr(  #144 (line in Coconut source)
        _column(ref._alias, ref._prefix + found.fieldDB),  #145 (line in Coconut source)
        _maybe_type(tp) if ref._nullable else tp)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_of)  #134 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _coconut_op_U5e_U2e(ref: EntityRef[T.Any], field: EntityField[T.Any, T.Any]) -> SqlExpr[T.Any]:  #150 (line in Coconut source)
    """
    (^.) :: SqlExpr (Entity val) -> EntityField val typ -> SqlExpr (Value typ)
    -- the same as an attribute: p ^. P.name is p.name
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(ref, field.name)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #150 (line in Coconut source)


def _column(alias: str, name: str) -> Render:  #158 (line in Coconut source)
    return lambda ctx: (  #158 (line in Coconut source)
        f"{ctx.conn.connEscape(alias)}.{ctx.conn.connEscape(name)}", [])  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #158 (line in Coconut source)


def _maybe_type(tp: T.Any) -> T.Any:  #163 (line in Coconut source)
    """The type of something that can also be NULL."""  #164 (line in Coconut source)
    return tp if _not_null(tp) is not tp else Maybe[tp]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_type)  #163 (line in Coconut source)


def _raw(text: str) -> Render:  #168 (line in Coconut source)
    return lambda _: (text, [])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #168 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _expr(x: T.Any) -> SqlExpr[T.Any]:  #171 (line in Coconut source)
        """An expression, from one or a plain value."""  #171 (line in Coconut source)

        if _coconut.isinstance(x, SqlExpr):  #174 (line in Coconut source)
            _coconut_case_x_0 = x  #174 (line in Coconut source)
            return _coconut_case_x_0  #174 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #175 (line in Coconut source)
            _coconut_case_x_1 = x  #175 (line in Coconut source)
            raise TypeError(f"{_coconut_case_x_1!r} is a whole table: use one of its fields")  #176 (line in Coconut source)
        return val(x)  #177 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SqlExpr[T.Any]'})  #172 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """An expression, from one or a plain value."""  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, SqlExpr):  #174 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)

                return x  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, EntityRef):  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)

                raise TypeError(f"{x!r} is a whole table: use one of its fields")  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)

                return _coconut_tail_call_of(val)(x)  #177 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expr:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




def _in_parens(x: SqlExpr[T.Any]) -> Render:  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _coconut_lambda_0(ctx: Context) -> Clause:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_around)("(", x.render(ctx), ")")  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #181 (line in Coconut source)
        lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #184 (line in Coconut source)



    return (x.render  #182 (line in Coconut source)
        if x.simple  #183 (line in Coconut source)
        else (_coconut_lambda_0))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_parens)  #180 (line in Coconut source)


def _around(before: str, clause: Clause, after: str) -> Clause:  #188 (line in Coconut source)
    return (before + clause[0] + after, clause[1])  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #188 (line in Coconut source)


def _joined(sep: str, clauses: _coconut.typing.Sequence[Clause]) -> Clause:  #193 (line in Coconut source)
    return (sep.join((sql for sql, _ in clauses)), [x for _, xs in clauses for x in xs])  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #193 (line in Coconut source)


def _all_of(sep: str, renders: _coconut.typing.Sequence[Render]) -> Render:  #198 (line in Coconut source)
    return lambda ctx: _joined(  #198 (line in Coconut source)
        sep, [render(ctx) for render in renders])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #198 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #203 (line in Coconut source)

def val(x: _coconut_typevar_A_1) -> SqlExpr[_coconut_typevar_A_1]:  #203 (line in Coconut source)
    """
    val :: PersistField typ => typ -> SqlExpr (Value typ)
    -- a value of the program's. It isn't often needed, since operators and
    --  functions take plain values too
    """  #208 (line in Coconut source)
    return SqlExpr(lambda _: ("?", [toPersistValue(x),]), _type_of(x))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(val)  #203 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def _type_of(x: T.Any) -> T.Any:  #212 (line in Coconut source)
        """The type to read a value back as."""  #212 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #215 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Just)(x)[0]  #215 (line in Coconut source)
            return _maybe_type(_type_of(_coconut_case_x_2))  #215 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #216 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #216 (line in Coconut source)
            _coconut_case_x_3 = x  #216 (line in Coconut source)
            return Maybe[T.Any]  #216 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Key, _coconut.typing.cast(Key, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #217 (line in Coconut source)
            _coconut_case_x_4 = x  #217 (line in Coconut source)
            return Key[_coconut_case_x_4.entity]  #217 (line in Coconut source)
        _coconut_case_item_0 = x  #218 (line in Coconut source)
        if _coconut.bool():  #218 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #218 (line in Coconut source)
            return type(_coconut_case_x_5)  #218 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #219 (line in Coconut source)
        if _coconut_case_x_6 is None or (isinstance)(_coconut_case_x_6, (list, dict)):  #219 (line in Coconut source)
            return T.Any  #219 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #220 (line in Coconut source)
        return type(_coconut_case_x_7)  #220 (line in Coconut source)


else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #213 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """The type to read a value back as."""  #212 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_1:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just):  #215 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)

                return _coconut_tail_call_of(_maybe_type)(_type_of(x))  #215 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #216 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, Nothing):  #216 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                x = _coconut_match_set_name_x  #216 (line in Coconut source)

                return Maybe[T.Any]  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #217 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Key):  #217 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)
                x = _coconut_match_set_name_x  #217 (line in Coconut source)

                return Key[x.entity]  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #218 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, (bool, int, float, str, bytes)):  #218 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                x = _coconut_match_set_name_x  #218 (line in Coconut source)

                return type(x)  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)
                if x is None or (isinstance)(x, (list, dict)):  #219 (line in Coconut source)

                    return T.Any  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return type(x)  #220 (line in Coconut source)



        if _coconut_match_check_1 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of:', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def valkey(entity: type[_coconut_typevar_R_1], n: int) -> SqlExpr[Key[_coconut_typevar_R_1]]:  #223 (line in Coconut source)
    """
    valkey :: (ToBackendKey SqlBackend entity) => Int64 -> SqlExpr (Value (Key entity))
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(val)(Key(entity, n))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valkey)  #223 (line in Coconut source)


def unsafeSqlValue(text: str, tp: T.Any=T.Any) -> SqlExpr[T.Any]:  #230 (line in Coconut source)
    """
    unsafeSqlValue :: Builder -> SqlExpr (Value a)
    -- SQL of your own, and the type of what it gives
    """  #234 (line in Coconut source)
    return SqlExpr(_raw(text), tp)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlValue)  #230 (line in Coconut source)


def unsafeSqlFunction(name: str, *args: T.Any, tp: T.Any=T.Any) -> SqlExpr[T.Any]:  #238 (line in Coconut source)
    """
    unsafeSqlFunction :: UnsafeSqlFunctionArgument a => Builder -> a -> SqlExpr (Value b)
    -- a call of one of the database's functions:
    --  unsafeSqlFunction("hex", p.photo, tp=str)
    """  #243 (line in Coconut source)
    arguments = _all_of(", ", [_expr(x).render for x in args])  #244 (line in Coconut source)
    return SqlExpr(lambda ctx: _around(name + "(", arguments(ctx), ")"), tp)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlFunction)  #238 (line in Coconut source)


def unsafeSqlBinOp(op: str, a: T.Any, b: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #248 (line in Coconut source)
    """
    unsafeSqlBinOp :: Builder -> SqlExpr (Value a) -> SqlExpr (Value b) -> SqlExpr (Value c)
    -- one of the database's operators, with spaces around it
    """  #252 (line in Coconut source)
    return SqlExpr(_all_of(op, [_in_parens(_expr(a)), _in_parens(_expr(b))]), tp, False)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlBinOp)  #248 (line in Coconut source)


def unsafeSqlCastAs(sql_type: str, x: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #256 (line in Coconut source)
    """
    unsafeSqlCastAs :: Text -> SqlExpr (Value a) -> SqlExpr (Value b)
    """  #259 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("CAST(", _expr(x).render(ctx), f" AS {sql_type})"), tp)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSqlCastAs)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _compared(x: SqlExpr[T.Any], op: PersistFilter, y: T.Any) -> SqlExpr[bool]:  #263 (line in Coconut source)
    _coconut_case_match_to_0 = op  #264 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, In):  #265 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, In, 'In', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #265 (line in Coconut source)
            _coconut_case_match_check_0 = True  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
        return _coconut_tail_call_of(in_)(x, y)  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NotIn):  #266 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #266 (line in Coconut source)
                _coconut_case_match_check_0 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
            return _coconut_tail_call_of(notIn)(x, y)  #266 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Eq):  #267 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #267 (line in Coconut source)
                _coconut_case_match_check_0 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(y, Nothing)):  #267 (line in Coconut source)
            _coconut_case_match_check_0 = False  #267 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                assert (isinstance)(y, Nothing)  #267 (line in Coconut source)
            return _coconut_tail_call_of(isNothing)(x)  #267 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ne):  #268 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #268 (line in Coconut source)
                _coconut_case_match_check_0 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(y, Nothing)):  #268 (line in Coconut source)
            _coconut_case_match_check_0 = False  #268 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                assert (isinstance)(y, Nothing)  #268 (line in Coconut source)
            return _coconut_tail_call_of(not_)(isNothing(x))  #268 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ne):  #269 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #269 (line in Coconut source)
                _coconut_case_match_check_0 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(unsafeSqlBinOp)(" != ", x, y, bool)  #269 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        try: assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(In, 0)[0] or In, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn, _coconut.unhandled_data_type(Ne, 0)[0] or Ne))  #270 (line in Coconut source)
        finally: pass  #270 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(f" {showSqlFilter(op)} ", x, y, bool)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared)  #263 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _coconut_op_U26_U26_U2e(a: T.Any, b: T.Any) -> SqlExpr[bool]:  #273 (line in Coconut source)
    """
    (&&.) :: SqlExpr (Value Bool) -> SqlExpr (Value Bool) -> SqlExpr (Value Bool)
    -- (all of these operators have the same precedence, unlike Haskell's, so
    --  the comparisons on each side need parentheses)
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" AND ", a, b, bool)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U2e)  #273 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _arithmetic(op: str, a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #282 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(  #282 (line in Coconut source)
        op, a, b, _expr(a).tp)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _coconut_op_U2b_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #287 (line in Coconut source)
    """
    (+.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" + ", a, b)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2e)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _coconut_op_U2d_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #294 (line in Coconut source)
    """
    (-.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" - ", a, b)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U2e)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _coconut_op_U2a_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #301 (line in Coconut source)
    """
    (*.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" * ", a, b)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2e)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _coconut_op_U2f_U2e(a: T.Any, b: T.Any) -> SqlExpr[T.Any]:  #308 (line in Coconut source)
    """
    (/.) :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value a) -> SqlExpr (Value a)
    -- of integers, an integer
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_arithmetic)(" / ", a, b)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2e)  #308 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _coconut_op_U2b_U2b_U2e(a: T.Any, b: T.Any) -> SqlExpr[str]:  #316 (line in Coconut source)
    """
    (++.) :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value s)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" || ", a, b, _expr(a).tp if (isinstance)(a, SqlExpr) else str)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2b_U2e)  #316 (line in Coconut source)


def not_(x: T.Any) -> SqlExpr[bool]:  #323 (line in Coconut source)
    """
    not_ :: SqlExpr (Value Bool) -> SqlExpr (Value Bool)
    """  #326 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("NOT ", _in_parens(_expr(x))(ctx), ""), bool, False)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #323 (line in Coconut source)


def between(x: T.Any, bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> SqlExpr[bool]:  #330 (line in Coconut source)
    """
    between :: PersistField a => SqlExpr (Value a) -> (SqlExpr (Value a), SqlExpr (Value a)) -> SqlExpr (Value Bool)
    """  #333 (line in Coconut source)
    low, high = bounds  #334 (line in Coconut source)
    render = _all_of(  #335 (line in Coconut source)
        " ", [  #336 (line in Coconut source)
            _in_parens(_expr(x)),  #338 (line in Coconut source)
            _raw("BETWEEN"),  #339 (line in Coconut source)
            _in_parens(_expr(low)),  #340 (line in Coconut source)
            _raw("AND"),  #341 (line in Coconut source)
            _in_parens(_expr(high))])  #342 (line in Coconut source)
    return SqlExpr(render, bool, False)  #345 (line in Coconut source)


# NULL:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #330 (line in Coconut source)


def isNothing(x: T.Any) -> SqlExpr[bool]:  #351 (line in Coconut source)
    """
    isNothing :: PersistField typ => SqlExpr (Value (Maybe typ)) -> SqlExpr (Value Bool)
    -- x ==. nothing is the same
    """  #355 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " IS NULL"), bool, False)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNothing)  #351 (line in Coconut source)


isNothing_ = isNothing  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def just(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #362 (line in Coconut source)
    """
    just :: SqlExpr (Value typ) -> SqlExpr (Value (Maybe typ))
    -- changes only the type
    """  #366 (line in Coconut source)
    found = _expr(x)  #367 (line in Coconut source)
    return _coconut_tail_call_of(found._replace)(tp=_maybe_type(found.tp))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #362 (line in Coconut source)


def joinV(x: SqlExpr[T.Any]) -> SqlExpr[T.Any]:  #371 (line in Coconut source)
    """
    joinV :: SqlExpr (Value (Maybe (Maybe typ))) -> SqlExpr (Value (Maybe typ))
    """  #374 (line in Coconut source)
    return x  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinV)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def withNonNull(  #378 (line in Coconut source)
    x: SqlExpr[T.Any],  #379 (line in Coconut source)
    func: _coconut.typing.Callable[[SqlExpr[T.Any]], SqlQuery[T.Any]]  #380 (line in Coconut source)
    ) -> SqlQuery[T.Any]:  #381 (line in Coconut source)
    """
    withNonNull :: SqlExpr (Value (Maybe typ)) -> (SqlExpr (Value typ) -> SqlQuery a) -> SqlQuery a
    -- only the rows where x isn't null, for which it has a type without a Maybe
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(where_(not_(isNothing(x))), func(x._replace(tp=_not_null(x.tp))))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonNull)  #378 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def coalesce(xs: _coconut.typing.Sequence[T.Any]) -> SqlExpr[T.Any]:  #389 (line in Coconut source)
    """
    coalesce :: PersistField a => [SqlExpr (Value (Maybe a))] -> SqlExpr (Value (Maybe a))
    -- the first that isn't null
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COALESCE", *xs, tp=_expr(xs[0]).tp)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coalesce)  #389 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def coalesceDefault(xs: _coconut.typing.Sequence[T.Any], default: T.Any) -> SqlExpr[T.Any]:  #397 (line in Coconut source)
    """
    coalesceDefault :: PersistField a => [SqlExpr (Value (Maybe a))] -> SqlExpr (Value a) -> SqlExpr (Value a)
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COALESCE", *xs, default, tp=_not_null(_expr(xs[0]).tp))  #401 (line in Coconut source)


# Functions:


#: countRows :: Num a => SqlExpr (Value a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(coalesceDefault)  #397 (line in Coconut source)


countRows: SqlExpr[int] = SqlExpr(_raw("COUNT(*)"), int)  #408 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def count(x: T.Any) -> SqlExpr[int]:  #411 (line in Coconut source)
    """
    count :: Num a => SqlExpr (Value typ) -> SqlExpr (Value a)
    -- how many aren't null
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("COUNT", x, tp=int)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #411 (line in Coconut source)


def countDistinct(x: T.Any) -> SqlExpr[int]:  #419 (line in Coconut source)
    """
    countDistinct :: Num a => SqlExpr (Value typ) -> SqlExpr (Value a)
    """  #422 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("COUNT(DISTINCT ", _expr(x).render(ctx), ")"), int)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countDistinct)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def _aggregate(name: str, x: T.Any) -> SqlExpr[T.Any]:  #426 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)(  #426 (line in Coconut source)
        name, x, tp=_maybe_type(_expr(x).tp))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aggregate)  #426 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def sum_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #431 (line in Coconut source)
    """
    sum_ :: (PersistField a, PersistField b) => SqlExpr (Value a) -> SqlExpr (Value (Maybe b))
    -- Nothing if there aren't any rows
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("SUM", x)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #431 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def min_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #439 (line in Coconut source)
    """
    min_ :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe a))
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("MIN", x)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min_)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def max_(x: T.Any) -> SqlExpr[Maybe[T.Any]]:  #446 (line in Coconut source)
    """
    max_ :: PersistField a => SqlExpr (Value a) -> SqlExpr (Value (Maybe a))
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("MAX", x)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max_)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def avg_(x: T.Any) -> SqlExpr[Maybe[float]]:  #453 (line in Coconut source)
    """
    avg_ :: (PersistField a, PersistField b) => SqlExpr (Value a) -> SqlExpr (Value (Maybe b))
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("AVG", x, tp=Maybe[float])  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avg_)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def round_(x: T.Any) -> SqlExpr[float]:  #460 (line in Coconut source)
    """
    round_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("ROUND", x, tp=float)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round_)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def ceiling_(x: T.Any) -> SqlExpr[float]:  #467 (line in Coconut source)
    """
    ceiling_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("CEILING", x, tp=float)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling_)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def floor_(x: T.Any) -> SqlExpr[float]:  #474 (line in Coconut source)
    """
    floor_ :: (PersistField a, Num a, PersistField b, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("FLOOR", x, tp=float)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor_)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def castNum(x: T.Any, tp: T.Any) -> SqlExpr[T.Any]:  #481 (line in Coconut source)
    """
    castNum :: (Num a, Num b) => SqlExpr (Value a) -> SqlExpr (Value b)
    -- changes only the type, to int or float
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(_expr(x)._replace)(tp=tp)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castNum)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def castString(x: T.Any, tp: T.Any=str) -> SqlExpr[T.Any]:  #489 (line in Coconut source)
    """
    castString :: (SqlString s, SqlString r) => SqlExpr (Value s) -> SqlExpr (Value r)
    -- changes only the type
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(_expr(x)._replace)(tp=tp)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castString)  #489 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _of_text(name: str, x: T.Any) -> SqlExpr[str]:  #497 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)(  #497 (line in Coconut source)
        name, x, tp=_expr(x).tp)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_text)  #497 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def lower_(x: T.Any) -> SqlExpr[str]:  #502 (line in Coconut source)
    """
    lower_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("LOWER", x)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lower_)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def upper_(x: T.Any) -> SqlExpr[str]:  #509 (line in Coconut source)
    """
    upper_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("UPPER", x)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upper_)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def trim_(x: T.Any) -> SqlExpr[str]:  #516 (line in Coconut source)
    """
    trim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("TRIM", x)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim_)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def ltrim_(x: T.Any) -> SqlExpr[str]:  #523 (line in Coconut source)
    """
    ltrim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("LTRIM", x)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ltrim_)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def rtrim_(x: T.Any) -> SqlExpr[str]:  #530 (line in Coconut source)
    """
    rtrim_ :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s)
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(_of_text)("RTRIM", x)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rtrim_)  #530 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def length_(x: T.Any) -> SqlExpr[int]:  #537 (line in Coconut source)
    """
    length_ :: (SqlString s, Num a) => SqlExpr (Value s) -> SqlExpr (Value a)
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlFunction)("LENGTH", x, tp=int)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length_)  #537 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def like(x: T.Any, pattern: T.Any) -> SqlExpr[bool]:  #544 (line in Coconut source)
    """
    like :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value Bool)
    -- like(p.name, wild ++. "ohn" ++. wild), or like(p.name, "%ohn%")
    """  #548 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSqlBinOp)(" LIKE ", x, pattern, bool)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(like)  #544 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def ilike(x: T.Any, pattern: T.Any) -> SqlExpr[bool]:  #552 (line in Coconut source)
    """
    ilike :: SqlString s => SqlExpr (Value s) -> SqlExpr (Value s) -> SqlExpr (Value Bool)
    -- like, but ignoring case
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(like)(lower_(x), lower_(pattern))  #557 (line in Coconut source)


#: (%) :: SqlString s => SqlExpr (Value s)
#: -- anything, in a pattern for like
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ilike)  #552 (line in Coconut source)


wild: SqlExpr[str] = SqlExpr(_raw("'%'"), str)  #562 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #562 (line in Coconut source)


def concat_(xs: _coconut.typing.Sequence[T.Any]) -> SqlExpr[str]:  #565 (line in Coconut source)
    """
    concat_ :: SqlString s => [SqlExpr (Value s)] -> SqlExpr (Value s)
    """  #568 (line in Coconut source)
    return reduce((_coconut_op_U2b_U2b_U2e), xs)  #569 (line in Coconut source)


# CASE:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat_)  #565 (line in Coconut source)


def when_(cond: T.Any, result: T.Any) -> (_coconut.typing.Tuple[SqlExpr[bool], SqlExpr[T.Any]]):  #575 (line in Coconut source)
    """
    when_ :: SqlExpr (Value Bool) -> () -> SqlExpr a -> (SqlExpr (Value Bool), SqlExpr a)
    -- (its then_ isn't needed)
    """  #579 (line in Coconut source)
    return (_expr(cond), _expr(result))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(when_)  #575 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def else_(x: T.Any) -> SqlExpr[T.Any]:  #583 (line in Coconut source)
    """
    else_ :: expr a -> expr a
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(_expr)(x)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(else_)  #583 (line in Coconut source)


def case_(cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])], otherwise: T.Any) -> SqlExpr[T.Any]:  #590 (line in Coconut source)
    """
    case_ :: PersistField a => [(SqlExpr (Value Bool), SqlExpr (Value a))] -> SqlExpr (Value a) -> SqlExpr (Value a)
    -- case_([(p.age <. 18, "child")], "adult")
    """  #594 (line in Coconut source)
    parts = [part for cond, result in cases for part in (  #595 (line in Coconut source)
        _raw("WHEN"), _in_parens(_expr(cond)), _raw("THEN"), _in_parens(_expr(result)))]  #596 (line in Coconut source)
    return SqlExpr(  #598 (line in Coconut source)
        _all_of(" ", [_raw("CASE"), *parts, _raw("ELSE"), _in_parens(_expr(otherwise)), _raw("END")]),  #599 (line in Coconut source)
        _expr(cases[0][1]).tp if cases else _expr(otherwise).tp)  #600 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_)  #590 (line in Coconut source)


class _Parts(_coconut.typing.NamedTuple("_Parts", [("from_", 'T.Tuple[Render, ...]'), ("where_", 'T.Tuple[SqlExpr[bool], ...]'), ("group_by", 'T.Tuple[Render, ...]'), ("having", 'T.Tuple[SqlExpr[bool], ...]'), ("order_by", 'T.Tuple[Render, ...]'), ("limit", 'int'), ("offset", 'int'), ("distinct", 'bool'), ("sets", 'T.Tuple[Update[T.Any], ...]'), ("ctes", 'T.Tuple[Render, ...]'), ("recursive", 'bool'), ("used", 'frozenset[str]')])):  #607 (line in Coconut source)
    """The clauses of a query so far, and the names that its tables have."""  #621 (line in Coconut source)


#: newtype SqlQuery a
#: -- a Monad, whose actions add clauses to a query
    __slots__ = ()  #607 (line in Coconut source)
    _coconut_is_data = True  #607 (line in Coconut source)
    __match_args__ = ('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'used')  #607 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #607 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #607 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #607 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #607 (line in Coconut source)
    def __eq__(self, other):  #607 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #607 (line in Coconut source)
    def __hash__(self):  #607 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #607 (line in Coconut source)
    if not TYPE_CHECKING:  #607 (line in Coconut source)
        from_: T.Tuple[Render, ...]  #607 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]  #607 (line in Coconut source)
        group_by: T.Tuple[Render, ...]  #607 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]  #607 (line in Coconut source)
        order_by: T.Tuple[Render, ...]  #607 (line in Coconut source)
        limit: int  #607 (line in Coconut source)
        offset: int  #607 (line in Coconut source)
        distinct: bool  #607 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]  #607 (line in Coconut source)
        ctes: T.Tuple[Render, ...]  #607 (line in Coconut source)
        recursive: bool  #607 (line in Coconut source)
        used: frozenset[str]  #607 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #607 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #607 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #607 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #607 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #607 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, used,) = _coconut.data_field_getters(12)  #607 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #607 (line in Coconut source)
    def __new__(cls,  #607 (line in Coconut source)
        from_: T.Tuple[Render, ...]=(),  #608 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]=(),  #609 (line in Coconut source)
        group_by: T.Tuple[Render, ...]=(),  #610 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]=(),  #611 (line in Coconut source)
        order_by: T.Tuple[Render, ...]=(),  #612 (line in Coconut source)
        limit: int=0,  #613 (line in Coconut source)
        offset: int=0,  #614 (line in Coconut source)
        distinct: bool=False,  #615 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]=(),  #616 (line in Coconut source)
        ctes: T.Tuple[Render, ...]=(),  #617 (line in Coconut source)
        recursive: bool=False,  #618 (line in Coconut source)
        used: frozenset[str]=frozenset()):  #619 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, used))  #607 (line in Coconut source)
    if not TYPE_CHECKING:  #607 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #607 (line in Coconut source)
        _field_defaults = {"from_": __new__.__defaults__[0], "where_": __new__.__defaults__[1], "group_by": __new__.__defaults__[2], "having": __new__.__defaults__[3], "order_by": __new__.__defaults__[4], "limit": __new__.__defaults__[5], "offset": __new__.__defaults__[6], "distinct": __new__.__defaults__[7], "sets": __new__.__defaults__[8], "ctes": __new__.__defaults__[9], "recursive": __new__.__defaults__[10], "used": __new__.__defaults__[11]}  #607 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'used'))  #607 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #626 (line in Coconut source)
if TYPE_CHECKING:  #626 (line in Coconut source)
    SqlQuery = _coconut.TypeAliasType("SqlQuery", 'State[_Parts, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #626 (line in Coconut source)
else:  #626 (line in Coconut source)
    SqlQuery = _coconut_type_alias('SqlQuery', 'State[_Parts, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #626 (line in Coconut source)



# (a query that's only pure(...) isn't a State until it's used)
_QUERIES = (State, Pure)  #630 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def _add(**new: T.Tuple[T.Any, ...]) -> SqlQuery[Unit]:  #633 (line in Coconut source)
    """Adds to some of the clauses."""  #634 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    def _coconut_lambda_1(parts: _Parts):  #637 (line in Coconut source)
        return _coconut_tail_call_of(parts._replace)(  #637 (line in Coconut source)
                    **{name: getattr(parts, name) + xs for name, xs in new.items()})  #638 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #635 (line in Coconut source)
            lambda: {"_Parts": lambda: _Parts})  #637 (line in Coconut source)



    return _coconut_tail_call_of(modify)((_coconut_lambda_1))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #633 (line in Coconut source)


def _condition(x: T.Any) -> SqlExpr[bool]:  #644 (line in Coconut source)
    if not (isinstance)(x, SqlExpr):  #645 (line in Coconut source)
        raise TypeError(  #646 (line in Coconut source)
            f"a condition of a query should be an SqlExpr, not {x!r} (compare with ==., rather than ==)")  #647 (line in Coconut source)
    return x  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condition)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def where_(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #652 (line in Coconut source)
    """
    where_ :: SqlExpr (Value Bool) -> SqlQuery ()
    -- only the rows that every condition is true of
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(_add)(where_=tuple(map(_condition, conds)))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_)  #652 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def groupBy(*exprs: T.Any) -> SqlQuery[Unit]:  #660 (line in Coconut source)
    """
    groupBy :: ToSomeValues a => a -> SqlQuery ()
    -- one result for all the rows with the same values (or tables' keys)
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(_add)(group_by=tuple((_group_key(x) for x in exprs)))  #665 (line in Coconut source)


#: groupBy_ :: ToSomeValues a => a -> SqlQuery ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #660 (line in Coconut source)


groupBy_ = groupBy  #669 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _group_key(x: T.Any) -> Render:  #672 (line in Coconut source)
    if (isinstance)(x, EntityRef):  #676 (line in Coconut source)
        return _coconut_tail_call_of(_all_of)(", ", [  #673 (line in Coconut source)
            _column(x._alias, x._prefix + field.fieldDB)  #674 (line in Coconut source)
            for field in getEntityKeyFields(entityDef(x._entity))])  #675 (line in Coconut source)
    return _expr(x).render  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_key)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def having(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #679 (line in Coconut source)
    """
    having :: SqlExpr (Value Bool) -> SqlQuery ()
    -- where_, but of the groups that groupBy makes
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(_add)(having=tuple(map(_condition, conds)))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(having)  #679 (line in Coconut source)


class OrderBy(_coconut.typing.NamedTuple("OrderBy", [("render", 'Render')])):  #687 (line in Coconut source)
    """
    type OrderBy
    """  #690 (line in Coconut source)


    __slots__ = ()  #687 (line in Coconut source)
    _coconut_is_data = True  #687 (line in Coconut source)
    __match_args__ = ('render',)  #687 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #687 (line in Coconut source)
    def __eq__(self, other):  #687 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #687 (line in Coconut source)
    def __hash__(self):  #687 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #687 (line in Coconut source)
    if not TYPE_CHECKING:  #687 (line in Coconut source)
        render: Render  #687 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #687 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #687 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #687 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #687 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #687 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render,) = _coconut.data_field_getters(1)  #687 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #687 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render',))  #687 (line in Coconut source)

def asc(x: T.Any) -> OrderBy:  #693 (line in Coconut source)
    """
    asc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #696 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " ASC"))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asc)  #693 (line in Coconut source)


def desc(x: T.Any) -> OrderBy:  #700 (line in Coconut source)
    """
    desc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #703 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " DESC"))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #700 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def orderBy(orders: _coconut.typing.Sequence[OrderBy]) -> SqlQuery[Unit]:  #707 (line in Coconut source)
    """
    orderBy :: [SqlExpr OrderBy] -> SqlQuery ()
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(_add)(order_by=tuple(map((((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render"))), orders)))  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderBy)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def limit(n: int) -> SqlQuery[Unit]:  #714 (line in Coconut source)
    """
    limit :: Int64 -> SqlQuery ()
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", limit=n))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #714 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def offset(n: int) -> SqlQuery[Unit]:  #721 (line in Coconut source)
    """
    offset :: Int64 -> SqlQuery ()
    """  #724 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", offset=n))  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offset)  #721 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #728 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def distinct(query: SqlQuery[_coconut_typevar_A_3]) -> SqlQuery[_coconut_typevar_A_3]:  #728 (line in Coconut source)
    """
    distinct :: SqlQuery a -> SqlQuery a
    -- without results that are the same as another
    """  #732 (line in Coconut source)
    return _coconut_tail_call_of(query.__bind__)(lambda result: modify(((lambda _coconut_obj: _coconut_obj._replace(distinct=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", distinct=True))).__fmap__(const(result)))  #733 (line in Coconut source)


# Tables, and joining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #728 (line in Coconut source)


class From(_coconut.typing.NamedTuple("From", [("run", 'SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]'), ("is_join", 'bool')])):  #739 (line in Coconut source)
    """
    newtype From a
    -- what a query's rows are from: what each of its tables or subqueries is
    --  to the rest of the query, and how it's written
    """  #744 (line in Coconut source)


    __slots__ = ()  #739 (line in Coconut source)
    _coconut_is_data = True  #739 (line in Coconut source)
    __match_args__ = ('run', 'is_join')  #739 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #739 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #739 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #739 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #739 (line in Coconut source)
    def __eq__(self, other):  #739 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #739 (line in Coconut source)
    def __hash__(self):  #739 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #739 (line in Coconut source)
    if not TYPE_CHECKING:  #739 (line in Coconut source)
        run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]  #739 (line in Coconut source)
        is_join: bool  #739 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #739 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #739 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #739 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #739 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #739 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, is_join,) = _coconut.data_field_getters(2)  #739 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #739 (line in Coconut source)
    def __new__(cls, run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])], is_join: bool=False):  #739 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, is_join))  #739 (line in Coconut source)
    if not TYPE_CHECKING:  #739 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #739 (line in Coconut source)
        _field_defaults = {"is_join": __new__.__defaults__[0]}  #739 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'is_join'))  #739 (line in Coconut source)

class Join(_coconut.typing.NamedTuple("Join", [("kind", 'str'), ("left", 'From'), ("right", 'From'), ("left_null", 'bool'), ("right_null", 'bool')])):  #747 (line in Coconut source)
    """
    data InnerJoin a b, data LeftOuterJoin a b, …
    -- a join, which needs `on` to be a From
    """  #751 (line in Coconut source)


    __slots__ = ()  #747 (line in Coconut source)
    _coconut_is_data = True  #747 (line in Coconut source)
    __match_args__ = ('kind', 'left', 'right', 'left_null', 'right_null')  #747 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #747 (line in Coconut source)
    def __eq__(self, other):  #747 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #747 (line in Coconut source)
    def __hash__(self):  #747 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #747 (line in Coconut source)
    if not TYPE_CHECKING:  #747 (line in Coconut source)
        kind: str  #747 (line in Coconut source)
        left: From  #747 (line in Coconut source)
        right: From  #747 (line in Coconut source)
        left_null: bool  #747 (line in Coconut source)
        right_null: bool  #747 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #747 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #747 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #747 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #747 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #747 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, left, right, left_null, right_null,) = _coconut.data_field_getters(5)  #747 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #747 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'left', 'right', 'left_null', 'right_null'))  #747 (line in Coconut source)

class OnClauseWithoutMatchingJoinException(Exception):  #754 (line in Coconut source)
    """
    data OnClauseWithoutMatchingJoinException = OnClauseWithoutMatchingJoinException String
    """  #757 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def _new_name(base: str) -> SqlQuery[str]:  #760 (line in Coconut source)
    """A name that no other table of the query has: person, then person2, person3, ..."""  #761 (line in Coconut source)

    def pick(parts: _Parts) -> (_coconut.typing.Tuple[str, _Parts]):  #763 (line in Coconut source)
        name = next((name for name in _names_like(base) if name not in parts.used))  #764 (line in Coconut source)
        return (name, parts._replace(used=parts.used | {name}))  #765 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"_Parts": lambda: _Parts, "_coconut": lambda: _coconut, "str": lambda: str})  #763 (line in Coconut source)


    return _coconut_tail_call_of(state)(pick)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #760 (line in Coconut source)


def _names_like(base: str) -> _coconut.typing.Iterable[str]:  #770 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (base,), lambda: map(  #770 (line in Coconut source)
        (lambda n: base + str(n)), iterate((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2)))))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_like)  #770 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #775 (line in Coconut source)

def table(entity: type[_coconut_typevar_R_2]) -> From:  #775 (line in Coconut source)
    """
    table :: PersistEntity ent => From (SqlExpr (Entity ent))
    """  #778 (line in Coconut source)
    name = entityDef(entity).entityDB  #779 (line in Coconut source)

    def written(alias: str) -> Render:  #781 (line in Coconut source)
        return (lambda ctx: (  #782 (line in Coconut source)
                ctx.conn.connEscape(name) + (  #783 (line in Coconut source)
                    "" if alias == name else f" AS {ctx.conn.connEscape(alias)}"), []))  #784 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(written, None, lambda: {"str": lambda: str, "Render": lambda: Render})  #781 (line in Coconut source)


    return From(  #790 (line in Coconut source)
        _new_name(name).__fmap__(lambda alias: ((EntityRef(entity, alias),), written(alias))))  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #775 (line in Coconut source)


if TYPE_CHECKING:  #795 (line in Coconut source)
    @_coconut_tco  #795 (line in Coconut source)
    def _as_from(source: T.Any) -> From:  #795 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #795 (line in Coconut source)

        if _coconut.isinstance(source, From):  #798 (line in Coconut source)
            _coconut_case_source_0 = source  #798 (line in Coconut source)
            return _coconut_case_source_0  #798 (line in Coconut source)
        if _coconut.isinstance(source, Join):  #799 (line in Coconut source)
            kind = source.kind  #799 (line in Coconut source)
            raise OnClauseWithoutMatchingJoinException(  #800 (line in Coconut source)
                f"a {kind} needs a condition: use `on`")  #801 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #803 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_3):  #803 (line in Coconut source)
            _coconut_case_source_1 = source  #803 (line in Coconut source)
            return table(_coconut_case_source_1)  #803 (line in Coconut source)
        _coconut_case_item_1 = source  #804 (line in Coconut source)
        if _coconut.bool():  #804 (line in Coconut source)
            _coconut_case_source_2 = _coconut_sentinel  #804 (line in Coconut source)
            return selectQuery(_coconut_case_source_2)  #804 (line in Coconut source)
        _coconut_case_source_3 = _coconut_sentinel  #805 (line in Coconut source)
        raise TypeError(f"not something to select from: {_coconut_case_source_3!r}")  #806 (line in Coconut source)


else:  #795 (line in Coconut source)
    @_coconut_tco  #795 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'From'})  #796 (line in Coconut source)
    def _as_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #795 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #795 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #795 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #795 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #795 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #795 (line in Coconut source)
        if not _coconut_match_check_2:  #798 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #798 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #798 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #798 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, From):  #798 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_15  #798 (line in Coconut source)
                    if not _coconut_match_kwargs:  #798 (line in Coconut source)
                        _coconut_match_check_2 = True  #798 (line in Coconut source)
            if _coconut_match_check_2:  #798 (line in Coconut source)
                source = _coconut_match_set_name_source  #798 (line in Coconut source)

                return source  #798 (line in Coconut source)

        if not _coconut_match_check_2:  #799 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #799 (line in Coconut source)
            if _coconut_match_args_len == 1:  #799 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #799 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Join):  #799 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Join and _coconut.len(_coconut_match_temp_16) == 5 else _coconut_match_data_fields(_coconut_match_temp_16, Join, 'Join', 5)  #799 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #799 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_17[0]  #799 (line in Coconut source)
                        if not _coconut_match_kwargs:  #799 (line in Coconut source)
                            _coconut_match_check_2 = True  #799 (line in Coconut source)
            if _coconut_match_check_2:  #799 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #799 (line in Coconut source)

                raise OnClauseWithoutMatchingJoinException(  #800 (line in Coconut source)
                    f"a {kind} needs a condition: use `on`")  #801 (line in Coconut source)

        if not _coconut_match_check_2:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #803 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, type):  #803 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_18  #803 (line in Coconut source)
                    if not _coconut_match_kwargs:  #803 (line in Coconut source)
                        _coconut_match_check_2 = True  #803 (line in Coconut source)
            if _coconut_match_check_2:  #803 (line in Coconut source)
                source = _coconut_match_set_name_source  #803 (line in Coconut source)

                return _coconut_tail_call_of(table)(source)  #803 (line in Coconut source)

        if not _coconut_match_check_2:  #804 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #804 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #804 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #804 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, (*_QUERIES, SetOperation)):  #804 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_19  #804 (line in Coconut source)
                    if not _coconut_match_kwargs:  #804 (line in Coconut source)
                        _coconut_match_check_2 = True  #804 (line in Coconut source)
            if _coconut_match_check_2:  #804 (line in Coconut source)
                source = _coconut_match_set_name_source  #804 (line in Coconut source)

                return _coconut_tail_call_of(selectQuery)(source)  #804 (line in Coconut source)

        if not _coconut_match_check_2:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #805 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_20  #805 (line in Coconut source)
                if not _coconut_match_kwargs:  #805 (line in Coconut source)
                    _coconut_match_check_2 = True  #805 (line in Coconut source)
            if _coconut_match_check_2:  #805 (line in Coconut source)
                source = _coconut_match_set_name_source  #805 (line in Coconut source)

                raise TypeError(f"not something to select from: {source!r}")  #806 (line in Coconut source)



        if _coconut_match_check_2 is False:  #795 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_from:', _coconut_match_args, _coconut_match_kwargs)  #795 (line in Coconut source)




@_coconut_tco  #809 (line in Coconut source)
def from_(source: T.Any) -> SqlQuery[T.Any]:  #809 (line in Coconut source)
    """
    from :: ToFrom a a' => a -> SqlQuery a'
    -- from_(table(Person)), or from_(Person), is the table; from_ of a join
    --  is a tuple of the tables; and a query can be from another query. It
    --  can be used more than once, for every combination of their rows
    """  #815 (line in Coconut source)
    if TYPE_CHECKING:  #816 (line in Coconut source)
        _coconut_lambda_2 = (  #817 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #816 (line in Coconut source)
            _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #817 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #816 (line in Coconut source)
    else:  #816 (line in Coconut source)
        @_coconut_tco  #816 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #816 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #816 (line in Coconut source)
            _coconut_match_check_3 = False  #816 (line in Coconut source)
            if TYPE_CHECKING:  #816 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #816 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #816 (line in Coconut source)
                refs = _coconut_sentinel  #816 (line in Coconut source)
                render = _coconut_sentinel  #816 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #817 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #816 (line in Coconut source)
            if _coconut_match_args_len == 1:  #816 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #816 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #816 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_21[0]  #816 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_21[1]  #816 (line in Coconut source)
                    if not _coconut_match_kwargs:  #816 (line in Coconut source)
                        _coconut_match_check_3 = True  #816 (line in Coconut source)
            if _coconut_match_check_3:  #816 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #816 (line in Coconut source)
                render = _coconut_match_set_name_render  #816 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #816 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_as_from(source).run.__bind__(def ((refs, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #816 (line in Coconut source)
            if _coconut_match_check_3 is False:  #816 (line in Coconut source)
                raise _coconut_FunctionMatchError('_as_from(source).run.__bind__(def ((refs, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #816 (line in Coconut source)
            return _coconut_tail_call_of(_add(from_=(render,)).__fmap__)(const(refs[0] if len(refs) == 1 else refs))  #817 (line in Coconut source)

    return _coconut_tail_call_of(_as_from(source).run.__bind__)(((lambda _coconut_lambda_arg_0: ([((  #816 (line in Coconut source)
        _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #817 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_)  #809 (line in Coconut source)


def _joined_with(  #821 (line in Coconut source)
    kind: str,  #822 (line in Coconut source)
    left_null: bool=False,  #823 (line in Coconut source)
    right_null: bool=False) -> _coconut.typing.Callable[[T.Any, T.Any], Join]:  #824 (line in Coconut source)
    return lambda a, b: Join(kind, _as_from(a), _as_from(b), left_null, right_null)  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_with)  #821 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def innerJoin(a: T.Any, b: T.Any) -> Join:  #829 (line in Coconut source)
    """
    innerJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& b') -> SqlExpr (Value Bool)) -> From (a' :& b')
    -- table(Person) `innerJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId)
    -- to join more, go on in the same way, and each `on` gets all of the tables so far
    """  #834 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("INNER JOIN"))(a, b)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoin)  #829 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def leftJoin(a: T.Any, b: T.Any) -> Join:  #838 (line in Coconut source)
    """
    leftJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (a' :& Maybe b')
    -- also has the rows of a with no match in b, for which b is Nothing
    """  #842 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("LEFT OUTER JOIN", right_null=True))(a, b)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoin)  #838 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def rightJoin(a: T.Any, b: T.Any) -> Join:  #846 (line in Coconut source)
    """
    rightJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& b')
    -- (SQLite has this and fullOuterJoin from 3.39 on)
    """  #850 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("RIGHT OUTER JOIN", left_null=True))(a, b)  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightJoin)  #846 (line in Coconut source)


@_coconut_tco  #854 (line in Coconut source)
def fullOuterJoin(a: T.Any, b: T.Any) -> Join:  #854 (line in Coconut source)
    """
    fullOuterJoin ::
        (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& Maybe b')
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("FULL OUTER JOIN", left_null=True, right_null=True))(a, b)  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOuterJoin)  #854 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def crossJoin(a: T.Any, b: T.Any) -> From:  #862 (line in Coconut source)
    """
    crossJoin :: (ToFrom a a', ToFrom b b') => a -> b -> From (a' :& b')
    -- every combination of their rows, so it doesn't need `on`
    """  #866 (line in Coconut source)
    return _coconut_tail_call_of(_join)(_joined_with("CROSS JOIN")(a, b), const(nothing))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoin)  #862 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def on(join: Join, cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> From:  #870 (line in Coconut source)
    """
    on :: ToFrom a a' => a -> (b -> SqlExpr (Value Bool)) -> (a, b -> SqlExpr (Value Bool))
    -- which rows go together: a function of a tuple of the tables
    """  #874 (line in Coconut source)
    if not (isinstance)(join, Join):  #875 (line in Coconut source)
        raise OnClauseWithoutMatchingJoinException(  #876 (line in Coconut source)
            f"on needs a join before it, not {join!r}")  #877 (line in Coconut source)
    return _coconut_tail_call_of(_join)(join, lambda refs: Just(_condition(cond(refs))))  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #870 (line in Coconut source)


def _join(join: Join, cond: _coconut.typing.Callable[[T.Any], Maybe[SqlExpr[bool]]]) -> From:  #882 (line in Coconut source)
    def both(  #883 (line in Coconut source)
        left: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]), right: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])) -> (  #884 (line in Coconut source)
        _coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]):  #885 (line in Coconut source)
        refs = tuple(map(_nullable, left[0])) if join.left_null else left[0]  #886 (line in Coconut source)
        other_refs = tuple(map(_nullable, right[0])) if join.right_null else right[0]  #887 (line in Coconut source)
        found = cond(refs + other_refs)  #888 (line in Coconut source)

        @_coconut_tco  #890 (line in Coconut source)
        def render(ctx: Context) -> Clause:  #890 (line in Coconut source)
            return _coconut_tail_call_of(_joined)("", [  #890 (line in Coconut source)
                left[1](ctx),  #891 (line in Coconut source)
                (f" {join.kind} ", []),  #892 (line in Coconut source)
                _around("(", right[1](ctx), ")") if join.right.is_join else right[1](ctx), *(  #893 (line in Coconut source)
                    [_around(" ON ", found.x.render(ctx), ""),] if  #895 (line in Coconut source)
                    (isinstance)(found, Just) else [])])  #896 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #890 (line in Coconut source)


        return (refs + other_refs, render)  #901 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Render": lambda: Render})  #883 (line in Coconut source)


    return From(  #903 (line in Coconut source)
        join.left.run.__bind__(  #904 (line in Coconut source)
            lambda left: join.right.run.__fmap__(lambda right: both(left, right))),  #905 (line in Coconut source)
        True)  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #882 (line in Coconut source)


if TYPE_CHECKING:  #911 (line in Coconut source)
    @_coconut_tco  #911 (line in Coconut source)
    def _nullable(x: T.Any) -> T.Any:  #911 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #911 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #914 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #914 (line in Coconut source)
            _coconut_case_x_8 = x  #914 (line in Coconut source)
            return EntityRef(_coconut_case_x_8._entity, _coconut_case_x_8._alias, _coconut_case_x_8._prefix, True)  #914 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #915 (line in Coconut source)
            _coconut_case_x_9 = x  #915 (line in Coconut source)
            return just(_coconut_case_x_9)  #915 (line in Coconut source)
        return tuple(map(_nullable, x))  #916 (line in Coconut source)


# Results:


else:  #911 (line in Coconut source)
    @_coconut_tco  #911 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #912 (line in Coconut source)
    def _nullable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #911 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #911 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #911 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #911 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #911 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #911 (line in Coconut source)
        if not _coconut_match_check_4:  #914 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #914 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #914 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #914 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, EntityRef):  #914 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #914 (line in Coconut source)
                    if not _coconut_match_kwargs:  #914 (line in Coconut source)
                        _coconut_match_check_4 = True  #914 (line in Coconut source)
            if _coconut_match_check_4:  #914 (line in Coconut source)
                x = _coconut_match_set_name_x  #914 (line in Coconut source)

                return EntityRef(x._entity, x._alias, x._prefix, True)  #914 (line in Coconut source)

        if not _coconut_match_check_4:  #915 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #915 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #915 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #915 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, SqlExpr):  #915 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #915 (line in Coconut source)
                    if not _coconut_match_kwargs:  #915 (line in Coconut source)
                        _coconut_match_check_4 = True  #915 (line in Coconut source)
            if _coconut_match_check_4:  #915 (line in Coconut source)
                x = _coconut_match_set_name_x  #915 (line in Coconut source)

                return _coconut_tail_call_of(just)(x)  #915 (line in Coconut source)

        if not _coconut_match_check_4:  #916 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #916 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #916 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #916 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #916 (line in Coconut source)
                if not _coconut_match_kwargs:  #916 (line in Coconut source)
                    _coconut_match_check_4 = True  #916 (line in Coconut source)
            if _coconut_match_check_4:  #916 (line in Coconut source)
                x = _coconut_match_set_name_x  #916 (line in Coconut source)

                return tuple(map(_nullable, x))  #916 (line in Coconut source)






        if _coconut_match_check_4 is False:  #911 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nullable:', _coconut_match_args, _coconut_match_kwargs)  #911 (line in Coconut source)




if TYPE_CHECKING:  #922 (line in Coconut source)
    @_coconut_tco  #922 (line in Coconut source)
    def _columns(x: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #922 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #922 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #925 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #926 (line in Coconut source)
            _coconut_case_x_10 = x  #926 (line in Coconut source)
            return [(field.fieldDB, _column(_coconut_case_x_10._alias, _coconut_case_x_10._prefix + field.fieldDB))  #926 (line in Coconut source)
                for field in keyAndEntityFields(entityDef(_coconut_case_x_10._entity))]  #927 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #929 (line in Coconut source)
            _coconut_case_x_11 = x  #929 (line in Coconut source)
            return [("", _coconut_case_x_11.render),]  #929 (line in Coconut source)
        _coconut_case_x_12 = x  #930 (line in Coconut source)
        if type(_coconut_case_x_12) in (tuple, list):  #930 (line in Coconut source)
            return [column for y in _coconut_case_x_12 for column in _columns(y)]  #930 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #931 (line in Coconut source)
        return _columns(val(_coconut_case_x_13))  #931 (line in Coconut source)


else:  #922 (line in Coconut source)
    @_coconut_tco  #922 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[str, Render])]'})  #923 (line in Coconut source)
    def _columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #922 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #922 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #922 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #922 (line in Coconut source)
        while True:  #922 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #922 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #922 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #922 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #922 (line in Coconut source)
            if not _coconut_match_check_5:  #925 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #925 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #925 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #925 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, EntityRef):  #925 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #925 (line in Coconut source)
                        if not _coconut_match_kwargs:  #925 (line in Coconut source)
                            _coconut_match_check_5 = True  #925 (line in Coconut source)
                if _coconut_match_check_5:  #925 (line in Coconut source)
                    x = _coconut_match_set_name_x  #925 (line in Coconut source)

                    return [(field.fieldDB, _column(x._alias, x._prefix + field.fieldDB))  #926 (line in Coconut source)
                        for field in keyAndEntityFields(entityDef(x._entity))]  #927 (line in Coconut source)

            if not _coconut_match_check_5:  #929 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #929 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #929 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #929 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, SqlExpr):  #929 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #929 (line in Coconut source)
                        if not _coconut_match_kwargs:  #929 (line in Coconut source)
                            _coconut_match_check_5 = True  #929 (line in Coconut source)
                if _coconut_match_check_5:  #929 (line in Coconut source)
                    x = _coconut_match_set_name_x  #929 (line in Coconut source)

                    return [("", x.render),]  #929 (line in Coconut source)

            if not _coconut_match_check_5:  #930 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #930 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #930 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #930 (line in Coconut source)
                    if not _coconut_match_kwargs:  #930 (line in Coconut source)
                        _coconut_match_check_5 = True  #930 (line in Coconut source)
                if _coconut_match_check_5:  #930 (line in Coconut source)
                    x = _coconut_match_set_name_x  #930 (line in Coconut source)
                    if type(x) in (tuple, list):  #930 (line in Coconut source)

                        return [column for y in x for column in _columns(y)]  #930 (line in Coconut source)
                    else:  #930 (line in Coconut source)
                        _coconut_match_check_5 = False  #930 (line in Coconut source)

            if not _coconut_match_check_5:  #931 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #931 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #931 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #931 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #931 (line in Coconut source)
                    if not _coconut_match_kwargs:  #931 (line in Coconut source)
                        _coconut_match_check_5 = True  #931 (line in Coconut source)
                if _coconut_match_check_5:  #931 (line in Coconut source)
                    x = _coconut_match_set_name_x  #931 (line in Coconut source)

                    try:  #931 (line in Coconut source)
                        _coconut_tre_check_0 = _columns is _coconut_recursive_func_0  #931 (line in Coconut source)
                    except _coconut.NameError:  #931 (line in Coconut source)
                        _coconut_tre_check_0 = False  #931 (line in Coconut source)
                    if _coconut_tre_check_0:  #931 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(val(x))  #931 (line in Coconut source)
                        continue  #931 (line in Coconut source)
                    else:  #931 (line in Coconut source)
                        return _coconut_tail_call_of(_columns)(val(x))  #931 (line in Coconut source)




            if _coconut_match_check_5 is False:  #922 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _columns:', _coconut_match_args, _coconut_match_kwargs)  #922 (line in Coconut source)
            return None  #922 (line in Coconut source)

    _coconut_recursive_func_0 = _columns  #922 (line in Coconut source)



if TYPE_CHECKING:  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def _row_type(x: T.Any) -> RowType:  #934 (line in Coconut source)
        """How the columns of a query's result are read back."""  #934 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #937 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #937 (line in Coconut source)
            _coconut_case_x_14 = x  #937 (line in Coconut source)
            return rowType(  #937 (line in Coconut source)
                Maybe[Entity[_coconut_case_x_14._entity]] if _coconut_case_x_14._nullable else Entity[_coconut_case_x_14._entity])  #938 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #940 (line in Coconut source)
            _coconut_case_x_15 = x  #940 (line in Coconut source)
            parser = persistParser(_coconut_case_x_15.tp)  #941 (line in Coconut source)
            return RowType(1, (), lambda row: parser(row[0]))  #942 (line in Coconut source)
        _coconut_case_x_16 = x  #943 (line in Coconut source)
        if type(_coconut_case_x_16) in (tuple, list):  #943 (line in Coconut source)
            return _tuple_type(list(map(_row_type, _coconut_case_x_16)))  #943 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #944 (line in Coconut source)
        return _row_type(val(_coconut_case_x_17))  #944 (line in Coconut source)


else:  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'RowType'})  #935 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #934 (line in Coconut source)
        """How the columns of a query's result are read back."""  #934 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #934 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #934 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #934 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #934 (line in Coconut source)
        if not _coconut_match_check_6:  #937 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #937 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #937 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #937 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, EntityRef):  #937 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #937 (line in Coconut source)
                    if not _coconut_match_kwargs:  #937 (line in Coconut source)
                        _coconut_match_check_6 = True  #937 (line in Coconut source)
            if _coconut_match_check_6:  #937 (line in Coconut source)
                x = _coconut_match_set_name_x  #937 (line in Coconut source)

                return _coconut_tail_call_of(rowType)(  #937 (line in Coconut source)
                    Maybe[Entity[x._entity]] if x._nullable else Entity[x._entity])  #938 (line in Coconut source)

        if not _coconut_match_check_6:  #940 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #940 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #940 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #940 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, SqlExpr):  #940 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #940 (line in Coconut source)
                    if not _coconut_match_kwargs:  #940 (line in Coconut source)
                        _coconut_match_check_6 = True  #940 (line in Coconut source)
            if _coconut_match_check_6:  #940 (line in Coconut source)
                x = _coconut_match_set_name_x  #940 (line in Coconut source)

                parser = persistParser(x.tp)  #941 (line in Coconut source)
                return _coconut_tail_call_of(RowType)(1, (), lambda row: parser(row[0]))  #942 (line in Coconut source)

        if not _coconut_match_check_6:  #943 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #943 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #943 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #943 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #943 (line in Coconut source)
                if not _coconut_match_kwargs:  #943 (line in Coconut source)
                    _coconut_match_check_6 = True  #943 (line in Coconut source)
            if _coconut_match_check_6:  #943 (line in Coconut source)
                x = _coconut_match_set_name_x  #943 (line in Coconut source)
                if type(x) in (tuple, list):  #943 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(_row_type, x)))  #943 (line in Coconut source)
                else:  #943 (line in Coconut source)
                    _coconut_match_check_6 = False  #943 (line in Coconut source)

        if not _coconut_match_check_6:  #944 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #944 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #944 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #944 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #944 (line in Coconut source)
                if not _coconut_match_kwargs:  #944 (line in Coconut source)
                    _coconut_match_check_6 = True  #944 (line in Coconut source)
            if _coconut_match_check_6:  #944 (line in Coconut source)
                x = _coconut_match_set_name_x  #944 (line in Coconut source)

                return _coconut_tail_call_of(_row_type)(val(x))  #944 (line in Coconut source)



        if _coconut_match_check_6 is False:  #934 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type:', _coconut_match_args, _coconut_match_kwargs)  #934 (line in Coconut source)




def _select_sql(parts: _Parts, columns: _coconut.typing.Sequence[Render], ctx: Context) -> Clause:  #947 (line in Coconut source)
    """A whole query, whose results are these columns."""  #948 (line in Coconut source)
    inner = Context(ctx.conn, ctx.used | parts.used)  #949 (line in Coconut source)

    def clause(name: str, sep: str, renders: _coconut.typing.Sequence[Render]) -> T.List[Clause]:  #951 (line in Coconut source)
        return [_around(name, _all_of(sep, renders)(inner), ""),] if renders else []  #952 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clause, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Render": lambda: Render, "T": lambda: T, "Clause": lambda: Clause})  #951 (line in Coconut source)


    sql, values = _joined("", [  #954 (line in Coconut source)
        *clause("WITH RECURSIVE " if parts.recursive else "WITH ", ", ", parts.ctes),  #955 (line in Coconut source)
        *([(" ", []),] if parts.ctes else []),  #956 (line in Coconut source)
        _around(  #957 (line in Coconut source)
            "SELECT DISTINCT " if parts.distinct else "SELECT ",  #958 (line in Coconut source)
            _all_of(", ", columns or [_raw("NULL"),])(inner),  #959 (line in Coconut source)
            ""),  #960 (line in Coconut source)
        *clause(" FROM ", ", ", parts.from_),  #962 (line in Coconut source)
        *clause(" WHERE ", " AND ", _conditions(parts.where_)),  #963 (line in Coconut source)
        *clause(" GROUP BY ", ", ", parts.group_by),  #964 (line in Coconut source)
        *clause(" HAVING ", " AND ", _conditions(parts.having)),  #965 (line in Coconut source)
        *clause(" ORDER BY ", ", ", parts.order_by)])  #966 (line in Coconut source)
    return (  #968 (line in Coconut source)
        decorateSQLWithLimitOffset(ctx.conn.connNoLimit, parts.limit, parts.offset, sql),  #969 (line in Coconut source)
        values)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select_sql)  #947 (line in Coconut source)


def _conditions(conds: _coconut.typing.Sequence[SqlExpr[bool]]) -> T.List[Render]:  #974 (line in Coconut source)
    return [conds[0].render,] if len(conds) == 1 else list(map(_in_parens, conds))  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditions)  #974 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #978 (line in Coconut source)

@_coconut_tco  #978 (line in Coconut source)
def _run_query(query: SqlQuery[_coconut_typevar_A_4], used: frozenset[str]=frozenset()) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _Parts]):  #978 (line in Coconut source)
    return _coconut_tail_call_of(runState)(asState(query), _Parts(used=used))  #978 (line in Coconut source)


# Queries in queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_query)  #978 (line in Coconut source)


def _leaves(x: T.Any) -> T.List[T.Any]:  #984 (line in Coconut source)
    return ([leaf for y in x for leaf in _leaves(y)] if type(x) in (tuple, list) else [x,])  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #984 (line in Coconut source)


def _labels(result: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #989 (line in Coconut source)
    """The columns of a query that's a table of another, and what they're called there."""  #990 (line in Coconut source)
    return [  #991 (line in Coconut source)
        (f"v{i}_{name}" if name else f"v{i}", render)  #992 (line in Coconut source)
        for i, leaf in enumerate(_leaves(result), 1)  #993 (line in Coconut source)
        for name, render in _columns(leaf)]  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #989 (line in Coconut source)


@_coconut_tco  #998 (line in Coconut source)
def _refs_to(table_name: str, x: T.Any, start: int=1) -> T.Any:  #998 (line in Coconut source)
    """The results of a query that's a table, to the one around it."""  #999 (line in Coconut source)
    while True:  #998 (line in Coconut source)
        _coconut_case_match_to_1 = x  #999 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #1001 (line in Coconut source)
        if TYPE_CHECKING:  #1001 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1001 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_sentinel  #1001 (line in Coconut source)
            ref = _coconut_sentinel  #1001 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_1, EntityRef):  #1001 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_case_match_to_1  #1001 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1001 (line in Coconut source)
        if _coconut_case_match_check_1:  #1001 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #1001 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1001 (line in Coconut source)
            return EntityRef(ref._entity, table_name, f"v{start}_", ref._nullable)  #1001 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1002 (line in Coconut source)
            if TYPE_CHECKING:  #1002 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1002 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_sentinel  #1002 (line in Coconut source)
                expr = _coconut_sentinel  #1002 (line in Coconut source)
            if (isinstance)(_coconut_case_match_to_1, SqlExpr):  #1002 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_case_match_to_1  #1002 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1002 (line in Coconut source)
            if _coconut_case_match_check_1:  #1002 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #1002 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1002 (line in Coconut source)
                return SqlExpr(_column(table_name, f"v{start}"), expr.tp)  #1002 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1003 (line in Coconut source)
            if TYPE_CHECKING:  #1003 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1003 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1003 (line in Coconut source)
            if _coconut_case_match_check_1 and not (type(x) in (tuple, list)):  #1003 (line in Coconut source)
                _coconut_case_match_check_1 = False  #1003 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1003 (line in Coconut source)
                if TYPE_CHECKING:  #1003 (line in Coconut source)
                    assert type(x) in (tuple, list)  #1003 (line in Coconut source)
                return tuple(  #1003 (line in Coconut source)
                    (_refs_to(table_name, y, n) for n, y in zip(scan((_coconut.operator.add), [len(_leaves(y)) for y in x], start), x)))  #1004 (line in Coconut source)
        try:  #1006 (line in Coconut source)
            _coconut_tre_check_0 = _refs_to is _coconut_recursive_func_1  #1006 (line in Coconut source)
        except _coconut.NameError:  #1006 (line in Coconut source)
            _coconut_tre_check_0 = False  #1006 (line in Coconut source)
        if _coconut_tre_check_0:  #1006 (line in Coconut source)
            (table_name, x, start,) = (table_name, val(x), start,)  #1006 (line in Coconut source)
            continue  #1006 (line in Coconut source)
        else:  #1006 (line in Coconut source)
            return _coconut_tail_call_of(_refs_to)(table_name, val(x), start)  #1006 (line in Coconut source)
        return None  #998 (line in Coconut source)


_coconut_recursive_func_1 = _refs_to  #998 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs_to)  #998 (line in Coconut source)


def _named(columns: T.List[(_coconut.typing.Tuple[str, Render])]) -> T.List[Render]:  #1009 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #1010 (line in Coconut source)
        if TYPE_CHECKING:  #1010 (line in Coconut source)
            label = render = _coconut.typing.cast(_coconut.typing.Any, None)  #1016 (line in Coconut source)
        else:  #1010 (line in Coconut source)
            try: label = _coconut_lambda_locals_0['label'] if 'label' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #1010 (line in Coconut source)
            except _coconut.NameError: pass  #1010 (line in Coconut source)
            try: render = _coconut_lambda_locals_0['render'] if 'render' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #1010 (line in Coconut source)
            except _coconut.NameError: pass  #1010 (line in Coconut source)
        @_coconut_tco  #1010 (line in Coconut source)
        def _coconut_lambda_3(ctx: Context) -> Clause:  #1012 (line in Coconut source)
            return _coconut_tail_call_of(_around)(  #1012 (line in Coconut source)
                        "", render(ctx), f" AS {ctx.conn.connEscape(label)}")  #1013 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #1010 (line in Coconut source)
                lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1012 (line in Coconut source)



        return _coconut_lambda_3  #1018 (line in Coconut source)
    return [(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #1010 (line in Coconut source)
        (lambda: (lambda: label, lambda: render, )))) for label, render in columns]  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #1009 (line in Coconut source)


class SetOperation(_coconut.typing.NamedTuple("SetOperation", [("op", 'str'), ("left", 'T.Any'), ("right", 'T.Any')])):  #1020 (line in Coconut source)
    """
    data SqlSetOperation a
    -- the results of two queries, together
    """  #1024 (line in Coconut source)


    __slots__ = ()  #1020 (line in Coconut source)
    _coconut_is_data = True  #1020 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #1020 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1020 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1020 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1020 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1020 (line in Coconut source)
    def __eq__(self, other):  #1020 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1020 (line in Coconut source)
    def __hash__(self):  #1020 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1020 (line in Coconut source)
    if not TYPE_CHECKING:  #1020 (line in Coconut source)
        op: str  #1020 (line in Coconut source)
        left: T.Any  #1020 (line in Coconut source)
        right: T.Any  #1020 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1020 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1020 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1020 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1020 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1020 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #1020 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1020 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #1020 (line in Coconut source)

def union_(a: T.Any, b: T.Any) -> SetOperation:  #1027 (line in Coconut source)
    """
    union_ :: Union_ a => a
    -- from_(union_(query1, query2)): the results of either, each of them once
    """  #1031 (line in Coconut source)
    return SetOperation("UNION", a, b)  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #1027 (line in Coconut source)


def unionAll_(a: T.Any, b: T.Any) -> SetOperation:  #1035 (line in Coconut source)
    """
    unionAll_ :: UnionAll_ a => a
    -- the results of both, even those that are the same
    """  #1039 (line in Coconut source)
    return SetOperation("UNION ALL", a, b)  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll_)  #1035 (line in Coconut source)


def except_(a: T.Any, b: T.Any) -> SetOperation:  #1043 (line in Coconut source)
    """
    except_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    -- the results of the first that aren't results of the second
    """  #1047 (line in Coconut source)
    return SetOperation("EXCEPT", a, b)  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #1043 (line in Coconut source)


def intersect_(a: T.Any, b: T.Any) -> SetOperation:  #1051 (line in Coconut source)
    """
    intersect_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    """  #1054 (line in Coconut source)
    return SetOperation("INTERSECT", a, b)  #1055 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect_)  #1051 (line in Coconut source)


if TYPE_CHECKING:  #1058 (line in Coconut source)
    @_coconut_tco  #1058 (line in Coconut source)
    def _inner_query(source: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1058 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1058 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1061 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_7):  #1061 (line in Coconut source)
            _coconut_case_source_4 = source  #1061 (line in Coconut source)
            return state(lambda outer: _inner_select(_coconut_case_source_4, outer))  #1061 (line in Coconut source)
        if _coconut.isinstance(source, SetOperation):  #1062 (line in Coconut source)
            op = source.op  #1062 (line in Coconut source)
            a = source.left  #1062 (line in Coconut source)
            b = source.right  #1063 (line in Coconut source)
            @_coconut_tco  #1065 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1065 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1065 (line in Coconut source)
                _coconut_match_check_7 = False  #1065 (line in Coconut source)
                if TYPE_CHECKING:  #1065 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #1065 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #1065 (line in Coconut source)
                    result = _coconut_sentinel  #1065 (line in Coconut source)
                    left = _coconut_sentinel  #1065 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1065 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1065 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1065 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #1065 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #1065 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_33[0]  #1065 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_33[1]  #1065 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                            _coconut_match_check_7 = True  #1065 (line in Coconut source)
                if _coconut_match_check_7:  #1065 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1065 (line in Coconut source)
                    left = _coconut_match_set_name_left  #1065 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #1065 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1065 (line in Coconut source)
                if _coconut_match_check_7 is False:  #1065 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #1065 (line in Coconut source)
                if TYPE_CHECKING:  #1065 (line in Coconut source)
                    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1065 (line in Coconut source)
                else:  #1065 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1065 (line in Coconut source)
                    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1065 (line in Coconut source)
                        _coconut_match_check_8 = False  #1065 (line in Coconut source)
                        if TYPE_CHECKING:  #1065 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #1065 (line in Coconut source)
                            right = _coconut_sentinel  #1065 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1065 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1065 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #1065 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_args[0]  #1065 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #1065 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_34[1]  #1065 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                                    _coconut_match_check_8 = True  #1065 (line in Coconut source)
                        if _coconut_match_check_8:  #1065 (line in Coconut source)
                            right = _coconut_match_set_name_right  #1065 (line in Coconut source)
                        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #1065 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1065 (line in Coconut source)
                        if _coconut_match_check_8 is False:  #1065 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #1065 (line in Coconut source)
                        return (result, _all_of(f" {op} ", [left, right]))  #1065 (line in Coconut source)

                return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #1065 (line in Coconut source)

            return _operand(a).__bind__(_coconut_lambda_4)  #1062 (line in Coconut source)
        raise TypeError(f"not a query: {source!r}")  #1066 (line in Coconut source)


else:  #1058 (line in Coconut source)
    @_coconut_tco  #1058 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]'})  #1059 (line in Coconut source)
    def _inner_query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1058 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1058 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #1058 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1058 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1058 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1058 (line in Coconut source)
        if not _coconut_match_check_9:  #1061 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1061 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1061 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1061 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, _QUERIES):  #1061 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_35  #1061 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1061 (line in Coconut source)
                        _coconut_match_check_9 = True  #1061 (line in Coconut source)
            if _coconut_match_check_9:  #1061 (line in Coconut source)
                source = _coconut_match_set_name_source  #1061 (line in Coconut source)

                return _coconut_tail_call_of(state)(lambda outer: _inner_select(source, outer))  #1061 (line in Coconut source)

        if not _coconut_match_check_9:  #1062 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1062 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1062 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #1062 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SetOperation):  #1062 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is SetOperation and _coconut.len(_coconut_match_temp_36) == 3 else _coconut_match_data_fields(_coconut_match_temp_36, SetOperation, 'SetOperation', 3)  #1062 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #1062 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_37[0]  #1062 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_37[1]  #1062 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_37[2]  #1062 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1062 (line in Coconut source)
                            _coconut_match_check_9 = True  #1062 (line in Coconut source)
            if _coconut_match_check_9:  #1062 (line in Coconut source)
                op = _coconut_match_set_name_op  #1062 (line in Coconut source)
                a = _coconut_match_set_name_a  #1062 (line in Coconut source)
                b = _coconut_match_set_name_b  #1062 (line in Coconut source)

                @_coconut_tco  #1065 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1065 (line in Coconut source)
                def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1065 (line in Coconut source)
                    _coconut_match_check_7 = False  #1065 (line in Coconut source)
                    if TYPE_CHECKING:  #1065 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #1065 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #1065 (line in Coconut source)
                        result = _coconut_sentinel  #1065 (line in Coconut source)
                        left = _coconut_sentinel  #1065 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1065 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1065 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1065 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[0]  #1065 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #1065 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_33[0]  #1065 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_33[1]  #1065 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                                _coconut_match_check_7 = True  #1065 (line in Coconut source)
                    if _coconut_match_check_7:  #1065 (line in Coconut source)
                        result = _coconut_match_set_name_result  #1065 (line in Coconut source)
                        left = _coconut_match_set_name_left  #1065 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #1065 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1065 (line in Coconut source)
                    if _coconut_match_check_7 is False:  #1065 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #1065 (line in Coconut source)
                    if TYPE_CHECKING:  #1065 (line in Coconut source)
                        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1065 (line in Coconut source)
                    else:  #1065 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #1065 (line in Coconut source)
                        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1065 (line in Coconut source)
                            _coconut_match_check_8 = False  #1065 (line in Coconut source)
                            if TYPE_CHECKING:  #1065 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_sentinel  #1065 (line in Coconut source)
                                right = _coconut_sentinel  #1065 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1065 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1065 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #1065 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_args[0]  #1065 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #1065 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_34[1]  #1065 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                                        _coconut_match_check_8 = True  #1065 (line in Coconut source)
                            if _coconut_match_check_8:  #1065 (line in Coconut source)
                                right = _coconut_match_set_name_right  #1065 (line in Coconut source)
                            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #1065 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1065 (line in Coconut source)
                            if _coconut_match_check_8 is False:  #1065 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #1065 (line in Coconut source)
                            return (result, _all_of(f" {op} ", [left, right]))  #1065 (line in Coconut source)

                    return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #1065 (line in Coconut source)

                return _coconut_tail_call_of(_operand(a).__bind__)(_coconut_lambda_4)  #1062 (line in Coconut source)

        if not _coconut_match_check_9:  #1065 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1065 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1065 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1065 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_38  #1065 (line in Coconut source)
                if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                    _coconut_match_check_9 = True  #1065 (line in Coconut source)
            if _coconut_match_check_9:  #1065 (line in Coconut source)
                source = _coconut_match_set_name_source  #1065 (line in Coconut source)

                raise TypeError(f"not a query: {source!r}")  #1066 (line in Coconut source)



        if _coconut_match_check_9 is False:  #1058 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inner_query:', _coconut_match_args, _coconut_match_kwargs)  #1058 (line in Coconut source)




def _inner_select(query: SqlQuery[T.Any], outer: _Parts) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, Render]), _Parts]):  #1069 (line in Coconut source)
    result, parts = _run_query(query, outer.used)  #1070 (line in Coconut source)
    return (  #1071 (line in Coconut source)
        (result, _partial(_select_sql, parts, _named(_labels(result)))),  #1072 (line in Coconut source)
        outer._replace(used=parts.used))  #1073 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner_select)  #1069 (line in Coconut source)


@_coconut_tco  #1077 (line in Coconut source)
def _operand(query: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1077 (line in Coconut source)
    """Part of a compound query, which in SQLite can't be compound, or have an order or a limit, unless it's in another."""  #1078 (line in Coconut source)
    if TYPE_CHECKING:  #1079 (line in Coconut source)
        _coconut_lambda_6 = (  #1080 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #1079 (line in Coconut source)
            (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1080 (line in Coconut source)
            [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1079 (line in Coconut source)
    else:  #1079 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1079 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1079 (line in Coconut source)
            _coconut_match_check_10 = False  #1079 (line in Coconut source)
            if TYPE_CHECKING:  #1079 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1079 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #1079 (line in Coconut source)
                result = _coconut_sentinel  #1079 (line in Coconut source)
                render = _coconut_sentinel  #1079 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1080 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1079 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1079 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #1079 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #1079 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_39[0]  #1079 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_39[1]  #1079 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1079 (line in Coconut source)
                        _coconut_match_check_10 = True  #1079 (line in Coconut source)
            if _coconut_match_check_10:  #1079 (line in Coconut source)
                result = _coconut_match_set_name_result  #1079 (line in Coconut source)
                render = _coconut_match_set_name_render  #1079 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #1079 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1079 (line in Coconut source)
            if _coconut_match_check_10 is False:  #1079 (line in Coconut source)
                raise _coconut_FunctionMatchError('_inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1079 (line in Coconut source)
            return ((result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))  #1080 (line in Coconut source)

    return _coconut_tail_call_of(_inner_query(query).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #1079 (line in Coconut source)
        (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1080 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand)  #1077 (line in Coconut source)


def _is_simple(query: T.Any) -> bool:  #1084 (line in Coconut source)
    if (isinstance)(query, SetOperation):  #1085 (line in Coconut source)
        return False  #1086 (line in Coconut source)
    parts = _run_query(query)[1]  #1087 (line in Coconut source)
    return not (parts.order_by or parts.limit or parts.offset or parts.ctes)  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple)  #1084 (line in Coconut source)


def selectQuery(query: T.Any) -> From:  #1091 (line in Coconut source)
    """
    selectQuery :: SqlSelect a r => SqlQuery a -> From a
    -- a query (or several, with union_) as something to select from, which
    --  from_ does by itself
    """  #1096 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #1097 (line in Coconut source)
        if TYPE_CHECKING:  #1097 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1097 (line in Coconut source)
        else:  #1097 (line in Coconut source)
            try: name = _coconut_lambda_locals_1['name'] if 'name' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #1097 (line in Coconut source)
            except _coconut.NameError: pass  #1097 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1097 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1097 (line in Coconut source)
            _coconut_match_check_11 = False  #1097 (line in Coconut source)
            if TYPE_CHECKING:  #1097 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1097 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #1097 (line in Coconut source)
                result = _coconut_sentinel  #1097 (line in Coconut source)
                render = _coconut_sentinel  #1097 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1097 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1097 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1097 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #1097 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #1097 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_40[0]  #1097 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_40[1]  #1097 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1097 (line in Coconut source)
                        _coconut_match_check_11 = True  #1097 (line in Coconut source)
            if _coconut_match_check_11:  #1097 (line in Coconut source)
                result = _coconut_match_set_name_result  #1097 (line in Coconut source)
                render = _coconut_match_set_name_render  #1097 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #1097 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1097 (line in Coconut source)
            if _coconut_match_check_11 is False:  #1097 (line in Coconut source)
                raise _coconut_FunctionMatchError('From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1097 (line in Coconut source)
            def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #1097 (line in Coconut source)
                if TYPE_CHECKING:  #1097 (line in Coconut source)
                    name = _coconut.typing.cast(_coconut.typing.Any, None)  #1097 (line in Coconut source)
                else:  #1097 (line in Coconut source)
                    try: name = _coconut_lambda_locals_2['name'] if 'name' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #1097 (line in Coconut source)
                    except _coconut.NameError: pass  #1097 (line in Coconut source)
                @_coconut_tco  #1097 (line in Coconut source)
                def _coconut_lambda_8(ctx: Context):  #1098 (line in Coconut source)
                    return _coconut_tail_call_of(_around)("(", render(ctx), f") AS {ctx.conn.connEscape(name)}")  #1098 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None,  #1097 (line in Coconut source)
                    lambda: {"Context": lambda: Context})  #1098 (line in Coconut source)



                return _coconut_lambda_8  #1100 (line in Coconut source)
            return (((_refs_to(name, result),), (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1100 (line in Coconut source)

        return _coconut_lambda_7  #1100 (line in Coconut source)
    return From(_new_name("q").__bind__(lambda name: _inner_query(query).__fmap__(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #1097 (line in Coconut source)
        (lambda: (lambda: name, ))))))  #1098 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectQuery)  #1091 (line in Coconut source)


def _cte(name: str, result: T.Any) -> From:  #1102 (line in Coconut source)
    """A table that's defined with WITH, each use of which has a name of its own."""  #1103 (line in Coconut source)
    return From(_new_name(name).__fmap__(lambda alias: (  #1104 (line in Coconut source)
        (_refs_to(alias, result),),  #1105 (line in Coconut source)
        (lambda ctx: (f"{ctx.conn.connEscape(name)} AS {ctx.conn.connEscape(alias)}", [])))))  #1106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cte)  #1102 (line in Coconut source)


@_coconut_tco  #1110 (line in Coconut source)
def _define(name: str, render: Render) -> SqlQuery[Unit]:  #1110 (line in Coconut source)
    @_coconut_tco  #1111 (line in Coconut source)
    def _coconut_lambda_9(ctx: Context):  #1114 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1114 (line in Coconut source)
                        f"{ctx.conn.connEscape(name)} AS (", render(ctx), ")")  #1115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None,  #1111 (line in Coconut source)
                lambda: {"Context": lambda: Context})  #1114 (line in Coconut source)



    return _coconut_tail_call_of(_add)(  #1111 (line in Coconut source)
        ctes=(  #1112 (line in Coconut source)
            (_coconut_lambda_9),))  #1113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define)  #1110 (line in Coconut source)


@_coconut_tco  #1122 (line in Coconut source)
def with_(query: T.Any) -> SqlQuery[From]:  #1122 (line in Coconut source)
    """
    with :: SqlQuery a -> SqlQuery (From a)
    -- a query whose results can be used several times:
    --  adults = await with_(adults_query)
    --  p, q = await from_(adults `crossJoin` adults)
    """  #1128 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #1129 (line in Coconut source)
        if TYPE_CHECKING:  #1129 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1129 (line in Coconut source)
        else:  #1129 (line in Coconut source)
            try: name = _coconut_lambda_locals_3['name'] if 'name' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #1129 (line in Coconut source)
            except _coconut.NameError: pass  #1129 (line in Coconut source)
        if TYPE_CHECKING:  #1129 (line in Coconut source)
            _coconut_lambda_10 = (  #1130 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #1129 (line in Coconut source)
                _define(name, render).__fmap__(lambda _: _cte(name, result)))) for  #1130 (line in Coconut source)
                [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1129 (line in Coconut source)
        else:  #1129 (line in Coconut source)
            @_coconut_tco  #1129 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1129 (line in Coconut source)
            def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1129 (line in Coconut source)
                _coconut_match_check_12 = False  #1129 (line in Coconut source)
                if TYPE_CHECKING:  #1129 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #1129 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_sentinel  #1129 (line in Coconut source)
                    result = _coconut_sentinel  #1129 (line in Coconut source)
                    render = _coconut_sentinel  #1129 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1130 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1129 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #1129 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #1129 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_41[0]  #1129 (line in Coconut source)
                        _coconut_match_set_name_render = _coconut_match_temp_41[1]  #1129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1129 (line in Coconut source)
                            _coconut_match_check_12 = True  #1129 (line in Coconut source)
                if _coconut_match_check_12:  #1129 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1129 (line in Coconut source)
                    render = _coconut_match_set_name_render  #1129 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1129 (line in Coconut source)
                if _coconut_match_check_12 is False:  #1129 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1129 (line in Coconut source)
                return _coconut_tail_call_of(_define(name, render).__fmap__)(lambda _: _cte(name, result))  #1130 (line in Coconut source)

        return _coconut_lambda_10  #1129 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: _inner_query(query).__bind__(((lambda _coconut_lambda_arg_0: ([((  #1129 (line in Coconut source)
        _define(name, render).__fmap__(lambda _: _cte(name, result)))) for  #1130 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #1122 (line in Coconut source)


@_coconut_tco  #1134 (line in Coconut source)
def withRecursive(  #1134 (line in Coconut source)
    base: SqlQuery[T.Any],  #1135 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], SetOperation],  #1136 (line in Coconut source)
    step: _coconut.typing.Callable[[From], SqlQuery[T.Any]]  #1137 (line in Coconut source)
    ) -> SqlQuery[From]:  #1138 (line in Coconut source)
    """
    withRecursive :: UnionKind kind => SqlQuery a -> kind -> (From a -> SqlQuery a) -> SqlQuery (From a)
    -- a query that also uses its own results:
    --  numbers = await withRecursive(one, unionAll_, numbers => ...)
    """  #1143 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: (  #1144 (line in Coconut source)
        _inner_query(combine(base, step(_cte(name, _run_query(base)[0])))).__bind__(  #1145 (line in Coconut source)
            _coconut_partial(_define_recursive, name))))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecursive)  #1134 (line in Coconut source)


@_coconut_tco  #1151 (line in Coconut source)
def _define_recursive(name: str, query: (_coconut.typing.Tuple[T.Any, Render])) -> SqlQuery[From]:  #1151 (line in Coconut source)
    result, render = query  #1152 (line in Coconut source)
    mark: SqlQuery[Unit] = modify(((lambda _coconut_obj: _coconut_obj._replace(recursive=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", recursive=True)))  #1153 (line in Coconut source)
    return _coconut_tail_call_of(((seqM)(_define(name, render), mark)).__fmap__)(lambda _: _cte(name, result))  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define_recursive)  #1151 (line in Coconut source)


def _subquery(  #1157 (line in Coconut source)
    query: SqlQuery[T.Any],  #1158 (line in Coconut source)
    tp: T.Any,  #1159 (line in Coconut source)
    change: _coconut.typing.Callable[[_Parts], _Parts]=ident  #1160 (line in Coconut source)
    ) -> SqlExpr[T.Any]:  #1161 (line in Coconut source)
    """A query as a value."""  #1162 (line in Coconut source)

    @_coconut_tco  #1164 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1164 (line in Coconut source)
        result, parts = _run_query(query, ctx.used)  #1165 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1166 (line in Coconut source)
            "(",  #1167 (line in Coconut source)
            _select_sql(change(parts), [column for _, column in _columns(result)], ctx),  #1168 (line in Coconut source)
            ")")  #1169 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1164 (line in Coconut source)


    return SqlExpr(render, tp)  #1172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subquery)  #1157 (line in Coconut source)


def _result_type(query: SqlQuery[T.Any]) -> T.Any:  #1175 (line in Coconut source)
    result = _run_query(query)[0]  #1176 (line in Coconut source)
    return result.tp if (isinstance)(result, SqlExpr) else T.Any  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_type)  #1175 (line in Coconut source)


@_coconut_tco  #1180 (line in Coconut source)
def subSelect(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[Maybe[T.Any]]:  #1180 (line in Coconut source)
    """
    subSelect :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value (Maybe a))
    -- the first result of a query, as a value
    """  #1184 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _maybe_type(_result_type(query)), ((lambda _coconut_obj: _coconut_obj._replace(limit=1)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", limit=1)))  #1185 (line in Coconut source)


#: subSelectMaybe :: PersistField a => SqlQuery (SqlExpr (Value (Maybe a))) -> SqlExpr (Value (Maybe a))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelect)  #1180 (line in Coconut source)


subSelectMaybe = subSelect  #1189 (line in Coconut source)


@_coconut_tco  #1192 (line in Coconut source)
def subSelectCount(query: SqlQuery[T.Any]) -> SqlExpr[int]:  #1192 (line in Coconut source)
    """
    subSelectCount :: (Num a, PersistField a) => SqlQuery ignored -> SqlExpr (Value a)
    -- how many results a query has
    """  #1196 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query.__fmap__(const(countRows)), int)  #1197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectCount)  #1192 (line in Coconut source)


@_coconut_tco  #1200 (line in Coconut source)
def subSelectUnsafe(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[T.Any]:  #1200 (line in Coconut source)
    """
    subSelectUnsafe :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value a)
    -- subSelect of a query that has exactly one result
    """  #1204 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _result_type(query))  #1205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectUnsafe)  #1200 (line in Coconut source)


def exists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1208 (line in Coconut source)
    """
    exists :: SqlQuery () -> SqlExpr (Value Bool)
    -- whether a query has any results
    """  #1212 (line in Coconut source)
    found = _subquery(query.__fmap__(const(unsafeSqlValue("1"))), bool)  #1213 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("EXISTS ", found.render(ctx), ""), bool)  #1214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #1208 (line in Coconut source)


@_coconut_tco  #1217 (line in Coconut source)
def notExists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1217 (line in Coconut source)
    """
    notExists :: SqlQuery () -> SqlExpr (Value Bool)
    """  #1220 (line in Coconut source)
    return _coconut_tail_call_of(not_)(exists(query))  #1221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notExists)  #1217 (line in Coconut source)


class ValueList(_coconut.typing.NamedTuple("ValueList", [("render", 'Render'), ("is_empty", 'bool')])):  #1224 (line in Coconut source)
    """
    newtype ValueList a
    -- what can be on the right of in_: a list, or a query
    """  #1228 (line in Coconut source)


    __slots__ = ()  #1224 (line in Coconut source)
    _coconut_is_data = True  #1224 (line in Coconut source)
    __match_args__ = ('render', 'is_empty')  #1224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1224 (line in Coconut source)
    def __eq__(self, other):  #1224 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1224 (line in Coconut source)
    def __hash__(self):  #1224 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1224 (line in Coconut source)
    if not TYPE_CHECKING:  #1224 (line in Coconut source)
        render: Render  #1224 (line in Coconut source)
        is_empty: bool  #1224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, is_empty,) = _coconut.data_field_getters(2)  #1224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'is_empty'))  #1224 (line in Coconut source)

def valList(xs: _coconut.typing.Sequence[T.Any]) -> ValueList:  #1231 (line in Coconut source)
    """
    valList :: PersistField typ => [typ] -> SqlExpr (ValueList typ)
    -- (in_ also takes a list itself)
    """  #1235 (line in Coconut source)
    values = list(map(toPersistValue, xs))  #1236 (line in Coconut source)
    return ValueList(lambda _: (f"({', '.join(('?' for _ in values))})", values), not values)  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valList)  #1231 (line in Coconut source)


def justList(xs: ValueList) -> ValueList:  #1240 (line in Coconut source)
    """
    justList :: SqlExpr (ValueList typ) -> SqlExpr (ValueList (Maybe typ))
    """  #1243 (line in Coconut source)
    return xs  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justList)  #1240 (line in Coconut source)


def subList_select(query: SqlQuery[SqlExpr[T.Any]]) -> ValueList:  #1247 (line in Coconut source)
    """
    subList_select :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (ValueList a)
    -- the results of a query (in_ also takes a query itself)
    """  #1251 (line in Coconut source)
    return ValueList(_subquery(query, T.Any).render, False)  #1252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subList_select)  #1247 (line in Coconut source)


if TYPE_CHECKING:  #1255 (line in Coconut source)
    @_coconut_tco  #1255 (line in Coconut source)
    def _value_list(xs: T.Any) -> ValueList:  #1255 (line in Coconut source)

        if _coconut.isinstance(xs, ValueList):  #1257 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1257 (line in Coconut source)
            return _coconut_case_xs_0  #1257 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1258 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_8):  #1258 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1258 (line in Coconut source)
            return subList_select(_coconut_case_xs_1)  #1258 (line in Coconut source)
        return valList(list(xs))  #1259 (line in Coconut source)


else:  #1255 (line in Coconut source)
    @_coconut_tco  #1255 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'ValueList'})  #1256 (line in Coconut source)
    def _value_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1255 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1255 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1255 (line in Coconut source)
        if not _coconut_match_check_13:  #1257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1257 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1257 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1257 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, ValueList):  #1257 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_42  #1257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1257 (line in Coconut source)
                        _coconut_match_check_13 = True  #1257 (line in Coconut source)
            if _coconut_match_check_13:  #1257 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1257 (line in Coconut source)

                return xs  #1257 (line in Coconut source)

        if not _coconut_match_check_13:  #1258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1258 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1258 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _QUERIES):  #1258 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_43  #1258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1258 (line in Coconut source)
                        _coconut_match_check_13 = True  #1258 (line in Coconut source)
            if _coconut_match_check_13:  #1258 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1258 (line in Coconut source)

                return _coconut_tail_call_of(subList_select)(xs)  #1258 (line in Coconut source)

        if not _coconut_match_check_13:  #1259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1259 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1259 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1259 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_44  #1259 (line in Coconut source)
                if not _coconut_match_kwargs:  #1259 (line in Coconut source)
                    _coconut_match_check_13 = True  #1259 (line in Coconut source)
            if _coconut_match_check_13:  #1259 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1259 (line in Coconut source)

                return _coconut_tail_call_of(valList)(list(xs))  #1259 (line in Coconut source)



        if _coconut_match_check_13 is False:  #1255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_list:', _coconut_match_args, _coconut_match_kwargs)  #1255 (line in Coconut source)




@_coconut_tco  #1262 (line in Coconut source)
def _membership(op: str, x: T.Any, xs: T.Any, if_empty: str) -> SqlExpr[bool]:  #1262 (line in Coconut source)
    found = _value_list(xs)  #1263 (line in Coconut source)
    if found.is_empty:  #1264 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlValue)(if_empty, bool)  #1264 (line in Coconut source)
    return (SqlExpr(_all_of("", [_in_parens(_expr(x)), _raw(op), found.render]), bool, False))  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_membership)  #1262 (line in Coconut source)


@_coconut_tco  #1269 (line in Coconut source)
def in_(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1269 (line in Coconut source)
    """
    in_ :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x <-. xs is the same
    """  #1273 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" IN ", x, xs, "(0=1)")  #1274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_)  #1269 (line in Coconut source)


@_coconut_tco  #1277 (line in Coconut source)
def notIn(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1277 (line in Coconut source)
    """
    notIn :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x /<-. xs is the same
    """  #1281 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" NOT IN ", x, xs, "(1=1)")  #1282 (line in Coconut source)


# Running queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notIn)  #1277 (line in Coconut source)


def _select(query: SqlQuery[T.Any]) -> (_coconut.typing.Tuple[RowType, _coconut.typing.Callable[[SqlBackend], Clause]]):  #1288 (line in Coconut source)
    """How to read a query's results, and its SQL."""  #1289 (line in Coconut source)
    result, parts = _run_query(query)  #1290 (line in Coconut source)
    columns = [column for _, column in _columns(result)]  #1291 (line in Coconut source)
# (nothing, a unit, has no columns, but there's still a row for each)
    rows = _row_type(result) if columns else RowType(1, (), const(Right(())))  #1293 (line in Coconut source)
    return (rows, lambda conn: _select_sql(parts, columns, Context(conn, frozenset())))  #1294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #1288 (line in Coconut source)


@_coconut_tco  #1297 (line in Coconut source)
def select(query: SqlQuery[T.Any]) -> SqlPersistT[T.List[T.Any]]:  #1297 (line in Coconut source)
    """
    select :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m [r]
    -- the results of a query, where a table is an Entity, and an expression
    --  is its value (without Haskell's Value around it)
    """  #1302 (line in Coconut source)
    rows, sql = _select(query)  #1303 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(rows.parser, sql)  #1304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #1297 (line in Coconut source)


@_coconut_tco  #1307 (line in Coconut source)
def selectOne(query: SqlQuery[T.Any]) -> SqlPersistT[Maybe[T.Any]]:  #1307 (line in Coconut source)
    """
    selectOne :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m (Maybe r)
    -- the first result
    """  #1311 (line in Coconut source)
    return _coconut_tail_call_of(select(query.__bind__(lambda result: limit(1).__fmap__(const(result)))).__fmap__)(  #1312 (line in Coconut source)
        lambda rows: Just(rows[0]) if rows else nothing)  #1313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectOne)  #1307 (line in Coconut source)


@_coconut_tco  #1317 (line in Coconut source)
def selectSource(query: SqlQuery[T.Any]) -> ConduitT[T.Any, T.Any, Unit]:  #1317 (line in Coconut source)
    """
    selectSource :: (SqlSelect a r, MonadResource m) => SqlQuery a -> ConduitT () r (ReaderT SqlBackend m) ()
    -- each result, as it's needed
    """  #1321 (line in Coconut source)
    rows, sql = _select(query)  #1322 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(rows.parser, sql)  #1323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #1317 (line in Coconut source)


@_coconut_tco  #1326 (line in Coconut source)
def renderQuerySelect(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1326 (line in Coconut source)
    """
    renderQuerySelect :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    -- the SQL of a query, and its parameters
    """  #1330 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_select(query)[1](conn)))  #1331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQuerySelect)  #1326 (line in Coconut source)


@_coconut_tco  #1334 (line in Coconut source)
def _affected(sql: _coconut.typing.Callable[[SqlBackend], Clause]) -> SqlPersistT[int]:  #1334 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #1334 (line in Coconut source)
        lambda conn: _execute(conn, *sql(conn)))  #1335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_affected)  #1334 (line in Coconut source)


@_coconut_tco  #1339 (line in Coconut source)
def _changed_table(render: Render, parts: _Parts, conn: SqlBackend) -> Clause:  #1339 (line in Coconut source)
    """The table and conditions of a DELETE or UPDATE."""  #1340 (line in Coconut source)
    ctx = Context(conn, parts.used)  #1341 (line in Coconut source)
    conds = (  #1342 (line in Coconut source)
        [_around(" WHERE ", _all_of(" AND ", _conditions(parts.where_))(ctx), ""),]  #1343 (line in Coconut source)
        if parts.where_  #1344 (line in Coconut source)
        else [])  #1345 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [render(ctx), *conds])  #1347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_table)  #1339 (line in Coconut source)


@_coconut_tco  #1350 (line in Coconut source)
def delete(query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1350 (line in Coconut source)
    """
    delete :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m ()
    -- the rows of the one table that the query is from, which where_ is true of
    """  #1354 (line in Coconut source)
    return _coconut_tail_call_of(deleteCount(query).__fmap__)(const(()))  #1355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #1350 (line in Coconut source)


@_coconut_tco  #1358 (line in Coconut source)
def deleteCount(query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1358 (line in Coconut source)
    """
    deleteCount :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m Int64
    """  #1361 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_delete_sql, query))  #1362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCount)  #1358 (line in Coconut source)


@_coconut_tco  #1365 (line in Coconut source)
def _delete_sql(query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1365 (line in Coconut source)
    parts = _run_query(query)[1]  #1366 (line in Coconut source)
    if len(parts.from_) != 1:  #1367 (line in Coconut source)
        raise ValueError(f"delete needs a query from one table, not {len(parts.from_)}")  #1368 (line in Coconut source)
    return _coconut_tail_call_of(_around)("DELETE FROM ", _changed_table(parts.from_[0], parts, conn), "")  #1369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_sql)  #1365 (line in Coconut source)


@_coconut_tco  #1372 (line in Coconut source)
def renderQueryDelete(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1372 (line in Coconut source)
    """
    renderQueryDelete :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1375 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_delete_sql(query, conn)))  #1376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryDelete)  #1372 (line in Coconut source)


@_coconut_tco  #1379 (line in Coconut source)
def set_(ref: EntityRef[T.Any], updates: _coconut.typing.Sequence[Update[T.Any]]) -> SqlQuery[Unit]:  #1379 (line in Coconut source)
    """
    set :: PersistEntity val => SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update] -> SqlQuery ()
    -- the changes of update: set_(p, [P.name =. "Ann", P.age +=. 1]), whose
    --  values can be expressions too
    """  #1384 (line in Coconut source)
    return _coconut_tail_call_of(_add)(sets=tuple(updates))  #1385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #1379 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #1388 (line in Coconut source)

@_coconut_tco  #1388 (line in Coconut source)
def update(  #1388 (line in Coconut source)
    entity: type[_coconut_typevar_R_3],  #1389 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_3]], SqlQuery[T.Any]]  #1390 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #1391 (line in Coconut source)
    """
    update :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m ()
    -- update(Person, p => set_(p, [P.age =. 18]) `seqM` where_(p.age <. 18))
    """  #1395 (line in Coconut source)
    return _coconut_tail_call_of(updateCount(entity, changes).__fmap__)(const(()))  #1396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1388 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #1399 (line in Coconut source)

@_coconut_tco  #1399 (line in Coconut source)
def updateCount(  #1399 (line in Coconut source)
    entity: type[_coconut_typevar_R_4],  #1400 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_4]], SqlQuery[T.Any]]  #1401 (line in Coconut source)
    ) -> SqlPersistT[int]:  #1402 (line in Coconut source)
    """
    updateCount :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m Int64
    """  #1405 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_update_sql, entity, changes))  #1406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCount)  #1399 (line in Coconut source)


@_coconut_tco  #1409 (line in Coconut source)
def _update_sql(  #1409 (line in Coconut source)
    entity: T.Any,  #1410 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[T.Any]], SqlQuery[T.Any]],  #1411 (line in Coconut source)
    conn: SqlBackend  #1412 (line in Coconut source)
    ) -> Clause:  #1413 (line in Coconut source)
    name = entityDef(entity).entityDB  #1414 (line in Coconut source)
    parts = _run_query(changes(EntityRef(entity, name)), frozenset([name,]))[1]  #1415 (line in Coconut source)
    if not parts.sets:  #1416 (line in Coconut source)
        raise ValueError("update needs a set_, which says what changes")  #1417 (line in Coconut source)
    sets = _all_of(", ", [_set_sql(change) for change in parts.sets])  #1418 (line in Coconut source)
    @_coconut_tco  #1419 (line in Coconut source)
    def _coconut_lambda_11(ctx: Context):  #1420 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1420 (line in Coconut source)
                f"UPDATE {conn.connEscape(name)} SET ", sets(ctx), "")  #1421 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None,  #1419 (line in Coconut source)
        lambda: {"Context": lambda: Context})  #1420 (line in Coconut source)



    table_and_sets = (_coconut_lambda_11)  #1419 (line in Coconut source)
    return _coconut_tail_call_of(_changed_table)(table_and_sets, parts, conn)  #1424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_sql)  #1409 (line in Coconut source)


def _set_sql(change: Update[T.Any]) -> Render:  #1427 (line in Coconut source)
    name = persistFieldDef(change.updateField).fieldDB  #1428 (line in Coconut source)

    @_coconut_tco  #1430 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1430 (line in Coconut source)
        column = ctx.conn.connEscape(name)  #1431 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1432 (line in Coconut source)
            f"{column} = {_operator_before(change.updateUpdate, column)}",  #1433 (line in Coconut source)
            _in_parens(_expr(change.updateValue))(ctx),  #1434 (line in Coconut source)
            "")  #1435 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1430 (line in Coconut source)


    return render  #1438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_sql)  #1427 (line in Coconut source)


if TYPE_CHECKING:  #1441 (line in Coconut source)
    def _operator_before(op: PersistUpdate, column: str) -> str:  #1441 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1441 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(op, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(op, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(op, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(op, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #1441 (line in Coconut source)
                pass  #1441 (line in Coconut source)
            else:  #1441 (line in Coconut source)
                _coconut.match_must_be_total(op)  #1441 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1443 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Add, 'Add', 0)  # type: _coconut_matched_fields  #1444 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1445 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1446 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1447 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Assign, _coconut.typing.cast(Assign, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1443 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #1443 (line in Coconut source)
            return ""  #1443 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Add, _coconut.typing.cast(Add, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1444 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_10):  #1444 (line in Coconut source)
            return column + " + "  #1444 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Subtract, _coconut.typing.cast(Subtract, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1445 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_11):  #1445 (line in Coconut source)
            return column + " - "  #1445 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Multiply, _coconut.typing.cast(Multiply, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1446 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_12):  #1446 (line in Coconut source)
            return column + " * "  #1446 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Divide, _coconut.typing.cast(Divide, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1447 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_13):  #1447 (line in Coconut source)
            return column + " / "  #1447 (line in Coconut source)


        raise _coconut.NotImplementedError  #1441 (line in Coconut source)
else:  #1441 (line in Coconut source)
    @_coconut_match_params('1 op, column', {"op": 'PersistUpdate', "column": 'str', "return": 'str'})  #1441 (line in Coconut source)
    def _operator_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1441 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1441 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1441 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1441 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1441 (line in Coconut source)
        if not _coconut_match_check_14:  #1443 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1443 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #1443 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Assign):  #1443 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1443 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #1443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1443 (line in Coconut source)
                            _coconut_match_check_14 = True  #1443 (line in Coconut source)
            if _coconut_match_check_14:  #1443 (line in Coconut source)

                return ""  #1443 (line in Coconut source)

        if not _coconut_match_check_14:  #1444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1444 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #1444 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1444 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Add):  #1444 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Add, 'Add', 0)  # type: _coconut_matched_fields  #1444 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_48  #1444 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #1444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1444 (line in Coconut source)
                            _coconut_match_check_14 = True  #1444 (line in Coconut source)
            if _coconut_match_check_14:  #1444 (line in Coconut source)
                column = _coconut_match_set_name_column  #1444 (line in Coconut source)

                return column + " + "  #1444 (line in Coconut source)

        if not _coconut_match_check_14:  #1445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1445 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1445 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #1445 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Subtract):  #1445 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1445 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_51  #1445 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #1445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1445 (line in Coconut source)
                            _coconut_match_check_14 = True  #1445 (line in Coconut source)
            if _coconut_match_check_14:  #1445 (line in Coconut source)
                column = _coconut_match_set_name_column  #1445 (line in Coconut source)

                return column + " - "  #1445 (line in Coconut source)

        if not _coconut_match_check_14:  #1446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1446 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1446 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #1446 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1446 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Multiply):  #1446 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1446 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_54  #1446 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #1446 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1446 (line in Coconut source)
                            _coconut_match_check_14 = True  #1446 (line in Coconut source)
            if _coconut_match_check_14:  #1446 (line in Coconut source)
                column = _coconut_match_set_name_column  #1446 (line in Coconut source)

                return column + " * "  #1446 (line in Coconut source)

        if not _coconut_match_check_14:  #1447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1447 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1447 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #1447 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Divide):  #1447 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1447 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_57  #1447 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #1447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1447 (line in Coconut source)
                            _coconut_match_check_14 = True  #1447 (line in Coconut source)
            if _coconut_match_check_14:  #1447 (line in Coconut source)
                column = _coconut_match_set_name_column  #1447 (line in Coconut source)

                return column + " / "  #1447 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1441 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operator_before:', _coconut_match_args, _coconut_match_kwargs)  #1441 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #1450 (line in Coconut source)

@_coconut_tco  #1450 (line in Coconut source)
def renderQueryUpdate(  #1450 (line in Coconut source)
    entity: type[_coconut_typevar_R_5],  #1451 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_5]], SqlQuery[T.Any]]  #1452 (line in Coconut source)
    ) -> SqlPersistT[Clause]:  #1453 (line in Coconut source)
    """
    renderQueryUpdate :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1456 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_update_sql(entity, changes, conn)))  #1457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryUpdate)  #1450 (line in Coconut source)


@_coconut_tco  #1460 (line in Coconut source)
def insertSelect(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1460 (line in Coconut source)
    """
    insertSelect :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m ()
    -- a row for each result of a query, which has a value for each field:
    --  a query with "return pure((p.name, 0))", where Haskell has
    --  return (Score <# (p ^. PersonName) <&> val 0)
    """  #1466 (line in Coconut source)
    return _coconut_tail_call_of(insertSelectCount(entity, query).__fmap__)(const(()))  #1467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelect)  #1460 (line in Coconut source)


@_coconut_tco  #1470 (line in Coconut source)
def insertSelectCount(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1470 (line in Coconut source)
    """
    insertSelectCount :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m Int64
    """  #1473 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_insert_sql, entity, query))  #1474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectCount)  #1470 (line in Coconut source)


@_coconut_tco  #1477 (line in Coconut source)
def _insert_sql(entity: T.Any, query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1477 (line in Coconut source)
    definition = entityDef(entity)  #1478 (line in Coconut source)
    rows, sql = _select(query)  #1479 (line in Coconut source)
    if rows.columns != len(definition.entityFields):  #1480 (line in Coconut source)
        raise ValueError(  #1481 (line in Coconut source)
            f"{entity.__name__} has {len(definition.entityFields)} fields, but the query has {rows.columns} columns")  #1482 (line in Coconut source)
    names = ", ".join(  #1484 (line in Coconut source)
        (conn.connEscape(field.fieldDB) for field in definition.entityFields))  #1485 (line in Coconut source)
    return _coconut_tail_call_of(_around)(  #1487 (line in Coconut source)
        f"INSERT INTO {conn.connEscape(definition.entityDB)}({names}) ", sql(conn), "")  #1488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #1477 (line in Coconut source)


@_coconut_tco  #1492 (line in Coconut source)
def renderQueryInsertInto(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1492 (line in Coconut source)
    """
    renderQueryInsertInto :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1495 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_insert_sql(entity, query, conn)))  #1496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryInsertInto)  #1492 (line in Coconut source)


@_coconut_tco  #1499 (line in Coconut source)
def deleteKey(key: Key[T.Any]) -> SqlPersistT[Unit]:  #1499 (line in Coconut source)
    """
    deleteKey :: Key record -> ReaderT backend m ()
    -- persistent's delete
    """  #1503 (line in Coconut source)
    return _coconut_tail_call_of(_persistent_delete)(key)  #1504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteKey)  #1499 (line in Coconut source)


__all__ = [  #1507 (line in Coconut source)
    "Context",  #1508 (line in Coconut source)
    "SqlExpr",  #1509 (line in Coconut source)
    "EntityRef",  #1510 (line in Coconut source)
    "val",  #1511 (line in Coconut source)
    "valkey",  #1512 (line in Coconut source)
    "unsafeSqlValue",  #1513 (line in Coconut source)
    "unsafeSqlFunction",  #1514 (line in Coconut source)
    "unsafeSqlBinOp",  #1515 (line in Coconut source)
    "unsafeSqlCastAs",  #1516 (line in Coconut source)
    "not_",  #1517 (line in Coconut source)
    "between",  #1518 (line in Coconut source)
    "isNothing",  #1519 (line in Coconut source)
    "isNothing_",  #1520 (line in Coconut source)
    "just",  #1521 (line in Coconut source)
    "joinV",  #1522 (line in Coconut source)
    "withNonNull",  #1523 (line in Coconut source)
    "coalesce",  #1524 (line in Coconut source)
    "coalesceDefault",  #1525 (line in Coconut source)
    "countRows",  #1526 (line in Coconut source)
    "count",  #1527 (line in Coconut source)
    "countDistinct",  #1528 (line in Coconut source)
    "sum_",  #1529 (line in Coconut source)
    "min_",  #1530 (line in Coconut source)
    "max_",  #1531 (line in Coconut source)
    "avg_",  #1532 (line in Coconut source)
    "round_",  #1533 (line in Coconut source)
    "ceiling_",  #1534 (line in Coconut source)
    "floor_",  #1535 (line in Coconut source)
    "castNum",  #1536 (line in Coconut source)
    "castString",  #1537 (line in Coconut source)
    "lower_",  #1538 (line in Coconut source)
    "upper_",  #1539 (line in Coconut source)
    "trim_",  #1540 (line in Coconut source)
    "ltrim_",  #1541 (line in Coconut source)
    "rtrim_",  #1542 (line in Coconut source)
    "length_",  #1543 (line in Coconut source)
    "like",  #1544 (line in Coconut source)
    "ilike",  #1545 (line in Coconut source)
    "wild",  #1546 (line in Coconut source)
    "concat_",  #1547 (line in Coconut source)
    "when_",  #1548 (line in Coconut source)
    "else_",  #1549 (line in Coconut source)
    "case_",  #1550 (line in Coconut source)
    "where_",  #1551 (line in Coconut source)
    "groupBy",  #1552 (line in Coconut source)
    "groupBy_",  #1553 (line in Coconut source)
    "having",  #1554 (line in Coconut source)
    "OrderBy",  #1555 (line in Coconut source)
    "asc",  #1556 (line in Coconut source)
    "desc",  #1557 (line in Coconut source)
    "orderBy",  #1558 (line in Coconut source)
    "limit",  #1559 (line in Coconut source)
    "offset",  #1560 (line in Coconut source)
    "distinct",  #1561 (line in Coconut source)
    "From",  #1562 (line in Coconut source)
    "Join",  #1563 (line in Coconut source)
    "OnClauseWithoutMatchingJoinException",  #1564 (line in Coconut source)
    "table",  #1565 (line in Coconut source)
    "from_",  #1566 (line in Coconut source)
    "innerJoin",  #1567 (line in Coconut source)
    "leftJoin",  #1568 (line in Coconut source)
    "rightJoin",  #1569 (line in Coconut source)
    "fullOuterJoin",  #1570 (line in Coconut source)
    "crossJoin",  #1571 (line in Coconut source)
    "on",  #1572 (line in Coconut source)
    "SetOperation",  #1573 (line in Coconut source)
    "union_",  #1574 (line in Coconut source)
    "unionAll_",  #1575 (line in Coconut source)
    "except_",  #1576 (line in Coconut source)
    "intersect_",  #1577 (line in Coconut source)
    "selectQuery",  #1578 (line in Coconut source)
    "with_",  #1579 (line in Coconut source)
    "withRecursive",  #1580 (line in Coconut source)
    "subSelect",  #1581 (line in Coconut source)
    "subSelectMaybe",  #1582 (line in Coconut source)
    "subSelectCount",  #1583 (line in Coconut source)
    "subSelectUnsafe",  #1584 (line in Coconut source)
    "exists",  #1585 (line in Coconut source)
    "notExists",  #1586 (line in Coconut source)
    "ValueList",  #1587 (line in Coconut source)
    "valList",  #1588 (line in Coconut source)
    "justList",  #1589 (line in Coconut source)
    "subList_select",  #1590 (line in Coconut source)
    "in_",  #1591 (line in Coconut source)
    "notIn",  #1592 (line in Coconut source)
    "select",  #1593 (line in Coconut source)
    "selectOne",  #1594 (line in Coconut source)
    "selectSource",  #1595 (line in Coconut source)
    "renderQuerySelect",  #1596 (line in Coconut source)
    "delete",  #1597 (line in Coconut source)
    "deleteCount",  #1598 (line in Coconut source)
    "renderQueryDelete",  #1599 (line in Coconut source)
    "set_",  #1600 (line in Coconut source)
    "update",  #1601 (line in Coconut source)
    "updateCount",  #1602 (line in Coconut source)
    "renderQueryUpdate",  #1603 (line in Coconut source)
    "insertSelect",  #1604 (line in Coconut source)
    "insertSelectCount",  #1605 (line in Coconut source)
    "renderQueryInsertInto",  #1606 (line in Coconut source)
    "deleteKey", "_coconut_op_U5e_U2e", "_coconut_op_U26_U26_U2e", "_coconut_op_U2b_U2e", "_coconut_op_U2d_U2e", "_coconut_op_U2a_U2e", "_coconut_op_U2f_U2e", "_coconut_op_U2b_U2b_U2e",  #1607 (line in Coconut source)
    "Clause",  #1615 (line in Coconut source)
    "Render",  #1616 (line in Coconut source)
    "SqlQuery"]  #1617 (line in Coconut source)
