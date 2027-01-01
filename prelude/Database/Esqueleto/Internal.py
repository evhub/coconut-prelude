#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4599b5b9

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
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



class Context(_coconut.NamedTuple("Context", [("conn", 'SqlBackend'), ("used", 'frozenset[str]')])):  #70 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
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
    class _coconut_data_fields_SqlExpr(_coconut.NamedTuple("SqlExpr", [("render", 'Render'), ("tp", 'T.Any'), ("simple", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        render: Render  #80 (line in Coconut source)
        tp: T.Any  #80 (line in Coconut source)
        simple: bool  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, tp, simple,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls, render: Render, tp: T.Any, simple: bool=True) -> 'SqlExpr[_coconut.typing.Any]':  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (render, tp, simple))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #80 (line in Coconut source)
        _field_defaults = {"simple": __new__.__defaults__[0]}  #80 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def __sqlCompare__(  #89 (line in Coconut source)
        self,  #90 (line in Coconut source)
        op: PersistFilter,  #91 (line in Coconut source)
        other: T.Any  #92 (line in Coconut source)
        ) -> SqlExpr[bool]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, op, other)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __sqlOr__(self, other: T.Any) -> SqlExpr[bool]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlBinOp)(  #95 (line in Coconut source)
            " OR ", self, other, bool)  #96 (line in Coconut source)


    def __bool__(self) -> T.NoReturn:  #99 (line in Coconut source)
        raise TypeError(  #100 (line in Coconut source)
            "an SqlExpr is only known by the database: use &&., ||., and not_ rather than and, or, and not")  #101 (line in Coconut source)


    def __repr__(self) -> str:  #104 (line in Coconut source)
        return "<SqlExpr>"  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'tp', 'simple'))  #104 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #107 (line in Coconut source)
class EntityRef(_coconut.typing.Generic[_coconut_typevar_R_0]):  #107 (line in Coconut source)
    """
    type SqlEntity ent = SqlExpr (Entity ent)
    -- a table of a query, whose fields are its attributes (and its key is
    --  Id): p.name is Haskell's p ^. PersonName. With an outer join it may
    --  be null, and then so may they, as with Haskell's ?.
    """  #113 (line in Coconut source)

    def __init__(  #115 (line in Coconut source)
        self,  #116 (line in Coconut source)
        entity: type[_coconut_typevar_R_0],  #117 (line in Coconut source)
        alias: str,  #118 (line in Coconut source)
        prefix: str="",  #119 (line in Coconut source)
        nullable: bool=False):  #120 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #122 (line in Coconut source)
        self._alias = alias  # NOQA (setting a new object's fields)  #123 (line in Coconut source)
        self._prefix = prefix  # NOQA (setting a new object's fields)  #124 (line in Coconut source)
        self._nullable = nullable  # NOQA (setting a new object's fields)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __getattr__(self, name: str) -> SqlExpr[T.Any]:  #127 (line in Coconut source)
        if name.startswith("__"):  #128 (line in Coconut source)
            raise AttributeError(name)  #129 (line in Coconut source)
        return _coconut_tail_call_of(_field_of)(self, _checked_field(self._entity, name))  #130 (line in Coconut source)


    def __repr__(self) -> str:  #132 (line in Coconut source)
        return f"<EntityRef {self._entity.__name__}>"  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)

def _field_of(ref: EntityRef[T.Any], name: str) -> SqlExpr[T.Any]:  #135 (line in Coconut source)
    definition = entityDef(ref._entity)  #136 (line in Coconut source)
    if name == "Id" and len(definition.entityPrimary) > 1:  #137 (line in Coconut source)
        raise TypeError(  #138 (line in Coconut source)
            f"the key of {ref._entity.__name__} is several columns: use its fields")  #139 (line in Coconut source)
    found = definition.entityPrimary[0] if name == "Id" and definition.entityPrimary else (  #141 (line in Coconut source)
        persistFieldDef(EntityField(ref._entity, name)))  #142 (line in Coconut source)
    tp: T.Any = Key[ref._entity] if name == "Id" else found.fieldType  #144 (line in Coconut source)
    return SqlExpr(  #145 (line in Coconut source)
        _column(ref._alias, ref._prefix + found.fieldDB),  #146 (line in Coconut source)
        _maybe_type(tp) if ref._nullable else tp)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_of)  #135 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _coconut_op_U5e_U2e(ref: EntityRef[T.Any], field: EntityField[T.Any, T.Any]) -> SqlExpr[T.Any]:  #151 (line in Coconut source)
    """
    (^.) :: SqlExpr (Entity val) -> EntityField val typ -> SqlExpr (Value typ)
    -- the same as an attribute: p ^. P.name is p.name
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(ref, field.name)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #151 (line in Coconut source)


def _column(alias: str, name: str) -> Render:  #159 (line in Coconut source)
    return lambda ctx: (  #159 (line in Coconut source)
        f"{ctx.conn.connEscape(alias)}.{ctx.conn.connEscape(name)}", [])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #159 (line in Coconut source)


def _maybe_type(tp: T.Any) -> T.Any:  #164 (line in Coconut source)
    """The type of something that can also be NULL."""  #165 (line in Coconut source)
    return tp if _not_null(tp) is not tp else Maybe[tp]  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_type)  #164 (line in Coconut source)


def _raw(text: str) -> Render:  #169 (line in Coconut source)
    return lambda _: (text, [])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #169 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _expr(x: T.Any) -> SqlExpr[T.Any]:  #172 (line in Coconut source)
        """An expression, from one or a plain value."""  #172 (line in Coconut source)

        if _coconut.isinstance(x, SqlExpr):  #175 (line in Coconut source)
            _coconut_case_x_0 = x  #175 (line in Coconut source)
            return _coconut_case_x_0  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #176 (line in Coconut source)
            _coconut_case_x_1 = x  #176 (line in Coconut source)
            raise TypeError(f"{_coconut_case_x_1!r} is a whole table: use one of its fields")  #177 (line in Coconut source)
        return val(x)  #178 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SqlExpr[T.Any]'})  #172 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """An expression, from one or a plain value."""  #172 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, SqlExpr):  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)

                return x  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, EntityRef):  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                raise TypeError(f"{x!r} is a whole table: use one of its fields")  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)

                return _coconut_tail_call_of(val)(x)  #178 (line in Coconut source)



        if _coconut_match_check_0 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expr', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




def _in_parens(x: SqlExpr[T.Any]) -> Render:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _coconut_lambda_0(ctx: Context) -> Clause:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_around)("(", x.render(ctx), ")")  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #181 (line in Coconut source)
        lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #184 (line in Coconut source)



    return (x.render  #182 (line in Coconut source)
        if x.simple  #183 (line in Coconut source)
        else (_coconut_lambda_0))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_parens)  #181 (line in Coconut source)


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
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #215 (line in Coconut source)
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
        if _coconut_case_x_6 is None or (_coconut.isinstance)(_coconut_case_x_6, (list, dict)):  #219 (line in Coconut source)
            return T.Any  #219 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #220 (line in Coconut source)
        return type(_coconut_case_x_7)  #220 (line in Coconut source)


else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #212 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """The type to read a value back as."""  #212 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_1:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #215 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_1 = True  #215 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #215 (line in Coconut source)
                        _coconut_match_check_1 = None  #215 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #215 (line in Coconut source)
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
                if (_coconut.isinstance)(_coconut_match_temp_7, (bool, int, float, str, bytes)):  #218 (line in Coconut source)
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
                if x is None or (_coconut.isinstance)(x, (list, dict)):  #219 (line in Coconut source)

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



        if not _coconut_match_check_1:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #212 (line in Coconut source)




_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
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
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_sentinel  #265 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, In if TYPE_CHECKING or _coconut_type(In) is _coconut_type else _coconut_checkable(In)):  #265 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, In, 'In', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #265 (line in Coconut source)
            _coconut_case_match_check_0 = True  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
        return _coconut_tail_call_of(in_)(x, y)  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NotIn if TYPE_CHECKING or _coconut_type(NotIn) is _coconut_type else _coconut_checkable(NotIn)):  #266 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, NotIn, 'NotIn', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #266 (line in Coconut source)
                _coconut_case_match_check_0 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
            return _coconut_tail_call_of(notIn)(x, y)  #266 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Eq if TYPE_CHECKING or _coconut_type(Eq) is _coconut_type else _coconut_checkable(Eq)):  #267 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Eq, 'Eq', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #267 (line in Coconut source)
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
        if _coconut.isinstance(_coconut_case_match_to_0, Ne if TYPE_CHECKING or _coconut_type(Ne) is _coconut_type else _coconut_checkable(Ne)):  #268 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #268 (line in Coconut source)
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
        if (not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Ne if TYPE_CHECKING or _coconut_type(Ne) is _coconut_type else _coconut_checkable(Ne))):  #269 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Ne, 'Ne', 0) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #269 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #269 (line in Coconut source)
                _coconut_case_match_check_0 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(unsafeSqlBinOp)(" != ", x, y, bool)  #269 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(In, 0)[0] or In, _coconut.unhandled_data_type(NotIn, 0)[0] or NotIn, _coconut.unhandled_data_type(Ne, 0)[0] or Ne))  #270 (line in Coconut source)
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
    return _coconut_tail_call_of(unsafeSqlBinOp)(" || ", a, b, _expr(a).tp if (_coconut.isinstance)(a, SqlExpr) else str)  #320 (line in Coconut source)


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
        _all_of(  #599 (line in Coconut source)
            " ", [  #600 (line in Coconut source)
                _raw("CASE"),  #602 (line in Coconut source)
                *parts,  #603 (line in Coconut source)
                _raw("ELSE"),  #604 (line in Coconut source)
                _in_parens(_expr(otherwise)),  #605 (line in Coconut source)
                _raw("END")]),  #606 (line in Coconut source)
        _expr(cases[0][1]).tp if cases else _expr(otherwise).tp)  #609 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_)  #590 (line in Coconut source)


class _Parts(_coconut.NamedTuple("_Parts", [("from_", 'T.Tuple[Render, ...]'), ("where_", 'T.Tuple[SqlExpr[bool], ...]'), ("group_by", 'T.Tuple[Render, ...]'), ("having", 'T.Tuple[SqlExpr[bool], ...]'), ("order_by", 'T.Tuple[Render, ...]'), ("limit", 'int'), ("offset", 'int'), ("distinct", 'bool'), ("sets", 'T.Tuple[Update[T.Any], ...]'), ("ctes", 'T.Tuple[Render, ...]'), ("recursive", 'bool'), ("distinct_on", 'T.Tuple[Render, ...]'), ("locks", 'T.Tuple[Render, ...]'), ("used", 'frozenset[str]')])):  #616 (line in Coconut source)
    """The clauses of a query so far, and the names that its tables have."""  #632 (line in Coconut source)


    #: newtype SqlQuery a
    #: -- a Monad, whose actions add clauses to a query
    __slots__ = ()  #616 (line in Coconut source)
    _coconut_is_data = True  #616 (line in Coconut source)
    __match_args__ = ('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'distinct_on', 'locks', 'used')  #616 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #616 (line in Coconut source)
    def __eq__(self, other):  #616 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #616 (line in Coconut source)
    def __hash__(self):  #616 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #616 (line in Coconut source)
    if not TYPE_CHECKING:  #616 (line in Coconut source)
        from_: T.Tuple[Render, ...]  #616 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]  #616 (line in Coconut source)
        group_by: T.Tuple[Render, ...]  #616 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]  #616 (line in Coconut source)
        order_by: T.Tuple[Render, ...]  #616 (line in Coconut source)
        limit: int  #616 (line in Coconut source)
        offset: int  #616 (line in Coconut source)
        distinct: bool  #616 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]  #616 (line in Coconut source)
        ctes: T.Tuple[Render, ...]  #616 (line in Coconut source)
        recursive: bool  #616 (line in Coconut source)
        distinct_on: T.Tuple[Render, ...]  #616 (line in Coconut source)
        locks: T.Tuple[Render, ...]  #616 (line in Coconut source)
        used: frozenset[str]  #616 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #616 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #616 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #616 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #616 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #616 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, distinct_on, locks, used,) = _coconut.data_field_getters(14)  #616 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #616 (line in Coconut source)
    def __new__(cls,  #616 (line in Coconut source)
        from_: T.Tuple[Render, ...]=(),  #617 (line in Coconut source)
        where_: T.Tuple[SqlExpr[bool], ...]=(),  #618 (line in Coconut source)
        group_by: T.Tuple[Render, ...]=(),  #619 (line in Coconut source)
        having: T.Tuple[SqlExpr[bool], ...]=(),  #620 (line in Coconut source)
        order_by: T.Tuple[Render, ...]=(),  #621 (line in Coconut source)
        limit: int=0,  #622 (line in Coconut source)
        offset: int=0,  #623 (line in Coconut source)
        distinct: bool=False,  #624 (line in Coconut source)
        sets: T.Tuple[Update[T.Any], ...]=(),  #625 (line in Coconut source)
        ctes: T.Tuple[Render, ...]=(),  #626 (line in Coconut source)
        recursive: bool=False,  #627 (line in Coconut source)
        distinct_on: T.Tuple[Render, ...]=(),  #628 (line in Coconut source)
        locks: T.Tuple[Render, ...]=(),  #629 (line in Coconut source)
        used: frozenset[str]=frozenset()):  #630 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (from_, where_, group_by, having, order_by, limit, offset, distinct, sets, ctes, recursive, distinct_on, locks, used))  #616 (line in Coconut source)
    if not TYPE_CHECKING:  #616 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13]}  #616 (line in Coconut source)
        _field_defaults = {"from_": __new__.__defaults__[0], "where_": __new__.__defaults__[1], "group_by": __new__.__defaults__[2], "having": __new__.__defaults__[3], "order_by": __new__.__defaults__[4], "limit": __new__.__defaults__[5], "offset": __new__.__defaults__[6], "distinct": __new__.__defaults__[7], "sets": __new__.__defaults__[8], "ctes": __new__.__defaults__[9], "recursive": __new__.__defaults__[10], "distinct_on": __new__.__defaults__[11], "locks": __new__.__defaults__[12], "used": __new__.__defaults__[13]}  #616 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'where_', 'group_by', 'having', 'order_by', 'limit', 'offset', 'distinct', 'sets', 'ctes', 'recursive', 'distinct_on', 'locks', 'used'))  #616 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #637 (line in Coconut source)
if TYPE_CHECKING:  #637 (line in Coconut source)
    SqlQuery = _coconut.TypeAliasType("SqlQuery", 'State[_Parts, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #637 (line in Coconut source)
else:  #637 (line in Coconut source)
    SqlQuery = _coconut_type_alias('SqlQuery', 'State[_Parts, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #637 (line in Coconut source)



# (a query that's only pure(...) isn't a State until it's used)
_QUERIES = (State, Pure)  #641 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def _add(**new: T.Tuple[T.Any, ...]) -> SqlQuery[Unit]:  #644 (line in Coconut source)
    """Adds to some of the clauses."""  #645 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    def _coconut_lambda_1(parts: _Parts):  #648 (line in Coconut source)
        return _coconut_tail_call_of(parts._replace)(  #648 (line in Coconut source)
                    **{name: getattr(parts, name) + xs for name, xs in new.items()})  #649 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #646 (line in Coconut source)
            lambda: {"_Parts": lambda: _Parts})  #648 (line in Coconut source)



    return _coconut_tail_call_of(modify)((_coconut_lambda_1))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #644 (line in Coconut source)


def _condition(x: T.Any) -> SqlExpr[bool]:  #655 (line in Coconut source)
    if not (_coconut.isinstance)(x, SqlExpr):  #656 (line in Coconut source)
        raise TypeError(  #657 (line in Coconut source)
            f"a condition of a query should be an SqlExpr, not {x!r} (compare with ==., rather than ==)")  #658 (line in Coconut source)
    return x  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condition)  #655 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def where_(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #663 (line in Coconut source)
    """
    where_ :: SqlExpr (Value Bool) -> SqlQuery ()
    -- only the rows that every condition is true of
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(_add)(where_=tuple(map(_condition, conds)))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_)  #663 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def groupBy(*exprs: T.Any) -> SqlQuery[Unit]:  #671 (line in Coconut source)
    """
    groupBy :: ToSomeValues a => a -> SqlQuery ()
    -- one result for all the rows with the same values (or tables' keys)
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(_add)(group_by=tuple((_group_key(x) for x in exprs)))  #676 (line in Coconut source)


#: groupBy_ :: ToSomeValues a => a -> SqlQuery ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #671 (line in Coconut source)


groupBy_ = groupBy  #680 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def _group_key(x: T.Any) -> Render:  #683 (line in Coconut source)
    if (_coconut.isinstance)(x, EntityRef):  #687 (line in Coconut source)
        return _coconut_tail_call_of(_all_of)(", ", [  #684 (line in Coconut source)
            _column(x._alias, x._prefix + field.fieldDB)  #685 (line in Coconut source)
            for field in getEntityKeyFields(entityDef(x._entity))])  #686 (line in Coconut source)
    return _expr(x).render  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_key)  #683 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def having(*conds: SqlExpr[bool]) -> SqlQuery[Unit]:  #690 (line in Coconut source)
    """
    having :: SqlExpr (Value Bool) -> SqlQuery ()
    -- where_, but of the groups that groupBy makes
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(_add)(having=tuple(map(_condition, conds)))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(having)  #690 (line in Coconut source)


class OrderBy(_coconut.NamedTuple("OrderBy", [("render", 'Render')])):  #698 (line in Coconut source)
    """
    type OrderBy
    """  #701 (line in Coconut source)


    __slots__ = ()  #698 (line in Coconut source)
    _coconut_is_data = True  #698 (line in Coconut source)
    __match_args__ = ('render',)  #698 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #698 (line in Coconut source)
    def __eq__(self, other):  #698 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #698 (line in Coconut source)
    def __hash__(self):  #698 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #698 (line in Coconut source)
    if not TYPE_CHECKING:  #698 (line in Coconut source)
        render: Render  #698 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #698 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #698 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #698 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #698 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #698 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render,) = _coconut.data_field_getters(1)  #698 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #698 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render',))  #698 (line in Coconut source)

def asc(x: T.Any) -> OrderBy:  #704 (line in Coconut source)
    """
    asc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #707 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " ASC"))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asc)  #704 (line in Coconut source)


def desc(x: T.Any) -> OrderBy:  #711 (line in Coconut source)
    """
    desc :: PersistField a => SqlExpr (Value a) -> SqlExpr OrderBy
    """  #714 (line in Coconut source)
    return OrderBy(lambda ctx: _around("", _in_parens(_expr(x))(ctx), " DESC"))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #711 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def orderBy(orders: _coconut.typing.Sequence[OrderBy]) -> SqlQuery[Unit]:  #718 (line in Coconut source)
    """
    orderBy :: [SqlExpr OrderBy] -> SqlQuery ()
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(_add)(order_by=tuple([_coconut_obj.render for _coconut_obj in orders]))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderBy)  #718 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def limit(n: int) -> SqlQuery[Unit]:  #725 (line in Coconut source)
    """
    limit :: Int64 -> SqlQuery ()
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", limit=n))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #725 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def offset(n: int) -> SqlQuery[Unit]:  #732 (line in Coconut source)
    """
    offset :: Int64 -> SqlQuery ()
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", offset=n))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offset)  #732 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #739 (line in Coconut source)

@_coconut_tco  #743 (line in Coconut source)
def distinct(query: SqlQuery[_coconut_typevar_A_3]) -> SqlQuery[_coconut_typevar_A_3]:  #739 (line in Coconut source)
    """
    distinct :: SqlQuery a -> SqlQuery a
    -- without results that are the same as another
    """  #743 (line in Coconut source)
    return _coconut_tail_call_of(query.__bind__)(lambda result: modify(((lambda _coconut_obj: _coconut_obj._replace(distinct=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", distinct=True))).__fmap__(const(result)))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #739 (line in Coconut source)


class _coconut_union_OnLockedBehavior(_coconut.union_base):  #747 (line in Coconut source)
    """
    data OnLockedBehavior = NoWait | SkipLocked | Wait
    -- what to do about rows that another transaction has locked
    """  #751 (line in Coconut source)
    __slots__ = ()  #747 (line in Coconut source)
    if TYPE_CHECKING:  #747 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoWait], _coconut.typing.Type[SkipLocked], _coconut.typing.Type[Wait]], ...]]'  #747 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OnLockedBehavior]]'  #747 (line in Coconut source)
    else:  #747 (line in Coconut source)
        _coconut_union_variants = ('NoWait', 'SkipLocked', 'Wait')  #747 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OnLockedBehavior = _coconut.class_named(_coconut_py_str('OnLockedBehavior'))(_coconut_union_OnLockedBehavior)  #747 (line in Coconut source)
class NoWait(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("NoWait", ()), _coconut.union_variant):  #752 (line in Coconut source)
    __slots__ = ()  #752 (line in Coconut source)
    _coconut_is_data = True  #752 (line in Coconut source)
    __match_args__ = ()  #752 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #752 (line in Coconut source)
    def __eq__(self, other):  #752 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #752 (line in Coconut source)
    def __hash__(self):  #752 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #752 (line in Coconut source)
    if not TYPE_CHECKING:  #752 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #752 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #752 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #752 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #752 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #752 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #752 (line in Coconut source)

class SkipLocked(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("SkipLocked", ()), _coconut.union_variant):  #753 (line in Coconut source)
    __slots__ = ()  #753 (line in Coconut source)
    _coconut_is_data = True  #753 (line in Coconut source)
    __match_args__ = ()  #753 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #753 (line in Coconut source)
    def __eq__(self, other):  #753 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #753 (line in Coconut source)
    def __hash__(self):  #753 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #753 (line in Coconut source)
    if not TYPE_CHECKING:  #753 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #753 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #753 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #753 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #753 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #753 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #753 (line in Coconut source)

class Wait(_coconut_union_OnLockedBehavior, _coconut.collections.namedtuple("Wait", ()), _coconut.union_variant):  #754 (line in Coconut source)
    __slots__ = ()  #754 (line in Coconut source)
    _coconut_is_data = True  #754 (line in Coconut source)
    __match_args__ = ()  #754 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #754 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #754 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #754 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #754 (line in Coconut source)
    def __eq__(self, other):  #754 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #754 (line in Coconut source)
    def __hash__(self):  #754 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #754 (line in Coconut source)
    if not TYPE_CHECKING:  #754 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #754 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #754 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #754 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #754 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #754 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #754 (line in Coconut source)



if TYPE_CHECKING:  #747 (line in Coconut source)
    OnLockedBehavior: _coconut.typing.TypeAlias = NoWait | SkipLocked | Wait  #747 (line in Coconut source)
else:  #747 (line in Coconut source)
    _coconut_union_OnLockedBehavior.__union_variants__ = (NoWait, SkipLocked, Wait)  #747 (line in Coconut source)
    _coconut_union_OnLockedBehavior.__union__ = _coconut_union_OnLockedBehavior  #747 (line in Coconut source)
    OnLockedBehavior = _coconut_union_OnLockedBehavior  #747 (line in Coconut source)

if TYPE_CHECKING:  #757 (line in Coconut source)
    def _on_locked(behavior: OnLockedBehavior) -> str:  #757 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #757 (line in Coconut source)
            if _coconut.isinstance(behavior, NoWait) or _coconut.isinstance(behavior, SkipLocked) or _coconut.isinstance(behavior, Wait):  #757 (line in Coconut source)
                pass  #757 (line in Coconut source)
            else:  #757 (line in Coconut source)
                _coconut.match_must_be_total(behavior)  #757 (line in Coconut source)
        if _coconut.isinstance(behavior, NoWait):  #759 (line in Coconut source)
            return " NOWAIT"  #759 (line in Coconut source)
        if _coconut.isinstance(behavior, SkipLocked):  #760 (line in Coconut source)
            return " SKIP LOCKED"  #760 (line in Coconut source)
        if _coconut.isinstance(behavior, Wait):  #761 (line in Coconut source)
            return ""  #761 (line in Coconut source)


        raise _coconut.NotImplementedError  #757 (line in Coconut source)
else:  #757 (line in Coconut source)
    @_coconut_match_params('1 behavior', {"behavior": 'OnLockedBehavior', "return": 'str'})  #757 (line in Coconut source)
    def _on_locked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #757 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #757 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #757 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #757 (line in Coconut source)
        if not _coconut_match_check_2:  #759 (line in Coconut source)
            if _coconut_match_args_len == 1:  #759 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #759 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, NoWait):  #759 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is NoWait and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, NoWait, 'NoWait', 0)  #759 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #759 (line in Coconut source)
                        if not _coconut_match_kwargs:  #759 (line in Coconut source)
                            _coconut_match_check_2 = True  #759 (line in Coconut source)
            if _coconut_match_check_2:  #759 (line in Coconut source)

                return " NOWAIT"  #759 (line in Coconut source)

        if not _coconut_match_check_2:  #760 (line in Coconut source)
            if _coconut_match_args_len == 1:  #760 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #760 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SkipLocked):  #760 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is SkipLocked and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, SkipLocked, 'SkipLocked', 0)  #760 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #760 (line in Coconut source)
                        if not _coconut_match_kwargs:  #760 (line in Coconut source)
                            _coconut_match_check_2 = True  #760 (line in Coconut source)
            if _coconut_match_check_2:  #760 (line in Coconut source)

                return " SKIP LOCKED"  #760 (line in Coconut source)

        if not _coconut_match_check_2:  #761 (line in Coconut source)
            if _coconut_match_args_len == 1:  #761 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #761 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Wait):  #761 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Wait and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Wait, 'Wait', 0)  #761 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #761 (line in Coconut source)
                        if not _coconut_match_kwargs:  #761 (line in Coconut source)
                            _coconut_match_check_2 = True  #761 (line in Coconut source)
            if _coconut_match_check_2:  #761 (line in Coconut source)

                return ""  #761 (line in Coconut source)



        if _coconut_match_check_2 is False:  #757 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_locked', _coconut_match_args, _coconut_match_kwargs)  #757 (line in Coconut source)




class LockingKind(_coconut.NamedTuple("LockingKind", [("clause", 'str')])):  #764 (line in Coconut source)
    """
    data LockingKind
    -- a clause that keeps others from changing a query's rows until the
    --  transaction ends. Not every database has them, and SQLite has none
    """  #769 (line in Coconut source)


    #: forUpdate :: LockingKind
    __slots__ = ()  #764 (line in Coconut source)
    _coconut_is_data = True  #764 (line in Coconut source)
    __match_args__ = ('clause',)  #764 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #764 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #764 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #764 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #764 (line in Coconut source)
    def __eq__(self, other):  #764 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #764 (line in Coconut source)
    def __hash__(self):  #764 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #764 (line in Coconut source)
    if not TYPE_CHECKING:  #764 (line in Coconut source)
        clause: str  #764 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #764 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #764 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #764 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #764 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #764 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clause,) = _coconut.data_field_getters(1)  #764 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #764 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clause',))  #764 (line in Coconut source)

forUpdate = LockingKind("FOR UPDATE")  #773 (line in Coconut source)

#: forUpdateSkipLocked :: LockingKind
forUpdateSkipLocked = LockingKind("FOR UPDATE SKIP LOCKED")  #776 (line in Coconut source)


@_coconut_tco  #779 (line in Coconut source)
def locking(kind: LockingKind) -> SqlQuery[Unit]:  #779 (line in Coconut source)
    """
    locking :: LockingKind -> SqlQuery ()
    -- (as in Haskell, the last one is the one that counts)
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut.operator.methodcaller("_replace", locks=(_raw(kind.clause),)))  #784 (line in Coconut source)


# Tables, and joining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locking)  #779 (line in Coconut source)


class From(_coconut.NamedTuple("From", [("run", 'SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]'), ("is_join", 'bool')])):  #790 (line in Coconut source)
    """
    newtype From a
    -- what a query's rows are from: what each of its tables or subqueries is
    --  to the rest of the query, and how it's written
    """  #795 (line in Coconut source)


    __slots__ = ()  #790 (line in Coconut source)
    _coconut_is_data = True  #790 (line in Coconut source)
    __match_args__ = ('run', 'is_join')  #790 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #790 (line in Coconut source)
    def __eq__(self, other):  #790 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #790 (line in Coconut source)
    def __hash__(self):  #790 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #790 (line in Coconut source)
    if not TYPE_CHECKING:  #790 (line in Coconut source)
        run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])]  #790 (line in Coconut source)
        is_join: bool  #790 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #790 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #790 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #790 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #790 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #790 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, is_join,) = _coconut.data_field_getters(2)  #790 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #790 (line in Coconut source)
    def __new__(cls, run: SqlQuery[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])], is_join: bool=False):  #790 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, is_join))  #790 (line in Coconut source)
    if not TYPE_CHECKING:  #790 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #790 (line in Coconut source)
        _field_defaults = {"is_join": __new__.__defaults__[0]}  #790 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'is_join'))  #790 (line in Coconut source)

class Join(_coconut.NamedTuple("Join", [("kind", 'str'), ("left", 'From'), ("right", '_coconut.typing.Union[From, (_coconut.typing.Callable[[T.Any], From])]'), ("left_null", 'bool'), ("right_null", 'bool')])):  #798 (line in Coconut source)
    """
    data InnerJoin a b, data LeftOuterJoin a b, …
    -- a join, which needs `on` to be a From. In a lateral one, the right side
    --  is a function of the left's tables
    """  #809 (line in Coconut source)


    __slots__ = ()  #798 (line in Coconut source)
    _coconut_is_data = True  #798 (line in Coconut source)
    __match_args__ = ('kind', 'left', 'right', 'left_null', 'right_null')  #798 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #798 (line in Coconut source)
    def __eq__(self, other):  #798 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #798 (line in Coconut source)
    def __hash__(self):  #798 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #798 (line in Coconut source)
    if not TYPE_CHECKING:  #798 (line in Coconut source)
        kind: str  #798 (line in Coconut source)
        left: From  #798 (line in Coconut source)
        right: _coconut.typing.Union[From, (_coconut.typing.Callable[[T.Any], From])]  #798 (line in Coconut source)
        left_null: bool  #798 (line in Coconut source)
        right_null: bool  #798 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #798 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #798 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #798 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #798 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #798 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, left, right, left_null, right_null,) = _coconut.data_field_getters(5)  #798 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #798 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'left', 'right', 'left_null', 'right_null'))  #798 (line in Coconut source)

class OnClauseWithoutMatchingJoinException(Exception):  #812 (line in Coconut source)
    """
    data OnClauseWithoutMatchingJoinException = OnClauseWithoutMatchingJoinException String
    """  #815 (line in Coconut source)


@_coconut_tco  #818 (line in Coconut source)
def _new_name(base: str) -> SqlQuery[str]:  #818 (line in Coconut source)
    """A name that no other table of the query has: person, then person2, person3, ..."""  #819 (line in Coconut source)

    def pick(parts: _Parts) -> (_coconut.typing.Tuple[str, _Parts]):  #821 (line in Coconut source)
        name = next((name for name in _names_like(base) if name not in parts.used))  #822 (line in Coconut source)
        return (name, parts._replace(used=parts.used | {name}))  #823 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"_Parts": lambda: _Parts, "_coconut": lambda: _coconut, "str": lambda: str})  #821 (line in Coconut source)


    return _coconut_tail_call_of(state)(pick)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #818 (line in Coconut source)


def _names_like(base: str) -> _coconut.typing.Iterable[str]:  #828 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (base,), lambda: map(  #828 (line in Coconut source)
        (lambda n: base + str(n)), iterate((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2)))))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_like)  #828 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #833 (line in Coconut source)

def table(entity: type[_coconut_typevar_R_2]) -> From:  #833 (line in Coconut source)
    """
    table :: PersistEntity ent => From (SqlExpr (Entity ent))
    """  #836 (line in Coconut source)
    name = entityDef(entity).entityDB  #837 (line in Coconut source)

    def written(alias: str) -> Render:  #839 (line in Coconut source)
        return (lambda ctx: (  #840 (line in Coconut source)
                ctx.conn.connEscape(name) + (  #841 (line in Coconut source)
                    "" if alias == name else f" AS {ctx.conn.connEscape(alias)}"), []))  #842 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(written, None, lambda: {"str": lambda: str, "Render": lambda: Render})  #839 (line in Coconut source)


    return From(  #848 (line in Coconut source)
        _new_name(name).__fmap__(lambda alias: ((EntityRef(entity, alias),), written(alias))))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #833 (line in Coconut source)


if TYPE_CHECKING:  #853 (line in Coconut source)
    @_coconut_tco  #853 (line in Coconut source)
    def _as_from(source: T.Any) -> From:  #853 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #853 (line in Coconut source)

        if _coconut.isinstance(source, From):  #856 (line in Coconut source)
            _coconut_case_source_0 = source  #856 (line in Coconut source)
            return _coconut_case_source_0  #856 (line in Coconut source)
        if _coconut.isinstance(source, Join):  #857 (line in Coconut source)
            kind = source.kind  #857 (line in Coconut source)
            raise OnClauseWithoutMatchingJoinException(  #858 (line in Coconut source)
                f"a {kind} needs a condition: use `on`")  #859 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #861 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_3):  #861 (line in Coconut source)
            _coconut_case_source_1 = source  #861 (line in Coconut source)
            return table(_coconut_case_source_1)  #861 (line in Coconut source)
        _coconut_case_item_1 = source  #862 (line in Coconut source)
        if _coconut.bool():  #862 (line in Coconut source)
            _coconut_case_source_2 = _coconut_sentinel  #862 (line in Coconut source)
            return selectQuery(_coconut_case_source_2)  #862 (line in Coconut source)
        _coconut_case_source_3 = _coconut_sentinel  #863 (line in Coconut source)
        raise TypeError(f"not something to select from: {_coconut_case_source_3!r}")  #864 (line in Coconut source)


else:  #853 (line in Coconut source)
    @_coconut_tco  #853 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'From'})  #853 (line in Coconut source)
    def _as_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #853 (line in Coconut source)
        """What from_ and joins take: a From, an entity, or a query."""  #853 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #853 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #853 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #853 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #853 (line in Coconut source)
        if not _coconut_match_check_3:  #856 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #856 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #856 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #856 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_21, From):  #856 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_21  #856 (line in Coconut source)
                    if not _coconut_match_kwargs:  #856 (line in Coconut source)
                        _coconut_match_check_3 = True  #856 (line in Coconut source)
            if _coconut_match_check_3:  #856 (line in Coconut source)
                source = _coconut_match_set_name_source  #856 (line in Coconut source)

                return source  #856 (line in Coconut source)

        if not _coconut_match_check_3:  #857 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #857 (line in Coconut source)
            if _coconut_match_args_len == 1:  #857 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #857 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Join):  #857 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Join and _coconut.len(_coconut_match_temp_22) == 5 else _coconut_match_data_fields(_coconut_match_temp_22, Join, 'Join', 5)  #857 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #857 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_23[0]  #857 (line in Coconut source)
                        if not _coconut_match_kwargs:  #857 (line in Coconut source)
                            _coconut_match_check_3 = True  #857 (line in Coconut source)
            if _coconut_match_check_3:  #857 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #857 (line in Coconut source)

                raise OnClauseWithoutMatchingJoinException(  #858 (line in Coconut source)
                    f"a {kind} needs a condition: use `on`")  #859 (line in Coconut source)

        if not _coconut_match_check_3:  #861 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #861 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #861 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #861 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_24, type):  #861 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_24  #861 (line in Coconut source)
                    if not _coconut_match_kwargs:  #861 (line in Coconut source)
                        _coconut_match_check_3 = True  #861 (line in Coconut source)
            if _coconut_match_check_3:  #861 (line in Coconut source)
                source = _coconut_match_set_name_source  #861 (line in Coconut source)

                return _coconut_tail_call_of(table)(source)  #861 (line in Coconut source)

        if not _coconut_match_check_3:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #862 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (*_QUERIES, SetOperation)):  #862 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_25  #862 (line in Coconut source)
                    if not _coconut_match_kwargs:  #862 (line in Coconut source)
                        _coconut_match_check_3 = True  #862 (line in Coconut source)
            if _coconut_match_check_3:  #862 (line in Coconut source)
                source = _coconut_match_set_name_source  #862 (line in Coconut source)

                return _coconut_tail_call_of(selectQuery)(source)  #862 (line in Coconut source)

        if not _coconut_match_check_3:  #863 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #863 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #863 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #863 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_26  #863 (line in Coconut source)
                if not _coconut_match_kwargs:  #863 (line in Coconut source)
                    _coconut_match_check_3 = True  #863 (line in Coconut source)
            if _coconut_match_check_3:  #863 (line in Coconut source)
                source = _coconut_match_set_name_source  #863 (line in Coconut source)

                raise TypeError(f"not something to select from: {source!r}")  #864 (line in Coconut source)



        if _coconut_match_check_3 is False:  #853 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_from', _coconut_match_args, _coconut_match_kwargs)  #853 (line in Coconut source)




@_coconut_tco  #867 (line in Coconut source)
def from_(source: T.Any) -> SqlQuery[T.Any]:  #867 (line in Coconut source)
    """
    from :: ToFrom a a' => a -> SqlQuery a'
    -- from_(table(Person)), or from_(Person), is the table; from_ of a join
    --  is a tuple of the tables; and a query can be from another query. It
    --  can be used more than once, for every combination of their rows
    """  #873 (line in Coconut source)
    if TYPE_CHECKING:  #874 (line in Coconut source)
        _coconut_lambda_2 = (  #875 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #874 (line in Coconut source)
            _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #875 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #874 (line in Coconut source)
    else:  #874 (line in Coconut source)
        @_coconut_tco  #874 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #874 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #874 (line in Coconut source)
            if TYPE_CHECKING:  #874 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut.unmatched  #874 (line in Coconut source)
                _coconut_match_set_name_render = _coconut.unmatched  #874 (line in Coconut source)
                refs = _coconut.unmatched  #874 (line in Coconut source)
                render = _coconut.unmatched  #874 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #875 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #874 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #874 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #874 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[0]  #874 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2)):  #874 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #874 (line in Coconut source)
            _coconut_match_set_name_refs = _coconut_match_temp_27[0]  #874 (line in Coconut source)
            _coconut_match_set_name_render = _coconut_match_temp_27[1]  #874 (line in Coconut source)
            if _coconut_match_kwargs:  #874 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #874 (line in Coconut source)
            refs = _coconut_match_set_name_refs  #874 (line in Coconut source)
            render = _coconut_match_set_name_render  #874 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #874 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((refs, render))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #874 (line in Coconut source)
            return _coconut_tail_call_of(_add(from_=(render,)).__fmap__)(const(refs[0] if len(refs) == 1 else refs))  #875 (line in Coconut source)

    return _coconut_tail_call_of(_as_from(source).run.__bind__)(((lambda _coconut_lambda_arg_0: ([((  #874 (line in Coconut source)
        _add(from_=(render,)).__fmap__(const(refs[0] if len(refs) == 1 else refs)))) for  #875 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_)  #867 (line in Coconut source)


def _joined_with(  #879 (line in Coconut source)
    kind: str,  #880 (line in Coconut source)
    left_null: bool=False,  #881 (line in Coconut source)
    right_null: bool=False) -> _coconut.typing.Callable[[T.Any, T.Any], Join]:  #882 (line in Coconut source)
    return lambda a, b: Join(kind, _as_from(a), _as_from(b), left_null, right_null)  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_with)  #879 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def innerJoin(a: T.Any, b: T.Any) -> Join:  #887 (line in Coconut source)
    """
    innerJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& b') -> SqlExpr (Value Bool)) -> From (a' :& b')
    -- table(Person) `innerJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId)
    -- to join more, go on in the same way, and each `on` gets all of the tables so far
    """  #892 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("INNER JOIN"))(a, b)  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoin)  #887 (line in Coconut source)


@_coconut_tco  #896 (line in Coconut source)
def leftJoin(a: T.Any, b: T.Any) -> Join:  #896 (line in Coconut source)
    """
    leftJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (a' :& Maybe b')
    -- also has the rows of a with no match in b, for which b is Nothing
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("LEFT OUTER JOIN", right_null=True))(a, b)  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoin)  #896 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def rightJoin(a: T.Any, b: T.Any) -> Join:  #904 (line in Coconut source)
    """
    rightJoin :: (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& b')
    -- (SQLite has this and fullOuterJoin from 3.39 on)
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("RIGHT OUTER JOIN", left_null=True))(a, b)  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightJoin)  #904 (line in Coconut source)


@_coconut_tco  #912 (line in Coconut source)
def fullOuterJoin(a: T.Any, b: T.Any) -> Join:  #912 (line in Coconut source)
    """
    fullOuterJoin ::
        (ToFrom a a', ToFrom b b') => a -> (b, (Maybe a' :& Maybe b') -> SqlExpr (Value Bool)) -> From (Maybe a' :& Maybe b')
    """  #916 (line in Coconut source)
    return _coconut_tail_call_of(_joined_with("FULL OUTER JOIN", left_null=True, right_null=True))(a, b)  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOuterJoin)  #912 (line in Coconut source)


@_coconut_tco  #920 (line in Coconut source)
def crossJoin(a: T.Any, b: T.Any) -> From:  #920 (line in Coconut source)
    """
    crossJoin :: (ToFrom a a', ToFrom b b') => a -> b -> From (a' :& b')
    -- every combination of their rows, so it doesn't need `on`
    """  #924 (line in Coconut source)
    return _coconut_tail_call_of(_join)(_joined_with("CROSS JOIN")(a, b), const(nothing))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoin)  #920 (line in Coconut source)


def _lateral(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], From]):  #928 (line in Coconut source)
    return lambda refs: _before("LATERAL ", _as_from(func(refs)))  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lateral)  #928 (line in Coconut source)


def _before(text: str, source: From) -> From:  #932 (line in Coconut source)
    if TYPE_CHECKING:  #933 (line in Coconut source)
        _coconut_lambda_3 = (  #934 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #933 (line in Coconut source)
            (refs, (lambda ctx: _around(text, render(ctx), ""))))) for  #934 (line in Coconut source)
            [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #933 (line in Coconut source)
    else:  #933 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #933 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #933 (line in Coconut source)
            if TYPE_CHECKING:  #933 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut.unmatched  #933 (line in Coconut source)
                _coconut_match_set_name_render = _coconut.unmatched  #933 (line in Coconut source)
                refs = _coconut.unmatched  #933 (line in Coconut source)
                render = _coconut.unmatched  #933 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #934 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #933 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #933 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #933 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_args[0]  #933 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 2)):  #933 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #933 (line in Coconut source)
            _coconut_match_set_name_refs = _coconut_match_temp_28[0]  #933 (line in Coconut source)
            _coconut_match_set_name_render = _coconut_match_temp_28[1]  #933 (line in Coconut source)
            if _coconut_match_kwargs:  #933 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((refs, render))', _coconut_match_args, _coconut_match_kwargs)  #933 (line in Coconut source)
            refs = _coconut_match_set_name_refs  #933 (line in Coconut source)
            render = _coconut_match_set_name_render  #933 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #933 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((refs, render))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #933 (line in Coconut source)
            return ((refs, (lambda ctx: _around(text, render(ctx), ""))))  #934 (line in Coconut source)

    return From(source.run.__fmap__(((lambda _coconut_lambda_arg_0: ([((  #933 (line in Coconut source)
        (refs, (lambda ctx: _around(text, render(ctx), ""))))) for  #934 (line in Coconut source)
        [refs, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #932 (line in Coconut source)


def innerJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> Join:  #938 (line in Coconut source)
    """
    innerJoinLateral ::
        (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b, (a' :& b) -> SqlExpr (Value Bool)) -> From (a' :& b)
    -- innerJoin, but with a query that uses the table before it (or a tuple of
    --  them): table(Person) `innerJoinLateral` (p => last_posts(p)) `on` (_ => val(True)).
    --  SQLite doesn't have these
    """  #945 (line in Coconut source)
    return Join("INNER JOIN", _as_from(a), _lateral(func), False, False)  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoinLateral)  #938 (line in Coconut source)


def leftJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> Join:  #949 (line in Coconut source)
    """
    leftJoinLateral ::
        (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b, (a' :& Maybe b) -> SqlExpr (Value Bool)) -> From (a' :& Maybe b)
    """  #953 (line in Coconut source)
    return Join("LEFT OUTER JOIN", _as_from(a), _lateral(func), False, True)  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoinLateral)  #949 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def crossJoinLateral(a: T.Any, func: _coconut.typing.Callable[[T.Any], SqlQuery[T.Any]]) -> From:  #957 (line in Coconut source)
    """
    crossJoinLateral :: (ToFrom a a', SqlSelect b r) => a -> (a' -> SqlQuery b) -> From (a' :& b)
    """  #960 (line in Coconut source)
    return _coconut_tail_call_of(_join)(Join("CROSS JOIN", _as_from(a), _lateral(func), False, False), const(nothing))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossJoinLateral)  #957 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def on(join: Join, cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> From:  #964 (line in Coconut source)
    """
    on :: ToFrom a a' => a -> (b -> SqlExpr (Value Bool)) -> (a, b -> SqlExpr (Value Bool))
    -- which rows go together: a function of a tuple of the tables
    """  #968 (line in Coconut source)
    if not (_coconut.isinstance)(join, Join):  #969 (line in Coconut source)
        raise OnClauseWithoutMatchingJoinException(  #970 (line in Coconut source)
            f"on needs a join before it, not {join!r}")  #971 (line in Coconut source)
    return _coconut_tail_call_of(_join)(join, lambda refs: Just(_condition(cond(refs))))  #973 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #964 (line in Coconut source)


def _join(join: Join, cond: _coconut.typing.Callable[[T.Any], Maybe[SqlExpr[bool]]]) -> From:  #976 (line in Coconut source)
    @_coconut_tco  #977 (line in Coconut source)
    def right_side(refs: T.Tuple[T.Any, ...]) -> From:  #977 (line in Coconut source)
        if (_coconut.isinstance)(join.right, From):  #979 (line in Coconut source)
            return join.right  #979 (line in Coconut source)
        return _coconut_tail_call_of(join.right)(refs[0] if len(refs) == 1 else refs)  #980 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_side, None, lambda: {"T": lambda: T, "From": lambda: From})  #977 (line in Coconut source)


    def both(  #983 (line in Coconut source)
        left: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]),  #984 (line in Coconut source)
        right: (_coconut.typing.Tuple[T.Tuple[T.Any, ...], Render])) -> (  #985 (line in Coconut source)
        _coconut.typing.Tuple[T.Tuple[T.Any, ...], Render]):  #986 (line in Coconut source)
        refs = tuple(map(_nullable, left[0])) if join.left_null else left[0]  #987 (line in Coconut source)
        other_refs = tuple(map(_nullable, right[0])) if join.right_null else right[0]  #988 (line in Coconut source)
        found = cond(refs + other_refs)  #989 (line in Coconut source)

        @_coconut_tco  #991 (line in Coconut source)
        def render(ctx: Context) -> Clause:  #991 (line in Coconut source)
            return _coconut_tail_call_of(_joined)("", [  #991 (line in Coconut source)
                left[1](ctx),  #992 (line in Coconut source)
                (f" {join.kind} ", []),  #993 (line in Coconut source)
                _around("(", right[1](ctx), ")") if right_side(left[0]).is_join else right[  #994 (line in Coconut source)
                    1  #995 (line in Coconut source)
                ](ctx), *(  #996 (line in Coconut source)
                    [_around(" ON ", found.x.render(ctx), ""),] if  #998 (line in Coconut source)
                    (isinstance)(found, Just) else [])])  #999 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #991 (line in Coconut source)


        return (refs + other_refs, render)  #1004 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Render": lambda: Render})  #983 (line in Coconut source)


    return From(  #1006 (line in Coconut source)
        join.left.run.__bind__(  #1007 (line in Coconut source)
            lambda left: right_side(left[0]).run.__fmap__(lambda right: both(left, right))),  #1008 (line in Coconut source)
        True)  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #976 (line in Coconut source)


if TYPE_CHECKING:  #1014 (line in Coconut source)
    @_coconut_tco  #1014 (line in Coconut source)
    def _nullable(x: T.Any) -> T.Any:  #1014 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #1014 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1017 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #1017 (line in Coconut source)
            _coconut_case_x_8 = x  #1017 (line in Coconut source)
            return EntityRef(_coconut_case_x_8._entity, _coconut_case_x_8._alias, _coconut_case_x_8._prefix, True)  #1017 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1018 (line in Coconut source)
            _coconut_case_x_9 = x  #1018 (line in Coconut source)
            return just(_coconut_case_x_9)  #1018 (line in Coconut source)
        return tuple(map(_nullable, x))  #1019 (line in Coconut source)


# Results:


else:  #1014 (line in Coconut source)
    @_coconut_tco  #1014 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #1014 (line in Coconut source)
    def _nullable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1014 (line in Coconut source)
        """What a table, or a subquery's result, is when it may not be there."""  #1014 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1014 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1014 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1014 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1014 (line in Coconut source)
        if not _coconut_match_check_4:  #1017 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1017 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1017 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1017 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_29, EntityRef):  #1017 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #1017 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1017 (line in Coconut source)
                        _coconut_match_check_4 = True  #1017 (line in Coconut source)
            if _coconut_match_check_4:  #1017 (line in Coconut source)
                x = _coconut_match_set_name_x  #1017 (line in Coconut source)

                return EntityRef(x._entity, x._alias, x._prefix, True)  #1017 (line in Coconut source)

        if not _coconut_match_check_4:  #1018 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1018 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1018 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1018 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_30, SqlExpr):  #1018 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #1018 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1018 (line in Coconut source)
                        _coconut_match_check_4 = True  #1018 (line in Coconut source)
            if _coconut_match_check_4:  #1018 (line in Coconut source)
                x = _coconut_match_set_name_x  #1018 (line in Coconut source)

                return _coconut_tail_call_of(just)(x)  #1018 (line in Coconut source)

        if not _coconut_match_check_4:  #1019 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1019 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1019 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1019 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #1019 (line in Coconut source)
                if not _coconut_match_kwargs:  #1019 (line in Coconut source)
                    _coconut_match_check_4 = True  #1019 (line in Coconut source)
            if _coconut_match_check_4:  #1019 (line in Coconut source)
                x = _coconut_match_set_name_x  #1019 (line in Coconut source)

                return tuple(map(_nullable, x))  #1019 (line in Coconut source)






        if _coconut_match_check_4 is False:  #1014 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nullable', _coconut_match_args, _coconut_match_kwargs)  #1014 (line in Coconut source)




if TYPE_CHECKING:  #1025 (line in Coconut source)
    @_coconut_tco  #1025 (line in Coconut source)
    def _columns(x: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #1025 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #1025 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1028 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #1029 (line in Coconut source)
            _coconut_case_x_10 = x  #1029 (line in Coconut source)
            return [(field.fieldDB, _column(_coconut_case_x_10._alias, _coconut_case_x_10._prefix + field.fieldDB))  #1029 (line in Coconut source)
                for field in keyAndEntityFields(entityDef(_coconut_case_x_10._entity))]  #1030 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1032 (line in Coconut source)
            _coconut_case_x_11 = x  #1032 (line in Coconut source)
            return [("", _coconut_case_x_11.render),]  #1032 (line in Coconut source)
        _coconut_case_x_12 = x  #1033 (line in Coconut source)
        if type(_coconut_case_x_12) in (tuple, list):  #1033 (line in Coconut source)
            return [column for y in _coconut_case_x_12 for column in _columns(y)]  #1033 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #1034 (line in Coconut source)
        return _columns(val(_coconut_case_x_13))  #1034 (line in Coconut source)


else:  #1025 (line in Coconut source)
    @_coconut_tco  #1025 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[str, Render])]'})  #1025 (line in Coconut source)
    def _columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1025 (line in Coconut source)
        """The columns of a query's result: for each, a name for it, how it's written, and its type."""  #1025 (line in Coconut source)
        while True:  #1025 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #1025 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1025 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1025 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #1025 (line in Coconut source)
            if not _coconut_match_check_5:  #1028 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1028 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1028 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1028 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_32, EntityRef):  #1028 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #1028 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1028 (line in Coconut source)
                            _coconut_match_check_5 = True  #1028 (line in Coconut source)
                if _coconut_match_check_5:  #1028 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1028 (line in Coconut source)

                    return [(field.fieldDB, _column(x._alias, x._prefix + field.fieldDB))  #1029 (line in Coconut source)
                        for field in keyAndEntityFields(entityDef(x._entity))]  #1030 (line in Coconut source)

            if not _coconut_match_check_5:  #1032 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1032 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1032 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1032 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_33, SqlExpr):  #1032 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #1032 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1032 (line in Coconut source)
                            _coconut_match_check_5 = True  #1032 (line in Coconut source)
                if _coconut_match_check_5:  #1032 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1032 (line in Coconut source)

                    return [("", x.render),]  #1032 (line in Coconut source)

            if not _coconut_match_check_5:  #1033 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1033 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1033 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1033 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #1033 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1033 (line in Coconut source)
                        _coconut_match_check_5 = True  #1033 (line in Coconut source)
                if _coconut_match_check_5:  #1033 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1033 (line in Coconut source)
                    if type(x) in (tuple, list):  #1033 (line in Coconut source)

                        return [column for y in x for column in _columns(y)]  #1033 (line in Coconut source)
                    else:  #1033 (line in Coconut source)
                        _coconut_match_check_5 = False  #1033 (line in Coconut source)

            if not _coconut_match_check_5:  #1034 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #1034 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1034 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1034 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #1034 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1034 (line in Coconut source)
                        _coconut_match_check_5 = True  #1034 (line in Coconut source)
                if _coconut_match_check_5:  #1034 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1034 (line in Coconut source)

                    try:  #1034 (line in Coconut source)
                        _coconut_tre_check_0 = _columns is _coconut_recursive_func_0  #1034 (line in Coconut source)
                    except _coconut.NameError:  #1034 (line in Coconut source)
                        _coconut_tre_check_0 = False  #1034 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #1034 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (val(x),), {}  #1034 (line in Coconut source)
                        continue  #1034 (line in Coconut source)
                    else:  #1034 (line in Coconut source)
                        return _coconut_tail_call_of(_columns)(val(x))  #1034 (line in Coconut source)




            if _coconut_match_check_5 is False:  #1025 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _columns', _coconut_match_args, _coconut_match_kwargs)  #1025 (line in Coconut source)
            return None  #1025 (line in Coconut source)

    _coconut_recursive_func_0 = _columns  #1025 (line in Coconut source)



if TYPE_CHECKING:  #1037 (line in Coconut source)
    @_coconut_tco  #1037 (line in Coconut source)
    def _row_type(x: T.Any) -> RowType:  #1037 (line in Coconut source)
        """How the columns of a query's result are read back."""  #1037 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(EntityRef, _coconut.typing.cast(EntityRef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1040 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #1040 (line in Coconut source)
            _coconut_case_x_14 = x  #1040 (line in Coconut source)
            return rowType(  #1040 (line in Coconut source)
                Maybe[Entity[_coconut_case_x_14._entity]] if _coconut_case_x_14._nullable else Entity[_coconut_case_x_14._entity])  #1041 (line in Coconut source)
        if _coconut.isinstance(x, SqlExpr):  #1043 (line in Coconut source)
            _coconut_case_x_15 = x  #1043 (line in Coconut source)
            parser = persistParser(_coconut_case_x_15.tp)  #1044 (line in Coconut source)
            return RowType(1, (), lambda row: parser(row[0]))  #1045 (line in Coconut source)
        _coconut_case_x_16 = x  #1046 (line in Coconut source)
        if type(_coconut_case_x_16) in (tuple, list):  #1046 (line in Coconut source)
            return _tuple_type(list(map(_row_type, _coconut_case_x_16)))  #1046 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #1047 (line in Coconut source)
        return _row_type(val(_coconut_case_x_17))  #1047 (line in Coconut source)


else:  #1037 (line in Coconut source)
    @_coconut_tco  #1037 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'RowType'})  #1037 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1037 (line in Coconut source)
        """How the columns of a query's result are read back."""  #1037 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1037 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1037 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1037 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1037 (line in Coconut source)
        if not _coconut_match_check_6:  #1040 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1040 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1040 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1040 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_36, EntityRef):  #1040 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #1040 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1040 (line in Coconut source)
                        _coconut_match_check_6 = True  #1040 (line in Coconut source)
            if _coconut_match_check_6:  #1040 (line in Coconut source)
                x = _coconut_match_set_name_x  #1040 (line in Coconut source)

                return _coconut_tail_call_of(rowType)(  #1040 (line in Coconut source)
                    Maybe[Entity[x._entity]] if x._nullable else Entity[x._entity])  #1041 (line in Coconut source)

        if not _coconut_match_check_6:  #1043 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1043 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1043 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1043 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_37, SqlExpr):  #1043 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #1043 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1043 (line in Coconut source)
                        _coconut_match_check_6 = True  #1043 (line in Coconut source)
            if _coconut_match_check_6:  #1043 (line in Coconut source)
                x = _coconut_match_set_name_x  #1043 (line in Coconut source)

                parser = persistParser(x.tp)  #1044 (line in Coconut source)
                return _coconut_tail_call_of(RowType)(1, (), lambda row: parser(row[0]))  #1045 (line in Coconut source)

        if not _coconut_match_check_6:  #1046 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1046 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1046 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1046 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #1046 (line in Coconut source)
                if not _coconut_match_kwargs:  #1046 (line in Coconut source)
                    _coconut_match_check_6 = True  #1046 (line in Coconut source)
            if _coconut_match_check_6:  #1046 (line in Coconut source)
                x = _coconut_match_set_name_x  #1046 (line in Coconut source)
                if type(x) in (tuple, list):  #1046 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(_row_type, x)))  #1046 (line in Coconut source)
                else:  #1046 (line in Coconut source)
                    _coconut_match_check_6 = False  #1046 (line in Coconut source)

        if not _coconut_match_check_6:  #1047 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1047 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #1047 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1047 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #1047 (line in Coconut source)
                if not _coconut_match_kwargs:  #1047 (line in Coconut source)
                    _coconut_match_check_6 = True  #1047 (line in Coconut source)
            if _coconut_match_check_6:  #1047 (line in Coconut source)
                x = _coconut_match_set_name_x  #1047 (line in Coconut source)

                return _coconut_tail_call_of(_row_type)(val(x))  #1047 (line in Coconut source)



        if _coconut_match_check_6 is False:  #1037 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type', _coconut_match_args, _coconut_match_kwargs)  #1037 (line in Coconut source)




@_coconut_tco  #1050 (line in Coconut source)
def _select_sql(parts: _Parts, columns: _coconut.typing.Sequence[Render], ctx: Context) -> Clause:  #1050 (line in Coconut source)
    """A whole query, whose results are these columns."""  #1051 (line in Coconut source)
    inner = Context(ctx.conn, ctx.used | parts.used)  #1052 (line in Coconut source)

    def clause(name: str, sep: str, renders: _coconut.typing.Sequence[Render]) -> T.List[Clause]:  #1054 (line in Coconut source)
        return [_around(name, _all_of(sep, renders)(inner), ""),] if renders else []  #1055 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clause, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Render": lambda: Render, "T": lambda: T, "Clause": lambda: Clause})  #1054 (line in Coconut source)


    sql, values = _joined("", [  #1057 (line in Coconut source)
        *clause("WITH RECURSIVE " if parts.recursive else "WITH ", ", ", parts.ctes),  #1058 (line in Coconut source)
        *([(" ", []),] if parts.ctes else []),  #1059 (line in Coconut source)
        _around(  #1060 (line in Coconut source)
            "SELECT DISTINCT " if parts.distinct and not parts.distinct_on else "SELECT ",  #1061 (line in Coconut source)
            _all_of("", [  #1062 (line in Coconut source)
                _parenthesized("DISTINCT ON (", parts.distinct_on, ") "),  #1063 (line in Coconut source)
                _all_of(", ", columns or [_raw("NULL"),])  #1064 (line in Coconut source)
            ])(inner),  #1065 (line in Coconut source)
            ""),  #1066 (line in Coconut source)
        *clause(" FROM ", ", ", parts.from_),  #1068 (line in Coconut source)
        *clause(" WHERE ", " AND ", _conditions(parts.where_)),  #1069 (line in Coconut source)
        *clause(" GROUP BY ", ", ", parts.group_by),  #1070 (line in Coconut source)
        *clause(" HAVING ", " AND ", _conditions(parts.having)),  #1071 (line in Coconut source)
        *clause(" ORDER BY ", ", ", parts.order_by)])  #1072 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [(  #1074 (line in Coconut source)
            decorateSQLWithLimitOffset(  #1076 (line in Coconut source)
                ctx.conn.connNoLimit, parts.limit, parts.offset, sql),  #1077 (line in Coconut source)
            values),  #1079 (line in Coconut source)
        *clause(" ", " ", parts.locks)])  #1081 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select_sql)  #1050 (line in Coconut source)


def _parenthesized(before: str, renders: _coconut.typing.Sequence[Render], after: str) -> Render:  #1085 (line in Coconut source)
    """Renders with something around them, or nothing if there aren't any."""  #1086 (line in Coconut source)
    return lambda ctx: _around(before, _all_of(", ", renders)(ctx), after) if renders else ("", [])  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parenthesized)  #1085 (line in Coconut source)


def _conditions(conds: _coconut.typing.Sequence[SqlExpr[bool]]) -> T.List[Render]:  #1090 (line in Coconut source)
    return [conds[0].render,] if len(conds) == 1 else list(map(_in_parens, conds))  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditions)  #1090 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1094 (line in Coconut source)

@_coconut_tco  #1094 (line in Coconut source)
def _run_query(  #1094 (line in Coconut source)
    query: SqlQuery[_coconut_typevar_A_4],  #1095 (line in Coconut source)
    used: frozenset[str]=frozenset()) -> (_coconut.typing.Tuple[_coconut_typevar_A_4,  #1096 (line in Coconut source)
    _Parts]):  #1097 (line in Coconut source)
    return _coconut_tail_call_of(runState)(asState(query), _Parts(used=used))  #1097 (line in Coconut source)


# Queries in queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_query)  #1094 (line in Coconut source)


def _leaves(x: T.Any) -> T.List[T.Any]:  #1103 (line in Coconut source)
    return ([leaf for y in x for leaf in _leaves(y)] if type(x) in (tuple, list) else [x,])  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #1103 (line in Coconut source)


def _labels(result: T.Any) -> T.List[(_coconut.typing.Tuple[str, Render])]:  #1108 (line in Coconut source)
    """The columns of a query that's a table of another, and what they're called there."""  #1109 (line in Coconut source)
    return [  #1110 (line in Coconut source)
        (f"v{i}_{name}" if name else f"v{i}", render)  #1111 (line in Coconut source)
        for i, leaf in enumerate(_leaves(result), 1)  #1112 (line in Coconut source)
        for name, render in _columns(leaf)]  #1113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #1108 (line in Coconut source)


@_coconut_tco  #1117 (line in Coconut source)
def _refs_to(table_name: str, x: T.Any, start: int=1) -> T.Any:  #1117 (line in Coconut source)
    """The results of a query that's a table, to the one around it."""  #1118 (line in Coconut source)
    while True:  #1117 (line in Coconut source)
        _coconut_case_match_to_1 = x  #1118 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #1120 (line in Coconut source)
        if TYPE_CHECKING:  #1120 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1120 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut.unmatched  #1120 (line in Coconut source)
            ref = _coconut.unmatched  #1120 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_1, EntityRef):  #1120 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_case_match_to_1  #1120 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1120 (line in Coconut source)
        if _coconut_case_match_check_1:  #1120 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #1120 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1120 (line in Coconut source)
            return EntityRef(  #1120 (line in Coconut source)
                ref._entity, table_name, f"v{start}_", ref._nullable)  #1121 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1123 (line in Coconut source)
            if TYPE_CHECKING:  #1123 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1123 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut.unmatched  #1123 (line in Coconut source)
                expr = _coconut.unmatched  #1123 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_1, SqlExpr):  #1123 (line in Coconut source)
                _coconut_match_set_name_expr = _coconut_case_match_to_1  #1123 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1123 (line in Coconut source)
            if _coconut_case_match_check_1:  #1123 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #1123 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1123 (line in Coconut source)
                return SqlExpr(  #1123 (line in Coconut source)
                    _column(table_name, f"v{start}"), expr.tp)  #1124 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #1126 (line in Coconut source)
            if TYPE_CHECKING:  #1126 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1126 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1126 (line in Coconut source)
            if _coconut_case_match_check_1 and not (type(x) in (tuple, list)):  #1126 (line in Coconut source)
                _coconut_case_match_check_1 = False  #1126 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #1126 (line in Coconut source)
                if TYPE_CHECKING:  #1126 (line in Coconut source)
                    assert type(x) in (tuple, list)  #1126 (line in Coconut source)
                return tuple(  #1126 (line in Coconut source)
                    (_refs_to(table_name, y, n)  #1127 (line in Coconut source)
                    for n, y in zip(scan((_coconut.operator.add), [len(_leaves(y)) for y in x], start), x)))  #1128 (line in Coconut source)
        try:  #1130 (line in Coconut source)
            _coconut_tre_check_0 = _refs_to is _coconut_recursive_func_1  #1130 (line in Coconut source)
        except _coconut.NameError:  #1130 (line in Coconut source)
            _coconut_tre_check_0 = False  #1130 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #1130 (line in Coconut source)
            (table_name, x, start,) = (table_name, val(x), start,)  #1130 (line in Coconut source)
            continue  #1130 (line in Coconut source)
        else:  #1130 (line in Coconut source)
            return _coconut_tail_call_of(_refs_to)(table_name, val(x), start)  #1130 (line in Coconut source)
        return None  #1117 (line in Coconut source)


_coconut_recursive_func_1 = _refs_to  #1117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs_to)  #1117 (line in Coconut source)


def _named(columns: T.List[(_coconut.typing.Tuple[str, Render])]) -> T.List[Render]:  #1133 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #1134 (line in Coconut source)
        if TYPE_CHECKING:  #1134 (line in Coconut source)
            label = render = _coconut.typing.cast(_coconut.typing.Any, None)  #1140 (line in Coconut source)
        else:  #1134 (line in Coconut source)
            try: label = _coconut_lambda_locals_0['label'] if 'label' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #1134 (line in Coconut source)
            except _coconut.NameError: pass  #1134 (line in Coconut source)
            try: render = _coconut_lambda_locals_0['render'] if 'render' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #1134 (line in Coconut source)
            except _coconut.NameError: pass  #1134 (line in Coconut source)
        @_coconut_tco  #1134 (line in Coconut source)
        def _coconut_lambda_4(ctx: Context) -> Clause:  #1136 (line in Coconut source)
            return _coconut_tail_call_of(_around)(  #1136 (line in Coconut source)
                        "", render(ctx), f" AS {ctx.conn.connEscape(label)}")  #1137 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #1134 (line in Coconut source)
                lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1136 (line in Coconut source)




        return _coconut_lambda_4  #1134 (line in Coconut source)
    return [(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #1134 (line in Coconut source)
        (lambda: (lambda: label, lambda: render, )))) for label, render in columns]  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #1133 (line in Coconut source)


class SetOperation(_coconut.NamedTuple("SetOperation", [("op", 'str'), ("left", 'T.Any'), ("right", 'T.Any')])):  #1144 (line in Coconut source)
    """
    data SqlSetOperation a
    -- the results of two queries, together
    """  #1148 (line in Coconut source)


    __slots__ = ()  #1144 (line in Coconut source)
    _coconut_is_data = True  #1144 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #1144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1144 (line in Coconut source)
    def __eq__(self, other):  #1144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1144 (line in Coconut source)
    def __hash__(self):  #1144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1144 (line in Coconut source)
    if not TYPE_CHECKING:  #1144 (line in Coconut source)
        op: str  #1144 (line in Coconut source)
        left: T.Any  #1144 (line in Coconut source)
        right: T.Any  #1144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #1144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #1144 (line in Coconut source)

def union_(a: T.Any, b: T.Any) -> SetOperation:  #1151 (line in Coconut source)
    """
    union_ :: Union_ a => a
    -- from_(union_(query1, query2)): the results of either, each of them once
    """  #1155 (line in Coconut source)
    return SetOperation("UNION", a, b)  #1156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #1151 (line in Coconut source)


def unionAll_(a: T.Any, b: T.Any) -> SetOperation:  #1159 (line in Coconut source)
    """
    unionAll_ :: UnionAll_ a => a
    -- the results of both, even those that are the same
    """  #1163 (line in Coconut source)
    return SetOperation("UNION ALL", a, b)  #1164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll_)  #1159 (line in Coconut source)


def except_(a: T.Any, b: T.Any) -> SetOperation:  #1167 (line in Coconut source)
    """
    except_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    -- the results of the first that aren't results of the second
    """  #1171 (line in Coconut source)
    return SetOperation("EXCEPT", a, b)  #1172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #1167 (line in Coconut source)


def intersect_(a: T.Any, b: T.Any) -> SetOperation:  #1175 (line in Coconut source)
    """
    intersect_ :: (ToSqlSetOperation a a', ToSqlSetOperation b a') => a -> b -> SqlSetOperation a'
    """  #1178 (line in Coconut source)
    return SetOperation("INTERSECT", a, b)  #1179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect_)  #1175 (line in Coconut source)


if TYPE_CHECKING:  #1182 (line in Coconut source)
    @_coconut_tco  #1182 (line in Coconut source)
    def _inner_query(source: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1182 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1182 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1185 (line in Coconut source)
        if _coconut.is_instance(source, _coconut_case_instance_7):  #1185 (line in Coconut source)
            _coconut_case_source_4 = source  #1185 (line in Coconut source)
            return state(lambda outer: _inner_select(_coconut_case_source_4, outer))  #1185 (line in Coconut source)
        if _coconut.isinstance(source, SetOperation):  #1186 (line in Coconut source)
            op = source.op  #1186 (line in Coconut source)
            a = source.left  #1186 (line in Coconut source)
            b = source.right  #1188 (line in Coconut source)
            @_coconut_tco  #1186 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1186 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
                if TYPE_CHECKING:  #1186 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #1186 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut.unmatched  #1186 (line in Coconut source)
                    result = _coconut.unmatched  #1186 (line in Coconut source)
                    left = _coconut.unmatched  #1186 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1186 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1186 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1186 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #1186 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2)):  #1186 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_40[0]  #1186 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_40[1]  #1186 (line in Coconut source)
                if _coconut_match_kwargs:  #1186 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                result = _coconut_match_set_name_result  #1186 (line in Coconut source)
                left = _coconut_match_set_name_left  #1186 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #1186 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1186 (line in Coconut source)
                if TYPE_CHECKING:  #1186 (line in Coconut source)
                    _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1188 (line in Coconut source)
                else:  #1186 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1186 (line in Coconut source)
                    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
                        if TYPE_CHECKING:  #1186 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut.unmatched  #1186 (line in Coconut source)
                            right = _coconut.unmatched  #1188 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1188 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1186 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #1186 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[0]  #1186 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2)):  #1186 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_41[1]  #1186 (line in Coconut source)
                        if _coconut_match_kwargs:  #1186 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                        right = _coconut_match_set_name_right  #1186 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1186 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1186 (line in Coconut source)
                        return (result, _all_of(f" {op} ", [left, right]))  #1188 (line in Coconut source)

                return _coconut_tail_call_of(_operand(b).__fmap__)(  #1187 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #1188 (line in Coconut source)

            return _operand(a).__bind__(_coconut_lambda_5)  #1186 (line in Coconut source)
        raise TypeError(f"not a query: {source!r}")  #1192 (line in Coconut source)


else:  #1182 (line in Coconut source)
    @_coconut_tco  #1182 (line in Coconut source)
    @_coconut_match_params('0 source', {"source": 'T.Any', "return": 'SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]'})  #1182 (line in Coconut source)
    def _inner_query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1182 (line in Coconut source)
        """The results of a query in another, and how it's written, with names for its columns."""  #1182 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #1182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1182 (line in Coconut source)
        if not _coconut_match_check_7:  #1185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1185 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1185 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, _QUERIES):  #1185 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_42  #1185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1185 (line in Coconut source)
                        _coconut_match_check_7 = True  #1185 (line in Coconut source)
            if _coconut_match_check_7:  #1185 (line in Coconut source)
                source = _coconut_match_set_name_source  #1185 (line in Coconut source)

                return _coconut_tail_call_of(state)(lambda outer: _inner_select(source, outer))  #1185 (line in Coconut source)

        if not _coconut_match_check_7:  #1186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1186 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #1186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SetOperation):  #1186 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is SetOperation and _coconut.len(_coconut_match_temp_43) == 3 else _coconut_match_data_fields(_coconut_match_temp_43, SetOperation, 'SetOperation', 3)  #1186 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #1186 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_44[0]  #1186 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_44[1]  #1186 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_44[2]  #1186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1186 (line in Coconut source)
                            _coconut_match_check_7 = True  #1186 (line in Coconut source)
            if _coconut_match_check_7:  #1186 (line in Coconut source)
                op = _coconut_match_set_name_op  #1186 (line in Coconut source)
                a = _coconut_match_set_name_a  #1186 (line in Coconut source)
                b = _coconut_match_set_name_b  #1186 (line in Coconut source)

                @_coconut_tco  #1186 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1186 (line in Coconut source)
                def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
                    if TYPE_CHECKING:  #1186 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut.unmatched  #1186 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut.unmatched  #1186 (line in Coconut source)
                        result = _coconut.unmatched  #1186 (line in Coconut source)
                        left = _coconut.unmatched  #1186 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1186 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1186 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1186 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #1186 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2)):  #1186 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_40[0]  #1186 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_40[1]  #1186 (line in Coconut source)
                    if _coconut_match_kwargs:  #1186 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, left))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1186 (line in Coconut source)
                    left = _coconut_match_set_name_left  #1186 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #1186 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1186 (line in Coconut source)
                    if TYPE_CHECKING:  #1186 (line in Coconut source)
                        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1188 (line in Coconut source)
                    else:  #1186 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #1186 (line in Coconut source)
                        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
                            if TYPE_CHECKING:  #1186 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut.unmatched  #1186 (line in Coconut source)
                                right = _coconut.unmatched  #1188 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1188 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1186 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #1186 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_args[0]  #1186 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2)):  #1186 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_41[1]  #1186 (line in Coconut source)
                            if _coconut_match_kwargs:  #1186 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, right))', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)
                            right = _coconut_match_set_name_right  #1186 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #1186 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1186 (line in Coconut source)
                            return (result, _all_of(f" {op} ", [left, right]))  #1188 (line in Coconut source)

                    return _coconut_tail_call_of(_operand(b).__fmap__)(  #1187 (line in Coconut source)
                            ((lambda _coconut_lambda_arg_0: ([((result, _all_of(f" {op} ", [left, right]))) for [_coconut_wildcard, right] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #1188 (line in Coconut source)

                return _coconut_tail_call_of(_operand(a).__bind__)(_coconut_lambda_5)  #1186 (line in Coconut source)

        if not _coconut_match_check_7:  #1191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #1191 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #1191 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_45  #1191 (line in Coconut source)
                if not _coconut_match_kwargs:  #1191 (line in Coconut source)
                    _coconut_match_check_7 = True  #1191 (line in Coconut source)
            if _coconut_match_check_7:  #1191 (line in Coconut source)
                source = _coconut_match_set_name_source  #1191 (line in Coconut source)

                raise TypeError(f"not a query: {source!r}")  #1192 (line in Coconut source)



        if _coconut_match_check_7 is False:  #1182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inner_query', _coconut_match_args, _coconut_match_kwargs)  #1182 (line in Coconut source)




def _inner_select(query: SqlQuery[T.Any], outer: _Parts) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, Render]), _Parts]):  #1195 (line in Coconut source)
    result, parts = _run_query(query, outer.used)  #1196 (line in Coconut source)
    return (  #1197 (line in Coconut source)
        (result, _partial(_select_sql, parts, _named(_labels(result)))),  #1198 (line in Coconut source)
        outer._replace(used=parts.used))  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner_select)  #1195 (line in Coconut source)


@_coconut_tco  #1203 (line in Coconut source)
def _operand(query: T.Any) -> SqlQuery[(_coconut.typing.Tuple[T.Any, Render])]:  #1203 (line in Coconut source)
    """Part of a compound query, which in SQLite can't be compound, or have an order or a limit, unless it's in another."""  #1204 (line in Coconut source)
    if TYPE_CHECKING:  #1205 (line in Coconut source)
        _coconut_lambda_7 = (  #1206 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #1205 (line in Coconut source)
            (result, render)  #1206 (line in Coconut source)
            if _is_simple(query)  #1207 (line in Coconut source)
            else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1208 (line in Coconut source)
            [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1205 (line in Coconut source)
    else:  #1205 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1205 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1205 (line in Coconut source)
            if TYPE_CHECKING:  #1205 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #1205 (line in Coconut source)
                _coconut_match_set_name_render = _coconut.unmatched  #1205 (line in Coconut source)
                result = _coconut.unmatched  #1205 (line in Coconut source)
                render = _coconut.unmatched  #1205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1206 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1205 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1205 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_args[0]  #1205 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #1205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1205 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_46[0]  #1205 (line in Coconut source)
            _coconut_match_set_name_render = _coconut_match_temp_46[1]  #1205 (line in Coconut source)
            if _coconut_match_kwargs:  #1205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1205 (line in Coconut source)
            result = _coconut_match_set_name_result  #1205 (line in Coconut source)
            render = _coconut_match_set_name_render  #1205 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1205 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, render))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1205 (line in Coconut source)
            return ((result, render)  #1206 (line in Coconut source)
                if _is_simple(query)  #1207 (line in Coconut source)
                else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))  #1208 (line in Coconut source)

    return _coconut_tail_call_of(_inner_query(query).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #1205 (line in Coconut source)
        (result, render)  #1206 (line in Coconut source)
        if _is_simple(query)  #1207 (line in Coconut source)
        else (result, (lambda ctx: _around("SELECT * FROM (", render(ctx), ")"))))) for  #1208 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #1205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operand)  #1203 (line in Coconut source)


def _is_simple(query: T.Any) -> bool:  #1212 (line in Coconut source)
    if (_coconut.isinstance)(query, SetOperation):  #1213 (line in Coconut source)
        return False  #1214 (line in Coconut source)
    parts = _run_query(query)[1]  #1215 (line in Coconut source)
    return not (parts.order_by or parts.limit or parts.offset or parts.ctes)  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple)  #1212 (line in Coconut source)


def selectQuery(query: T.Any) -> From:  #1219 (line in Coconut source)
    """
    selectQuery :: SqlSelect a r => SqlQuery a -> From a
    -- a query (or several, with union_) as something to select from, which
    --  from_ does by itself
    """  #1224 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #1225 (line in Coconut source)
        if TYPE_CHECKING:  #1225 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1225 (line in Coconut source)
        else:  #1225 (line in Coconut source)
            try: name = _coconut_lambda_locals_1['name'] if 'name' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #1225 (line in Coconut source)
            except _coconut.NameError: pass  #1225 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1225 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1225 (line in Coconut source)
            if TYPE_CHECKING:  #1225 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #1225 (line in Coconut source)
                _coconut_match_set_name_render = _coconut.unmatched  #1225 (line in Coconut source)
                result = _coconut.unmatched  #1225 (line in Coconut source)
                render = _coconut.unmatched  #1225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1225 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1225 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1225 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_args[0]  #1225 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_47) == 2)):  #1225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1225 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_47[0]  #1225 (line in Coconut source)
            _coconut_match_set_name_render = _coconut_match_temp_47[1]  #1225 (line in Coconut source)
            if _coconut_match_kwargs:  #1225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1225 (line in Coconut source)
            result = _coconut_match_set_name_result  #1225 (line in Coconut source)
            render = _coconut_match_set_name_render  #1225 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #1225 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, render))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1225 (line in Coconut source)
            def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #1225 (line in Coconut source)
                if TYPE_CHECKING:  #1225 (line in Coconut source)
                    name = _coconut.typing.cast(_coconut.typing.Any, None)  #1225 (line in Coconut source)
                else:  #1225 (line in Coconut source)
                    try: name = _coconut_lambda_locals_2['name'] if 'name' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #1225 (line in Coconut source)
                    except _coconut.NameError: pass  #1225 (line in Coconut source)
                @_coconut_tco  #1225 (line in Coconut source)
                def _coconut_lambda_9(ctx: Context):  #1229 (line in Coconut source)
                    return _coconut_tail_call_of(_around)(  #1229 (line in Coconut source)
                                    "(", render(ctx), f") AS {ctx.conn.connEscape(name)}")  #1230 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None,  #1225 (line in Coconut source)
                            lambda: {"Context": lambda: Context})  #1229 (line in Coconut source)




                return _coconut_lambda_9  #1225 (line in Coconut source)

            return (((_refs_to(name, result),),  #1227 (line in Coconut source)
                    (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or  #1228 (line in Coconut source)
                (lambda: (lambda: name, ))))))  #1225 (line in Coconut source)


        return _coconut_lambda_8  #1225 (line in Coconut source)
    return From(_new_name("q").__bind__(lambda name: _inner_query(query).__fmap__(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #1225 (line in Coconut source)
            (lambda: (lambda: name, ))))))  #1227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectQuery)  #1219 (line in Coconut source)


def _cte(name: str, result: T.Any) -> From:  #1237 (line in Coconut source)
    """A table that's defined with WITH, each use of which has a name of its own."""  #1238 (line in Coconut source)
    return From(_new_name(name).__fmap__(lambda alias: (  #1239 (line in Coconut source)
        (_refs_to(alias, result),),  #1240 (line in Coconut source)
        (lambda ctx: (f"{ctx.conn.connEscape(name)} AS {ctx.conn.connEscape(alias)}", [])))))  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cte)  #1237 (line in Coconut source)


@_coconut_tco  #1245 (line in Coconut source)
def _define(name: str, render: Render, hint: str="") -> SqlQuery[Unit]:  #1245 (line in Coconut source)
    @_coconut_tco  #1246 (line in Coconut source)
    def _coconut_lambda_10(ctx: Context):  #1249 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1249 (line in Coconut source)
                        f"{ctx.conn.connEscape(name)} AS {hint}(", render(ctx), ")")  #1250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None,  #1246 (line in Coconut source)
                lambda: {"Context": lambda: Context})  #1249 (line in Coconut source)



    return _coconut_tail_call_of(_add)(  #1246 (line in Coconut source)
        ctes=(  #1247 (line in Coconut source)
            (_coconut_lambda_10),))  #1248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define)  #1245 (line in Coconut source)


@_coconut_tco  #1257 (line in Coconut source)
def with_(query: T.Any) -> SqlQuery[From]:  #1257 (line in Coconut source)
    """
    with :: SqlQuery a -> SqlQuery (From a)
    -- a query whose results can be used several times:
    --  adults = await with_(adults_query)
    --  p, q = await from_(adults `crossJoin` adults)
    """  #1263 (line in Coconut source)
    return _coconut_tail_call_of(_with)(query)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #1257 (line in Coconut source)


@_coconut_tco  #1267 (line in Coconut source)
def _with(query: T.Any, hint: str="") -> SqlQuery[From]:  #1267 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #1268 (line in Coconut source)
        if TYPE_CHECKING:  #1268 (line in Coconut source)
            name = _coconut.typing.cast(_coconut.typing.Any, None)  #1268 (line in Coconut source)
        else:  #1268 (line in Coconut source)
            try: name = _coconut_lambda_locals_3['name'] if 'name' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #1268 (line in Coconut source)
            except _coconut.NameError: pass  #1268 (line in Coconut source)
        if TYPE_CHECKING:  #1268 (line in Coconut source)
            _coconut_lambda_11 = (  #1269 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #1268 (line in Coconut source)
                _define(name, render, hint).__fmap__(lambda _: _cte(name, result)))) for  #1269 (line in Coconut source)
                [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1268 (line in Coconut source)
        else:  #1268 (line in Coconut source)
            @_coconut_tco  #1268 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1268 (line in Coconut source)
            def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1268 (line in Coconut source)
                if TYPE_CHECKING:  #1268 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #1268 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut.unmatched  #1268 (line in Coconut source)
                    result = _coconut.unmatched  #1268 (line in Coconut source)
                    render = _coconut.unmatched  #1268 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1269 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1268 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1268 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1268 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #1268 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2)):  #1268 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1268 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_48[0]  #1268 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_temp_48[1]  #1268 (line in Coconut source)
                if _coconut_match_kwargs:  #1268 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, render))', _coconut_match_args, _coconut_match_kwargs)  #1268 (line in Coconut source)
                result = _coconut_match_set_name_result  #1268 (line in Coconut source)
                render = _coconut_match_set_name_render  #1268 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #1268 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, render))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1268 (line in Coconut source)
                return _coconut_tail_call_of(_define(name, render, hint).__fmap__)(lambda _: _cte(name, result))  #1269 (line in Coconut source)

        return _coconut_lambda_11  #1268 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: _inner_query(query).__bind__(((lambda _coconut_lambda_arg_0: ([((  #1268 (line in Coconut source)
        _define(name, render, hint).__fmap__(lambda _: _cte(name, result)))) for  #1269 (line in Coconut source)
        [result, render] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, ))))))  #1268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1267 (line in Coconut source)


@_coconut_tco  #1273 (line in Coconut source)
def withRecursive(  #1273 (line in Coconut source)
    base: SqlQuery[T.Any],  #1274 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], SetOperation],  #1275 (line in Coconut source)
    step: _coconut.typing.Callable[[From], SqlQuery[T.Any]]  #1276 (line in Coconut source)
    ) -> SqlQuery[From]:  #1277 (line in Coconut source)
    """
    withRecursive :: UnionKind kind => SqlQuery a -> kind -> (From a -> SqlQuery a) -> SqlQuery (From a)
    -- a query that also uses its own results:
    --  numbers = await withRecursive(one, unionAll_, numbers => ...)
    """  #1282 (line in Coconut source)
    return _coconut_tail_call_of(_new_name("cte").__bind__)(lambda name: (  #1283 (line in Coconut source)
        _inner_query(combine(base, step(_cte(name, _run_query(base)[0])))).__bind__(  #1284 (line in Coconut source)
            _coconut_partial(_define_recursive, name))))  #1285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecursive)  #1273 (line in Coconut source)


@_coconut_tco  #1290 (line in Coconut source)
def _define_recursive(name: str, query: (_coconut.typing.Tuple[T.Any, Render])) -> SqlQuery[From]:  #1290 (line in Coconut source)
    result, render = query  #1291 (line in Coconut source)
    mark: SqlQuery[Unit] = modify(((lambda _coconut_obj: _coconut_obj._replace(recursive=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", recursive=True)))  #1292 (line in Coconut source)
    return _coconut_tail_call_of(((seqM)(_define(name, render), mark)).__fmap__)(lambda _: _cte(name, result))  #1293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define_recursive)  #1290 (line in Coconut source)


def _subquery(  #1296 (line in Coconut source)
    query: SqlQuery[T.Any],  #1297 (line in Coconut source)
    tp: T.Any,  #1298 (line in Coconut source)
    change: _coconut.typing.Callable[[_Parts], _Parts]=ident  #1299 (line in Coconut source)
    ) -> SqlExpr[T.Any]:  #1300 (line in Coconut source)
    """A query as a value."""  #1301 (line in Coconut source)

    @_coconut_tco  #1303 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1303 (line in Coconut source)
        result, parts = _run_query(query, ctx.used)  #1304 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1305 (line in Coconut source)
            "(",  #1306 (line in Coconut source)
            _select_sql(change(parts), [column for _, column in _columns(result)], ctx),  #1307 (line in Coconut source)
            ")")  #1308 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1303 (line in Coconut source)


    return SqlExpr(render, tp)  #1311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subquery)  #1296 (line in Coconut source)


def _result_type(query: SqlQuery[T.Any]) -> T.Any:  #1314 (line in Coconut source)
    result = _run_query(query)[0]  #1315 (line in Coconut source)
    return result.tp if (_coconut.isinstance)(result, SqlExpr) else T.Any  #1316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_type)  #1314 (line in Coconut source)


@_coconut_tco  #1319 (line in Coconut source)
def subSelect(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[Maybe[T.Any]]:  #1319 (line in Coconut source)
    """
    subSelect :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value (Maybe a))
    -- the first result of a query, as a value
    """  #1323 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _maybe_type(_result_type(query)), ((lambda _coconut_obj: _coconut_obj._replace(limit=1)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", limit=1)))  #1324 (line in Coconut source)


#: subSelectMaybe :: PersistField a => SqlQuery (SqlExpr (Value (Maybe a))) -> SqlExpr (Value (Maybe a))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelect)  #1319 (line in Coconut source)


subSelectMaybe = subSelect  #1328 (line in Coconut source)


@_coconut_tco  #1331 (line in Coconut source)
def subSelectCount(query: SqlQuery[T.Any]) -> SqlExpr[int]:  #1331 (line in Coconut source)
    """
    subSelectCount :: (Num a, PersistField a) => SqlQuery ignored -> SqlExpr (Value a)
    -- how many results a query has
    """  #1335 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query.__fmap__(const(countRows)), int)  #1336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectCount)  #1331 (line in Coconut source)


@_coconut_tco  #1339 (line in Coconut source)
def subSelectUnsafe(query: SqlQuery[SqlExpr[T.Any]]) -> SqlExpr[T.Any]:  #1339 (line in Coconut source)
    """
    subSelectUnsafe :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (Value a)
    -- subSelect of a query that has exactly one result
    """  #1343 (line in Coconut source)
    return _coconut_tail_call_of(_subquery)(query, _result_type(query))  #1344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSelectUnsafe)  #1339 (line in Coconut source)


def exists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1347 (line in Coconut source)
    """
    exists :: SqlQuery () -> SqlExpr (Value Bool)
    -- whether a query has any results
    """  #1351 (line in Coconut source)
    found = _subquery(query.__fmap__(const(unsafeSqlValue("1"))), bool)  #1352 (line in Coconut source)
    return SqlExpr(lambda ctx: _around("EXISTS ", found.render(ctx), ""), bool)  #1353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #1347 (line in Coconut source)


@_coconut_tco  #1356 (line in Coconut source)
def notExists(query: SqlQuery[T.Any]) -> SqlExpr[bool]:  #1356 (line in Coconut source)
    """
    notExists :: SqlQuery () -> SqlExpr (Value Bool)
    """  #1359 (line in Coconut source)
    return _coconut_tail_call_of(not_)(exists(query))  #1360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notExists)  #1356 (line in Coconut source)


class ValueList(_coconut.NamedTuple("ValueList", [("render", 'Render'), ("is_empty", 'bool')])):  #1363 (line in Coconut source)
    """
    newtype ValueList a
    -- what can be on the right of in_: a list, or a query
    """  #1367 (line in Coconut source)


    __slots__ = ()  #1363 (line in Coconut source)
    _coconut_is_data = True  #1363 (line in Coconut source)
    __match_args__ = ('render', 'is_empty')  #1363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1363 (line in Coconut source)
    def __eq__(self, other):  #1363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1363 (line in Coconut source)
    def __hash__(self):  #1363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1363 (line in Coconut source)
    if not TYPE_CHECKING:  #1363 (line in Coconut source)
        render: Render  #1363 (line in Coconut source)
        is_empty: bool  #1363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, is_empty,) = _coconut.data_field_getters(2)  #1363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1363 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'is_empty'))  #1363 (line in Coconut source)

def valList(xs: _coconut.typing.Sequence[T.Any]) -> ValueList:  #1370 (line in Coconut source)
    """
    valList :: PersistField typ => [typ] -> SqlExpr (ValueList typ)
    -- (in_ also takes a list itself)
    """  #1374 (line in Coconut source)
    values = list(map(toPersistValue, xs))  #1375 (line in Coconut source)
    return ValueList(lambda _: (f"({', '.join(['?' for _coconut_comp__ in values])})", values), not values)  #1376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valList)  #1370 (line in Coconut source)


def justList(xs: ValueList) -> ValueList:  #1379 (line in Coconut source)
    """
    justList :: SqlExpr (ValueList typ) -> SqlExpr (ValueList (Maybe typ))
    """  #1382 (line in Coconut source)
    return xs  #1383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justList)  #1379 (line in Coconut source)


def subList_select(query: SqlQuery[SqlExpr[T.Any]]) -> ValueList:  #1386 (line in Coconut source)
    """
    subList_select :: PersistField a => SqlQuery (SqlExpr (Value a)) -> SqlExpr (ValueList a)
    -- the results of a query (in_ also takes a query itself)
    """  #1390 (line in Coconut source)
    return ValueList(_subquery(query, T.Any).render, False)  #1391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subList_select)  #1386 (line in Coconut source)


if TYPE_CHECKING:  #1394 (line in Coconut source)
    @_coconut_tco  #1394 (line in Coconut source)
    def _value_list(xs: T.Any) -> ValueList:  #1394 (line in Coconut source)

        if _coconut.isinstance(xs, ValueList):  #1396 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1396 (line in Coconut source)
            return _coconut_case_xs_0  #1396 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_QUERIES, _coconut.typing.cast(_QUERIES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1397 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_8):  #1397 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1397 (line in Coconut source)
            return subList_select(_coconut_case_xs_1)  #1397 (line in Coconut source)
        return valList(list(xs))  #1398 (line in Coconut source)


else:  #1394 (line in Coconut source)
    @_coconut_tco  #1394 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'ValueList'})  #1394 (line in Coconut source)
    def _value_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1394 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1394 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1394 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1394 (line in Coconut source)
        if not _coconut_match_check_8:  #1396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1396 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1396 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1396 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_49, ValueList):  #1396 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #1396 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1396 (line in Coconut source)
                        _coconut_match_check_8 = True  #1396 (line in Coconut source)
            if _coconut_match_check_8:  #1396 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1396 (line in Coconut source)

                return xs  #1396 (line in Coconut source)

        if not _coconut_match_check_8:  #1397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1397 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1397 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1397 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_50, _QUERIES):  #1397 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_50  #1397 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1397 (line in Coconut source)
                        _coconut_match_check_8 = True  #1397 (line in Coconut source)
            if _coconut_match_check_8:  #1397 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1397 (line in Coconut source)

                return _coconut_tail_call_of(subList_select)(xs)  #1397 (line in Coconut source)

        if not _coconut_match_check_8:  #1398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1398 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #1398 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #1398 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_51  #1398 (line in Coconut source)
                if not _coconut_match_kwargs:  #1398 (line in Coconut source)
                    _coconut_match_check_8 = True  #1398 (line in Coconut source)
            if _coconut_match_check_8:  #1398 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1398 (line in Coconut source)

                return _coconut_tail_call_of(valList)(list(xs))  #1398 (line in Coconut source)



        if _coconut_match_check_8 is False:  #1394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_list', _coconut_match_args, _coconut_match_kwargs)  #1394 (line in Coconut source)




@_coconut_tco  #1401 (line in Coconut source)
def _membership(op: str, x: T.Any, xs: T.Any, if_empty: str) -> SqlExpr[bool]:  #1401 (line in Coconut source)
    found = _value_list(xs)  #1402 (line in Coconut source)
    if found.is_empty:  #1403 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSqlValue)(if_empty, bool)  #1403 (line in Coconut source)
    return (SqlExpr(_all_of("", [_in_parens(_expr(x)), _raw(op), found.render]), bool, False))  #1404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_membership)  #1401 (line in Coconut source)


@_coconut_tco  #1408 (line in Coconut source)
def in_(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1408 (line in Coconut source)
    """
    in_ :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x <-. xs is the same
    """  #1412 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" IN ", x, xs, "(0=1)")  #1413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_)  #1408 (line in Coconut source)


@_coconut_tco  #1416 (line in Coconut source)
def notIn(x: T.Any, xs: T.Any) -> SqlExpr[bool]:  #1416 (line in Coconut source)
    """
    notIn :: PersistField typ => SqlExpr (Value typ) -> SqlExpr (ValueList typ) -> SqlExpr (Value Bool)
    -- x /<-. xs is the same
    """  #1420 (line in Coconut source)
    return _coconut_tail_call_of(_membership)(" NOT IN ", x, xs, "(1=1)")  #1421 (line in Coconut source)


# Running queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notIn)  #1416 (line in Coconut source)


def _select(query: SqlQuery[T.Any]) -> (_coconut.typing.Tuple[RowType, _coconut.typing.Callable[[SqlBackend], Clause]]):  #1427 (line in Coconut source)
    """How to read a query's results, and its SQL."""  #1428 (line in Coconut source)
    result, parts = _run_query(query)  #1429 (line in Coconut source)
    columns = [column for _, column in _columns(result)]  #1430 (line in Coconut source)
    # (nothing, a unit, has no columns, but there's still a row for each)
    rows = _row_type(result) if columns else RowType(1, (), const(Right(())))  #1432 (line in Coconut source)
    return (rows, lambda conn: _select_sql(parts, columns, Context(conn, frozenset())))  #1433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #1427 (line in Coconut source)


@_coconut_tco  #1436 (line in Coconut source)
def select(query: SqlQuery[T.Any]) -> SqlPersistT[T.List[T.Any]]:  #1436 (line in Coconut source)
    """
    select :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m [r]
    -- the results of a query, where a table is an Entity, and an expression
    --  is its value (without Haskell's Value around it)
    """  #1441 (line in Coconut source)
    rows, sql = _select(query)  #1442 (line in Coconut source)
    return _coconut_tail_call_of(queryRows)(rows.parser, sql)  #1443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #1436 (line in Coconut source)


@_coconut_tco  #1446 (line in Coconut source)
def selectOne(query: SqlQuery[T.Any]) -> SqlPersistT[Maybe[T.Any]]:  #1446 (line in Coconut source)
    """
    selectOne :: (SqlSelect a r, MonadIO m) => SqlQuery a -> ReaderT SqlBackend m (Maybe r)
    -- the first result
    """  #1450 (line in Coconut source)
    return _coconut_tail_call_of(select(query.__bind__(lambda result: limit(1).__fmap__(const(result)))).__fmap__)(  #1451 (line in Coconut source)
        lambda rows: Just(rows[0]) if rows else nothing)  #1452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectOne)  #1446 (line in Coconut source)


@_coconut_tco  #1456 (line in Coconut source)
def selectSource(query: SqlQuery[T.Any]) -> ConduitT[T.Any, T.Any, Unit]:  #1456 (line in Coconut source)
    """
    selectSource :: (SqlSelect a r, MonadResource m) => SqlQuery a -> ConduitT () r (ReaderT SqlBackend m) ()
    -- each result, as it's needed
    """  #1460 (line in Coconut source)
    rows, sql = _select(query)  #1461 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(rows.parser, sql)  #1462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectSource)  #1456 (line in Coconut source)


@_coconut_tco  #1465 (line in Coconut source)
def renderQuerySelect(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1465 (line in Coconut source)
    """
    renderQuerySelect :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    -- the SQL of a query, and its parameters
    """  #1469 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_select(query)[1](conn)))  #1470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQuerySelect)  #1465 (line in Coconut source)


@_coconut_tco  #1473 (line in Coconut source)
def _affected(sql: _coconut.typing.Callable[[SqlBackend], Clause]) -> SqlPersistT[int]:  #1473 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #1473 (line in Coconut source)
        lambda conn: _execute(conn, *sql(conn)))  #1474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_affected)  #1473 (line in Coconut source)


@_coconut_tco  #1478 (line in Coconut source)
def _changed_table(render: Render, parts: _Parts, conn: SqlBackend) -> Clause:  #1478 (line in Coconut source)
    """The table and conditions of a DELETE or UPDATE."""  #1479 (line in Coconut source)
    ctx = Context(conn, parts.used)  #1480 (line in Coconut source)
    conds = (  #1481 (line in Coconut source)
        [_around(" WHERE ", _all_of(" AND ", _conditions(parts.where_))(ctx), ""),]  #1482 (line in Coconut source)
        if parts.where_  #1483 (line in Coconut source)
        else [])  #1484 (line in Coconut source)
    return _coconut_tail_call_of(_joined)("", [render(ctx), *conds])  #1486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_table)  #1478 (line in Coconut source)


@_coconut_tco  #1489 (line in Coconut source)
def delete(query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1489 (line in Coconut source)
    """
    delete :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m ()
    -- the rows of the one table that the query is from, which where_ is true of
    """  #1493 (line in Coconut source)
    return _coconut_tail_call_of(deleteCount(query).__fmap__)(const(()))  #1494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #1489 (line in Coconut source)


@_coconut_tco  #1497 (line in Coconut source)
def deleteCount(query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1497 (line in Coconut source)
    """
    deleteCount :: MonadIO m => SqlQuery () -> ReaderT SqlBackend m Int64
    """  #1500 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_delete_sql, query))  #1501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCount)  #1497 (line in Coconut source)


@_coconut_tco  #1504 (line in Coconut source)
def _delete_sql(query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1504 (line in Coconut source)
    parts = _run_query(query)[1]  #1505 (line in Coconut source)
    if len(parts.from_) != 1:  #1506 (line in Coconut source)
        raise ValueError(f"delete needs a query from one table, not {len(parts.from_)}")  #1507 (line in Coconut source)
    return _coconut_tail_call_of(_around)("DELETE FROM ", _changed_table(parts.from_[0], parts, conn), "")  #1508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_sql)  #1504 (line in Coconut source)


@_coconut_tco  #1511 (line in Coconut source)
def renderQueryDelete(query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1511 (line in Coconut source)
    """
    renderQueryDelete :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1514 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_delete_sql(query, conn)))  #1515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryDelete)  #1511 (line in Coconut source)


@_coconut_tco  #1518 (line in Coconut source)
def set_(ref: EntityRef[T.Any], updates: _coconut.typing.Sequence[Update[T.Any]]) -> SqlQuery[Unit]:  #1518 (line in Coconut source)
    """
    set :: PersistEntity val => SqlExpr (Entity val) -> [SqlExpr (Entity val) -> SqlExpr Update] -> SqlQuery ()
    -- the changes of update: set_(p, [P.name =. "Ann", P.age +=. 1]), whose
    --  values can be expressions too
    """  #1523 (line in Coconut source)
    return _coconut_tail_call_of(_add)(sets=tuple(updates))  #1524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #1518 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #1527 (line in Coconut source)

@_coconut_tco  #1534 (line in Coconut source)
def update(  #1527 (line in Coconut source)
    entity: type[_coconut_typevar_R_3],  #1528 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_3]], SqlQuery[T.Any]]  #1529 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #1530 (line in Coconut source)
    """
    update :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m ()
    -- update(Person, p => set_(p, [P.age =. 18]) `seqM` where_(p.age <. 18))
    """  #1534 (line in Coconut source)
    return _coconut_tail_call_of(updateCount(entity, changes).__fmap__)(const(()))  #1535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1527 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #1538 (line in Coconut source)

@_coconut_tco  #1544 (line in Coconut source)
def updateCount(  #1538 (line in Coconut source)
    entity: type[_coconut_typevar_R_4],  #1539 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_4]], SqlQuery[T.Any]]  #1540 (line in Coconut source)
    ) -> SqlPersistT[int]:  #1541 (line in Coconut source)
    """
    updateCount :: (MonadIO m, PersistEntity val) => (SqlExpr (Entity val) -> SqlQuery ()) -> ReaderT SqlBackend m Int64
    """  #1544 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_update_sql, entity, changes))  #1545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCount)  #1538 (line in Coconut source)


@_coconut_tco  #1548 (line in Coconut source)
def _update_sql(  #1548 (line in Coconut source)
    entity: T.Any,  #1549 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[T.Any]], SqlQuery[T.Any]],  #1550 (line in Coconut source)
    conn: SqlBackend  #1551 (line in Coconut source)
    ) -> Clause:  #1552 (line in Coconut source)
    name = entityDef(entity).entityDB  #1553 (line in Coconut source)
    parts = _run_query(changes(EntityRef(entity, name)), frozenset([name,]))[1]  #1554 (line in Coconut source)
    if not parts.sets:  #1555 (line in Coconut source)
        raise ValueError("update needs a set_, which says what changes")  #1556 (line in Coconut source)
    sets = _all_of(", ", [_set_sql(change) for change in parts.sets])  #1557 (line in Coconut source)
    @_coconut_tco  #1558 (line in Coconut source)
    def _coconut_lambda_12(ctx: Context):  #1559 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1559 (line in Coconut source)
                f"UPDATE {conn.connEscape(name)} SET ", sets(ctx), "")  #1560 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None,  #1558 (line in Coconut source)
        lambda: {"Context": lambda: Context})  #1559 (line in Coconut source)



    table_and_sets = (_coconut_lambda_12)  #1558 (line in Coconut source)
    return _coconut_tail_call_of(_changed_table)(table_and_sets, parts, conn)  #1563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_sql)  #1548 (line in Coconut source)


def _set_sql(change: Update[T.Any], table_name: str="") -> Render:  #1566 (line in Coconut source)
    """A change of a column, whose old value may need the table's name before it."""  #1567 (line in Coconut source)
    name = persistFieldDef(change.updateField).fieldDB  #1568 (line in Coconut source)

    @_coconut_tco  #1570 (line in Coconut source)
    def render(ctx: Context) -> Clause:  #1570 (line in Coconut source)
        column = ctx.conn.connEscape(name)  #1571 (line in Coconut source)
        old = f"{ctx.conn.connEscape(table_name)}.{column}" if table_name else column  #1572 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #1573 (line in Coconut source)
            f"{column} = {_operator_before(change.updateUpdate, old)}",  #1574 (line in Coconut source)
            _in_parens(_expr(change.updateValue))(ctx),  #1575 (line in Coconut source)
            "")  #1576 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"Context": lambda: Context, "Clause": lambda: Clause})  #1570 (line in Coconut source)


    return render  #1579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_sql)  #1566 (line in Coconut source)


if TYPE_CHECKING:  #1582 (line in Coconut source)
    def _operator_before(op: PersistUpdate, column: str) -> str:  #1582 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1582 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Assign, 0)[0] or Assign) or _coconut.isinstance(op, _coconut.unhandled_data_type(Add, 0)[0] or Add) or _coconut.isinstance(op, _coconut.unhandled_data_type(Subtract, 0)[0] or Subtract) or _coconut.isinstance(op, _coconut.unhandled_data_type(Multiply, 0)[0] or Multiply) or _coconut.isinstance(op, _coconut.unhandled_data_type(Divide, 0)[0] or Divide):  #1582 (line in Coconut source)
                pass  #1582 (line in Coconut source)
            else:  #1582 (line in Coconut source)
                _coconut.match_must_be_total(op)  #1582 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1584 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Add, 'Add', 0)  # type: _coconut_matched_fields  #1585 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1586 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1587 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1588 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Assign, _coconut.typing.cast(Assign, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1584 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_9):  #1584 (line in Coconut source)
            return ""  #1584 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Add, _coconut.typing.cast(Add, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1585 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_10):  #1585 (line in Coconut source)
            return column + " + "  #1585 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Subtract, _coconut.typing.cast(Subtract, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1586 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_11):  #1586 (line in Coconut source)
            return column + " - "  #1586 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Multiply, _coconut.typing.cast(Multiply, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1587 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_12):  #1587 (line in Coconut source)
            return column + " * "  #1587 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Divide, _coconut.typing.cast(Divide, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1588 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_13):  #1588 (line in Coconut source)
            return column + " / "  #1588 (line in Coconut source)


        raise _coconut.NotImplementedError  #1582 (line in Coconut source)
else:  #1582 (line in Coconut source)
    @_coconut_match_params('1 op, column', {"op": 'PersistUpdate', "column": 'str', "return": 'str'})  #1582 (line in Coconut source)
    def _operator_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1582 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #1582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1582 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1582 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1582 (line in Coconut source)
        if not _coconut_match_check_9:  #1584 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1584 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #1584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Assign if TYPE_CHECKING or _coconut_type(Assign) is _coconut_type else _coconut_checkable(Assign)):  #1584 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Assign, 'Assign', 0)  # type: _coconut_matched_fields  #1584 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #1584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1584 (line in Coconut source)
                            _coconut_match_check_9 = True  #1584 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #1584 (line in Coconut source)
                        _coconut_match_check_9 = None  #1584 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_52, Assign, 'Assign', 0, ())  #1584 (line in Coconut source)
            if _coconut_match_check_9:  #1584 (line in Coconut source)

                return ""  #1584 (line in Coconut source)

        if not _coconut_match_check_9:  #1585 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1585 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1585 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #1585 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1585 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Add if TYPE_CHECKING or _coconut_type(Add) is _coconut_type else _coconut_checkable(Add)):  #1585 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, Add, 'Add', 0)  # type: _coconut_matched_fields  #1585 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_55  #1585 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #1585 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1585 (line in Coconut source)
                            _coconut_match_check_9 = True  #1585 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #1585 (line in Coconut source)
                        _coconut_match_check_9 = None  #1585 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_54, Add, 'Add', 0, ())  #1585 (line in Coconut source)
            if _coconut_match_check_9:  #1585 (line in Coconut source)
                column = _coconut_match_set_name_column  #1585 (line in Coconut source)

                return column + " + "  #1585 (line in Coconut source)

        if not _coconut_match_check_9:  #1586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1586 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1586 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #1586 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1586 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Subtract if TYPE_CHECKING or _coconut_type(Subtract) is _coconut_type else _coconut_checkable(Subtract)):  #1586 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Subtract, 'Subtract', 0)  # type: _coconut_matched_fields  #1586 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_58  #1586 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #1586 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1586 (line in Coconut source)
                            _coconut_match_check_9 = True  #1586 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #1586 (line in Coconut source)
                        _coconut_match_check_9 = None  #1586 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_57, Subtract, 'Subtract', 0, ())  #1586 (line in Coconut source)
            if _coconut_match_check_9:  #1586 (line in Coconut source)
                column = _coconut_match_set_name_column  #1586 (line in Coconut source)

                return column + " - "  #1586 (line in Coconut source)

        if not _coconut_match_check_9:  #1587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1587 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1587 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #1587 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Multiply if TYPE_CHECKING or _coconut_type(Multiply) is _coconut_type else _coconut_checkable(Multiply)):  #1587 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Multiply, 'Multiply', 0)  # type: _coconut_matched_fields  #1587 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_61  #1587 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #1587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1587 (line in Coconut source)
                            _coconut_match_check_9 = True  #1587 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #1587 (line in Coconut source)
                        _coconut_match_check_9 = None  #1587 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_60, Multiply, 'Multiply', 0, ())  #1587 (line in Coconut source)
            if _coconut_match_check_9:  #1587 (line in Coconut source)
                column = _coconut_match_set_name_column  #1587 (line in Coconut source)

                return column + " * "  #1587 (line in Coconut source)

        if not _coconut_match_check_9:  #1588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("column" in _coconut_match_kwargs)):  #1588 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #1588 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("column")  #1588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Divide if TYPE_CHECKING or _coconut_type(Divide) is _coconut_type else _coconut_checkable(Divide)):  #1588 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, Divide, 'Divide', 0)  # type: _coconut_matched_fields  #1588 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_64  #1588 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #1588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1588 (line in Coconut source)
                            _coconut_match_check_9 = True  #1588 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #1588 (line in Coconut source)
                        _coconut_match_check_9 = None  #1588 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_63, Divide, 'Divide', 0, ())  #1588 (line in Coconut source)
            if _coconut_match_check_9:  #1588 (line in Coconut source)
                column = _coconut_match_set_name_column  #1588 (line in Coconut source)

                return column + " / "  #1588 (line in Coconut source)



        if not _coconut_match_check_9:  #1582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operator_before', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_1)  #1582 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #1591 (line in Coconut source)

@_coconut_tco  #1597 (line in Coconut source)
def renderQueryUpdate(  #1591 (line in Coconut source)
    entity: type[_coconut_typevar_R_5],  #1592 (line in Coconut source)
    changes: _coconut.typing.Callable[[EntityRef[_coconut_typevar_R_5]], SqlQuery[T.Any]]  #1593 (line in Coconut source)
    ) -> SqlPersistT[Clause]:  #1594 (line in Coconut source)
    """
    renderQueryUpdate :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1597 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_update_sql(entity, changes, conn)))  #1598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryUpdate)  #1591 (line in Coconut source)


@_coconut_tco  #1601 (line in Coconut source)
def insertSelect(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Unit]:  #1601 (line in Coconut source)
    """
    insertSelect :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m ()
    -- a row for each result of a query, which has a value for each field:
    --  a query with "return pure((p.name, 0))", where Haskell has
    --  return (Score <# (p ^. PersonName) <&> val 0)
    """  #1607 (line in Coconut source)
    return _coconut_tail_call_of(insertSelectCount(entity, query).__fmap__)(const(()))  #1608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelect)  #1601 (line in Coconut source)


@_coconut_tco  #1611 (line in Coconut source)
def insertSelectCount(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[int]:  #1611 (line in Coconut source)
    """
    insertSelectCount :: (MonadIO m, PersistEntity a) => SqlQuery (SqlExpr (Insertion a)) -> ReaderT SqlBackend m Int64
    """  #1614 (line in Coconut source)
    return _coconut_tail_call_of(_affected)(_coconut_partial(_insert_sql, entity, query))  #1615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSelectCount)  #1611 (line in Coconut source)


@_coconut_tco  #1618 (line in Coconut source)
def _insert_sql(entity: T.Any, query: SqlQuery[T.Any], conn: SqlBackend) -> Clause:  #1618 (line in Coconut source)
    definition = entityDef(entity)  #1619 (line in Coconut source)
    rows, sql = _select(query)  #1620 (line in Coconut source)
    if rows.columns != len(definition.entityFields):  #1621 (line in Coconut source)
        raise ValueError(  #1622 (line in Coconut source)
            f"{entity.__name__} has {len(definition.entityFields)} fields, but the query has {rows.columns} columns")  #1623 (line in Coconut source)
    names = ", ".join(  #1625 (line in Coconut source)
        [conn.connEscape(field.fieldDB) for field in definition.entityFields])  #1626 (line in Coconut source)
    return _coconut_tail_call_of(_around)(  #1628 (line in Coconut source)
        f"INSERT INTO {conn.connEscape(definition.entityDB)}({names}) ", sql(conn), "")  #1629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #1618 (line in Coconut source)


@_coconut_tco  #1633 (line in Coconut source)
def renderQueryInsertInto(entity: T.Any, query: SqlQuery[T.Any]) -> SqlPersistT[Clause]:  #1633 (line in Coconut source)
    """
    renderQueryInsertInto :: (SqlSelect a r, Monad m) => SqlQuery a -> ReaderT SqlBackend m (Text, [PersistValue])
    """  #1636 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: IO.__pure__(_insert_sql(entity, query, conn)))  #1637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryInsertInto)  #1633 (line in Coconut source)


@_coconut_tco  #1640 (line in Coconut source)
def deleteKey(key: Key[T.Any]) -> SqlPersistT[Unit]:  #1640 (line in Coconut source)
    """
    deleteKey :: Key record -> ReaderT backend m ()
    -- persistent's delete
    """  #1644 (line in Coconut source)
    return _coconut_tail_call_of(_persistent_delete)(key)  #1645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteKey)  #1640 (line in Coconut source)


__all__ = [  #1648 (line in Coconut source)
    "Context",  #1649 (line in Coconut source)
    "SqlExpr",  #1650 (line in Coconut source)
    "EntityRef",  #1651 (line in Coconut source)
    "val",  #1652 (line in Coconut source)
    "valkey",  #1653 (line in Coconut source)
    "unsafeSqlValue",  #1654 (line in Coconut source)
    "unsafeSqlFunction",  #1655 (line in Coconut source)
    "unsafeSqlBinOp",  #1656 (line in Coconut source)
    "unsafeSqlCastAs",  #1657 (line in Coconut source)
    "not_",  #1658 (line in Coconut source)
    "between",  #1659 (line in Coconut source)
    "isNothing",  #1660 (line in Coconut source)
    "isNothing_",  #1661 (line in Coconut source)
    "just",  #1662 (line in Coconut source)
    "joinV",  #1663 (line in Coconut source)
    "withNonNull",  #1664 (line in Coconut source)
    "coalesce",  #1665 (line in Coconut source)
    "coalesceDefault",  #1666 (line in Coconut source)
    "countRows",  #1667 (line in Coconut source)
    "count",  #1668 (line in Coconut source)
    "countDistinct",  #1669 (line in Coconut source)
    "sum_",  #1670 (line in Coconut source)
    "min_",  #1671 (line in Coconut source)
    "max_",  #1672 (line in Coconut source)
    "avg_",  #1673 (line in Coconut source)
    "round_",  #1674 (line in Coconut source)
    "ceiling_",  #1675 (line in Coconut source)
    "floor_",  #1676 (line in Coconut source)
    "castNum",  #1677 (line in Coconut source)
    "castString",  #1678 (line in Coconut source)
    "lower_",  #1679 (line in Coconut source)
    "upper_",  #1680 (line in Coconut source)
    "trim_",  #1681 (line in Coconut source)
    "ltrim_",  #1682 (line in Coconut source)
    "rtrim_",  #1683 (line in Coconut source)
    "length_",  #1684 (line in Coconut source)
    "like",  #1685 (line in Coconut source)
    "ilike",  #1686 (line in Coconut source)
    "wild",  #1687 (line in Coconut source)
    "concat_",  #1688 (line in Coconut source)
    "when_",  #1689 (line in Coconut source)
    "else_",  #1690 (line in Coconut source)
    "case_",  #1691 (line in Coconut source)
    "where_",  #1692 (line in Coconut source)
    "groupBy",  #1693 (line in Coconut source)
    "groupBy_",  #1694 (line in Coconut source)
    "having",  #1695 (line in Coconut source)
    "OrderBy",  #1696 (line in Coconut source)
    "asc",  #1697 (line in Coconut source)
    "desc",  #1698 (line in Coconut source)
    "orderBy",  #1699 (line in Coconut source)
    "limit",  #1700 (line in Coconut source)
    "offset",  #1701 (line in Coconut source)
    "distinct",  #1702 (line in Coconut source)
    "OnLockedBehavior",  #1703 (line in Coconut source)
    "NoWait",  #1704 (line in Coconut source)
    "SkipLocked",  #1705 (line in Coconut source)
    "Wait",  #1706 (line in Coconut source)
    "LockingKind",  #1707 (line in Coconut source)
    "forUpdate",  #1708 (line in Coconut source)
    "forUpdateSkipLocked",  #1709 (line in Coconut source)
    "locking",  #1710 (line in Coconut source)
    "From",  #1711 (line in Coconut source)
    "Join",  #1712 (line in Coconut source)
    "OnClauseWithoutMatchingJoinException",  #1713 (line in Coconut source)
    "table",  #1714 (line in Coconut source)
    "from_",  #1715 (line in Coconut source)
    "innerJoin",  #1716 (line in Coconut source)
    "leftJoin",  #1717 (line in Coconut source)
    "rightJoin",  #1718 (line in Coconut source)
    "fullOuterJoin",  #1719 (line in Coconut source)
    "crossJoin",  #1720 (line in Coconut source)
    "innerJoinLateral",  #1721 (line in Coconut source)
    "leftJoinLateral",  #1722 (line in Coconut source)
    "crossJoinLateral",  #1723 (line in Coconut source)
    "on",  #1724 (line in Coconut source)
    "SetOperation",  #1725 (line in Coconut source)
    "union_",  #1726 (line in Coconut source)
    "unionAll_",  #1727 (line in Coconut source)
    "except_",  #1728 (line in Coconut source)
    "intersect_",  #1729 (line in Coconut source)
    "selectQuery",  #1730 (line in Coconut source)
    "with_",  #1731 (line in Coconut source)
    "withRecursive",  #1732 (line in Coconut source)
    "subSelect",  #1733 (line in Coconut source)
    "subSelectMaybe",  #1734 (line in Coconut source)
    "subSelectCount",  #1735 (line in Coconut source)
    "subSelectUnsafe",  #1736 (line in Coconut source)
    "exists",  #1737 (line in Coconut source)
    "notExists",  #1738 (line in Coconut source)
    "ValueList",  #1739 (line in Coconut source)
    "valList",  #1740 (line in Coconut source)
    "justList",  #1741 (line in Coconut source)
    "subList_select",  #1742 (line in Coconut source)
    "in_",  #1743 (line in Coconut source)
    "notIn",  #1744 (line in Coconut source)
    "select",  #1745 (line in Coconut source)
    "selectOne",  #1746 (line in Coconut source)
    "selectSource",  #1747 (line in Coconut source)
    "renderQuerySelect",  #1748 (line in Coconut source)
    "delete",  #1749 (line in Coconut source)
    "deleteCount",  #1750 (line in Coconut source)
    "renderQueryDelete",  #1751 (line in Coconut source)
    "set_",  #1752 (line in Coconut source)
    "update",  #1753 (line in Coconut source)
    "updateCount",  #1754 (line in Coconut source)
    "renderQueryUpdate",  #1755 (line in Coconut source)
    "insertSelect",  #1756 (line in Coconut source)
    "insertSelectCount",  #1757 (line in Coconut source)
    "renderQueryInsertInto",  #1758 (line in Coconut source)
    "deleteKey", "_coconut_op_U5e_U2e", "_coconut_op_U26_U26_U2e", "_coconut_op_U2b_U2e", "_coconut_op_U2d_U2e", "_coconut_op_U2a_U2e", "_coconut_op_U2f_U2e", "_coconut_op_U2b_U2b_U2e",  #1759 (line in Coconut source)
    "Clause",  #1767 (line in Coconut source)
    "Render",  #1768 (line in Coconut source)
    "SqlQuery"]  #1769 (line in Coconut source)
