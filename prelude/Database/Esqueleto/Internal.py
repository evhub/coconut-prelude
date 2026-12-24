#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e9f5017

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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


class _Parts(_coconut.typing.NamedTuple("_Parts", [("from_", 'T.Tuple[Render, ...]'), ("where_", 'T.Tuple[SqlExpr[bool], ...]'), ("group_by", 'T.Tuple[Render, ...]'), ("having", 'T.Tuple[SqlExpr[bool], ...]'), ("order_by", 'T.Tuple[Render, ...]'), ("limit", 'int'), ("offset", 'int'), ("distinct", 'bool'), ("sets", 'T.Tuple[Update[T.Any], ...]'), ("ctes", 'T.Tuple[Render, ...]'), ("recursive", 'bool'), ("distinct_on", 'T.Tuple[Render, ...]'), ("locks", 'T.Tuple[Render, ...]'), ("used", 'frozenset[str]')])):  #607 (line in Coconut source)
    """The clauses of a query so far, and the names that its tables have."""  #623 (line in Coconut source)


#: newtype SqlQuery a
#: -- a Monad, whose actions add clauses to a query
    __slots__ = ()  #607 (line in Coconut source)
    _coconut_is_data = True  #607 (line in Coconut source)
    __match_args__ = ('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'distinct_on', 'locks', 'used')  #607 (line in Coconut source)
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
        distinct_on: T.Tuple[Render, ...]  #607 (line in Coconut source)
        locks: T.Tuple[Render, ...]  #607 (line in Coconut source)
        used: frozenset[str]  #607 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #607 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #607 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #607 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #607 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #607 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, distinct_on, locks, used,) = _coconut.data_field_getters(14)  #607 (line in Coconut source)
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
        distinct_on: T.Tuple[Render, ...]=(),  #619 (line in Coconut source)
        locks: T.Tuple[Render, ...]=(),  #620 (line in Coconut source)
        used: frozenset[str]=frozenset()):  #621 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, distinct_on, locks, used))  #607 (line in Coconut source)
    if not TYPE_CHECKING:  #607 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13]}  #607 (line in Coconut source)
        _field_defaults = {"from_": __new__.__defaults__[0], "where_": __new__.__defaults__[1], "group_by": __new__.__defaults__[2], "having": __new__.__defaults__[3], "order_by": __new__.__defaults__[4], "limit": __new__.__defaults__[5], "offset": __new__.__defaults__[6], "distinct": __new__.__defaults__[7], "sets": __new__.__defaults__[8], "ctes": __new__.__defaults__[9], "recursive": __new__.__defaults__[10], "distinct_on": __new__.__defaults__[11], "locks": __new__.__defaults__[12], "used": __new__.__defaults__[13]}  #607 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'distinct_on', 'locks', 'used'))  #607 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #628 (line in Coconut source)
if TYPE_CHECKING:  #628 (line in Coconut source)
    SqlQuery = _coconut.TypeAliasType("SqlQuery", 'State[_Parts, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #628 (line in Coconut source)
else:  #628 (line in Coconut source)
    SqlQuery = _coconut_type_alias('SqlQuery', 'State[_Parts, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #628 (line in Coconut source)



# (a query that's only pure(...) isn't a State until it's used)
_QUERIES = (State, Pure)  #632 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def _add(**new: T.Tuple[T.Any, ...]) -> SqlQuery[Unit]:  #635 (line in Coconut source)
    """Adds to some of the clauses."""  #636 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def _coconut_lambda_1(parts: _Parts):  #639 (line in Coconut source)
        return _coconut_tail_call_of(parts._replace)(  #639 (line in Coconut source)
                    **{name: getattr(parts, name) + xs for name, xs in new.items()})  #640 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #637 (line in Coconut source)
            lambda: {"_Parts": lambda: _Parts})  #639 (line in Coconut source)



    return _coconut_tail_call_of(modify)((_coconut_lambda_1))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #635 (line in Coconut source)


def _condition(x: T.Any) -> SqlExpr[bool]:  #646 (line in Coconut source)
    if not (isinstance)(x, SqlExpr):  #647 (line in Coconut source)
        raise TypeError(  #648 (line in Coconut source)
            f"a condition of a query should be an SqlExpr, not {x!r} (compare with ==., rather than ==)")  #649 (line in Coconut source)
    return x  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condition)  #646 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def where_(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #654 (line in Coconut source)
    """
    where_ :: SqlExpr (Value Bool) -> SqlQuery ()
    -- only the rows that every condition is true of
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(_add)(where_=tuple(map(_condition, conds)))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_)  #654 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def groupBy(*exprs: T.Any) -> SqlQuery[Unit]:  #662 (line in Coconut source)
    """
    groupBy :: ToSomeValues a => a -> SqlQuery ()
    -- one result for all the rows with the same values (or tables' keys)
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of(_add)(group_by=tuple((_group_key(x) for x in exprs)))  #667 (line in Coconut source)


#: groupBy_ :: ToSomeValues a => a -> SqlQuery ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #662 (line in Coconut source)


groupBy_ = groupBy  #671 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def _group_key(x: T.Any) -> Render:  #674 (line in Coconut source)
    if (isinstance)(x, EntityRef):  #678 (line in Coconut source)
        return _coconut_tail_call_of(_all_of)(", ", [  #675 (line in Coconut source)
            _column(x._alias, x._prefix + field.fieldDB)  #676 (line in Coconut source)
            for field in getEntityKeyFields(entityDef(x._entity))])  #677 (line in Coconut source)
    return _expr(x).render  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_key)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def having(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #681 (line in Coconut source)
    """
    having :: SqlExpr (Value Bool) -> SqlQuery ()
    -- where_, but of the groups that groupBy makes
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(_add)(having=tuple(map(_condition, conds)))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(having)  #681 (line in Coconut source)


class OrderBy(_coconut.typing.NamedTuple("OrderBy", [("render", 'Render')])):  #689 (line in Coconut source)
    """
    type OrderBy
    """  #692 (line in Coconut source)


    __slots__ = ()  #689 (line in Coconut source)
    _coconut_is_data = True  #689 (line in Coconut source)
    __match_args__ = ('render',)  #689 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #689 (line in Coconut source)
    def __eq__(self, other):  #689 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #689 (line in Coconut source)
    def __hash__(self):  #689 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #689 (line in Coconut source)
    if not TYPE_CHECKING:  #689 (line in Coconut source)
        render: Render  #689 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #689 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #689 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #689 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #689 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #689 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render,) = _coconut.data_field_getters(1)  #689 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #689 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render',))  #689 (line in Coconut source)

def asc(x: T.Any) -> OrderBy:  #695 (line in Coconut source)
    """
    asc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #698 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " ASC"))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asc)  #695 (line in Coconut source)


def desc(x: T.Any) -> OrderBy:  #702 (line in Coconut source)
    """
    desc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #705 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " DESC"))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def orderBy(orders: _coconut.typing.Sequence[OrderBy]) -> SqlQuery[Unit]:  #709 (line in Coconut source)
    """
    orderBy :: [SqlExpr OrderBy] -> SqlQuery ()
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(_add)(order_by=tuple(map((((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render"))), orders)))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderBy)  #709 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def limit(n: int) -> SqlQuery[Unit]:  #716 (line in Coconut source)
    """
    limit :: Int64 -> SqlQuery ()
    """  #719 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", limit=n))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #716 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def offset(n: int) -> SqlQuery[Unit]:  #723 (line in Coconut source)
    """
    offset :: Int64 -> SqlQuery ()
    """  #726 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", offset=n))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offset)  #723 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #730 (line in Coconut source)

@_coconut_tco  #730 (line in Coconut source)
def distinct(query: SqlQuery[_coconut_typevar_A_3]) -> SqlQuery[_coconut_typevar_A_3]:  #730 (line in Coconut source)
    """
    distinct :: SqlQuery a -> SqlQuery a
    -- without results that are the same as another
    """  #734 (line in Coconut source)
    return _coconut_tail_call_of(query.__bind__)(lambda result: modify(((lambda _coconut_obj: _coconut_obj._replace(distinct=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", distinct=True))).__fmap__(const(result)))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #730 (line in Coconut source)


class _coconut_union_OnLockedBehavior(_coconut.union_base):  #738 (line in Coconut source)
    """
    data OnLockedBehavior = NoWait | SkipLocked | Wait
    -- what to do about rows that another transaction has locked
    """  #742 (line in Coconut source)
    __slots__ = ()  #738 (line in Coconut source)
    if TYPE_CHECKING:  #738 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoWait], _coconut.typing.Type[SkipLocked], _coconut.typing.Type[Wait]], ...]]'  #738 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OnLockedBehavior]]'  #738 (line in Coconut source)
    else:  #738 (line in Coconut source)
        _coconut_union_variants = ('NoWait', 'SkipLocked', 'Wait')  #738 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OnLockedBehavior'))(_coconut_union_OnLockedBehavior)  #738 (line in Coconut source)
class NoWait(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("NoWait", ()), _coconut.union_variant):  #743 (line in Coconut source)
    __slots__ = ()  #743 (line in Coconut source)
    _coconut_is_data = True  #743 (line in Coconut source)
    __match_args__ = ()  #743 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #743 (line in Coconut source)
    def __eq__(self, other):  #743 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #743 (line in Coconut source)
    def __hash__(self):  #743 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #743 (line in Coconut source)
    if not TYPE_CHECKING:  #743 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #743 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #743 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #743 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #743 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #743 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #743 (line in Coconut source)

class SkipLocked(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("SkipLocked", ()), _coconut.union_variant):  #744 (line in Coconut source)
    __slots__ = ()  #744 (line in Coconut source)
    _coconut_is_data = True  #744 (line in Coconut source)
    __match_args__ = ()  #744 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #744 (line in Coconut source)
    def __eq__(self, other):  #744 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #744 (line in Coconut source)
    def __hash__(self):  #744 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #744 (line in Coconut source)
    if not TYPE_CHECKING:  #744 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #744 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #744 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #744 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #744 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #744 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #744 (line in Coconut source)

class Wait(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("Wait", ()), _coconut.union_variant):  #745 (line in Coconut source)
    __slots__ = ()  #745 (line in Coconut source)
    _coconut_is_data = True  #745 (line in Coconut source)
    __match_args__ = ()  #745 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #745 (line in Coconut source)
    def __eq__(self, other):  #745 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #745 (line in Coconut source)
    def __hash__(self):  #745 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #745 (line in Coconut source)
    if not TYPE_CHECKING:  #745 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #745 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #745 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #745 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #745 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #745 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #745 (line in Coconut source)



if TYPE_CHECKING:  #738 (line in Coconut source)
    OnLockedBehavior = NoWait | SkipLocked | Wait  #738 (line in Coconut source)
else:  #738 (line in Coconut source)
    _coconut_union_OnLockedBehavior.__union_variants__ = (NoWait, SkipLocked, Wait)  #738 (line in Coconut source)
    _coconut_union_OnLockedBehavior.__union__ = _coconut_union_OnLockedBehavior  #738 (line in Coconut source)
    OnLockedBehavior = _coconut_union_OnLockedBehavior  #738 (line in Coconut source)

if TYPE_CHECKING:  #748 (line in Coconut source)
    def _on_locked(behavior: OnLockedBehavior) -> str:  #748 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #748 (line in Coconut source)
            if _coconut.isinstance(behavior, NoWait) or _coconut.isinstance(behavior, SkipLocked) or _coconut.isinstance(behavior, Wait):  #748 (line in Coconut source)
                pass  #748 (line in Coconut source)
            else:  #748 (line in Coconut source)
                _coconut.match_must_be_total(behavior)  #748 (line in Coconut source)
        if _coconut.isinstance(behavior, NoWait):  #750 (line in Coconut source)
            return " NOWAIT"  #750 (line in Coconut source)
        if _coconut.isinstance(behavior, SkipLocked):  #751 (line in Coconut source)
            return " SKIP LOCKED"  #751 (line in Coconut source)
        if _coconut.isinstance(behavior, Wait):  #752 (line in Coconut source)
            return ""  #752 (line in Coconut source)


        raise _coconut.NotImplementedError  #748 (line in Coconut source)
else:  #748 (line in Coconut source)
    @_coconut_match_params('1 behavior', {"behavior": 'OnLockedBehavior', "return": 'str'})  #748 (line in Coconut source)
    def _on_locked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #748 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #748 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #748 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #748 (line in Coconut source)
        if not _coconut_match_check_2:  #750 (line in Coconut source)
            if _coconut_match_args_len == 1:  #750 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #750 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, NoWait):  #750 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is NoWait and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, NoWait, 'NoWait', 0)  #750 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #750 (line in Coconut source)
                        if not _coconut_match_kwargs:  #750 (line in Coconut source)
                            _coconut_match_check_2 = True  #750 (line in Coconut source)
            if _coconut_match_check_2:  #750 (line in Coconut source)

                return " NOWAIT"  #750 (line in Coconut source)

        if not _coconut_match_check_2:  #751 (line in Coconut source)
            if _coconut_match_args_len == 1:  #751 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #751 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SkipLocked):  #751 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is SkipLocked and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, SkipLocked, 'SkipLocked', 0)  #751 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #751 (line in Coconut source)
                        if not _coconut_match_kwargs:  #751 (line in Coconut source)
                            _coconut_match_check_2 = True  #751 (line in Coconut source)
            if _coconut_match_check_2:  #751 (line in Coconut source)

                return " SKIP LOCKED"  #751 (line in Coconut source)

        if not _coconut_match_check_2:  #752 (line in Coconut source)
            if _coconut_match_args_len == 1:  #752 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #752 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Wait):  #752 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Wait and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Wait, 'Wait', 0)  #752 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #752 (line in Coconut source)
                        if not _coconut_match_kwargs:  #752 (line in Coconut source)
                            _coconut_match_check_2 = True  #752 (line in Coconut source)
            if _coconut_match_check_2:  #752 (line in Coconut source)

                return ""  #752 (line in Coconut source)



        if _coconut_match_check_2 is False:  #748 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_locked:', _coconut_match_args, _coconut_match_kwargs)  #748 (line in Coconut source)




class LockingKind(_coconut.typing.NamedTuple("LockingKind", [("clause", 'str')])):  #755 (line in Coconut source)
    """
    data LockingKind
    -- a clause that keeps others from changing a query's rows until the
    --  transaction ends. Not every database has them, and SQLite has none
    """  #760 (line in Coconut source)


#: forUpdate :: LockingKind
    __slots__ = ()  #755 (line in Coconut source)
    _coconut_is_data = True  #755 (line in Coconut source)
    __match_args__ = ('clause',)  #755 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #755 (line in Coconut source)
    def __eq__(self, other):  #755 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #755 (line in Coconut source)
    def __hash__(self):  #755 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #755 (line in Coconut source)
    if not TYPE_CHECKING:  #755 (line in Coconut source)
        clause: str  #755 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #755 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #755 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #755 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #755 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #755 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clause,) = _coconut.data_field_getters(1)  #755 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #755 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clause',))  #755 (line in Coconut source)

forUpdate = LockingKind("FOR UPDATE")  #764 (line in Coconut source)

#: forUpdateSkipLocked :: LockingKind
forUpdateSkipLocked = LockingKind("FOR UPDATE SKIP LOCKED")  #767 (line in Coconut source)


@_coconut_tco  #770 (line in Coconut source)
def locking(kind: LockingKind) -> SqlQuery[Unit]:  #770 (line in Coconut source)
    """
    locking :: LockingKind -> SqlQuery ()
    -- (as in Haskell, the last one is the one that counts)
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", locks=(_raw(kind.clause),)))  #775 (line in Coconut source)


# Tables, and joining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locking)  #770 (line in Coconut source)


class From(_coconut.typing.NamedTuple("From", [("run", 'SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]'), ("is_join", 'bool')])):  #781 (line in Coconut source)
    """
    newtype From a
    -- what a query's rows are from: what each of its tables or subqueries is
    --  to the rest of the query, and how it's written
    """  #786 (line in Coconut source)


    __slots__ = ()  #781 (line in Coconut source)
    _coconut_is_data = True  #781 (line in Coconut source)
    __match_args__ = ('run', 'is_join')  #781 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #781 (line in Coconut source)
    def __eq__(self, other):  #781 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #781 (line in Coconut source)
    def __hash__(self):  #781 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]  #781 (line in Coconut source)
        is_join: bool  #781 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #781 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #781 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #781 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #781 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #781 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, is_join,) = _coconut.data_field_getters(2)  #781 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #781 (line in Coconut source)
    def __new__(cls, run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])], is_join: bool=False):  #781 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, is_join))  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #781 (line in Coconut source)
        _field_defaults = {"is_join": __new__.__defaults__[0]}  #781 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'is_join'))  #781 (line in Coconut source)

class Join(_coconut.typing.NamedTuple("Join", [("kind", 'str'), ("left", 'From'), ("right", '_coconut.typing.Union[From, (_coconut.typing.Callable[[T.Any], From])]'), ("left_null", 'bool'), ("right_null", 'bool')])):  #789 (line in Coconut source)
    """
    data InnerJoin a b, data LeftOuterJoin a b, …
    -- a join, which needs `on` to be a From. In a lateral one, the right side
    --  is a function of the left's tables
    """  #800 (line in Coconut source)


    __slots__ = ()  #789 (line in Coconut source)
    _coconut_is_data = True  #789 (line in Coconut source)
    __match_args__ = ('kind', 'left', 'right', 'left_null', 'right_null')  #789 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #789 (line in Coconut source)
    def __eq__(self, other):  #789 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #789 (line in Coconut source)
    def __hash__(self):  #789 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #789 (line in Coconut source)
    if not TYPE_CHECKING:  #789 (line in Coconut source)
        kind: str  #789 (line in Coconut source)
        left: From  #789 (line in Coconut source)
        right: _coconut.typing.Union[From, (_coconut.typing.Callable[[T.Any], From])]  #789 (line in Coconut source)
        left_null: bool  #789 (line in Coconut source)
        right_null: bool  #789 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #789 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #789 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #789 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #789 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #789 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, left, right, left_null, right_null,) = _coconut.data_field_getters(5)  #789 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #789 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'left', 'right', 'left_null', 'right_null'))  #789 (line in Coconut source)

class OnClauseWithoutMatchingJoinException(Exception):  #803 (line in Coconut source)
    """
    data OnClauseWithoutMatchingJoinException = OnClauseWithoutMatchingJoinException String
    """  #806 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def _new_name(base: str) -> SqlQuery[str]:  #809 (line in Coconut source)
    """A name that no other table of the query has: person, then person2, person3, ..."""  #810 (line in Coconut source)

    def pick(parts: _Parts) -> (_coconut.typing.Tuple[str, _Parts]):  #812 (line in Coconut source)
        name = next((name for name in _names_like(base) if name not in parts.used))  #813 (line in Coconut source)
        return (name, parts._replace(used=parts.used | {name}))  #814 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"_Parts": lambda: _Parts, "_coconut": lambda: _coconut, "str": lambda: str})  #812 (line in Coconut source)


    return _coconut_tail_call_of(state)(pick)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #809 (line in Coconut source)


def _names_like(base: str) -> _coconut.typing.Iterable[str]:  #819 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (base,), lambda: map(  #819 (line in Coconut source)
        (lambda n: base + str(n)), iterate((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2)))))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_like)  #819 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #824 (line in Coconut source)

def table(entity: type[_coconut_typevar_R_2]) -> From:  #824 (line in Coconut source)
    """
    table :: PersistEntity ent => From (SqlExpr (Entity ent))
    """  #827 (line in Coconut source)
    name = entityDef(entity).entityDB  #828 (line in Coconut source)

    def written(alias: str) -> Render:  #830 (line in Coconut source)
        return (lambda ctx: (  #831 (line in Coconut source)
                ctx.conn.connEscape(name) + (  #832 (line in Coconut source)
                    "" if alias == name else f" AS {ctx.conn.connEscape(alias)}"), []))  #833 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(written, None, lambda: {"str": lambda: str, "Render": lambda: Render})  #830 (line in Coconut source)


    return From(  #839 (line in Coconut source)
        _new_name(name).__fmap__(lambda alias: ((EntityRef(entity, alias),), written(alias))))  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #824 (line in Coconut source)


if TYPE_CHECKING:  #844 (line in Coconut source)
    @_coconut_tco  #844 (line in Coconut source)
    def _as_from(source: T.Any) -> From:  #844 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #844 (line in Coconut source)

        if _coconut.isinstance(source, From):  #847 (line in Coconut source)
            _coconut_case_source_0 = source  #847 (line in Coconut source)
            return _coconut_case_source_0  #847 (line in Coconut source)
        if _coconut.isinstance(source, Join):  #848 (line in Coconut source)
            kind = source.kind  #848 (line in Coconut source)
            raise OnClauseWithoutMatchingJoinException(  #849 (line in Coconut source)
                f"a {kind} needs a condition: use `on`")  #850 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #852 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_3):  #852 (line in Coconut source)
            _coconut_case_source_1 = source  #852 (line in Coconut source)
            return table(_coconut_case_source_1)  #852 (line in Coconut source)
        _coconut_case_item_1 = source  #853 (line in Coconut source)
        if _coconut.bool():  #853 (line in Coconut source)
            _coconut_case_source_2 = _coconut_sentinel  #853 (line in Coconut source)
            return selectQuery(_coconut_case_source_2)  #853 (line in Coconut source)
        _coconut_case_source_3 = _coconut_sentinel  #854 (line in Coconut source)
        raise TypeError(f"not something to select from: {_coconut_case_source_3!r}")  #855 (line in Coconut source)


else:  #844 (line in Coconut source)
    @_coconut_tco  #844 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'From'})  #845 (line in Coconut source)
    def _as_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #844 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #844 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #844 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #844 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #844 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #844 (line in Coconut source)
        if not _coconut_match_check_3:  #847 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #847 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #847 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #847 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, From):  #847 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_21  #847 (line in Coconut source)
                    if not _coconut_match_kwargs:  #847 (line in Coconut source)
                        _coconut_match_check_3 = True  #847 (line in Coconut source)
            if _coconut_match_check_3:  #847 (line in Coconut source)
                source = _coconut_match_set_name_source  #847 (line in Coconut source)

                return source  #847 (line in Coconut source)

        if not _coconut_match_check_3:  #848 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #848 (line in Coconut source)
            if _coconut_match_args_len == 1:  #848 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #848 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Join):  #848 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Join and _coconut.len(_coconut_match_temp_22) == 5 else _coconut_match_data_fields(_coconut_match_temp_22, Join, 'Join', 5)  #848 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #848 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_23[0]  #848 (line in Coconut source)
                        if not _coconut_match_kwargs:  #848 (line in Coconut source)
                            _coconut_match_check_3 = True  #848 (line in Coconut source)
            if _coconut_match_check_3:  #848 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #848 (line in Coconut source)

                raise OnClauseWithoutMatchingJoinException(  #849 (line in Coconut source)
                    f"a {kind} needs a condition: use `on`")  #850 (line in Coconut source)

        if not _coconut_match_check_3:  #852 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #852 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #852 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #852 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, type):  #852 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_24  #852 (line in Coconut source)
                    if not _coconut_match_kwargs:  #852 (line in Coconut source)
                        _coconut_match_check_3 = True  #852 (line in Coconut source)
            if _coconut_match_check_3:  #852 (line in Coconut source)
                source = _coconut_match_set_name_source  #852 (line in Coconut source)

                return _coconut_tail_call_of(table)(source)  #852 (line in Coconut source)

        if not _coconut_match_check_3:  #853 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #853 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #853 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #853 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (*_QUERIES, SetOperation)):  #853 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_25  #853 (line in Coconut source)
                    if not _coconut_match_kwargs:  #853 (line in Coconut source)
                        _coconut_match_check_3 = True  #853 (line in Coconut source)
            if _coconut_match_check_3:  #853 (line in Coconut source)
                source = _coconut_match_set_name_source  #853 (line in Coconut source)

                return _coconut_tail_call_of(selectQuery)(source)  #853 (line in Coconut source)

        if not _coconut_match_check_3:  #854 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #854 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #854 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #854 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_26  #854 (line in Coconut source)
                if not _coconut_match_kwargs:  #854 (line in Coconut source)
                    _coconut_match_check_3 = True  #854 (line in Coconut source)
            if _coconut_match_check_3:  #854 (line in Coconut source)
                source = _coconut_match_set_name_source  #854 (line in Coconut source)

                raise TypeError(f"not something to select from: {source!r}")  #855 (line in Coconut source)



        if _coconut_match_check_3 is False:  #844 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_from:', _coconut_match_args, _coconut_match_kwargs)  #844 (line in Coconut source)




@_coconut_tco  #858 (line in Coconut source)
def from_(source: T.Any) -> SqlQuery[T.Any]:  #858 (line in Coconut source)
    """
    from :: ToFrom a a' => a -> SqlQuery a'
    -- from_(table(Person)), or from_(Person), is the table; from_ of a join
    --  is a tuple of the tables; and a query can be from another query. It
    --  can be used more than once, for every combination of their rows
    """  #864 (line in Coconut source)
    if TYPE_CHECKING:  #865 (line in Coconut source)
        _coconut_lambda_2 = (  #866 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #865 (line in Coconut source)
            _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #866 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #865 (line in Coconut source)
    else:  #865 (line in Coconut source)
        @_coconut_tco  #865 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #865 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #865 (line in Coconut source)
            _coconut_match_check_4 = False  #865 (line in Coconut source)
            if TYPE_CHECKING:  #865 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #865 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #865 (line in Coconut source)
                refs = _coconut_sentinel  #865 (line in Coconut source)
                render = _coconut_sentinel  #865 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #866 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #865 (line in Coconut source)
            if _coconut_match_args_len == 1:  #865 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #865 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #865 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_27[0]  #865 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_27[1]  #865 (line in Coconut source)
                    if not _coconut_match_kwargs:  #865 (line in Coconut source)
                        _coconut_match_check_4 = True  #865 (line in Coconut source)
            if _coconut_match_check_4:  #865 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #865 (line in Coconut source)
                render = _coconut_match_set_name_render  #865 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #865 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_as_from(source).run.__bind__(def ((refs, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #865 (line in Coconut source)
            if _coconut_match_check_4 is False:  #865 (line in Coconut source)
                raise _coconut_FunctionMatchError('_as_from(source).run.__bind__(def ((refs, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)
            return _coconut_tail_call_of(_add(from_=(render,)).__fmap__)(const(refs[0] if len(refs) == 1 else refs))  #866 (line in Coconut source)

    return _coconut_tail_call_of(_as_from(source).run.__bind__)(((lambda _coconut_lambda_arg_0: ([((  #865 (line in Coconut source)
        _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #866 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_)  #858 (line in Coconut source)


def _joined_with(  #870 (line in Coconut source)
    kind: str,  #871 (line in Coconut source)
    left_null: bool=False,  #872 (line in Coconut source)
    right_null: bool=False) -> _coconut.typing.Callable[[T.Any, T.Any], Join]:  #873 (line in Coconut source)
    return lambda a, b: Join(kind, _as_from(a), _as_from(b), left_null, right_null)  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_with)  #870 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def innerJoin(a: T.Any, b: T.Any) -> Join:  #878 (line in Coconut source)
    """
    innerJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& b') -> SqlExpr (Value Bool)) -> From (a' :& b')
    -- table(Person) `innerJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId)
    -- to join more, go on in the same way, and each `on` gets all of the tables so far
    """  #883 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("INNER JOIN"))(a, b)  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoin)  #878 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def leftJoin(a: T.Any, b: T.Any) -> Join:  #887 (line in Coconut source)
    """
    leftJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (a' :& Maybe b')
    -- also has the rows of a with no match in b, for which b is Nothing
    """  #891 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("LEFT OUTER JOIN", right_null=True))(a, b)  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoin)  #887 (line in Coconut source)


@_coconut_tco  #895 (line in Coconut source)
def rightJoin(a: T.Any, b: T.Any) -> Join:  #895 (line in Coconut source)
    """
    rightJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& b')
    -- (SQLite has this and fullOuterJoin from 3.39 on)
    """  #899 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("RIGHT OUTER JOIN", left_null=True))(a, b)  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightJoin)  #895 (line in Coconut source)


@_coconut_tco  #903 (line in Coconut source)
def fullOuterJoin(a: T.Any, b: T.Any) -> Join:  #903 (line in Coconut source)
    """
    fullOuterJoin ::
        (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& Maybe b')
    """  #907 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("FULL OUTER JOIN", left_null=True, right_null=True))(a, b)  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOuterJoin)  #903 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def crossJoin(a: T.Any, b: T.Any) -> From:  #911 (line in Coconut source)
    """
    crossJoin :: (ToFrom a a', ToFrom b b') => a -> b -> From (a' :& b')
    -- every combination of their rows, so it doesn't need `on`
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(_join)(_joined_with("CROSS JOIN")(a, b), const(nothing))  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoin)  #911 (line in Coconut source)


def _lateral(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], From]):  #919 (line in Coconut source)
    return lambda refs: _before("LATERAL ", _as_from(func(refs)))  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lateral)  #919 (line in Coconut source)


def _before(text: str, source: From) -> From:  #923 (line in Coconut source)
    if TYPE_CHECKING:  #924 (line in Coconut source)
        _coconut_lambda_3 = (  #925 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #924 (line in Coconut source)
            (refs, (lambda ctx: _around(text, render(ctx), ""))))) for  #925 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #924 (line in Coconut source)
    else:  #924 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #924 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #924 (line in Coconut source)
            _coconut_match_check_5 = False  #924 (line in Coconut source)
            if TYPE_CHECKING:  #924 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #924 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #924 (line in Coconut source)
                refs = _coconut_sentinel  #924 (line in Coconut source)
                render = _coconut_sentinel  #924 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #925 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #924 (line in Coconut source)
            if _coconut_match_args_len == 1:  #924 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #924 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #924 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_28[0]  #924 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_28[1]  #924 (line in Coconut source)
                    if not _coconut_match_kwargs:  #924 (line in Coconut source)
                        _coconut_match_check_5 = True  #924 (line in Coconut source)
            if _coconut_match_check_5:  #924 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #924 (line in Coconut source)
                render = _coconut_match_set_name_render  #924 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #924 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'From(source.run.__fmap__(def ((refs, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #924 (line in Coconut source)
            if _coconut_match_check_5 is False:  #924 (line in Coconut source)
                raise _coconut_FunctionMatchError('From(source.run.__fmap__(def ((refs, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #924 (line in Coconut source)
            return ((refs, (lambda ctx: _around(text, render(ctx), ""))))  #925 (line in Coconut source)

    return From(source.run.__fmap__(((lambda _coconut_lambda_arg_0: ([((  #924 (line in Coconut source)
        (refs, (lambda ctx: _around(text, render(ctx), ""))))) for  #925 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #923 (line in Coconut source)


def innerJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> Join:  #929 (line in Coconut source)
    """
    innerJoinLateral ::
        (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b, (a' :& b) -> SqlExpr (Value Bool)) -> From (a' :& b)
    -- innerJoin, but with a query that uses the table before it (or a tuple of
    --  them): table(Person) `innerJoinLateral` (p => last_posts(p)) `on` (_ => val(True)).
    --  SQLite doesn't have these
    """  #936 (line in Coconut source)
    return Join("INNER JOIN", _as_from(a), _lateral(func), False, False)  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoinLateral)  #929 (line in Coconut source)


def leftJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> Join:  #940 (line in Coconut source)
    """
    leftJoinLateral ::
        (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b, (a' :& Maybe b) -> SqlExpr (Value Bool)) -> From (a' :& Maybe b)
    """  #944 (line in Coconut source)
    return Join("LEFT OUTER JOIN", _as_from(a), _lateral(func), False, True)  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoinLateral)  #940 (line in Coconut source)


@_coconut_tco  #948 (line in Coconut source)
def crossJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> From:  #948 (line in Coconut source)
    """
    crossJoinLateral :: (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b) -> From (a' :& b)
    """  #951 (line in Coconut source)
    return _coconut_tail_call_of(_join)(Join("CROSS JOIN", _as_from(a), _lateral(func), False, False), const(nothing))  #952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoinLateral)  #948 (line in Coconut source)


@_coconut_tco  #955 (line in Coconut source)
def on(join: Join, cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> From:  #955 (line in Coconut source)
    """
    on :: ToFrom a a' => a -> (b -> SqlExpr (Value Bool)) -> (a, b -> SqlExpr (Value Bool))
    -- which rows go together: a function of a tuple of the tables
    """  #959 (line in Coconut source)
    if not (isinstance)(join, Join):  #960 (line in Coconut source)
        raise OnClauseWithoutMatchingJoinException(  #961 (line in Coconut source)
            f"on needs a join before it, not {join!r}")  #962 (line in Coconut source)
    return _coconut_tail_call_of(_join)(join, lambda refs: Just(_condition(cond(refs))))  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #955 (line in Coconut source)


def _join(join: Join, cond: _coconut.typing.Callable[[T.Any], Maybe[SqlExpr[bool]]]) -> From:  #967 (line in Coconut source)
    @_coconut_tco  #968 (line in Coconut source)
    def right_side(refs: T.Tuple[T.Any, ...]) -> From:  #968 (line in Coconut source)
        if (isinstance)(join.right, From):  #971 (line in Coconut source)
            return join.right  #971 (line in Coconut source)
        return _coconut_tail_call_of(join.right)(refs[0] if len(refs) == 1 else refs)  #972 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_side, None, lambda: {"T": lambda: T, "From": lambda: From})  #968 (line in Coconut source)


    def both(  #975 (line in Coconut source)
        left: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]),  #976 (line in Coconut source)
        right: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])) -> (  #977 (line in Coconut source)
        _coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]):  #978 (line in Coconut source)
        refs = tuple(map(_nullable, left[0])) if join.left_null else left[0]  #979 (line in Coconut source)
        other_refs = tuple(map(_nullable, right[0])) if join.right_null else right[0]  #980 (line in Coconut source)
        found = cond(refs + other_refs)  #981 (line in Coconut source)

        @_coconut_tco  #983 (line in Coconut source)
        def render(ctx: Context) -> Clause:  #983 (line in Coconut source)
            return _coconut_tail_call_of(_joined)("", [  #983 (line in Coconut source)
                left[1](ctx),  #984 (line in Coconut source)
                (f" {join.kind} ", []),  #985 (line in Coconut source)
                _around("(", right[1](ctx), ")") if right_side(left[0]).is_join else right[  #986 (line in Coconut source)
                    1  #987 (line in Coconut source)
                ](ctx), *(  #988 (line in Coconut source)
                    [_around(" ON ", found.x.render(ctx), ""),] if  #990 (line in Coconut source)
                    (isinstance)(found, Just) else [])])  #991 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #983 (line in Coconut source)


        return (refs + other_refs, render)  #996 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Render": lambda: Render})  #975 (line in Coconut source)


    return From(  #998 (line in Coconut source)
        join.left.run.__bind__(  #999 (line in Coconut source)
            lambda left: right_side(left[0]).run.__fmap__(lambda right: both(left, right))),  #1000 (line in Coconut source)
        True)  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #967 (line in Coconut source)


if TYPE_CHECKING:  #1006 (line in Coconut source)
    @_coconut_tco  #1006 (line in Coconut source)
    def _nullable(x: T.Any) -> T.Any:  #1006 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #1006 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1009 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #1009 (line in Coconut source)
            _coconut_case_x_8 = x  #1009 (line in Coconut source)
            return EntityRef(_coconut_case_x_8._entity, _coconut_case_x_8._alias, _coconut_case_x_8._prefix, True)  #1009 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1010 (line in Coconut source)
            _coconut_case_x_9 = x  #1010 (line in Coconut source)
            return just(_coconut_case_x_9)  #1010 (line in Coconut source)
        return tuple(map(_nullable, x))  #1011 (line in Coconut source)


# Results:


else:  #1006 (line in Coconut source)
    @_coconut_tco  #1006 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #1007 (line in Coconut source)
    def _nullable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1006 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #1006 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1006 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1006 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1006 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1006 (line in Coconut source)
        if not _coconut_match_check_6:  #1009 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1009 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1009 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1009 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, EntityRef):  #1009 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #1009 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1009 (line in Coconut source)
                        _coconut_match_check_6 = True  #1009 (line in Coconut source)
            if _coconut_match_check_6:  #1009 (line in Coconut source)
                x = _coconut_match_set_name_x  #1009 (line in Coconut source)

                return EntityRef(x._entity, x._alias, x._prefix, True)  #1009 (line in Coconut source)

        if not _coconut_match_check_6:  #1010 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1010 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1010 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1010 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, SqlExpr):  #1010 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #1010 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1010 (line in Coconut source)
                        _coconut_match_check_6 = True  #1010 (line in Coconut source)
            if _coconut_match_check_6:  #1010 (line in Coconut source)
                x = _coconut_match_set_name_x  #1010 (line in Coconut source)

                return _coconut_tail_call_of(just)(x)  #1010 (line in Coconut source)

        if not _coconut_match_check_6:  #1011 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1011 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1011 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1011 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #1011 (line in Coconut source)
                if not _coconut_match_kwargs:  #1011 (line in Coconut source)
                    _coconut_match_check_6 = True  #1011 (line in Coconut source)
            if _coconut_match_check_6:  #1011 (line in Coconut source)
                x = _coconut_match_set_name_x  #1011 (line in Coconut source)

                return tuple(map(_nullable, x))  #1011 (line in Coconut source)






        if _coconut_match_check_6 is False:  #1006 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nullable:', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)




if TYPE_CHECKING:  #1017 (line in Coconut source)
    @_coconut_tco  #1017 (line in Coconut source)
    def _columns(x: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #1017 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #1017 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1020 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #1021 (line in Coconut source)
            _coconut_case_x_10 = x  #1021 (line in Coconut source)
            return [(field.fieldDB, _column(_coconut_case_x_10._alias, _coconut_case_x_10._prefix + field.fieldDB))  #1021 (line in Coconut source)
                for field in keyAndEntityFields(entityDef(_coconut_case_x_10._entity))]  #1022 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1024 (line in Coconut source)
            _coconut_case_x_11 = x  #1024 (line in Coconut source)
            return [("", _coconut_case_x_11.render),]  #1024 (line in Coconut source)
        _coconut_case_x_12 = x  #1025 (line in Coconut source)
        if type(_coconut_case_x_12) in (tuple, list):  #1025 (line in Coconut source)
            return [column for y in _coconut_case_x_12 for column in _columns(y)]  #1025 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #1026 (line in Coconut source)
        return _columns(val(_coconut_case_x_13))  #1026 (line in Coconut source)


else:  #1017 (line in Coconut source)
    @_coconut_tco  #1017 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[str, Render])]'})  #1018 (line in Coconut source)
    def _columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1017 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #1017 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #1017 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #1017 (line in Coconut source)
        while True:  #1017 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #1017 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1017 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1017 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #1017 (line in Coconut source)
            if not _coconut_match_check_7:  #1020 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1020 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1020 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1020 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, EntityRef):  #1020 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #1020 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1020 (line in Coconut source)
                            _coconut_match_check_7 = True  #1020 (line in Coconut source)
                if _coconut_match_check_7:  #1020 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1020 (line in Coconut source)

                    return [(field.fieldDB, _column(x._alias, x._prefix + field.fieldDB))  #1021 (line in Coconut source)
                        for field in keyAndEntityFields(entityDef(x._entity))]  #1022 (line in Coconut source)

            if not _coconut_match_check_7:  #1024 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1024 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1024 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1024 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, SqlExpr):  #1024 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #1024 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1024 (line in Coconut source)
                            _coconut_match_check_7 = True  #1024 (line in Coconut source)
                if _coconut_match_check_7:  #1024 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1024 (line in Coconut source)

                    return [("", x.render),]  #1024 (line in Coconut source)

            if not _coconut_match_check_7:  #1025 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1025 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1025 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1025 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #1025 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1025 (line in Coconut source)
                        _coconut_match_check_7 = True  #1025 (line in Coconut source)
                if _coconut_match_check_7:  #1025 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1025 (line in Coconut source)
                    if type(x) in (tuple, list):  #1025 (line in Coconut source)

                        return [column for y in x for column in _columns(y)]  #1025 (line in Coconut source)
                    else:  #1025 (line in Coconut source)
                        _coconut_match_check_7 = False  #1025 (line in Coconut source)

            if not _coconut_match_check_7:  #1026 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #1026 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1026 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1026 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #1026 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1026 (line in Coconut source)
                        _coconut_match_check_7 = True  #1026 (line in Coconut source)
                if _coconut_match_check_7:  #1026 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1026 (line in Coconut source)

                    try:  #1026 (line in Coconut source)
                        _coconut_tre_check_0 = _columns is _coconut_recursive_func_0  #1026 (line in Coconut source)
                    except _coconut.NameError:  #1026 (line in Coconut source)
                        _coconut_tre_check_0 = False  #1026 (line in Coconut source)
                    if _coconut_tre_check_0:  #1026 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(val(x))  #1026 (line in Coconut source)
                        continue  #1026 (line in Coconut source)
                    else:  #1026 (line in Coconut source)
                        return _coconut_tail_call_of(_columns)(val(x))  #1026 (line in Coconut source)




            if _coconut_match_check_7 is False:  #1017 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _columns:', _coconut_match_args, _coconut_match_kwargs)  #1017 (line in Coconut source)
            return None  #1017 (line in Coconut source)

    _coconut_recursive_func_0 = _columns  #1017 (line in Coconut source)



if TYPE_CHECKING:  #1029 (line in Coconut source)
    @_coconut_tco  #1029 (line in Coconut source)
    def _row_type(x: T.Any) -> RowType:  #1029 (line in Coconut source)
        """How the columns of a query's result are read back."""  #1029 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1032 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #1032 (line in Coconut source)
            _coconut_case_x_14 = x  #1032 (line in Coconut source)
            return rowType(  #1032 (line in Coconut source)
                Maybe[Entity[_coconut_case_x_14._entity]] if _coconut_case_x_14._nullable else Entity[_coconut_case_x_14._entity])  #1033 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1035 (line in Coconut source)
            _coconut_case_x_15 = x  #1035 (line in Coconut source)
            parser = persistParser(_coconut_case_x_15.tp)  #1036 (line in Coconut source)
            return RowType(1, (), lambda row: parser(row[0]))  #1037 (line in Coconut source)
        _coconut_case_x_16 = x  #1038 (line in Coconut source)
        if type(_coconut_case_x_16) in (tuple, list):  #1038 (line in Coconut source)
            return _tuple_type(list(map(_row_type, _coconut_case_x_16)))  #1038 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #1039 (line in Coconut source)
        return _row_type(val(_coconut_case_x_17))  #1039 (line in Coconut source)


else:  #1029 (line in Coconut source)
    @_coconut_tco  #1029 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'RowType'})  #1030 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1029 (line in Coconut source)
        """How the columns of a query's result are read back."""  #1029 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1029 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1029 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1029 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1029 (line in Coconut source)
        if not _coconut_match_check_8:  #1032 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1032 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1032 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1032 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, EntityRef):  #1032 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #1032 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1032 (line in Coconut source)
                        _coconut_match_check_8 = True  #1032 (line in Coconut source)
            if _coconut_match_check_8:  #1032 (line in Coconut source)
                x = _coconut_match_set_name_x  #1032 (line in Coconut source)

                return _coconut_tail_call_of(rowType)(  #1032 (line in Coconut source)
                    Maybe[Entity[x._entity]] if x._nullable else Entity[x._entity])  #1033 (line in Coconut source)

        if not _coconut_match_check_8:  #1035 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1035 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1035 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1035 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, SqlExpr):  #1035 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #1035 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1035 (line in Coconut source)
                        _coconut_match_check_8 = True  #1035 (line in Coconut source)
            if _coconut_match_check_8:  #1035 (line in Coconut source)
                x = _coconut_match_set_name_x  #1035 (line in Coconut source)

                parser = persistParser(x.tp)  #1036 (line in Coconut source)
                return _coconut_tail_call_of(RowType)(1, (), lambda row: parser(row[0]))  #1037 (line in Coconut source)

        if not _coconut_match_check_8:  #1038 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1038 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1038 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1038 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #1038 (line in Coconut source)
                if not _coconut_match_kwargs:  #1038 (line in Coconut source)
                    _coconut_match_check_8 = True  #1038 (line in Coconut source)
            if _coconut_match_check_8:  #1038 (line in Coconut source)
                x = _coconut_match_set_name_x  #1038 (line in Coconut source)
                if type(x) in (tuple, list):  #1038 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(_row_type, x)))  #1038 (line in Coconut source)
                else:  #1038 (line in Coconut source)
                    _coconut_match_check_8 = False  #1038 (line in Coconut source)

        if not _coconut_match_check_8:  #1039 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1039 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1039 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1039 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #1039 (line in Coconut source)
                if not _coconut_match_kwargs:  #1039 (line in Coconut source)
                    _coconut_match_check_8 = True  #1039 (line in Coconut source)
            if _coconut_match_check_8:  #1039 (line in Coconut source)
                x = _coconut_match_set_name_x  #1039 (line in Coconut source)

                return _coconut_tail_call_of(_row_type)(val(x))  #1039 (line in Coconut source)



        if _coconut_match_check_8 is False:  #1029 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type:', _coconut_match_args, _coconut_match_kwargs)  #1029 (line in Coconut source)




@_coconut_tco  #1042 (line in Coconut source)
def _select_sql(parts: _Parts, columns: _coconut.typing.Sequence[Render], ctx: Context) -> Clause:  #1042 (line in Coconut source)
    """A whole query, whose results are these columns."""  #1043 (line in Coconut source)
    inner = Context(ctx.conn, ctx.used | parts.used)  #1044 (line in Coconut source)

    def clause(name: str, sep: str, renders: _coconut.typing.Sequence[Render]) -> T.List[Clause]:  #1046 (line in Coconut source)
        return [_around(name, _all_of(sep, renders)(inner), ""),] if renders else []  #1047 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clause, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Render": lambda: Render, "T": lambda: T, "Clause": lambda: Clause})  #1046 (line in Coconut source)


    sql, values = _joined("", [  #1049 (line in Coconut source)
        *clause("WITH RECURSIVE " if parts.recursive else "WITH ", ", ", parts.ctes),  #1050 (line in Coconut source)
        *([(" ", []),] if parts.ctes else []),  #1051 (line in Coconut source)
        _around(  #1052 (line in Coconut source)
            "SELECT DISTINCT " if parts.distinct and not parts.distinct_on else "SELECT ",  #1053 (line in Coconut source)
            _all_of("", [  #1054 (line in Coconut source)
                _parenthesized("DISTINCT ON (", parts.distinct_on, ") "),  #1055 (line in Coconut source)
                _all_of(", ", columns or [_raw("NULL"),])  #1056 (line in Coconut source)
            ])(inner),  #1057 (line in Coconut source)
            ""),  #1058 (line in Coconut source)
        *clause(" FROM ", ", ", parts.from_),  #1060 (line in Coconut source)
        *clause(" WHERE ", " AND ", _conditions(parts.where_)),  #1061 (line in Coconut source)
        *clause(" GROUP BY ", ", ", parts.group_by),  #1062 (line in Coconut source)
        *clause(" HAVING ", " AND ", _conditions(parts.having)),  #1063 (line in Coconut source)
        *clause(" ORDER BY ", ", ", parts.order_by)])  #1064 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [(  #1066 (line in Coconut source)
            decorateSQLWithLimitOffset(  #1068 (line in Coconut source)
                ctx.conn.connNoLimit, parts.limit, parts.offset, sql),  #1069 (line in Coconut source)
            values),  #1071 (line in Coconut source)
        *clause(" ", " ", parts.locks)])  #1073 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select_sql)  #1042 (line in Coconut source)


def _parenthesized(before: str, renders: _coconut.typing.Sequence[Render], after: str) -> Render:  #1077 (line in Coconut source)
    """Renders with something around them, or nothing if there aren't any."""  #1078 (line in Coconut source)
    return lambda ctx: _around(before, _all_of(", ", renders)(ctx), after) if renders else ("", [])  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parenthesized)  #1077 (line in Coconut source)


def _conditions(conds: _coconut.typing.Sequence[SqlExpr[bool]]) -> T.List[Render]:  #1082 (line in Coconut source)
    return [conds[0].render,] if len(conds) == 1 else list(map(_in_parens, conds))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditions)  #1082 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1086 (line in Coconut source)

@_coconut_tco  #1086 (line in Coconut source)
def _run_query(  #1086 (line in Coconut source)
    query: SqlQuery[_coconut_typevar_A_4],  #1087 (line in Coconut source)
    used: frozenset[str]=frozenset()) -> (_coconut.typing.Tuple[_coconut_typevar_A_4,  #1088 (line in Coconut source)
    _Parts]):  #1089 (line in Coconut source)
    return _coconut_tail_call_of(runState)(asState(query), _Parts(used=used))  #1089 (line in Coconut source)


# Queries in queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_query)  #1086 (line in Coconut source)


def _leaves(x: T.Any) -> T.List[T.Any]:  #1095 (line in Coconut source)
    return ([leaf for y in x for leaf in _leaves(y)] if type(x) in (tuple, list) else [x,])  #1096 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #1095 (line in Coconut source)


def _labels(result: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #1100 (line in Coconut source)
    """The columns of a query that's a table of another, and what they're called there."""  #1101 (line in Coconut source)
    return [  #1102 (line in Coconut source)
        (f"v{i}_{name}" if name else f"v{i}", render)  #1103 (line in Coconut source)
        for i, leaf in enumerate(_leaves(result), 1)  #1104 (line in Coconut source)
        for name, render in _columns(leaf)]  #1105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #1100 (line in Coconut source)


@_coconut_tco  #1109 (line in Coconut source)
def _refs_to(table_name: str, x: T.Any, start: int=1) -> T.Any:  #1109 (line in Coconut source)
    """The results of a query that's a table, to the one around it."""  #1110 (line in Coconut source)
    while True:  #1109 (line in Coconut source)
        _coconut_case_match_to_1 = x  #1110 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #1112 (line in Coconut source)
        if TYPE_CHECKING:  #1112 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1112 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_sentinel  #1112 (line in Coconut source)
            ref = _coconut_sentinel  #1112 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_1, EntityRef):  #1112 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_case_match_to_1  #1112 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1112 (line in Coconut source)
        if _coconut_case_match_check_1:  #1112 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #1112 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1112 (line in Coconut source)
            return EntityRef(ref._entity, table_name, f"v{start}_", ref._nullable)  #1112 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1113 (line in Coconut source)
            if TYPE_CHECKING:  #1113 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1113 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_sentinel  #1113 (line in Coconut source)
                expr = _coconut_sentinel  #1113 (line in Coconut source)
            if (isinstance)(_coconut_case_match_to_1, SqlExpr):  #1113 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_case_match_to_1  #1113 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1113 (line in Coconut source)
            if _coconut_case_match_check_1:  #1113 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #1113 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1113 (line in Coconut source)
                return SqlExpr(_column(table_name, f"v{start}"), expr.tp)  #1113 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1114 (line in Coconut source)
            if TYPE_CHECKING:  #1114 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1114 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1114 (line in Coconut source)
            if _coconut_case_match_check_1 and not (type(x) in (tuple, list)):  #1114 (line in Coconut source)
                _coconut_case_match_check_1 = False  #1114 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1114 (line in Coconut source)
                if TYPE_CHECKING:  #1114 (line in Coconut source)
                    assert type(x) in (tuple, list)  #1114 (line in Coconut source)
                return tuple(  #1114 (line in Coconut source)
                    (_refs_to(table_name, y, n) for n, y in zip(scan((_coconut.operator.add), [len(_leaves(y)) for y in x], start), x)))  #1115 (line in Coconut source)
        try:  #1117 (line in Coconut source)
            _coconut_tre_check_0 = _refs_to is _coconut_recursive_func_1  #1117 (line in Coconut source)
        except _coconut.NameError:  #1117 (line in Coconut source)
            _coconut_tre_check_0 = False  #1117 (line in Coconut source)
        if _coconut_tre_check_0:  #1117 (line in Coconut source)
            (table_name, x, start,) = (table_name, val(x), start,)  #1117 (line in Coconut source)
            continue  #1117 (line in Coconut source)
        else:  #1117 (line in Coconut source)
            return _coconut_tail_call_of(_refs_to)(table_name, val(x), start)  #1117 (line in Coconut source)
        return None  #1109 (line in Coconut source)


_coconut_recursive_func_1 = _refs_to  #1109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs_to)  #1109 (line in Coconut source)


def _named(columns: T.List[(_coconut.typing.Tuple[str, Render])]) -> T.List[Render]:  #1120 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #1121 (line in Coconut source)
        if TYPE_CHECKING:  #1121 (line in Coconut source)
            label = render = _coconut.typing.cast(_coconut.typing.Any, None)  #1127 (line in Coconut source)
        else:  #1121 (line in Coconut source)
            try: label = _coconut_lambda_locals_0['label'] if 'label' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #1121 (line in Coconut source)
            except _coconut.NameError: pass  #1121 (line in Coconut source)
            try: render = _coconut_lambda_locals_0['render'] if 'render' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #1121 (line in Coconut source)
            except _coconut.NameError: pass  #1121 (line in Coconut source)
        @_coconut_tco  #1121 (line in Coconut source)
        def _coconut_lambda_4(ctx: Context) -> Clause:  #1123 (line in Coconut source)
            return _coconut_tail_call_of(_around)(  #1123 (line in Coconut source)
                        "", render(ctx), f" AS {ctx.conn.connEscape(label)}")  #1124 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #1121 (line in Coconut source)
                lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1123 (line in Coconut source)



        return _coconut_lambda_4  #1129 (line in Coconut source)
    return [(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #1121 (line in Coconut source)
        (lambda: (lambda: label, lambda: render, )))) for label, render in columns]  #1127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #1120 (line in Coconut source)


class SetOperation(_coconut.typing.NamedTuple("SetOperation", [("op", 'str'), ("left", 'T.Any'), ("right", 'T.Any')])):  #1131 (line in Coconut source)
    """
    data SqlSetOperation a
    -- the results of two queries, together
    """  #1135 (line in Coconut source)


    __slots__ = ()  #1131 (line in Coconut source)
    _coconut_is_data = True  #1131 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #1131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1131 (line in Coconut source)
    def __eq__(self, other):  #1131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1131 (line in Coconut source)
    def __hash__(self):  #1131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1131 (line in Coconut source)
    if not TYPE_CHECKING:  #1131 (line in Coconut source)
        op: str  #1131 (line in Coconut source)
        left: T.Any  #1131 (line in Coconut source)
        right: T.Any  #1131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #1131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #1131 (line in Coconut source)

def union_(a: T.Any, b: T.Any) -> SetOperation:  #1138 (line in Coconut source)
    """
    union_ :: Union_ a => a
    -- from_(union_(query1, query2)): the results of either, each of them once
    """  #1142 (line in Coconut source)
    return SetOperation("UNION", a, b)  #1143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #1138 (line in Coconut source)


def unionAll_(a: T.Any, b: T.Any) -> SetOperation:  #1146 (line in Coconut source)
    """
    unionAll_ :: UnionAll_ a => a
    -- the results of both, even those that are the same
    """  #1150 (line in Coconut source)
    return SetOperation("UNION ALL", a, b)  #1151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll_)  #1146 (line in Coconut source)


def except_(a: T.Any, b: T.Any) -> SetOperation:  #1154 (line in Coconut source)
    """
    except_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    -- the results of the first that aren't results of the second
    """  #1158 (line in Coconut source)
    return SetOperation("EXCEPT", a, b)  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #1154 (line in Coconut source)


def intersect_(a: T.Any, b: T.Any) -> SetOperation:  #1162 (line in Coconut source)
    """
    intersect_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    """  #1165 (line in Coconut source)
    return SetOperation("INTERSECT", a, b)  #1166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect_)  #1162 (line in Coconut source)


if TYPE_CHECKING:  #1169 (line in Coconut source)
    @_coconut_tco  #1169 (line in Coconut source)
    def _inner_query(source: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1169 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1169 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1172 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_7):  #1172 (line in Coconut source)
            _coconut_case_source_4 = source  #1172 (line in Coconut source)
            return state(lambda outer: _inner_select(_coconut_case_source_4, outer))  #1172 (line in Coconut source)
        if _coconut.isinstance(source, SetOperation):  #1173 (line in Coconut source)
            op = source.op  #1173 (line in Coconut source)
            a = source.left  #1173 (line in Coconut source)
            b = source.right  #1174 (line in Coconut source)
            @_coconut_tco  #1176 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1176 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1176 (line in Coconut source)
                _coconut_match_check_9 = False  #1176 (line in Coconut source)
                if TYPE_CHECKING:  #1176 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #1176 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #1176 (line in Coconut source)
                    result = _coconut_sentinel  #1176 (line in Coconut source)
                    left = _coconut_sentinel  #1176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1176 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1176 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #1176 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #1176 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_40[0]  #1176 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_40[1]  #1176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                            _coconut_match_check_9 = True  #1176 (line in Coconut source)
                if _coconut_match_check_9:  #1176 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1176 (line in Coconut source)
                    left = _coconut_match_set_name_left  #1176 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #1176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1176 (line in Coconut source)
                if _coconut_match_check_9 is False:  #1176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #1176 (line in Coconut source)
                if TYPE_CHECKING:  #1176 (line in Coconut source)
                    _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1176 (line in Coconut source)
                else:  #1176 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1176 (line in Coconut source)
                    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1176 (line in Coconut source)
                        _coconut_match_check_10 = False  #1176 (line in Coconut source)
                        if TYPE_CHECKING:  #1176 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #1176 (line in Coconut source)
                            right = _coconut_sentinel  #1176 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1176 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1176 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #1176 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_args[0]  #1176 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #1176 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_41[1]  #1176 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                                    _coconut_match_check_10 = True  #1176 (line in Coconut source)
                        if _coconut_match_check_10:  #1176 (line in Coconut source)
                            right = _coconut_match_set_name_right  #1176 (line in Coconut source)
                        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1176 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1176 (line in Coconut source)
                        if _coconut_match_check_10 is False:  #1176 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #1176 (line in Coconut source)
                        return (result, _all_of(f" {op} ", [left, right]))  #1176 (line in Coconut source)

                return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #1176 (line in Coconut source)

            return _operand(a).__bind__(_coconut_lambda_5)  #1173 (line in Coconut source)
        raise TypeError(f"not a query: {source!r}")  #1177 (line in Coconut source)


else:  #1169 (line in Coconut source)
    @_coconut_tco  #1169 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]'})  #1170 (line in Coconut source)
    def _inner_query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1169 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1169 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1169 (line in Coconut source)
        if not _coconut_match_check_11:  #1172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1172 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1172 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, _QUERIES):  #1172 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_42  #1172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1172 (line in Coconut source)
                        _coconut_match_check_11 = True  #1172 (line in Coconut source)
            if _coconut_match_check_11:  #1172 (line in Coconut source)
                source = _coconut_match_set_name_source  #1172 (line in Coconut source)

                return _coconut_tail_call_of(state)(lambda outer: _inner_select(source, outer))  #1172 (line in Coconut source)

        if not _coconut_match_check_11:  #1173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1173 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #1173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SetOperation):  #1173 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is SetOperation and _coconut.len(_coconut_match_temp_43) == 3 else _coconut_match_data_fields(_coconut_match_temp_43, SetOperation, 'SetOperation', 3)  #1173 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #1173 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_44[0]  #1173 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_44[1]  #1173 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_44[2]  #1173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1173 (line in Coconut source)
                            _coconut_match_check_11 = True  #1173 (line in Coconut source)
            if _coconut_match_check_11:  #1173 (line in Coconut source)
                op = _coconut_match_set_name_op  #1173 (line in Coconut source)
                a = _coconut_match_set_name_a  #1173 (line in Coconut source)
                b = _coconut_match_set_name_b  #1173 (line in Coconut source)

                @_coconut_tco  #1176 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1176 (line in Coconut source)
                def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1176 (line in Coconut source)
                    _coconut_match_check_9 = False  #1176 (line in Coconut source)
                    if TYPE_CHECKING:  #1176 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #1176 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #1176 (line in Coconut source)
                        result = _coconut_sentinel  #1176 (line in Coconut source)
                        left = _coconut_sentinel  #1176 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1176 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1176 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1176 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[0]  #1176 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #1176 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_40[0]  #1176 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_40[1]  #1176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                                _coconut_match_check_9 = True  #1176 (line in Coconut source)
                    if _coconut_match_check_9:  #1176 (line in Coconut source)
                        result = _coconut_match_set_name_result  #1176 (line in Coconut source)
                        left = _coconut_match_set_name_left  #1176 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #1176 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1176 (line in Coconut source)
                    if _coconut_match_check_9 is False:  #1176 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(SetOperation(op, a, b)) = _operand(a).__bind__(def ((result, left)) => (', _coconut_match_args, _coconut_match_kwargs)  #1176 (line in Coconut source)
                    if TYPE_CHECKING:  #1176 (line in Coconut source)
                        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1176 (line in Coconut source)
                    else:  #1176 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #1176 (line in Coconut source)
                        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1176 (line in Coconut source)
                            _coconut_match_check_10 = False  #1176 (line in Coconut source)
                            if TYPE_CHECKING:  #1176 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_sentinel  #1176 (line in Coconut source)
                                right = _coconut_sentinel  #1176 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1176 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1176 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #1176 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_args[0]  #1176 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #1176 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_41[1]  #1176 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                                        _coconut_match_check_10 = True  #1176 (line in Coconut source)
                            if _coconut_match_check_10:  #1176 (line in Coconut source)
                                right = _coconut_match_set_name_right  #1176 (line in Coconut source)
                            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1176 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1176 (line in Coconut source)
                            if _coconut_match_check_10 is False:  #1176 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_operand(b).__fmap__(def ((_, right)) => (result, _all_of(f" {op} ", [left, right])))', _coconut_match_args, _coconut_match_kwargs)  #1176 (line in Coconut source)
                            return (result, _all_of(f" {op} ", [left, right]))  #1176 (line in Coconut source)

                    return _coconut_tail_call_of(_operand(b).__fmap__)(((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #1176 (line in Coconut source)

                return _coconut_tail_call_of(_operand(a).__bind__)(_coconut_lambda_5)  #1173 (line in Coconut source)

        if not _coconut_match_check_11:  #1176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1176 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1176 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_45  #1176 (line in Coconut source)
                if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                    _coconut_match_check_11 = True  #1176 (line in Coconut source)
            if _coconut_match_check_11:  #1176 (line in Coconut source)
                source = _coconut_match_set_name_source  #1176 (line in Coconut source)

                raise TypeError(f"not a query: {source!r}")  #1177 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inner_query:', _coconut_match_args, _coconut_match_kwargs)  #1169 (line in Coconut source)




def _inner_select(query: SqlQuery[T.Any], outer: _Parts) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, Render]), _Parts]):  #1180 (line in Coconut source)
    result, parts = _run_query(query, outer.used)  #1181 (line in Coconut source)
    return (  #1182 (line in Coconut source)
        (result, _partial(_select_sql, parts, _named(_labels(result)))),  #1183 (line in Coconut source)
        outer._replace(used=parts.used))  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner_select)  #1180 (line in Coconut source)


@_coconut_tco  #1188 (line in Coconut source)
def _operand(query: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1188 (line in Coconut source)
    """Part of a compound query, which in SQLite can't be compound, or have an order or a limit, unless it's in another."""  #1189 (line in Coconut source)
    if TYPE_CHECKING:  #1190 (line in Coconut source)
        _coconut_lambda_7 = (  #1191 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #1190 (line in Coconut source)
            (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1191 (line in Coconut source)
            [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1190 (line in Coconut source)
    else:  #1190 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1190 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1190 (line in Coconut source)
            _coconut_match_check_12 = False  #1190 (line in Coconut source)
            if TYPE_CHECKING:  #1190 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1190 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #1190 (line in Coconut source)
                result = _coconut_sentinel  #1190 (line in Coconut source)
                render = _coconut_sentinel  #1190 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1191 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1190 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #1190 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #1190 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_46[0]  #1190 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_46[1]  #1190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1190 (line in Coconut source)
                        _coconut_match_check_12 = True  #1190 (line in Coconut source)
            if _coconut_match_check_12:  #1190 (line in Coconut source)
                result = _coconut_match_set_name_result  #1190 (line in Coconut source)
                render = _coconut_match_set_name_render  #1190 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1190 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1190 (line in Coconut source)
            if _coconut_match_check_12 is False:  #1190 (line in Coconut source)
                raise _coconut_FunctionMatchError('_inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1190 (line in Coconut source)
            return ((result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))  #1191 (line in Coconut source)

    return _coconut_tail_call_of(_inner_query(query).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #1190 (line in Coconut source)
        (result, render) if _is_simple(query) else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1191 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #1190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand)  #1188 (line in Coconut source)


def _is_simple(query: T.Any) -> bool:  #1195 (line in Coconut source)
    if (isinstance)(query, SetOperation):  #1196 (line in Coconut source)
        return False  #1197 (line in Coconut source)
    parts = _run_query(query)[1]  #1198 (line in Coconut source)
    return not (parts.order_by or parts.limit or parts.offset or parts.ctes)  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple)  #1195 (line in Coconut source)


def selectQuery(query: T.Any) -> From:  #1202 (line in Coconut source)
    """
    selectQuery :: SqlSelect a r => SqlQuery a -> From a
    -- a query (or several, with union_) as something to select from, which
    --  from_ does by itself
    """  #1207 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #1208 (line in Coconut source)
        if TYPE_CHECKING:  #1208 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1208 (line in Coconut source)
        else:  #1208 (line in Coconut source)
            try: name = _coconut_lambda_locals_1['name'] if 'name' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #1208 (line in Coconut source)
            except _coconut.NameError: pass  #1208 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1208 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1208 (line in Coconut source)
            _coconut_match_check_13 = False  #1208 (line in Coconut source)
            if TYPE_CHECKING:  #1208 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1208 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #1208 (line in Coconut source)
                result = _coconut_sentinel  #1208 (line in Coconut source)
                render = _coconut_sentinel  #1208 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1208 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1208 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #1208 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #1208 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_47[0]  #1208 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_47[1]  #1208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1208 (line in Coconut source)
                        _coconut_match_check_13 = True  #1208 (line in Coconut source)
            if _coconut_match_check_13:  #1208 (line in Coconut source)
                result = _coconut_match_set_name_result  #1208 (line in Coconut source)
                render = _coconut_match_set_name_render  #1208 (line in Coconut source)
            if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #1208 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1208 (line in Coconut source)
            if _coconut_match_check_13 is False:  #1208 (line in Coconut source)
                raise _coconut_FunctionMatchError('From(_new_name("q").__bind__(name => _inner_query(query).__fmap__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1208 (line in Coconut source)
            def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #1208 (line in Coconut source)
                if TYPE_CHECKING:  #1208 (line in Coconut source)
                    name = _coconut.typing.cast(_coconut.typing.Any, None)  #1208 (line in Coconut source)
                else:  #1208 (line in Coconut source)
                    try: name = _coconut_lambda_locals_2['name'] if 'name' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #1208 (line in Coconut source)
                    except _coconut.NameError: pass  #1208 (line in Coconut source)
                @_coconut_tco  #1208 (line in Coconut source)
                def _coconut_lambda_9(ctx: Context):  #1209 (line in Coconut source)
                    return _coconut_tail_call_of(_around)("(", render(ctx), f") AS {ctx.conn.connEscape(name)}")  #1209 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None,  #1208 (line in Coconut source)
                    lambda: {"Context": lambda: Context})  #1209 (line in Coconut source)



                return _coconut_lambda_9  #1211 (line in Coconut source)
            return (((_refs_to(name, result),), (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1211 (line in Coconut source)

        return _coconut_lambda_8  #1211 (line in Coconut source)
    return From(_new_name("q").__bind__(lambda name: _inner_query(query).__fmap__(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #1208 (line in Coconut source)
        (lambda: (lambda: name, ))))))  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectQuery)  #1202 (line in Coconut source)


def _cte(name: str, result: T.Any) -> From:  #1213 (line in Coconut source)
    """A table that's defined with WITH, each use of which has a name of its own."""  #1214 (line in Coconut source)
    return From(_new_name(name).__fmap__(lambda alias: (  #1215 (line in Coconut source)
        (_refs_to(alias, result),),  #1216 (line in Coconut source)
        (lambda ctx: (f"{ctx.conn.connEscape(name)} AS {ctx.conn.connEscape(alias)}", [])))))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cte)  #1213 (line in Coconut source)


@_coconut_tco  #1221 (line in Coconut source)
def _define(name: str, render: Render, hint: str="") -> SqlQuery[Unit]:  #1221 (line in Coconut source)
    @_coconut_tco  #1222 (line in Coconut source)
    def _coconut_lambda_10(ctx: Context):  #1225 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1225 (line in Coconut source)
                        f"{ctx.conn.connEscape(name)} AS {hint}(", render(ctx), ")")  #1226 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None,  #1222 (line in Coconut source)
                lambda: {"Context": lambda: Context})  #1225 (line in Coconut source)



    return _coconut_tail_call_of(_add)(  #1222 (line in Coconut source)
        ctes=(  #1223 (line in Coconut source)
            (_coconut_lambda_10),))  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define)  #1221 (line in Coconut source)


@_coconut_tco  #1233 (line in Coconut source)
def with_(query: T.Any) -> SqlQuery[From]:  #1233 (line in Coconut source)
    """
    with :: SqlQuery a -> SqlQuery (From a)
    -- a query whose results can be used several times:
    --  adults = await with_(adults_query)
    --  p, q = await from_(adults `crossJoin` adults)
    """  #1239 (line in Coconut source)
    return _coconut_tail_call_of(_with)(query)  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #1233 (line in Coconut source)


@_coconut_tco  #1243 (line in Coconut source)
def _with(query: T.Any, hint: str="") -> SqlQuery[From]:  #1243 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #1244 (line in Coconut source)
        if TYPE_CHECKING:  #1244 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1244 (line in Coconut source)
        else:  #1244 (line in Coconut source)
            try: name = _coconut_lambda_locals_3['name'] if 'name' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #1244 (line in Coconut source)
            except _coconut.NameError: pass  #1244 (line in Coconut source)
        if TYPE_CHECKING:  #1244 (line in Coconut source)
            _coconut_lambda_11 = (  #1245 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #1244 (line in Coconut source)
                _define(name, render, hint).__fmap__(lambda _: _cte(name, result)))) for  #1245 (line in Coconut source)
                [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1244 (line in Coconut source)
        else:  #1244 (line in Coconut source)
            @_coconut_tco  #1244 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1244 (line in Coconut source)
            def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1244 (line in Coconut source)
                _coconut_match_check_14 = False  #1244 (line in Coconut source)
                if TYPE_CHECKING:  #1244 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #1244 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_sentinel  #1244 (line in Coconut source)
                    result = _coconut_sentinel  #1244 (line in Coconut source)
                    render = _coconut_sentinel  #1244 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1245 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1244 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1244 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #1244 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #1244 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_48[0]  #1244 (line in Coconut source)
                        _coconut_match_set_name_render = _coconut_match_temp_48[1]  #1244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1244 (line in Coconut source)
                            _coconut_match_check_14 = True  #1244 (line in Coconut source)
                if _coconut_match_check_14:  #1244 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1244 (line in Coconut source)
                    render = _coconut_match_set_name_render  #1244 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #1244 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1244 (line in Coconut source)
                if _coconut_match_check_14 is False:  #1244 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_new_name("cte").__bind__(name => _inner_query(query).__bind__(def ((result, render)) => (', _coconut_match_args, _coconut_match_kwargs)  #1244 (line in Coconut source)
                return _coconut_tail_call_of(_define(name, render, hint).__fmap__)(lambda _: _cte(name, result))  #1245 (line in Coconut source)

        return _coconut_lambda_11  #1244 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: _inner_query(query).__bind__(((lambda _coconut_lambda_arg_0: ([((  #1244 (line in Coconut source)
        _define(name, render, hint).__fmap__(lambda _: _cte(name, result)))) for  #1245 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1243 (line in Coconut source)


@_coconut_tco  #1249 (line in Coconut source)
def withRecursive(  #1249 (line in Coconut source)
    base: SqlQuery[T.Any],  #1250 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], SetOperation],  #1251 (line in Coconut source)
    step: _coconut.typing.Callable[[From], SqlQuery[T.Any]]  #1252 (line in Coconut source)
    ) -> SqlQuery[From]:  #1253 (line in Coconut source)
    """
    withRecursive :: UnionKind kind => SqlQuery a -> kind -> (From a -> SqlQuery a) -> SqlQuery (From a)
    -- a query that also uses its own results:
    --  numbers = await withRecursive(one, unionAll_, numbers => ...)
    """  #1258 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: (  #1259 (line in Coconut source)
        _inner_query(combine(base, step(_cte(name, _run_query(base)[0])))).__bind__(  #1260 (line in Coconut source)
            _coconut_partial(_define_recursive, name))))  #1261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecursive)  #1249 (line in Coconut source)


@_coconut_tco  #1266 (line in Coconut source)
def _define_recursive(name: str, query: (_coconut.typing.Tuple[T.Any, Render])) -> SqlQuery[From]:  #1266 (line in Coconut source)
    result, render = query  #1267 (line in Coconut source)
    mark: SqlQuery[Unit] = modify(((lambda _coconut_obj: _coconut_obj._replace(recursive=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", recursive=True)))  #1268 (line in Coconut source)
    return _coconut_tail_call_of(((seqM)(_define(name, render), mark)).__fmap__)(lambda _: _cte(name, result))  #1269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define_recursive)  #1266 (line in Coconut source)


def _subquery(  #1272 (line in Coconut source)
    query: SqlQuery[T.Any],  #1273 (line in Coconut source)
    tp: T.Any,  #1274 (line in Coconut source)
    change: _coconut.typing.Callable[[_Parts], _Parts]=ident  #1275 (line in Coconut source)
    ) -> SqlExpr[T.Any]:  #1276 (line in Coconut source)
    """A query as a value."""  #1277 (line in Coconut source)

    @_coconut_tco  #1279 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1279 (line in Coconut source)
        result, parts = _run_query(query, ctx.used)  #1280 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1281 (line in Coconut source)
            "(",  #1282 (line in Coconut source)
            _select_sql(change(parts), [column for _, column in _columns(result)], ctx),  #1283 (line in Coconut source)
            ")")  #1284 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1279 (line in Coconut source)


    return SqlExpr(render, tp)  #1287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subquery)  #1272 (line in Coconut source)


def _result_type(query: SqlQuery[T.Any]) -> T.Any:  #1290 (line in Coconut source)
    result = _run_query(query)[0]  #1291 (line in Coconut source)
    return result.tp if (isinstance)(result, SqlExpr) else T.Any  #1292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_type)  #1290 (line in Coconut source)


@_coconut_tco  #1295 (line in Coconut source)
def subSelect(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[Maybe[T.Any]]:  #1295 (line in Coconut source)
    """
    subSelect :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value (Maybe a))
    -- the first result of a query, as a value
    """  #1299 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _maybe_type(_result_type(query)), ((lambda _coconut_obj: _coconut_obj._replace(limit=1)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", limit=1)))  #1300 (line in Coconut source)


#: subSelectMaybe :: PersistField a => SqlQuery (SqlExpr (Value (Maybe a))) -> SqlExpr (Value (Maybe a))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelect)  #1295 (line in Coconut source)


subSelectMaybe = subSelect  #1304 (line in Coconut source)


@_coconut_tco  #1307 (line in Coconut source)
def subSelectCount(query: SqlQuery[T.Any]) -> SqlExpr[int]:  #1307 (line in Coconut source)
    """
    subSelectCount :: (Num a, PersistField a) => SqlQuery ignored -> SqlExpr (Value a)
    -- how many results a query has
    """  #1311 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query.__fmap__(const(countRows)), int)  #1312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectCount)  #1307 (line in Coconut source)


@_coconut_tco  #1315 (line in Coconut source)
def subSelectUnsafe(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[T.Any]:  #1315 (line in Coconut source)
    """
    subSelectUnsafe :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value a)
    -- subSelect of a query that has exactly one result
    """  #1319 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _result_type(query))  #1320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectUnsafe)  #1315 (line in Coconut source)


def exists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1323 (line in Coconut source)
    """
    exists :: SqlQuery () -> SqlExpr (Value Bool)
    -- whether a query has any results
    """  #1327 (line in Coconut source)
    found = _subquery(query.__fmap__(const(unsafeSqlValue("1"))), bool)  #1328 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("EXISTS ", found.render(ctx), ""), bool)  #1329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #1323 (line in Coconut source)


@_coconut_tco  #1332 (line in Coconut source)
def notExists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1332 (line in Coconut source)
    """
    notExists :: SqlQuery () -> SqlExpr (Value Bool)
    """  #1335 (line in Coconut source)
    return _coconut_tail_call_of(not_)(exists(query))  #1336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notExists)  #1332 (line in Coconut source)


class ValueList(_coconut.typing.NamedTuple("ValueList", [("render", 'Render'), ("is_empty", 'bool')])):  #1339 (line in Coconut source)
    """
    newtype ValueList a
    -- what can be on the right of in_: a list, or a query
    """  #1343 (line in Coconut source)


    __slots__ = ()  #1339 (line in Coconut source)
    _coconut_is_data = True  #1339 (line in Coconut source)
    __match_args__ = ('render', 'is_empty')  #1339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1339 (line in Coconut source)
    def __eq__(self, other):  #1339 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1339 (line in Coconut source)
    def __hash__(self):  #1339 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1339 (line in Coconut source)
    if not TYPE_CHECKING:  #1339 (line in Coconut source)
        render: Render  #1339 (line in Coconut source)
        is_empty: bool  #1339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, is_empty,) = _coconut.data_field_getters(2)  #1339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1339 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'is_empty'))  #1339 (line in Coconut source)

def valList(xs: _coconut.typing.Sequence[T.Any]) -> ValueList:  #1346 (line in Coconut source)
    """
    valList :: PersistField typ => [typ] -> SqlExpr (ValueList typ)
    -- (in_ also takes a list itself)
    """  #1350 (line in Coconut source)
    values = list(map(toPersistValue, xs))  #1351 (line in Coconut source)
    return ValueList(lambda _: (f"({', '.join(('?' for _ in values))})", values), not values)  #1352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valList)  #1346 (line in Coconut source)


def justList(xs: ValueList) -> ValueList:  #1355 (line in Coconut source)
    """
    justList :: SqlExpr (ValueList typ) -> SqlExpr (ValueList (Maybe typ))
    """  #1358 (line in Coconut source)
    return xs  #1359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justList)  #1355 (line in Coconut source)


def subList_select(query: SqlQuery[SqlExpr[T.Any]]) -> ValueList:  #1362 (line in Coconut source)
    """
    subList_select :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (ValueList a)
    -- the results of a query (in_ also takes a query itself)
    """  #1366 (line in Coconut source)
    return ValueList(_subquery(query, T.Any).render, False)  #1367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subList_select)  #1362 (line in Coconut source)


if TYPE_CHECKING:  #1370 (line in Coconut source)
    @_coconut_tco  #1370 (line in Coconut source)
    def _value_list(xs: T.Any) -> ValueList:  #1370 (line in Coconut source)

        if _coconut.isinstance(xs, ValueList):  #1372 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1372 (line in Coconut source)
            return _coconut_case_xs_0  #1372 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1373 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_8):  #1373 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1373 (line in Coconut source)
            return subList_select(_coconut_case_xs_1)  #1373 (line in Coconut source)
        return valList(list(xs))  #1374 (line in Coconut source)


else:  #1370 (line in Coconut source)
    @_coconut_tco  #1370 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'ValueList'})  #1371 (line in Coconut source)
    def _value_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1370 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1370 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1370 (line in Coconut source)
        if not _coconut_match_check_15:  #1372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1372 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1372 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1372 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, ValueList):  #1372 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #1372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1372 (line in Coconut source)
                        _coconut_match_check_15 = True  #1372 (line in Coconut source)
            if _coconut_match_check_15:  #1372 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1372 (line in Coconut source)

                return xs  #1372 (line in Coconut source)

        if not _coconut_match_check_15:  #1373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1373 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1373 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1373 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_50, _QUERIES):  #1373 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_50  #1373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1373 (line in Coconut source)
                        _coconut_match_check_15 = True  #1373 (line in Coconut source)
            if _coconut_match_check_15:  #1373 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1373 (line in Coconut source)

                return _coconut_tail_call_of(subList_select)(xs)  #1373 (line in Coconut source)

        if not _coconut_match_check_15:  #1374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1374 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1374 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1374 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_51  #1374 (line in Coconut source)
                if not _coconut_match_kwargs:  #1374 (line in Coconut source)
                    _coconut_match_check_15 = True  #1374 (line in Coconut source)
            if _coconut_match_check_15:  #1374 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1374 (line in Coconut source)

                return _coconut_tail_call_of(valList)(list(xs))  #1374 (line in Coconut source)



        if _coconut_match_check_15 is False:  #1370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_list:', _coconut_match_args, _coconut_match_kwargs)  #1370 (line in Coconut source)




@_coconut_tco  #1377 (line in Coconut source)
def _membership(op: str, x: T.Any, xs: T.Any, if_empty: str) -> SqlExpr[bool]:  #1377 (line in Coconut source)
    found = _value_list(xs)  #1378 (line in Coconut source)
    if found.is_empty:  #1379 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlValue)(if_empty, bool)  #1379 (line in Coconut source)
    return (SqlExpr(_all_of("", [_in_parens(_expr(x)), _raw(op), found.render]), bool, False))  #1380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_membership)  #1377 (line in Coconut source)


@_coconut_tco  #1384 (line in Coconut source)
def in_(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1384 (line in Coconut source)
    """
    in_ :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x <-. xs is the same
    """  #1388 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" IN ", x, xs, "(0=1)")  #1389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_)  #1384 (line in Coconut source)


@_coconut_tco  #1392 (line in Coconut source)
def notIn(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1392 (line in Coconut source)
    """
    notIn :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x /<-. xs is the same
    """  #1396 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" NOT IN ", x, xs, "(1=1)")  #1397 (line in Coconut source)


# Running queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notIn)  #1392 (line in Coconut source)


def _select(query: SqlQuery[T.Any]) -> (_coconut.typing.Tuple[RowType, _coconut.typing.Callable[[SqlBackend], Clause]]):  #1403 (line in Coconut source)
    """How to read a query's results, and its SQL."""  #1404 (line in Coconut source)
    result, parts = _run_query(query)  #1405 (line in Coconut source)
    columns = [column for _, column in _columns(result)]  #1406 (line in Coconut source)
# (nothing, a unit, has no columns, but there's still a row for each)
    rows = _row_type(result) if columns else RowType(1, (), const(Right(())))  #1408 (line in Coconut source)
    return (rows, lambda conn: _select_sql(parts, columns, Context(conn, frozenset())))  #1409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #1403 (line in Coconut source)


@_coconut_tco  #1412 (line in Coconut source)
def select(query: SqlQuery[T.Any]) -> SqlPersistT[T.List[T.Any]]:  #1412 (line in Coconut source)
    """
    select :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m [r]
    -- the results of a query, where a table is an Entity, and an expression
    --  is its value (without Haskell's Value around it)
    """  #1417 (line in Coconut source)
    rows, sql = _select(query)  #1418 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(rows.parser, sql)  #1419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #1412 (line in Coconut source)


@_coconut_tco  #1422 (line in Coconut source)
def selectOne(query: SqlQuery[T.Any]) -> SqlPersistT[Maybe[T.Any]]:  #1422 (line in Coconut source)
    """
    selectOne :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m (Maybe r)
    -- the first result
    """  #1426 (line in Coconut source)
    return _coconut_tail_call_of(select(query.__bind__(lambda result: limit(1).__fmap__(const(result)))).__fmap__)(  #1427 (line in Coconut source)
        lambda rows: Just(rows[0]) if rows else nothing)  #1428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectOne)  #1422 (line in Coconut source)


@_coconut_tco  #1432 (line in Coconut source)
def selectSource(query: SqlQuery[T.Any]) -> ConduitT[T.Any, T.Any, Unit]:  #1432 (line in Coconut source)
    """
    selectSource :: (SqlSelect a r, MonadResource m) => SqlQuery a -> ConduitT () r (ReaderT SqlBackend m) ()
    -- each result, as it's needed
    """  #1436 (line in Coconut source)
    rows, sql = _select(query)  #1437 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(rows.parser, sql)  #1438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #1432 (line in Coconut source)


@_coconut_tco  #1441 (line in Coconut source)
def renderQuerySelect(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1441 (line in Coconut source)
    """
    renderQuerySelect :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    -- the SQL of a query, and its parameters
    """  #1445 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_select(query)[1](conn)))  #1446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQuerySelect)  #1441 (line in Coconut source)


@_coconut_tco  #1449 (line in Coconut source)
def _affected(sql: _coconut.typing.Callable[[SqlBackend], Clause]) -> SqlPersistT[int]:  #1449 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #1449 (line in Coconut source)
        lambda conn: _execute(conn, *sql(conn)))  #1450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_affected)  #1449 (line in Coconut source)


@_coconut_tco  #1454 (line in Coconut source)
def _changed_table(render: Render, parts: _Parts, conn: SqlBackend) -> Clause:  #1454 (line in Coconut source)
    """The table and conditions of a DELETE or UPDATE."""  #1455 (line in Coconut source)
    ctx = Context(conn, parts.used)  #1456 (line in Coconut source)
    conds = (  #1457 (line in Coconut source)
        [_around(" WHERE ", _all_of(" AND ", _conditions(parts.where_))(ctx), ""),]  #1458 (line in Coconut source)
        if parts.where_  #1459 (line in Coconut source)
        else [])  #1460 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [render(ctx), *conds])  #1462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_table)  #1454 (line in Coconut source)


@_coconut_tco  #1465 (line in Coconut source)
def delete(query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1465 (line in Coconut source)
    """
    delete :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m ()
    -- the rows of the one table that the query is from, which where_ is true of
    """  #1469 (line in Coconut source)
    return _coconut_tail_call_of(deleteCount(query).__fmap__)(const(()))  #1470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #1465 (line in Coconut source)


@_coconut_tco  #1473 (line in Coconut source)
def deleteCount(query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1473 (line in Coconut source)
    """
    deleteCount :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m Int64
    """  #1476 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_delete_sql, query))  #1477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCount)  #1473 (line in Coconut source)


@_coconut_tco  #1480 (line in Coconut source)
def _delete_sql(query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1480 (line in Coconut source)
    parts = _run_query(query)[1]  #1481 (line in Coconut source)
    if len(parts.from_) != 1:  #1482 (line in Coconut source)
        raise ValueError(f"delete needs a query from one table, not {len(parts.from_)}")  #1483 (line in Coconut source)
    return _coconut_tail_call_of(_around)("DELETE FROM ", _changed_table(parts.from_[0], parts, conn), "")  #1484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_sql)  #1480 (line in Coconut source)


@_coconut_tco  #1487 (line in Coconut source)
def renderQueryDelete(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1487 (line in Coconut source)
    """
    renderQueryDelete :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1490 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_delete_sql(query, conn)))  #1491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryDelete)  #1487 (line in Coconut source)


@_coconut_tco  #1494 (line in Coconut source)
def set_(ref: EntityRef[T.Any], updates: _coconut.typing.Sequence[Update[T.Any]]) -> SqlQuery[Unit]:  #1494 (line in Coconut source)
    """
    set :: PersistEntity val => SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update] -> SqlQuery ()
    -- the changes of update: set_(p, [P.name =. "Ann", P.age +=. 1]), whose
    --  values can be expressions too
    """  #1499 (line in Coconut source)
    return _coconut_tail_call_of(_add)(sets=tuple(updates))  #1500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #1494 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #1503 (line in Coconut source)

@_coconut_tco  #1503 (line in Coconut source)
def update(  #1503 (line in Coconut source)
    entity: type[_coconut_typevar_R_3],  #1504 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_3]], SqlQuery[T.Any]]  #1505 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #1506 (line in Coconut source)
    """
    update :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m ()
    -- update(Person, p => set_(p, [P.age =. 18]) `seqM` where_(p.age <. 18))
    """  #1510 (line in Coconut source)
    return _coconut_tail_call_of(updateCount(entity, changes).__fmap__)(const(()))  #1511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1503 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #1514 (line in Coconut source)

@_coconut_tco  #1514 (line in Coconut source)
def updateCount(  #1514 (line in Coconut source)
    entity: type[_coconut_typevar_R_4],  #1515 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_4]], SqlQuery[T.Any]]  #1516 (line in Coconut source)
    ) -> SqlPersistT[int]:  #1517 (line in Coconut source)
    """
    updateCount :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m Int64
    """  #1520 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_update_sql, entity, changes))  #1521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCount)  #1514 (line in Coconut source)


@_coconut_tco  #1524 (line in Coconut source)
def _update_sql(  #1524 (line in Coconut source)
    entity: T.Any,  #1525 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[T.Any]], SqlQuery[T.Any]],  #1526 (line in Coconut source)
    conn: SqlBackend  #1527 (line in Coconut source)
    ) -> Clause:  #1528 (line in Coconut source)
    name = entityDef(entity).entityDB  #1529 (line in Coconut source)
    parts = _run_query(changes(EntityRef(entity, name)), frozenset([name,]))[1]  #1530 (line in Coconut source)
    if not parts.sets:  #1531 (line in Coconut source)
        raise ValueError("update needs a set_, which says what changes")  #1532 (line in Coconut source)
    sets = _all_of(", ", [_set_sql(change) for change in parts.sets])  #1533 (line in Coconut source)
    @_coconut_tco  #1534 (line in Coconut source)
    def _coconut_lambda_12(ctx: Context):  #1535 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1535 (line in Coconut source)
                f"UPDATE {conn.connEscape(name)} SET ", sets(ctx), "")  #1536 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None,  #1534 (line in Coconut source)
        lambda: {"Context": lambda: Context})  #1535 (line in Coconut source)



    table_and_sets = (_coconut_lambda_12)  #1534 (line in Coconut source)
    return _coconut_tail_call_of(_changed_table)(table_and_sets, parts, conn)  #1539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_sql)  #1524 (line in Coconut source)


def _set_sql(change: Update[T.Any], table_name: str="") -> Render:  #1542 (line in Coconut source)
    """A change of a column, whose old value may need the table's name before it."""  #1543 (line in Coconut source)
    name = persistFieldDef(change.updateField).fieldDB  #1544 (line in Coconut source)

    @_coconut_tco  #1546 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1546 (line in Coconut source)
        column = ctx.conn.connEscape(name)  #1547 (line in Coconut source)
        old = f"{ctx.conn.connEscape(table_name)}.{column}" if table_name else column  #1548 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1549 (line in Coconut source)
            f"{column} = {_operator_before(change.updateUpdate, old)}",  #1550 (line in Coconut source)
            _in_parens(_expr(change.updateValue))(ctx),  #1551 (line in Coconut source)
            "")  #1552 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1546 (line in Coconut source)


    return render  #1555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_sql)  #1542 (line in Coconut source)


if TYPE_CHECKING:  #1558 (line in Coconut source)
    def _operator_before(op: PersistUpdate, column: str) -> str:  #1558 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1558 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(op, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(op, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(op, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(op, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #1558 (line in Coconut source)
                pass  #1558 (line in Coconut source)
            else:  #1558 (line in Coconut source)
                _coconut.match_must_be_total(op)  #1558 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1560 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Add, 'Add', 0)  # type: _coconut_matched_fields  #1561 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1562 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1563 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1564 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Assign, _coconut.typing.cast(Assign, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1560 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #1560 (line in Coconut source)
            return ""  #1560 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Add, _coconut.typing.cast(Add, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1561 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_10):  #1561 (line in Coconut source)
            return column + " + "  #1561 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Subtract, _coconut.typing.cast(Subtract, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1562 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_11):  #1562 (line in Coconut source)
            return column + " - "  #1562 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Multiply, _coconut.typing.cast(Multiply, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1563 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_12):  #1563 (line in Coconut source)
            return column + " * "  #1563 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Divide, _coconut.typing.cast(Divide, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1564 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_13):  #1564 (line in Coconut source)
            return column + " / "  #1564 (line in Coconut source)


        raise _coconut.NotImplementedError  #1558 (line in Coconut source)
else:  #1558 (line in Coconut source)
    @_coconut_match_params('1 op, column', {"op": 'PersistUpdate', "column": 'str', "return": 'str'})  #1558 (line in Coconut source)
    def _operator_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1558 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1558 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1558 (line in Coconut source)
        if not _coconut_match_check_16:  #1560 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1560 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #1560 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Assign):  #1560 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1560 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #1560 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1560 (line in Coconut source)
                            _coconut_match_check_16 = True  #1560 (line in Coconut source)
            if _coconut_match_check_16:  #1560 (line in Coconut source)

                return ""  #1560 (line in Coconut source)

        if not _coconut_match_check_16:  #1561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1561 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1561 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #1561 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1561 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Add):  #1561 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, Add, 'Add', 0)  # type: _coconut_matched_fields  #1561 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_55  #1561 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #1561 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1561 (line in Coconut source)
                            _coconut_match_check_16 = True  #1561 (line in Coconut source)
            if _coconut_match_check_16:  #1561 (line in Coconut source)
                column = _coconut_match_set_name_column  #1561 (line in Coconut source)

                return column + " + "  #1561 (line in Coconut source)

        if not _coconut_match_check_16:  #1562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1562 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1562 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #1562 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Subtract):  #1562 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1562 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_58  #1562 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #1562 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1562 (line in Coconut source)
                            _coconut_match_check_16 = True  #1562 (line in Coconut source)
            if _coconut_match_check_16:  #1562 (line in Coconut source)
                column = _coconut_match_set_name_column  #1562 (line in Coconut source)

                return column + " - "  #1562 (line in Coconut source)

        if not _coconut_match_check_16:  #1563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1563 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1563 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #1563 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1563 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Multiply):  #1563 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1563 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_61  #1563 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #1563 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1563 (line in Coconut source)
                            _coconut_match_check_16 = True  #1563 (line in Coconut source)
            if _coconut_match_check_16:  #1563 (line in Coconut source)
                column = _coconut_match_set_name_column  #1563 (line in Coconut source)

                return column + " * "  #1563 (line in Coconut source)

        if not _coconut_match_check_16:  #1564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1564 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1564 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #1564 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Divide):  #1564 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1564 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_64  #1564 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #1564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1564 (line in Coconut source)
                            _coconut_match_check_16 = True  #1564 (line in Coconut source)
            if _coconut_match_check_16:  #1564 (line in Coconut source)
                column = _coconut_match_set_name_column  #1564 (line in Coconut source)

                return column + " / "  #1564 (line in Coconut source)



        if _coconut_match_check_16 is False:  #1558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operator_before:', _coconut_match_args, _coconut_match_kwargs)  #1558 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #1567 (line in Coconut source)

@_coconut_tco  #1567 (line in Coconut source)
def renderQueryUpdate(  #1567 (line in Coconut source)
    entity: type[_coconut_typevar_R_5],  #1568 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_5]], SqlQuery[T.Any]]  #1569 (line in Coconut source)
    ) -> SqlPersistT[Clause]:  #1570 (line in Coconut source)
    """
    renderQueryUpdate :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1573 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_update_sql(entity, changes, conn)))  #1574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryUpdate)  #1567 (line in Coconut source)


@_coconut_tco  #1577 (line in Coconut source)
def insertSelect(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1577 (line in Coconut source)
    """
    insertSelect :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m ()
    -- a row for each result of a query, which has a value for each field:
    --  a query with "return pure((p.name, 0))", where Haskell has
    --  return (Score <# (p ^. PersonName) <&> val 0)
    """  #1583 (line in Coconut source)
    return _coconut_tail_call_of(insertSelectCount(entity, query).__fmap__)(const(()))  #1584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelect)  #1577 (line in Coconut source)


@_coconut_tco  #1587 (line in Coconut source)
def insertSelectCount(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1587 (line in Coconut source)
    """
    insertSelectCount :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m Int64
    """  #1590 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_insert_sql, entity, query))  #1591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectCount)  #1587 (line in Coconut source)


@_coconut_tco  #1594 (line in Coconut source)
def _insert_sql(entity: T.Any, query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1594 (line in Coconut source)
    definition = entityDef(entity)  #1595 (line in Coconut source)
    rows, sql = _select(query)  #1596 (line in Coconut source)
    if rows.columns != len(definition.entityFields):  #1597 (line in Coconut source)
        raise ValueError(  #1598 (line in Coconut source)
            f"{entity.__name__} has {len(definition.entityFields)} fields, but the query has {rows.columns} columns")  #1599 (line in Coconut source)
    names = ", ".join(  #1601 (line in Coconut source)
        (conn.connEscape(field.fieldDB) for field in definition.entityFields))  #1602 (line in Coconut source)
    return _coconut_tail_call_of(_around)(  #1604 (line in Coconut source)
        f"INSERT INTO {conn.connEscape(definition.entityDB)}({names}) ", sql(conn), "")  #1605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #1594 (line in Coconut source)


@_coconut_tco  #1609 (line in Coconut source)
def renderQueryInsertInto(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1609 (line in Coconut source)
    """
    renderQueryInsertInto :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1612 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_insert_sql(entity, query, conn)))  #1613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryInsertInto)  #1609 (line in Coconut source)


@_coconut_tco  #1616 (line in Coconut source)
def deleteKey(key: Key[T.Any]) -> SqlPersistT[Unit]:  #1616 (line in Coconut source)
    """
    deleteKey :: Key record -> ReaderT backend m ()
    -- persistent's delete
    """  #1620 (line in Coconut source)
    return _coconut_tail_call_of(_persistent_delete)(key)  #1621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteKey)  #1616 (line in Coconut source)


__all__ = [  #1624 (line in Coconut source)
    "Context",  #1625 (line in Coconut source)
    "SqlExpr",  #1626 (line in Coconut source)
    "EntityRef",  #1627 (line in Coconut source)
    "val",  #1628 (line in Coconut source)
    "valkey",  #1629 (line in Coconut source)
    "unsafeSqlValue",  #1630 (line in Coconut source)
    "unsafeSqlFunction",  #1631 (line in Coconut source)
    "unsafeSqlBinOp",  #1632 (line in Coconut source)
    "unsafeSqlCastAs",  #1633 (line in Coconut source)
    "not_",  #1634 (line in Coconut source)
    "between",  #1635 (line in Coconut source)
    "isNothing",  #1636 (line in Coconut source)
    "isNothing_",  #1637 (line in Coconut source)
    "just",  #1638 (line in Coconut source)
    "joinV",  #1639 (line in Coconut source)
    "withNonNull",  #1640 (line in Coconut source)
    "coalesce",  #1641 (line in Coconut source)
    "coalesceDefault",  #1642 (line in Coconut source)
    "countRows",  #1643 (line in Coconut source)
    "count",  #1644 (line in Coconut source)
    "countDistinct",  #1645 (line in Coconut source)
    "sum_",  #1646 (line in Coconut source)
    "min_",  #1647 (line in Coconut source)
    "max_",  #1648 (line in Coconut source)
    "avg_",  #1649 (line in Coconut source)
    "round_",  #1650 (line in Coconut source)
    "ceiling_",  #1651 (line in Coconut source)
    "floor_",  #1652 (line in Coconut source)
    "castNum",  #1653 (line in Coconut source)
    "castString",  #1654 (line in Coconut source)
    "lower_",  #1655 (line in Coconut source)
    "upper_",  #1656 (line in Coconut source)
    "trim_",  #1657 (line in Coconut source)
    "ltrim_",  #1658 (line in Coconut source)
    "rtrim_",  #1659 (line in Coconut source)
    "length_",  #1660 (line in Coconut source)
    "like",  #1661 (line in Coconut source)
    "ilike",  #1662 (line in Coconut source)
    "wild",  #1663 (line in Coconut source)
    "concat_",  #1664 (line in Coconut source)
    "when_",  #1665 (line in Coconut source)
    "else_",  #1666 (line in Coconut source)
    "case_",  #1667 (line in Coconut source)
    "where_",  #1668 (line in Coconut source)
    "groupBy",  #1669 (line in Coconut source)
    "groupBy_",  #1670 (line in Coconut source)
    "having",  #1671 (line in Coconut source)
    "OrderBy",  #1672 (line in Coconut source)
    "asc",  #1673 (line in Coconut source)
    "desc",  #1674 (line in Coconut source)
    "orderBy",  #1675 (line in Coconut source)
    "limit",  #1676 (line in Coconut source)
    "offset",  #1677 (line in Coconut source)
    "distinct",  #1678 (line in Coconut source)
    "OnLockedBehavior",  #1679 (line in Coconut source)
    "NoWait",  #1680 (line in Coconut source)
    "SkipLocked",  #1681 (line in Coconut source)
    "Wait",  #1682 (line in Coconut source)
    "LockingKind",  #1683 (line in Coconut source)
    "forUpdate",  #1684 (line in Coconut source)
    "forUpdateSkipLocked",  #1685 (line in Coconut source)
    "locking",  #1686 (line in Coconut source)
    "From",  #1687 (line in Coconut source)
    "Join",  #1688 (line in Coconut source)
    "OnClauseWithoutMatchingJoinException",  #1689 (line in Coconut source)
    "table",  #1690 (line in Coconut source)
    "from_",  #1691 (line in Coconut source)
    "innerJoin",  #1692 (line in Coconut source)
    "leftJoin",  #1693 (line in Coconut source)
    "rightJoin",  #1694 (line in Coconut source)
    "fullOuterJoin",  #1695 (line in Coconut source)
    "crossJoin",  #1696 (line in Coconut source)
    "innerJoinLateral",  #1697 (line in Coconut source)
    "leftJoinLateral",  #1698 (line in Coconut source)
    "crossJoinLateral",  #1699 (line in Coconut source)
    "on",  #1700 (line in Coconut source)
    "SetOperation",  #1701 (line in Coconut source)
    "union_",  #1702 (line in Coconut source)
    "unionAll_",  #1703 (line in Coconut source)
    "except_",  #1704 (line in Coconut source)
    "intersect_",  #1705 (line in Coconut source)
    "selectQuery",  #1706 (line in Coconut source)
    "with_",  #1707 (line in Coconut source)
    "withRecursive",  #1708 (line in Coconut source)
    "subSelect",  #1709 (line in Coconut source)
    "subSelectMaybe",  #1710 (line in Coconut source)
    "subSelectCount",  #1711 (line in Coconut source)
    "subSelectUnsafe",  #1712 (line in Coconut source)
    "exists",  #1713 (line in Coconut source)
    "notExists",  #1714 (line in Coconut source)
    "ValueList",  #1715 (line in Coconut source)
    "valList",  #1716 (line in Coconut source)
    "justList",  #1717 (line in Coconut source)
    "subList_select",  #1718 (line in Coconut source)
    "in_",  #1719 (line in Coconut source)
    "notIn",  #1720 (line in Coconut source)
    "select",  #1721 (line in Coconut source)
    "selectOne",  #1722 (line in Coconut source)
    "selectSource",  #1723 (line in Coconut source)
    "renderQuerySelect",  #1724 (line in Coconut source)
    "delete",  #1725 (line in Coconut source)
    "deleteCount",  #1726 (line in Coconut source)
    "renderQueryDelete",  #1727 (line in Coconut source)
    "set_",  #1728 (line in Coconut source)
    "update",  #1729 (line in Coconut source)
    "updateCount",  #1730 (line in Coconut source)
    "renderQueryUpdate",  #1731 (line in Coconut source)
    "insertSelect",  #1732 (line in Coconut source)
    "insertSelectCount",  #1733 (line in Coconut source)
    "renderQueryInsertInto",  #1734 (line in Coconut source)
    "deleteKey", "_coconut_op_U5e_U2e", "_coconut_op_U26_U26_U2e", "_coconut_op_U2b_U2e", "_coconut_op_U2d_U2e", "_coconut_op_U2a_U2e", "_coconut_op_U2f_U2e", "_coconut_op_U2b_U2b_U2e",  #1735 (line in Coconut source)
    "Clause",  #1743 (line in Coconut source)
    "Render",  #1744 (line in Coconut source)
    "SqlQuery"]  #1745 (line in Coconut source)
