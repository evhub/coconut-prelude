#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf0aceef2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Database/Persist/SqlBackend.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.SqlBackend: a connection to an SQL database, as what
Persistent needs to be able to do with it. Database.Persist.Sqlite makes ones
for SQLite; another database only needs a function that makes a SqlBackend.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Monad.Logger import LogFunc  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import ResourceT  #13 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #14 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #15 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.List[PersistValue]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.List[PersistValue]', _coconut.globals())  #19 (line in Coconut source)


#: type CautiousMigration = [(Bool, Sql)] -- statements, and whether each could lose data
if TYPE_CHECKING:  #22 (line in Coconut source)
    CautiousMigration = _coconut.TypeAliasType("CautiousMigration", 'T.List[(_coconut.typing.Tuple[bool, str])]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    CautiousMigration = _coconut_type_alias('CautiousMigration', 'T.List[(_coconut.typing.Tuple[bool, str])]', _coconut.globals())  #22 (line in Coconut source)



class _coconut_union_IsolationLevel(_coconut.union_base):  #25 (line in Coconut source)
    """
    data IsolationLevel = ReadUncommitted | ReadCommitted | RepeatableRead | Serializable
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadUncommitted], _coconut.typing.Type[ReadCommitted], _coconut.typing.Type[RepeatableRead], _coconut.typing.Type[Serializable]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IsolationLevel]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('ReadUncommitted', 'ReadCommitted', 'RepeatableRead', 'Serializable')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IsolationLevel = _coconut.class_named(_coconut_py_str('IsolationLevel'))(_coconut_union_IsolationLevel)  #25 (line in Coconut source)
class ReadUncommitted(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("ReadUncommitted", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class ReadCommitted(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("ReadCommitted", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class RepeatableRead(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("RepeatableRead", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Serializable(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("Serializable", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)



if TYPE_CHECKING:  #25 (line in Coconut source)
    IsolationLevel = ReadUncommitted | ReadCommitted | RepeatableRead | Serializable  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_IsolationLevel.__union_variants__ = (ReadUncommitted, ReadCommitted, RepeatableRead, Serializable)  #25 (line in Coconut source)
    _coconut_union_IsolationLevel.__union__ = _coconut_union_IsolationLevel  #25 (line in Coconut source)
    IsolationLevel = _coconut_union_IsolationLevel  #25 (line in Coconut source)

class _coconut_union_InsertSqlResult(_coconut.union_base):  #35 (line in Coconut source)
    """
    data InsertSqlResult = ISRSingle Text | ISRInsertGet Text Text
    -- how to insert a row and get its key: with one statement that gives it,
    --  or with one that doesn't and then a query for it
    """  #40 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ISRSingle], _coconut.typing.Type[ISRInsertGet]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InsertSqlResult]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('ISRSingle', 'ISRInsertGet')  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_InsertSqlResult = _coconut.class_named(_coconut_py_str('InsertSqlResult'))(_coconut_union_InsertSqlResult)  #35 (line in Coconut source)
class ISRSingle(_coconut_union_InsertSqlResult, _coconut.NamedTuple("ISRSingle", [("sql", 'str')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('sql',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        sql: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sql,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sql',))  #41 (line in Coconut source)
class ISRInsertGet(_coconut_union_InsertSqlResult, _coconut.NamedTuple("ISRInsertGet", [("sql", 'str'), ("query", 'str')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('sql', 'query')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        sql: str  #42 (line in Coconut source)
        query: str  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sql, query,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sql', 'query'))  #42 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    InsertSqlResult = ISRSingle | ISRInsertGet  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_InsertSqlResult.__union_variants__ = (ISRSingle, ISRInsertGet)  #35 (line in Coconut source)
    _coconut_union_InsertSqlResult.__union__ = _coconut_union_InsertSqlResult  #35 (line in Coconut source)
    InsertSqlResult = _coconut_union_InsertSqlResult  #35 (line in Coconut source)

class SqlBackend(_coconut.NamedTuple("SqlBackend", [("connExecute", '_coconut.typing.Callable[[str, _coconut.typing.Sequence[PersistValue]], IO[int]]'), ("connQuery", '_coconut.typing.Callable[[str, _coconut.typing.Sequence[PersistValue]], Acquire[T.Iterator[Row]]]'), ("connMigrateSql", '_coconut.typing.Callable[[EntityDef], IO[CautiousMigration]]'), ("connBegin", '_coconut.typing.Callable[[Maybe[IsolationLevel]], IO[Unit]]'), ("connCommit", 'IO[Unit]'), ("connRollback", 'IO[Unit]'), ("connClose", 'IO[Unit]'), ("connEscape", '_coconut.typing.Callable[[str], str]'), ("connInsertSql", '_coconut.typing.Callable[[EntityDef, str], InsertSqlResult]'), ("connOnConflict", 'bool'), ("connNoLimit", 'str'), ("connRDBMS", 'str'), ("connMaxParams", 'int'), ("connLogFunc", 'Maybe[LogFunc]'), ("connUnderlying", 'T.Any')])):  #45 (line in Coconut source)
    """
    data SqlBackend
    -- connExecute runs a statement, and says how many rows it changed;
    --  connQuery gives the rows of a query, one at a time; connInsertSql is
    --  given an INSERT without RETURNING; connOnConflict is whether there's
    --  ON CONFLICT, with DO UPDATE and RETURNING; connMaxParams is how many ?
    --  a statement can have; and connUnderlying is the connection itself
    """  #69 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('connExecute', 'connQuery', 'connMigrateSql', 'connBegin', 'connCommit', 'connRollback', 'connClose', 'connEscape', 'connInsertSql', 'connOnConflict', 'connNoLimit', 'connRDBMS', 'connMaxParams', 'connLogFunc', 'connUnderlying')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        connExecute: _coconut.typing.Callable[[str, _coconut.typing.Sequence[PersistValue]], IO[int]]  #45 (line in Coconut source)
        connQuery: _coconut.typing.Callable[[str, _coconut.typing.Sequence[PersistValue]], Acquire[T.Iterator[Row]]]  #45 (line in Coconut source)
        connMigrateSql: _coconut.typing.Callable[[EntityDef], IO[CautiousMigration]]  #45 (line in Coconut source)
        connBegin: _coconut.typing.Callable[[Maybe[IsolationLevel]], IO[Unit]]  #45 (line in Coconut source)
        connCommit: IO[Unit]  #45 (line in Coconut source)
        connRollback: IO[Unit]  #45 (line in Coconut source)
        connClose: IO[Unit]  #45 (line in Coconut source)
        connEscape: _coconut.typing.Callable[[str], str]  #45 (line in Coconut source)
        connInsertSql: _coconut.typing.Callable[[EntityDef, str], InsertSqlResult]  #45 (line in Coconut source)
        connOnConflict: bool  #45 (line in Coconut source)
        connNoLimit: str  #45 (line in Coconut source)
        connRDBMS: str  #45 (line in Coconut source)
        connMaxParams: int  #45 (line in Coconut source)
        connLogFunc: Maybe[LogFunc]  #45 (line in Coconut source)
        connUnderlying: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connExecute, connQuery, connMigrateSql, connBegin, connCommit, connRollback, connClose, connEscape, connInsertSql, connOnConflict, connNoLimit, connRDBMS, connMaxParams, connLogFunc, connUnderlying,) = _coconut.data_field_getters(15)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __repr__(self) -> str:  #70 (line in Coconut source)
        return f"<SqlBackend {self.connRDBMS}>"  #70 (line in Coconut source)


    #: type SqlPersistT = ReaderT SqlBackend -- actions on a database, which run in a ResourceT

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connExecute', 'connQuery', 'connMigrateSql', 'connBegin', 'connCommit', 'connRollback', 'connClose', 'connEscape', 'connInsertSql', 'connOnConflict', 'connNoLimit', 'connRDBMS', 'connMaxParams', 'connLogFunc', 'connUnderlying'))  #70 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    SqlPersistT = _coconut.TypeAliasType("SqlPersistT", 'ReaderT[SqlBackend, ResourceT, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    SqlPersistT = _coconut_type_alias('SqlPersistT', 'ReaderT[SqlBackend, ResourceT, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #74 (line in Coconut source)



@_coconut_tco  #77 (line in Coconut source)
def setConnLogFunc(logFunc: LogFunc, backend: SqlBackend) -> SqlBackend:  #77 (line in Coconut source)
    """
    -- logs each statement with logFunc, as debugging messages from "SQL"
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(backend._replace)(connLogFunc=Just(logFunc))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConnLogFunc)  #77 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "IsolationLevel",  #85 (line in Coconut source)
    "InsertSqlResult",  #86 (line in Coconut source)
    "SqlBackend",  #87 (line in Coconut source)
    "setConnLogFunc",  #88 (line in Coconut source)
    "Row",  #89 (line in Coconut source)
    "CautiousMigration",  #90 (line in Coconut source)
    "SqlPersistT",  #91 (line in Coconut source)
    "ReadUncommitted",  #92 (line in Coconut source)
    "ReadCommitted",  #93 (line in Coconut source)
    "RepeatableRead",  #94 (line in Coconut source)
    "Serializable",  #95 (line in Coconut source)
    "ISRSingle",  #96 (line in Coconut source)
    "ISRInsertGet"]  #97 (line in Coconut source)
