#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc105a225

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Database/Persist/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Types: entities (the data types that are the tables of a
database), their keys and fields, and what a query's filters and options are.

    @entity(unique=[("email",)])
    data Person(name: str, email: str, age: Maybe[int])

    @entity(onDelete={"author": Cascade()})
    data BlogPost(title: str, author: Key[Person])

A data type can be an entity without the decorator, which is only for what
the types of its fields don't say.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.show import showsPrec  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlType  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValue  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import sqlType  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #19 (line in Coconut source)
from prelude.util import field_types  #28 (line in Coconut source)
from prelude.util import type_parts  #28 (line in Coconut source)


# Keys and entities:


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Key(_coconut.typing.Tuple['type[_coconut_typevar_R_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
        __match_args__ = ('entity', 'unKey')  #34 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_0]', unKey: 'T.Any'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_0]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def unKey(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Key(_coconut.typing.NamedTuple("Key", [("entity", 'type[_coconut_typevar_R_0]'), ("unKey", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Key(_coconut_data_fields_Key[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
    """
    data Key record -- PersonId, and its constructor PersonKey, are Key[Person] and Key(Person, 1)
    -- which row of an entity's table something is. Of an entity whose primary
    --  key is several of its fields, it has a tuple of them
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('entity', 'unKey')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        entity: type[_coconut_typevar_R_0]  #34 (line in Coconut source)
        unKey: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, unKey,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, _KeyShown(self))  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return f"Key({self.entity.__name__}, {self.unKey!r})"  #42 (line in Coconut source)


    def __str__(self) -> str:  #44 (line in Coconut source)
        return str(self.unKey)  #44 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #46 (line in Coconut source)
        return self.unKey < other.unKey  #46 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #48 (line in Coconut source)
        return self.unKey <= other.unKey  #48 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #50 (line in Coconut source)
        return self.unKey > other.unKey  #50 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #52 (line in Coconut source)
        return self.unKey >= other.unKey  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #54 (line in Coconut source)
        _coconut_where_values_0 = keyToValues(self)  #56 (line in Coconut source)

        if len(_coconut_where_values_0) == 1:  #55 (line in Coconut source)
            return _coconut_where_values_0[0]  #55 (line in Coconut source)
        return _coconut_tail_call_of(PersistList)(tuple(_coconut_where_values_0))  #55 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __fromPersistValue__(  #59 (line in Coconut source)
        value: PersistValue,  #60 (line in Coconut source)
        entity: T.Any  #61 (line in Coconut source)
        ) -> Either[str, Key[T.Any]]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(keyFromValues)(  #63 (line in Coconut source)
            entity, list(value.values) if (isinstance)(value, PersistList) else [value,])  #64 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __sqlType__(entity: T.Any) -> SqlType:  #68 (line in Coconut source)
        _coconut_where_key_types_0 = _key_types(entity)  #70 (line in Coconut source)

        return _coconut_tail_call_of(sqlType)(_coconut_where_key_types_0[0] if len(_coconut_where_key_types_0) == 1 else list)  #69 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #72 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #73 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.unKey)  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def __parseJSON__(value: T.Any, entity: T.Any) -> Either[str, Key[T.Any]]:  #77 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #78 (line in Coconut source)
        key_types = _key_types(entity)  #79 (line in Coconut source)
        tp: T.Any = key_types[0] if len(key_types) == 1 else T.Tuple[tuple(key_types)]  #80 (line in Coconut source)
        return _coconut_tail_call_of(either)(Left, lambda key: Right(Key(entity, key)), parseJSON(tp, value))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'unKey'))  #81 (line in Coconut source)

class _KeyShown():  #84 (line in Coconut source)
    """PersonKey 1, for show."""  #85 (line in Coconut source)

    def __init__(self, key: Key[T.Any]):  #87 (line in Coconut source)
        self.key = key  # NOQA (setting a new object's fields)  #88 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #90 (line in Coconut source)
        text = f"{self.key.entity.__name__}Key {showsPrec(11, self.key.unKey)('')}"  #91 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #95 (line in Coconut source)

def toSqlKey(entity: type[_coconut_typevar_R_1], n: int) -> Key[_coconut_typevar_R_1]:  #95 (line in Coconut source)
    """
    toSqlKey :: ToBackendKey SqlBackend record => Int64 -> Key record
    """  #98 (line in Coconut source)
    return Key(entity, n)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSqlKey)  #95 (line in Coconut source)


def fromSqlKey(key: Key[T.Any]) -> int:  #102 (line in Coconut source)
    """
    fromSqlKey :: ToBackendKey SqlBackend record => Key record -> Int64
    """  #105 (line in Coconut source)
    return key.unKey  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSqlKey)  #102 (line in Coconut source)


def _key_types(entity: T.Any) -> T.List[T.Any]:  #109 (line in Coconut source)
    return [field.fieldType for field in getEntityKeyFields(entityDef(entity))]  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_types)  #109 (line in Coconut source)


def keyToValues(key: Key[T.Any]) -> T.List[PersistValue]:  #113 (line in Coconut source)
    """
    keyToValues :: PersistEntity record => Key record -> [PersistValue]
    """  #116 (line in Coconut source)
    return list(  #117 (line in Coconut source)
        map(  #118 (line in Coconut source)
            toPersistValue,  #119 (line in Coconut source)
            key.unKey if len(_key_types(key.entity)) > 1 else (key.unKey,)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyToValues)  #113 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def keyFromValues(entity: type[_coconut_typevar_R_2], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, Key[_coconut_typevar_R_2]]:  #125 (line in Coconut source)
    """
    keyFromValues :: PersistEntity record => [PersistValue] -> Either Text (Key record)
    """  #128 (line in Coconut source)
    _coconut_where_key_types_1 = _key_types(entity)  #137 (line in Coconut source)
    _coconut_where_made_0 = (  #138 (line in Coconut source)
        fromPersistValue(_coconut_where_key_types_1[0], values[0])  #139 (line in Coconut source)
        if len(_coconut_where_key_types_1) == 1 == len(values)  #140 (line in Coconut source)
        else fromPersistValue(  #141 (line in Coconut source)
            T.cast(T.Any, T.Tuple[tuple(_coconut_where_key_types_1)]), PersistList(tuple(values))))  #142 (line in Coconut source)


    if len(_coconut_where_key_types_1) != len(values):  #133 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #130 (line in Coconut source)
                f"a key of {entity.__name__} has {len(_coconut_where_key_types_1)} columns, not {len(values)}")  #131 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #133 (line in Coconut source)
            Left, lambda key: Right(Key(entity, key)), _coconut_where_made_0)  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyFromValues)  #125 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.Tuple['Key[_coconut_typevar_R_3]', '_coconut_typevar_R_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_3]):  #147 (line in Coconut source)
        __match_args__ = ('entityKey', 'entityVal')  #147 (line in Coconut source)
        def __new__(cls, entityKey: 'Key[_coconut_typevar_R_3]', entityVal: '_coconut_typevar_R_3'):  #147 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def entityKey(self) -> 'Key[_coconut_typevar_R_3]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def entityVal(self) -> '_coconut_typevar_R_3':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.NamedTuple("Entity", [("entityKey", 'Key[_coconut_typevar_R_3]'), ("entityVal", '_coconut_typevar_R_3')]), _coconut.typing.Generic[_coconut_typevar_R_3]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class Entity(_coconut_data_fields_Entity[_coconut_typevar_R_3], _coconut.typing.Generic[_coconut_typevar_R_3]):  #147 (line in Coconut source)
    """
    data Entity record = Entity { entityKey :: Key record, entityVal :: record }
    -- a row of a table: which one, and what's in it
    """  #151 (line in Coconut source)

    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('entityKey', 'entityVal')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        entityKey: Key[_coconut_typevar_R_3]  #147 (line in Coconut source)
        entityVal: _coconut_typevar_R_3  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityKey, entityVal,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)

    @_coconut_tco  #153 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #153 (line in Coconut source)
        from prelude.Data.Aeson import Object  #154 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #154 (line in Coconut source)
        return _coconut_tail_call_of(Object)(  #155 (line in Coconut source)
            frozendict({"id": toJSON(self.entityKey)})  #156 (line in Coconut source)
            | T.cast(T.Any, toJSON(self.entityVal)).items)  #157 (line in Coconut source)


    @staticmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __parseJSON__(value: T.Any, record: T.Any) -> Either[str, Entity[T.Any]]:  #161 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #162 (line in Coconut source)
        from prelude.Data.Aeson import withObject  #162 (line in Coconut source)

        @_coconut_tco  #164 (line in Coconut source)
        def parse(items: T.Mapping[str, T.Any]) -> Either[str, Entity[T.Any]]:  #164 (line in Coconut source)
            if "id" not in items:  #165 (line in Coconut source)
                return _coconut_tail_call_of(Left)("key \"id\" not found")  #165 (line in Coconut source)
            return _coconut_tail_call_of((_and_then))(parseJSON(T.cast(T.Any, Key[record]), items["id"]),  #166 (line in Coconut source)
                    (lambda key: either(Left, _coconut_base_compose(_coconut_partial(Entity, key), (Right, 0, False)), parseJSON(record, value))))  #167 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either, "Entity": lambda: Entity})  #164 (line in Coconut source)


        return _coconut_tail_call_of(withObject)("Entity", parse, value)  #171 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityKey', 'entityVal'))  #171 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def _and_then(  #174 (line in Coconut source)
    result: Either[T.Any, T.Any],  #175 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]  #176 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #177 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, func, result)  #177 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #174 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #183 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.Tuple['type[_coconut_typevar_R_4]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #183 (line in Coconut source)
        __match_args__ = ('entity', 'name')  #183 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_4]', name: 'str') -> 'EntityField[_coconut_typevar_R_4, _coconut.typing.Any]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_4]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def name(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.NamedTuple("EntityField", [("entity", 'type[_coconut_typevar_R_4]'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #183 (line in Coconut source)
        __slots__ = ()  #183 (line in Coconut source)
class EntityField(_coconut_data_fields_EntityField[_coconut_typevar_R_4, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #183 (line in Coconut source)
    """
    data EntityField record typ -- PersonAge is entityFields(Person).age
    -- a field of an entity, for filters and updates
    """  #187 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('entity', 'name')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        entity: type[_coconut_typevar_R_4]  #183 (line in Coconut source)
        name: str  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, name,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #188 (line in Coconut source)
        def _coconut_lambda_0(rest: str) -> str:  #189 (line in Coconut source)
            return repr(self) + rest  #189 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #188 (line in Coconut source)
            lambda: {"str": lambda: str})  #189 (line in Coconut source)



        return (_coconut_lambda_0)  #188 (line in Coconut source)


    def __repr__(self) -> str:  #192 (line in Coconut source)
        return (self.entity.__name__ + self.name[:1].upper() + self.name[1:])  #193 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'name'))  #192 (line in Coconut source)

_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #197 (line in Coconut source)
class EntityFields(_coconut.typing.Generic[_coconut_typevar_R_5]):  #197 (line in Coconut source)
    """
    -- the fields of an entity, as attributes: with P = entityFields(Person),
    --  P.age is Haskell's PersonAge, and P.Id is PersonId
    """  #201 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_5]):  #203 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #204 (line in Coconut source)


    def __getattr__(self, name: str) -> EntityField[_coconut_typevar_R_5, T.Any]:  #206 (line in Coconut source)
        return EntityField(  #206 (line in Coconut source)
            self._entity, _checked_field(self._entity, name))  #207 (line in Coconut source)


    def __repr__(self) -> str:  #210 (line in Coconut source)
        return f"entityFields({self._entity.__name__})"  #210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #210 (line in Coconut source)

def _checked_field(entity: T.Any, name: str) -> str:  #213 (line in Coconut source)
    """A field's name, or an AttributeError if the entity has none with it."""  #214 (line in Coconut source)
    if name != "Id" and name not in entity._fields:  #215 (line in Coconut source)
        raise AttributeError(f"{entity.__name__} has no field {name!r}")  #216 (line in Coconut source)
    return name  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_field)  #213 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #220 (line in Coconut source)

def entityFields(entity: type[_coconut_typevar_R_6]) -> EntityFields[_coconut_typevar_R_6]:  #220 (line in Coconut source)
    """
    entityFields -- (not in Haskell, where each field has a constructor)
    -- entityFields(Person).age is Haskell's PersonAge
    """  #224 (line in Coconut source)
    return EntityFields(entity)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityFields)  #220 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #228 (line in Coconut source)

def persistIdField(entity: type[_coconut_typevar_R_7]) -> EntityField[_coconut_typevar_R_7, Key[_coconut_typevar_R_7]]:  #228 (line in Coconut source)
    """
    persistIdField :: EntityField record (Key record)
    """  #231 (line in Coconut source)
    return EntityField(entity, "Id")  #232 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistIdField)  #228 (line in Coconut source)


class _coconut_union_CascadeAction(_coconut.union_base):  #238 (line in Coconut source)
    """
    data CascadeAction = Cascade | Restrict | SetNull | SetDefault
    -- what happens to the rows that refer to one that's deleted, or whose key changes
    """  #242 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cascade], _coconut.typing.Type[Restrict], _coconut.typing.Type[SetNull], _coconut.typing.Type[SetDefault]], ...]]'  #238 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CascadeAction]]'  #238 (line in Coconut source)
    else:  #238 (line in Coconut source)
        _coconut_union_variants = ('Cascade', 'Restrict', 'SetNull', 'SetDefault')  #238 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CascadeAction'))(_coconut_union_CascadeAction)  #238 (line in Coconut source)
class Cascade(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Cascade", ()), _coconut.union_variant):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ()  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)

class Restrict(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Restrict", ()), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ()  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)

class SetNull(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetNull", ()), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ()  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

class SetDefault(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetDefault", ()), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ()  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)



if TYPE_CHECKING:  #238 (line in Coconut source)
    CascadeAction = Cascade | Restrict | SetNull | SetDefault  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    _coconut_union_CascadeAction.__union_variants__ = (Cascade, Restrict, SetNull, SetDefault)  #238 (line in Coconut source)
    _coconut_union_CascadeAction.__union__ = _coconut_union_CascadeAction  #238 (line in Coconut source)
    CascadeAction = _coconut_union_CascadeAction  #238 (line in Coconut source)

class FieldDef(_coconut.typing.NamedTuple("FieldDef", [("fieldHaskell", 'str'), ("fieldDB", 'str'), ("fieldType", 'T.Any'), ("fieldSqlType", 'SqlType'), ("fieldNullable", 'bool'), ("fieldDefault", 'Maybe[str]'), ("fieldReference", 'Maybe[T.Any]'), ("fieldOnDelete", 'Maybe[CascadeAction]'), ("fieldOnUpdate", 'Maybe[CascadeAction]')])):  #249 (line in Coconut source)
    """
    data FieldDef
    -- a column: its name here and in the database, its type, its default (as
    --  SQL), and the entity that it's a key of
    """  #264 (line in Coconut source)


    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        fieldHaskell: str  #249 (line in Coconut source)
        fieldDB: str  #249 (line in Coconut source)
        fieldType: T.Any  #249 (line in Coconut source)
        fieldSqlType: SqlType  #249 (line in Coconut source)
        fieldNullable: bool  #249 (line in Coconut source)
        fieldDefault: Maybe[str]  #249 (line in Coconut source)
        fieldReference: Maybe[T.Any]  #249 (line in Coconut source)
        fieldOnDelete: Maybe[CascadeAction]  #249 (line in Coconut source)
        fieldOnUpdate: Maybe[CascadeAction]  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldHaskell, fieldDB, fieldType, fieldSqlType, fieldNullable, fieldDefault, fieldReference, fieldOnDelete, fieldOnUpdate,) = _coconut.data_field_getters(9)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate'))  #249 (line in Coconut source)

class UniqueDef(_coconut.typing.NamedTuple("UniqueDef", [("uniqueHaskell", 'str'), ("uniqueDBName", 'str'), ("uniqueFields", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #267 (line in Coconut source)
    """
    data UniqueDef = UniqueDef
      { uniqueHaskell :: ConstraintNameHS, uniqueDBName :: ConstraintNameDB
      , uniqueFields :: NonEmpty (FieldNameHS, FieldNameDB), .. }
    """  #276 (line in Coconut source)


    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('uniqueHaskell', 'uniqueDBName', 'uniqueFields')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        uniqueHaskell: str  #267 (line in Coconut source)
        uniqueDBName: str  #267 (line in Coconut source)
        uniqueFields: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uniqueHaskell, uniqueDBName, uniqueFields,) = _coconut.data_field_getters(3)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uniqueHaskell', 'uniqueDBName', 'uniqueFields'))  #267 (line in Coconut source)

class EntityDef(_coconut.typing.NamedTuple("EntityDef", [("entityHaskell", 'T.Any'), ("entityDB", 'str'), ("entityId", 'Maybe[FieldDef]'), ("entityPrimary", 'T.Tuple[FieldDef, ...]'), ("entityFields", 'T.Tuple[FieldDef, ...]'), ("entityUniques", 'T.Tuple[UniqueDef, ...]'), ("entitySafeToRemove", 'T.Tuple[str, ...]')])):  #279 (line in Coconut source)
    """
    data EntityDef
    -- a table. Its key is either a column of its own, entityId, or the fields
    --  in entityPrimary
    """  #292 (line in Coconut source)


    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove')  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        entityHaskell: T.Any  #279 (line in Coconut source)
        entityDB: str  #279 (line in Coconut source)
        entityId: Maybe[FieldDef]  #279 (line in Coconut source)
        entityPrimary: T.Tuple[FieldDef, ...]  #279 (line in Coconut source)
        entityFields: T.Tuple[FieldDef, ...]  #279 (line in Coconut source)
        entityUniques: T.Tuple[UniqueDef, ...]  #279 (line in Coconut source)
        entitySafeToRemove: T.Tuple[str, ...]  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityHaskell, entityDB, entityId, entityPrimary, entityFields, entityUniques, entitySafeToRemove,) = _coconut.data_field_getters(7)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove'))  #279 (line in Coconut source)

_NONE: T.Mapping[str, T.Any] = frozendict()  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)


class _Settings(_coconut.typing.NamedTuple("_Settings", [("table", '_coconut.typing.Optional[str]'), ("columns", 'T.Mapping[str, str]'), ("unique", 'T.Any'), ("primary", '_coconut.typing.Sequence[str]'), ("idType", 'T.Any'), ("idColumn", 'str'), ("defaults", 'T.Mapping[str, str]'), ("sqlTypes", 'T.Mapping[str, SqlType]'), ("onDelete", 'T.Mapping[str, CascadeAction]'), ("onUpdate", 'T.Mapping[str, CascadeAction]'), ("noReference", '_coconut.typing.Sequence[str]'), ("safeToRemove", '_coconut.typing.Sequence[str]')])):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove')  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        table: _coconut.typing.Optional[str]  #298 (line in Coconut source)
        columns: T.Mapping[str, str]  #298 (line in Coconut source)
        unique: T.Any  #298 (line in Coconut source)
        primary: _coconut.typing.Sequence[str]  #298 (line in Coconut source)
        idType: T.Any  #298 (line in Coconut source)
        idColumn: str  #298 (line in Coconut source)
        defaults: T.Mapping[str, str]  #298 (line in Coconut source)
        sqlTypes: T.Mapping[str, SqlType]  #298 (line in Coconut source)
        onDelete: T.Mapping[str, CascadeAction]  #298 (line in Coconut source)
        onUpdate: T.Mapping[str, CascadeAction]  #298 (line in Coconut source)
        noReference: _coconut.typing.Sequence[str]  #298 (line in Coconut source)
        safeToRemove: _coconut.typing.Sequence[str]  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, columns, unique, primary, idType, idColumn, defaults, sqlTypes, onDelete, onUpdate, noReference, safeToRemove,) = _coconut.data_field_getters(12)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove'))  #298 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #314 (line in Coconut source)

def entity(*,  #314 (line in Coconut source)
    table: _coconut.typing.Optional[str]=None,  #316 (line in Coconut source)
    columns: T.Mapping[str, str]=_NONE,  #317 (line in Coconut source)
    unique: T.Any=(),  #318 (line in Coconut source)
    primary: _coconut.typing.Sequence[str]=(),  #319 (line in Coconut source)
    idType: T.Any=int,  #320 (line in Coconut source)
    idColumn: str="id",  #321 (line in Coconut source)
    defaults: T.Mapping[str, str]=_NONE,  #322 (line in Coconut source)
    sqlTypes: T.Mapping[str, SqlType]=_NONE,  #323 (line in Coconut source)
    onDelete: T.Mapping[str, CascadeAction]=_NONE,  #324 (line in Coconut source)
    onUpdate: T.Mapping[str, CascadeAction]=_NONE,  #325 (line in Coconut source)
    noReference: _coconut.typing.Sequence[str]=(),  #326 (line in Coconut source)
    safeToRemove: _coconut.typing.Sequence[str]=()) -> (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]):  #327 (line in Coconut source)
    """
    entity -- (what Haskell has a quasi-quoter for)
    -- a decorator that says how a data type is a table:
    --  table, columns     their names, if they aren't the usual ones: BlogPost
    --                     is blog_post, and its field authorId is author_id
    --  unique             fields whose values are different in every row, as
    --                     tuples of names: [("name",), ("street", "city")],
    --                     or {"UniqueName": ("name",)} to name them too
    --  primary            the fields that are its key, rather than an id
    --  idType, idColumn   an id that isn't an int, and another name for it
    --  defaults           what a column of the table has by default, in SQL
    --  sqlTypes           the types of columns, such as SqlOther("CITEXT")
    --  onDelete, onUpdate what happens to it, if the row that a Key refers to
    --                     is deleted, or changes its key
    --  noReference        fields that are Keys, but not foreign keys
    --  safeToRemove       columns that the type no longer has, and which
    --                     migrations can delete
    """  #346 (line in Coconut source)
    given = _Settings(  #347 (line in Coconut source)
        table,  #348 (line in Coconut source)
        columns,  #349 (line in Coconut source)
        unique,  #350 (line in Coconut source)
        primary,  #351 (line in Coconut source)
        idType,  #352 (line in Coconut source)
        idColumn,  #353 (line in Coconut source)
        defaults,  #354 (line in Coconut source)
        sqlTypes,  #355 (line in Coconut source)
        onDelete,  #356 (line in Coconut source)
        onUpdate,  #357 (line in Coconut source)
        noReference,  #358 (line in Coconut source)
        safeToRemove)  #359 (line in Coconut source)

    def set_on(tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #362 (line in Coconut source)
        cls: T.Any = tp  #363 (line in Coconut source)
        used = [*columns, *primary, *defaults, *sqlTypes, *onDelete, *onUpdate, *noReference] + (  #364 (line in Coconut source)
            (list)(  #368 (line in Coconut source)
            (flatten)(  #367 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((1)),  #366 (line in Coconut source)
            _unique_fields(unique)))))  #365 (line in Coconut source)
        unknown = sorted(  #370 (line in Coconut source)
            {name for name in used if name not in cls._fields and name != "Id"})  #371 (line in Coconut source)
        if unknown:  #373 (line in Coconut source)
            raise TypeError(f"{cls.__name__} has no field {unknown[0]!r}")  #374 (line in Coconut source)
        cls.__persistSettings__ = given  # NOQA (setting the class's attribute)  #375 (line in Coconut source)
        return tp  #376 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_on, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #362 (line in Coconut source)


    return set_on  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #314 (line in Coconut source)


def _unique_fields(unique: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Tuple[str, ...]])]:  #381 (line in Coconut source)
    return [(name, tuple(names)) for name, names in unique.items()] if (isinstance)(unique, T.Mapping) else ([(  #382 (line in Coconut source)
                "Unique" + "".join((name[:1].upper() + name[1:] for name in names)),  #385 (line in Coconut source)
                tuple(names))  #386 (line in Coconut source)
            for names in unique])  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_fields)  #381 (line in Coconut source)


_DEFAULT_SETTINGS = _Settings(None, {}, (), (), int, "id", {}, {}, {}, {}, (), ())  #393 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def toDatabaseName(name: str) -> str:  #396 (line in Coconut source)
    """
    psToDBName lowerCaseSettings :: Text -> Text
    -- toDatabaseName("BlogPost") == "blog_post"
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of("".join(("_" + c.lower() if c.isupper() else c for c in name)).lstrip)("_")  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDatabaseName)  #396 (line in Coconut source)


@memoize(None)  #404 (line in Coconut source)
def entityDef(entity: T.Any) -> EntityDef:  #405 (line in Coconut source)
    """
    entityDef :: PersistEntity record => proxy record -> EntityDef
    """  #408 (line in Coconut source)
    _coconut_where_given_0 = getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS)  #432 (line in Coconut source)
    _coconut_where_fields_0 = tuple(  #433 (line in Coconut source)
        (_field_def(_coconut_where_given_0, name, tp) for name, tp in field_types(entity).items()))  #434 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _coconut_lambda_1(name: str):  #436 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := _coconut_where_given_0.columns.get(name)) is None:  #436 (line in Coconut source)
            return _coconut_tail_call_of(toDatabaseName)(name)  #436 (line in Coconut source)
        return __coconut_none_coalesce_0__  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #436 (line in Coconut source)



    _coconut_where_column_0 = (_coconut_lambda_1)  #436 (line in Coconut source)


    return EntityDef(  #409 (line in Coconut source)
        entity,  #410 (line in Coconut source)
        (toDatabaseName(entity.__name__) if (__coconut_none_coalesce_1__ := _coconut_where_given_0.table) is None else __coconut_none_coalesce_1__),  #411 (line in Coconut source)
        nothing if _coconut_where_given_0.primary else Just(  #412 (line in Coconut source)
            _field_def(_coconut_where_given_0, "Id", _coconut_where_given_0.idType)._replace(fieldDB=_coconut_where_given_0.idColumn)),  #413 (line in Coconut source)
        tuple(  #415 (line in Coconut source)
            (field  #416 (line in Coconut source)
            for name in _coconut_where_given_0.primary  #417 (line in Coconut source)
            for field in  #418 (line in Coconut source)
            _coconut_where_fields_0 if field.fieldHaskell == name)),  #419 (line in Coconut source)
        _coconut_where_fields_0,  #421 (line in Coconut source)
        tuple(  #422 (line in Coconut source)
            (UniqueDef(  #423 (line in Coconut source)
                name,  #424 (line in Coconut source)
                toDatabaseName(name),  #425 (line in Coconut source)
                tuple(((field, _coconut_where_column_0(field)) for field in names)))  #426 (line in Coconut source)
            for name, names in _unique_fields(_coconut_where_given_0.unique))),  #428 (line in Coconut source)
        tuple(_coconut_where_given_0.safeToRemove))  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityDef)  #404 (line in Coconut source)


def _field_def(given: _Settings, name: str, tp: T.Any) -> FieldDef:  #439 (line in Coconut source)
    _coconut_where_inner_0 = _not_null(tp)  #454 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_where_inner_0)  #455 (line in Coconut source)


    return FieldDef(  #440 (line in Coconut source)
        name,  #441 (line in Coconut source)
        (toDatabaseName(name) if (__coconut_none_coalesce_2__ := given.columns.get(name)) is None else __coconut_none_coalesce_2__),  #442 (line in Coconut source)
        tp,  #443 (line in Coconut source)
        (sqlType(tp) if (__coconut_none_coalesce_3__ := given.sqlTypes.get(name)) is None else __coconut_none_coalesce_3__),  #444 (line in Coconut source)
        _coconut_where_inner_0 is not tp,  #445 (line in Coconut source)
        _maybe(given.defaults.get(name)),  #446 (line in Coconut source)
        Just(_coconut_where_args_0[0])  #447 (line in Coconut source)
        if _coconut_where_origin_0 is Key and name not in given.noReference and not _is_composite(  #448 (line in Coconut source)
            _coconut_where_args_0[0]  #449 (line in Coconut source)
        ) else nothing,  #450 (line in Coconut source)
        _maybe(given.onDelete.get(name)),  #451 (line in Coconut source)
        _maybe(given.onUpdate.get(name)))  #452 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_def)  #439 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[T.Any]) -> Maybe[T.Any]:  #458 (line in Coconut source)
    if x is None:  #458 (line in Coconut source)
        return nothing  #458 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #458 (line in Coconut source)


def _is_composite(entity: T.Any) -> bool:  #461 (line in Coconut source)
    return (len(getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS).primary) > 1)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_composite)  #461 (line in Coconut source)


def _not_null(tp: T.Any) -> T.Any:  #466 (line in Coconut source)
    """What a type that can be null is otherwise, or the type itself."""  #467 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #475 (line in Coconut source)


    return (  #468 (line in Coconut source)
        _coconut_where_args_1[0] if (_coconut_where_origin_1 is Maybe or _coconut_where_origin_1 is Just) and  #469 (line in Coconut source)
        _coconut_where_args_1 else T.Union[  #470 (line in Coconut source)
            tuple((arg for arg in _coconut_where_args_1 if arg is not type(None)))] if  #471 (line in Coconut source)
        _coconut_where_origin_1 is T.Union and type(None) in  #472 (line in Coconut source)
        _coconut_where_args_1 else tp)  #473 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_null)  #466 (line in Coconut source)


def getEntityKeyFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #478 (line in Coconut source)
    """
    getEntityKeyFields :: EntityDef -> NonEmpty FieldDef
    -- the columns that are its key
    """  #482 (line in Coconut source)
    _coconut_case_match_to_0 = definition.entityId  #483 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #484 (line in Coconut source)
    if TYPE_CHECKING:  #484 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #484 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #484 (line in Coconut source)
        field = _coconut_sentinel  #484 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #484 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #484 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_0[0]  #484 (line in Coconut source)
            _coconut_case_match_check_0 = True  #484 (line in Coconut source)
    if _coconut_case_match_check_0:  #484 (line in Coconut source)
        field = _coconut_match_set_name_field  #484 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #484 (line in Coconut source)
        return (field,)  #484 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #485 (line in Coconut source)
        if TYPE_CHECKING:  #485 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #485 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #485 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #485 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #485 (line in Coconut source)
                _coconut_case_match_check_0 = True  #485 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #485 (line in Coconut source)
            return definition.entityPrimary  #485 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #483 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #483 (line in Coconut source)
                _coconut.match_already_handled()  #483 (line in Coconut source)
            else:  #483 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #483 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #483 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntityKeyFields)  #478 (line in Coconut source)


def keyAndEntityFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #488 (line in Coconut source)
    """
    keyAndEntityFields :: EntityDef -> NonEmpty FieldDef
    -- all of the columns of a table, without those of a key that's some of its fields twice
    """  #492 (line in Coconut source)
    _coconut_case_match_to_1 = definition.entityId  #493 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #494 (line in Coconut source)
    if TYPE_CHECKING:  #494 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #494 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #494 (line in Coconut source)
        field = _coconut_sentinel  #494 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #494 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #494 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_2[0]  #494 (line in Coconut source)
            _coconut_case_match_check_1 = True  #494 (line in Coconut source)
    if _coconut_case_match_check_1:  #494 (line in Coconut source)
        field = _coconut_match_set_name_field  #494 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #494 (line in Coconut source)
        return (field, *definition.entityFields)  #494 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #495 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #495 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #495 (line in Coconut source)
                _coconut_case_match_check_1 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #495 (line in Coconut source)
            return definition.entityFields  #495 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #493 (line in Coconut source)
        if TYPE_CHECKING:  #493 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #493 (line in Coconut source)
                _coconut.match_already_handled()  #493 (line in Coconut source)
            else:  #493 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #493 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #493 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_1)  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyAndEntityFields)  #488 (line in Coconut source)


def persistFieldDef(field: EntityField[T.Any, T.Any]) -> FieldDef:  #498 (line in Coconut source)
    """
    persistFieldDef :: PersistEntity record => EntityField record typ -> FieldDef
    """  #501 (line in Coconut source)
    _coconut_where_columns_0 = keyAndEntityFields(entityDef(field.entity))  #503 (line in Coconut source)


    return next((found for found in _coconut_where_columns_0 if found.fieldHaskell == field.name))  #502 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFieldDef)  #498 (line in Coconut source)


def toPersistFields(record: T.Any) -> T.List[PersistValue]:  #506 (line in Coconut source)
    """
    toPersistFields :: PersistEntity record => record -> [PersistValue]
    """  #509 (line in Coconut source)
    return [toPersistValue(getattr(record, name)) for name in type(record)._fields]  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPersistFields)  #506 (line in Coconut source)


@memoize(None)  #513 (line in Coconut source)
def _record_parsers(entity: T.Any) -> T.List[T.Any]:  #514 (line in Coconut source)
    return [persistParser(field.fieldType) for field in entityDef(entity).entityFields]  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_parsers)  #513 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #519 (line in Coconut source)

@_coconut_tco  #522 (line in Coconut source)
def fromPersistValues(entity: type[_coconut_typevar_R_8], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, _coconut_typevar_R_8]:  #519 (line in Coconut source)
    """
    fromPersistValues :: PersistEntity record => [PersistValue] -> Either Text record
    """  #522 (line in Coconut source)
    tp: T.Any = entity  #523 (line in Coconut source)
    parsers = _record_parsers(entity)  #524 (line in Coconut source)
    if len(parsers) != len(values):  #525 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{tp.__name__}: expected {len(parsers)} columns, not {len(values)}")  #526 (line in Coconut source)
    parsed = [parser(value) for parser, value in zip(parsers, values)]  #527 (line in Coconut source)
    _coconut_case_match_to_2 = [(name, x.x) for name, x in zip(tp._fields, parsed) if (isinstance)(x, Left)]  #528 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #529 (line in Coconut source)
    if TYPE_CHECKING:  #529 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #529 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #529 (line in Coconut source)
        name = _coconut_sentinel  #529 (line in Coconut source)
        err = _coconut_sentinel  #529 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #529 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2[0]  #529 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #529 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #529 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[1]  #529 (line in Coconut source)
            _coconut_case_match_check_2 = True  #529 (line in Coconut source)
    if _coconut_case_match_check_2:  #529 (line in Coconut source)
        name = _coconut_match_set_name_name  #529 (line in Coconut source)
        err = _coconut_match_set_name_err  #529 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #529 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, err)] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #529 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #529 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"field {toDatabaseName(name)}: {err}")  #530 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #531 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tp(*[x.x for x in parsed]))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPersistValues)  #519 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #535 (line in Coconut source)

@_coconut_tco  #542 (line in Coconut source)
def fromEntityValues(  #535 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #536 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #537 (line in Coconut source)
    ) -> Either[str, Entity[_coconut_typevar_R_9]]:  #538 (line in Coconut source)
    """
    parseEntityValues :: PersistEntity record => EntityDef -> [PersistValue] -> Either Text (Entity record)
    -- from the columns of keyAndEntityFields
    """  #542 (line in Coconut source)
    _coconut_where_definition_0 = entityDef(entity)  #546 (line in Coconut source)
    _coconut_where_in_record_0 = list(values) if _coconut_where_definition_0.entityPrimary else list(values[1:])  #547 (line in Coconut source)
    _coconut_where_record_0 = fromPersistValues(entity, _coconut_where_in_record_0)  #548 (line in Coconut source)
    _coconut_where_names_0 = [field.fieldHaskell for field in _coconut_where_definition_0.entityFields]  #549 (line in Coconut source)
    _coconut_where_key_values_0 = (  #550 (line in Coconut source)
            [_coconut_where_in_record_0[_coconut_where_names_0.index(field.fieldHaskell)]  #552 (line in Coconut source)
            for field in _coconut_where_definition_0.entityPrimary]  #553 (line in Coconut source)
        or list(values[:1]))  #555 (line in Coconut source)
    _coconut_where_parsed_key_0 = keyFromValues(entity, _coconut_where_key_values_0)  #557 (line in Coconut source)


# Unique keys:


    return _coconut_tail_call_of(either)(  #543 (line in Coconut source)
        Left, lambda key: either(Left, lambda x: Right(Entity(key, x)), _coconut_where_record_0), _coconut_where_parsed_key_0)  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntityValues)  #535 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #563 (line in Coconut source)
if TYPE_CHECKING:  #563 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.Tuple['type[_coconut_typevar_R_10]', 'str', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_10]):  #563 (line in Coconut source)
        __match_args__ = ('entity', 'constraint', 'values')  #563 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_10]', constraint: 'str', values: 'T.Tuple[T.Any, ...]'):  #563 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #563 (line in Coconut source)
        @_coconut.property  #563 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_10]':  #563 (line in Coconut source)
            raise _coconut.NotImplementedError()  #563 (line in Coconut source)
        @_coconut.property  #563 (line in Coconut source)
        def constraint(self) -> 'str':  #563 (line in Coconut source)
            raise _coconut.NotImplementedError()  #563 (line in Coconut source)
        @_coconut.property  #563 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #563 (line in Coconut source)
            raise _coconut.NotImplementedError()  #563 (line in Coconut source)
else:  #563 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.NamedTuple("Unique", [("entity", 'type[_coconut_typevar_R_10]'), ("constraint", 'str'), ("values", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_R_10]):  #563 (line in Coconut source)
        __slots__ = ()  #563 (line in Coconut source)
class Unique(_coconut_data_fields_Unique[_coconut_typevar_R_10], _coconut.typing.Generic[_coconut_typevar_R_10]):  #563 (line in Coconut source)
    """
    data Unique record -- UniqueName "ann" is unique(Person, name="ann")
    -- the values of fields that only one row of a table can have
    """  #567 (line in Coconut source)

    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ('entity', 'constraint', 'values')  #563 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        entity: type[_coconut_typevar_R_10]  #563 (line in Coconut source)
        constraint: str  #563 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, constraint, values,) = _coconut.data_field_getters(3)  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)

    def __repr__(self) -> str:  #569 (line in Coconut source)
        _coconut_where_fields_1 = ", ".join(  #570 (line in Coconut source)
            (f"{name}={x!r}"  #571 (line in Coconut source)
            for (name, _), x in zip(_unique_def(self).uniqueFields, self.values)))  #572 (line in Coconut source)

        return f"unique({self.entity.__name__}, {_coconut_where_fields_1})"  #569 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #575 (line in Coconut source)
        text = " ".join([self.constraint, *(showsPrec(11, x)("") for x in self.values)])  #576 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #577 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'constraint', 'values'))  #577 (line in Coconut source)

_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #580 (line in Coconut source)

def unique(entity: type[_coconut_typevar_R_11], **values: T.Any) -> Unique[_coconut_typevar_R_11]:  #580 (line in Coconut source)
    """
    unique -- (not in Haskell, where each unique key has a constructor)
    -- the unique key with these fields: unique(Person, name="ann")
    """  #584 (line in Coconut source)
    _coconut_case_match_to_3 = [found for found in entityDef(entity).entityUniques if {name for name, _ in found.uniqueFields} == set(values)]  #585 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #586 (line in Coconut source)
    if TYPE_CHECKING:  #586 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #586 (line in Coconut source)
        found = _coconut_sentinel  #586 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #586 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_case_match_to_3[0]  #586 (line in Coconut source)
        _coconut_case_match_check_3 = True  #586 (line in Coconut source)
    if _coconut_case_match_check_3:  #586 (line in Coconut source)
        found = _coconut_match_set_name_found  #586 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #586 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [found] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #586 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #586 (line in Coconut source)
        return Unique(  #587 (line in Coconut source)
            entity,  #588 (line in Coconut source)
            found.uniqueHaskell,  #589 (line in Coconut source)
            tuple((values[name] for name, _ in found.uniqueFields)))  #590 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #592 (line in Coconut source)
        raise TypeError(  #593 (line in Coconut source)
            f"{entity.__name__} has no unique key of {', '.join(values) or 'nothing'}")  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique)  #580 (line in Coconut source)


def _unique_def(key: Unique[T.Any]) -> UniqueDef:  #598 (line in Coconut source)
    return next(  #599 (line in Coconut source)
        (found  #600 (line in Coconut source)
        for found in entityDef(key.entity).entityUniques  #601 (line in Coconut source)
        if found.uniqueHaskell == key.constraint))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_def)  #598 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #606 (line in Coconut source)

def persistUniqueKeys(record: _coconut_typevar_R_12) -> T.List[Unique[_coconut_typevar_R_12]]:  #606 (line in Coconut source)
    """
    persistUniqueKeys :: PersistEntity record => record -> [Unique record]
    """  #609 (line in Coconut source)
    return [  #610 (line in Coconut source)
        Unique(  #611 (line in Coconut source)
            type(record),  #612 (line in Coconut source)
            found.uniqueHaskell,  #613 (line in Coconut source)
            tuple((getattr(record, name) for name, _ in found.uniqueFields)))  #614 (line in Coconut source)
        for found in entityDef(type(record)).entityUniques]  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueKeys)  #606 (line in Coconut source)


def persistUniqueToFieldNames(key: Unique[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #620 (line in Coconut source)
    """
    persistUniqueToFieldNames :: Unique record -> NonEmpty (FieldNameHS, FieldNameDB)
    """  #623 (line in Coconut source)
    return list(_unique_def(key).uniqueFields)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToFieldNames)  #620 (line in Coconut source)


def persistUniqueToValues(key: Unique[T.Any]) -> T.List[PersistValue]:  #627 (line in Coconut source)
    """
    persistUniqueToValues :: Unique record -> [PersistValue]
    """  #630 (line in Coconut source)
    return list(map(toPersistValue, key.values))  #631 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToValues)  #627 (line in Coconut source)


class _coconut_union_PersistFilter(_coconut.union_base):  #637 (line in Coconut source)
    """
    data PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter Text
    """  #640 (line in Coconut source)
    __slots__ = ()  #637 (line in Coconut source)
    if TYPE_CHECKING:  #637 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eq], _coconut.typing.Type[Ne], _coconut.typing.Type[Gt], _coconut.typing.Type[Lt], _coconut.typing.Type[Ge], _coconut.typing.Type[Le], _coconut.typing.Type[In], _coconut.typing.Type[NotIn], _coconut.typing.Type[BackendSpecificFilter]], ...]]'  #637 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistFilter]]'  #637 (line in Coconut source)
    else:  #637 (line in Coconut source)
        _coconut_union_variants = ('Eq', 'Ne', 'Gt', 'Lt', 'Ge', 'Le', 'In', 'NotIn', 'BackendSpecificFilter')  #637 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistFilter'))(_coconut_union_PersistFilter)  #637 (line in Coconut source)
class Eq(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Eq", ()), _coconut.union_variant):  #641 (line in Coconut source)
    __slots__ = ()  #641 (line in Coconut source)
    _coconut_is_data = True  #641 (line in Coconut source)
    __match_args__ = ()  #641 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #641 (line in Coconut source)
    def __eq__(self, other):  #641 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #641 (line in Coconut source)
    def __hash__(self):  #641 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #641 (line in Coconut source)
    if not TYPE_CHECKING:  #641 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #641 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #641 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #641 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #641 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #641 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #641 (line in Coconut source)

class Ne(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ne", ()), _coconut.union_variant):  #642 (line in Coconut source)
    __slots__ = ()  #642 (line in Coconut source)
    _coconut_is_data = True  #642 (line in Coconut source)
    __match_args__ = ()  #642 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #642 (line in Coconut source)
    def __eq__(self, other):  #642 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #642 (line in Coconut source)
    def __hash__(self):  #642 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #642 (line in Coconut source)
    if not TYPE_CHECKING:  #642 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #642 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #642 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #642 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #642 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #642 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #642 (line in Coconut source)

class Gt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Gt", ()), _coconut.union_variant):  #643 (line in Coconut source)
    __slots__ = ()  #643 (line in Coconut source)
    _coconut_is_data = True  #643 (line in Coconut source)
    __match_args__ = ()  #643 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #643 (line in Coconut source)
    def __eq__(self, other):  #643 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #643 (line in Coconut source)
    def __hash__(self):  #643 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #643 (line in Coconut source)
    if not TYPE_CHECKING:  #643 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #643 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #643 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #643 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #643 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #643 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #643 (line in Coconut source)

class Lt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Lt", ()), _coconut.union_variant):  #644 (line in Coconut source)
    __slots__ = ()  #644 (line in Coconut source)
    _coconut_is_data = True  #644 (line in Coconut source)
    __match_args__ = ()  #644 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #644 (line in Coconut source)
    def __eq__(self, other):  #644 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #644 (line in Coconut source)
    def __hash__(self):  #644 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #644 (line in Coconut source)
    if not TYPE_CHECKING:  #644 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #644 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #644 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #644 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #644 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #644 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #644 (line in Coconut source)

class Ge(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ge", ()), _coconut.union_variant):  #645 (line in Coconut source)
    __slots__ = ()  #645 (line in Coconut source)
    _coconut_is_data = True  #645 (line in Coconut source)
    __match_args__ = ()  #645 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #645 (line in Coconut source)
    def __eq__(self, other):  #645 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #645 (line in Coconut source)
    def __hash__(self):  #645 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #645 (line in Coconut source)
    if not TYPE_CHECKING:  #645 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #645 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #645 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #645 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #645 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #645 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #645 (line in Coconut source)

class Le(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Le", ()), _coconut.union_variant):  #646 (line in Coconut source)
    __slots__ = ()  #646 (line in Coconut source)
    _coconut_is_data = True  #646 (line in Coconut source)
    __match_args__ = ()  #646 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #646 (line in Coconut source)
    def __eq__(self, other):  #646 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #646 (line in Coconut source)
    def __hash__(self):  #646 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #646 (line in Coconut source)
    if not TYPE_CHECKING:  #646 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #646 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #646 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #646 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #646 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #646 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #646 (line in Coconut source)

class In(_coconut_union_PersistFilter, _coconut.collections.namedtuple("In", ()), _coconut.union_variant):  #647 (line in Coconut source)
    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ()  #647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)

class NotIn(_coconut_union_PersistFilter, _coconut.collections.namedtuple("NotIn", ()), _coconut.union_variant):  #648 (line in Coconut source)
    __slots__ = ()  #648 (line in Coconut source)
    _coconut_is_data = True  #648 (line in Coconut source)
    __match_args__ = ()  #648 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #648 (line in Coconut source)
    def __eq__(self, other):  #648 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #648 (line in Coconut source)
    def __hash__(self):  #648 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #648 (line in Coconut source)
    if not TYPE_CHECKING:  #648 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #648 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #648 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #648 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #648 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #648 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #648 (line in Coconut source)

class BackendSpecificFilter(_coconut_union_PersistFilter, _coconut.typing.NamedTuple("BackendSpecificFilter", [("operator_", 'str')]), _coconut.union_variant):  #649 (line in Coconut source)
    __slots__ = ()  #649 (line in Coconut source)
    _coconut_is_data = True  #649 (line in Coconut source)
    __match_args__ = ('operator_',)  #649 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #649 (line in Coconut source)
    def __eq__(self, other):  #649 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #649 (line in Coconut source)
    def __hash__(self):  #649 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #649 (line in Coconut source)
    if not TYPE_CHECKING:  #649 (line in Coconut source)
        operator_: str  #649 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #649 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #649 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #649 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #649 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #649 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operator_,) = _coconut.data_field_getters(1)  #649 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #649 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operator_',))  #649 (line in Coconut source)


if TYPE_CHECKING:  #637 (line in Coconut source)
    PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter  #637 (line in Coconut source)
else:  #637 (line in Coconut source)
    _coconut_union_PersistFilter.__union_variants__ = (Eq, Ne, Gt, Lt, Ge, Le, In, NotIn, BackendSpecificFilter)  #637 (line in Coconut source)
    _coconut_union_PersistFilter.__union__ = _coconut_union_PersistFilter  #637 (line in Coconut source)
    PersistFilter = _coconut_union_PersistFilter  #637 (line in Coconut source)

_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #652 (line in Coconut source)
class _coconut_union_Filter(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_13]):  #652 (line in Coconut source)
    """
    data Filter record
      = Filter { filterField :: EntityField record typ, filterValue :: FilterValue typ, filterFilter :: PersistFilter }
      | FilterAnd [Filter record]
      | FilterOr [Filter record]
    -- which rows a query is about. In and NotIn have a list of values
    """  #659 (line in Coconut source)
    __slots__ = ()  #652 (line in Coconut source)
    if TYPE_CHECKING:  #652 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]], ...]]'  #652 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]]]'  #652 (line in Coconut source)
    else:  #652 (line in Coconut source)
        _coconut_union_variants = ('FieldFilter', 'FilterAnd', 'FilterOr')  #652 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Filter'))(_coconut_union_Filter)  #652 (line in Coconut source)
if TYPE_CHECKING:  #660 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_13, T.Any]', 'T.Any', 'PersistFilter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #660 (line in Coconut source)
        __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #660 (line in Coconut source)
        def __new__(cls,  #660 (line in Coconut source)
            filterField: 'EntityField[_coconut_typevar_R_13, T.Any]',  #661 (line in Coconut source)
            filterValue: 'T.Any',  #662 (line in Coconut source)
            filterFilter: 'PersistFilter'):  #663 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #660 (line in Coconut source)
        @_coconut.property  #660 (line in Coconut source)
        def filterField(self) -> 'EntityField[_coconut_typevar_R_13, T.Any]':  #660 (line in Coconut source)
            raise _coconut.NotImplementedError()  #660 (line in Coconut source)
        @_coconut.property  #660 (line in Coconut source)
        def filterValue(self) -> 'T.Any':  #660 (line in Coconut source)
            raise _coconut.NotImplementedError()  #660 (line in Coconut source)
        @_coconut.property  #660 (line in Coconut source)
        def filterFilter(self) -> 'PersistFilter':  #660 (line in Coconut source)
            raise _coconut.NotImplementedError()  #660 (line in Coconut source)
else:  #660 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.NamedTuple("FieldFilter", [("filterField", 'EntityField[_coconut_typevar_R_13, T.Any]'), ("filterValue", 'T.Any'), ("filterFilter", 'PersistFilter')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #660 (line in Coconut source)
        __slots__ = ()  #660 (line in Coconut source)
class FieldFilter(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FieldFilter[_coconut_typevar_R_13], _coconut.union_variant):  #660 (line in Coconut source)
    __slots__ = ()  #660 (line in Coconut source)
    _coconut_is_data = True  #660 (line in Coconut source)
    __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #660 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #660 (line in Coconut source)
    def __eq__(self, other):  #660 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #660 (line in Coconut source)
    def __hash__(self):  #660 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #660 (line in Coconut source)
    if not TYPE_CHECKING:  #660 (line in Coconut source)
        filterField: EntityField[_coconut_typevar_R_13, T.Any]  #660 (line in Coconut source)
        filterValue: T.Any  #660 (line in Coconut source)
        filterFilter: PersistFilter  #660 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #660 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #660 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #660 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #660 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #660 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filterField, filterValue, filterFilter,) = _coconut.data_field_getters(3)  #660 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #660 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filterField', 'filterValue', 'filterFilter'))  #660 (line in Coconut source)
if TYPE_CHECKING:  #665 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #665 (line in Coconut source)
        __match_args__ = ('filters',)  #665 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterAnd[_coconut.typing.Any]':  #665 (line in Coconut source)
            raise _coconut.NotImplementedError()  #665 (line in Coconut source)
        @_coconut.property  #665 (line in Coconut source)
        def filters(self) -> 'T.Any':  #665 (line in Coconut source)
            raise _coconut.NotImplementedError()  #665 (line in Coconut source)
else:  #665 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.NamedTuple("FilterAnd", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #665 (line in Coconut source)
        __slots__ = ()  #665 (line in Coconut source)
class FilterAnd(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterAnd[_coconut_typevar_R_13], _coconut.union_variant):  #665 (line in Coconut source)
    __slots__ = ()  #665 (line in Coconut source)
    _coconut_is_data = True  #665 (line in Coconut source)
    __match_args__ = ('filters',)  #665 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #665 (line in Coconut source)
    def __eq__(self, other):  #665 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #665 (line in Coconut source)
    def __hash__(self):  #665 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #665 (line in Coconut source)
    if not TYPE_CHECKING:  #665 (line in Coconut source)
        filters: T.Any  #665 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #665 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #665 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #665 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #665 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #665 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #665 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #665 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #665 (line in Coconut source)
if TYPE_CHECKING:  #666 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #666 (line in Coconut source)
        __match_args__ = ('filters',)  #666 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterOr[_coconut.typing.Any]':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def filters(self) -> 'T.Any':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
else:  #666 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.NamedTuple("FilterOr", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #666 (line in Coconut source)
        __slots__ = ()  #666 (line in Coconut source)
class FilterOr(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterOr[_coconut_typevar_R_13], _coconut.union_variant):  #666 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('filters',)  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        filters: T.Any  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #666 (line in Coconut source)


if TYPE_CHECKING:  #652 (line in Coconut source)
    Filter = _coconut.typing.Union[FieldFilter[_coconut_typevar_R_13], FilterAnd[_coconut_typevar_R_13], FilterOr[_coconut_typevar_R_13]]  #652 (line in Coconut source)
else:  #652 (line in Coconut source)
    _coconut_union_Filter.__union_variants__ = (FieldFilter, FilterAnd, FilterOr)  #652 (line in Coconut source)
    _coconut_union_Filter.__union__ = _coconut_union_Filter  #652 (line in Coconut source)
    Filter = _coconut_union_Filter  #652 (line in Coconut source)

class _coconut_union_PersistUpdate(_coconut.union_base):  #669 (line in Coconut source)
    """
    data PersistUpdate = Assign | Add | Subtract | Multiply | Divide | BackendSpecificUpdate Text
    """  #672 (line in Coconut source)
    __slots__ = ()  #669 (line in Coconut source)
    if TYPE_CHECKING:  #669 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Add], _coconut.typing.Type[Subtract], _coconut.typing.Type[Multiply], _coconut.typing.Type[Divide]], ...]]'  #669 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistUpdate]]'  #669 (line in Coconut source)
    else:  #669 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Add', 'Subtract', 'Multiply', 'Divide')  #669 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistUpdate'))(_coconut_union_PersistUpdate)  #669 (line in Coconut source)
class Assign(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Assign", ()), _coconut.union_variant):  #673 (line in Coconut source)
    __slots__ = ()  #673 (line in Coconut source)
    _coconut_is_data = True  #673 (line in Coconut source)
    __match_args__ = ()  #673 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #673 (line in Coconut source)
    def __eq__(self, other):  #673 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #673 (line in Coconut source)
    def __hash__(self):  #673 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #673 (line in Coconut source)
    if not TYPE_CHECKING:  #673 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #673 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #673 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #673 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #673 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #673 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #673 (line in Coconut source)

class Add(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Add", ()), _coconut.union_variant):  #674 (line in Coconut source)
    __slots__ = ()  #674 (line in Coconut source)
    _coconut_is_data = True  #674 (line in Coconut source)
    __match_args__ = ()  #674 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #674 (line in Coconut source)
    def __eq__(self, other):  #674 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #674 (line in Coconut source)
    def __hash__(self):  #674 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #674 (line in Coconut source)
    if not TYPE_CHECKING:  #674 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #674 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #674 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #674 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #674 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #674 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #674 (line in Coconut source)

class Subtract(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Subtract", ()), _coconut.union_variant):  #675 (line in Coconut source)
    __slots__ = ()  #675 (line in Coconut source)
    _coconut_is_data = True  #675 (line in Coconut source)
    __match_args__ = ()  #675 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #675 (line in Coconut source)
    def __eq__(self, other):  #675 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #675 (line in Coconut source)
    def __hash__(self):  #675 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #675 (line in Coconut source)
    if not TYPE_CHECKING:  #675 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #675 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #675 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #675 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #675 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #675 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #675 (line in Coconut source)

class Multiply(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Multiply", ()), _coconut.union_variant):  #676 (line in Coconut source)
    __slots__ = ()  #676 (line in Coconut source)
    _coconut_is_data = True  #676 (line in Coconut source)
    __match_args__ = ()  #676 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #676 (line in Coconut source)
    def __eq__(self, other):  #676 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #676 (line in Coconut source)
    def __hash__(self):  #676 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #676 (line in Coconut source)
    if not TYPE_CHECKING:  #676 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #676 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #676 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #676 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #676 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #676 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #676 (line in Coconut source)

class Divide(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Divide", ()), _coconut.union_variant):  #677 (line in Coconut source)
    __slots__ = ()  #677 (line in Coconut source)
    _coconut_is_data = True  #677 (line in Coconut source)
    __match_args__ = ()  #677 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #677 (line in Coconut source)
    def __eq__(self, other):  #677 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #677 (line in Coconut source)
    def __hash__(self):  #677 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #677 (line in Coconut source)
    if not TYPE_CHECKING:  #677 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #677 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #677 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #677 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #677 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #677 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #677 (line in Coconut source)



if TYPE_CHECKING:  #669 (line in Coconut source)
    PersistUpdate = Assign | Add | Subtract | Multiply | Divide  #669 (line in Coconut source)
else:  #669 (line in Coconut source)
    _coconut_union_PersistUpdate.__union_variants__ = (Assign, Add, Subtract, Multiply, Divide)  #669 (line in Coconut source)
    _coconut_union_PersistUpdate.__union__ = _coconut_union_PersistUpdate  #669 (line in Coconut source)
    PersistUpdate = _coconut_union_PersistUpdate  #669 (line in Coconut source)

_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #680 (line in Coconut source)
if TYPE_CHECKING:  #680 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_14, T.Any]', 'T.Any', 'PersistUpdate'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_14]):  #680 (line in Coconut source)
        __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #680 (line in Coconut source)
        def __new__(cls,  #680 (line in Coconut source)
            updateField: 'EntityField[_coconut_typevar_R_14, T.Any]',  #681 (line in Coconut source)
            updateValue: 'T.Any',  #682 (line in Coconut source)
            updateUpdate: 'PersistUpdate'):  #683 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def updateField(self) -> 'EntityField[_coconut_typevar_R_14, T.Any]':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def updateValue(self) -> 'T.Any':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def updateUpdate(self) -> 'PersistUpdate':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
else:  #680 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.NamedTuple("Update", [("updateField", 'EntityField[_coconut_typevar_R_14, T.Any]'), ("updateValue", 'T.Any'), ("updateUpdate", 'PersistUpdate')]), _coconut.typing.Generic[_coconut_typevar_R_14]):  #680 (line in Coconut source)
        __slots__ = ()  #680 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_R_14], _coconut.typing.Generic[_coconut_typevar_R_14]):  #680 (line in Coconut source)
    """
    data Update record = Update
      { updateField :: EntityField record typ, updateValue :: typ, updateUpdate :: PersistUpdate }
    -- a change to a field of some rows
    """  #689 (line in Coconut source)


    __slots__ = ()  #680 (line in Coconut source)
    _coconut_is_data = True  #680 (line in Coconut source)
    __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #680 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #680 (line in Coconut source)
    def __eq__(self, other):  #680 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #680 (line in Coconut source)
    def __hash__(self):  #680 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #680 (line in Coconut source)
    if not TYPE_CHECKING:  #680 (line in Coconut source)
        updateField: EntityField[_coconut_typevar_R_14, T.Any]  #680 (line in Coconut source)
        updateValue: T.Any  #680 (line in Coconut source)
        updateUpdate: PersistUpdate  #680 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #680 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #680 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #680 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #680 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #680 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateField, updateValue, updateUpdate,) = _coconut.data_field_getters(3)  #680 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #680 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateField', 'updateValue', 'updateUpdate'))  #680 (line in Coconut source)

_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #692 (line in Coconut source)
class _coconut_union_SelectOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_15]):  #692 (line in Coconut source)
    """
    data SelectOpt record
      = Asc (EntityField record typ) | Desc (EntityField record typ) | OffsetBy Int | LimitTo Int
    -- the order of a query's results, and which of them there are
    """  #697 (line in Coconut source)
    __slots__ = ()  #692 (line in Coconut source)
    if TYPE_CHECKING:  #692 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]], ...]]'  #692 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]]]'  #692 (line in Coconut source)
    else:  #692 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc', 'OffsetBy', 'LimitTo')  #692 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SelectOpt'))(_coconut_union_SelectOpt)  #692 (line in Coconut source)
if TYPE_CHECKING:  #698 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #698 (line in Coconut source)
        __match_args__ = ('field',)  #698 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #698 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #698 (line in Coconut source)
        @_coconut.property  #698 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #698 (line in Coconut source)
            raise _coconut.NotImplementedError()  #698 (line in Coconut source)
else:  #698 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.NamedTuple("Asc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #698 (line in Coconut source)
        __slots__ = ()  #698 (line in Coconut source)
class Asc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Asc[_coconut_typevar_R_15], _coconut.union_variant):  #698 (line in Coconut source)
    __slots__ = ()  #698 (line in Coconut source)
    _coconut_is_data = True  #698 (line in Coconut source)
    __match_args__ = ('field',)  #698 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #698 (line in Coconut source)
    def __eq__(self, other):  #698 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #698 (line in Coconut source)
    def __hash__(self):  #698 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #698 (line in Coconut source)
    if not TYPE_CHECKING:  #698 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #698 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #698 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #698 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #698 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #698 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #698 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #698 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #698 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #698 (line in Coconut source)
if TYPE_CHECKING:  #699 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #699 (line in Coconut source)
        __match_args__ = ('field',)  #699 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #699 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #699 (line in Coconut source)
        @_coconut.property  #699 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #699 (line in Coconut source)
            raise _coconut.NotImplementedError()  #699 (line in Coconut source)
else:  #699 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.NamedTuple("Desc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #699 (line in Coconut source)
        __slots__ = ()  #699 (line in Coconut source)
class Desc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Desc[_coconut_typevar_R_15], _coconut.union_variant):  #699 (line in Coconut source)
    __slots__ = ()  #699 (line in Coconut source)
    _coconut_is_data = True  #699 (line in Coconut source)
    __match_args__ = ('field',)  #699 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #699 (line in Coconut source)
    def __eq__(self, other):  #699 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #699 (line in Coconut source)
    def __hash__(self):  #699 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #699 (line in Coconut source)
    if not TYPE_CHECKING:  #699 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #699 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #699 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #699 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #699 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #699 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #699 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #699 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #699 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #699 (line in Coconut source)
if TYPE_CHECKING:  #700 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #700 (line in Coconut source)
        __match_args__ = ('n',)  #700 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'OffsetBy[_coconut.typing.Any]':  #700 (line in Coconut source)
            raise _coconut.NotImplementedError()  #700 (line in Coconut source)
        @_coconut.property  #700 (line in Coconut source)
        def n(self) -> 'int':  #700 (line in Coconut source)
            raise _coconut.NotImplementedError()  #700 (line in Coconut source)
else:  #700 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.NamedTuple("OffsetBy", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #700 (line in Coconut source)
        __slots__ = ()  #700 (line in Coconut source)
class OffsetBy(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_OffsetBy[_coconut_typevar_R_15], _coconut.union_variant):  #700 (line in Coconut source)
    __slots__ = ()  #700 (line in Coconut source)
    _coconut_is_data = True  #700 (line in Coconut source)
    __match_args__ = ('n',)  #700 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #700 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #700 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #700 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #700 (line in Coconut source)
    def __eq__(self, other):  #700 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #700 (line in Coconut source)
    def __hash__(self):  #700 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #700 (line in Coconut source)
    if not TYPE_CHECKING:  #700 (line in Coconut source)
        n: int  #700 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #700 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #700 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #700 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #700 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #700 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #700 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #700 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #700 (line in Coconut source)
if TYPE_CHECKING:  #701 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #701 (line in Coconut source)
        __match_args__ = ('n',)  #701 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'LimitTo[_coconut.typing.Any]':  #701 (line in Coconut source)
            raise _coconut.NotImplementedError()  #701 (line in Coconut source)
        @_coconut.property  #701 (line in Coconut source)
        def n(self) -> 'int':  #701 (line in Coconut source)
            raise _coconut.NotImplementedError()  #701 (line in Coconut source)
else:  #701 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.NamedTuple("LimitTo", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #701 (line in Coconut source)
        __slots__ = ()  #701 (line in Coconut source)
class LimitTo(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_LimitTo[_coconut_typevar_R_15], _coconut.union_variant):  #701 (line in Coconut source)
    __slots__ = ()  #701 (line in Coconut source)
    _coconut_is_data = True  #701 (line in Coconut source)
    __match_args__ = ('n',)  #701 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #701 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #701 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #701 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #701 (line in Coconut source)
    def __eq__(self, other):  #701 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #701 (line in Coconut source)
    def __hash__(self):  #701 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #701 (line in Coconut source)
    if not TYPE_CHECKING:  #701 (line in Coconut source)
        n: int  #701 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #701 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #701 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #701 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #701 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #701 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #701 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #701 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #701 (line in Coconut source)


if TYPE_CHECKING:  #692 (line in Coconut source)
    SelectOpt = _coconut.typing.Union[Asc[_coconut_typevar_R_15], Desc[_coconut_typevar_R_15], OffsetBy[_coconut_typevar_R_15], LimitTo[_coconut_typevar_R_15]]  #692 (line in Coconut source)
else:  #692 (line in Coconut source)
    _coconut_union_SelectOpt.__union_variants__ = (Asc, Desc, OffsetBy, LimitTo)  #692 (line in Coconut source)
    _coconut_union_SelectOpt.__union__ = _coconut_union_SelectOpt  #692 (line in Coconut source)
    SelectOpt = _coconut_union_SelectOpt  #692 (line in Coconut source)

def limitOffsetOrder(opts: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> (_coconut.typing.Tuple[int, int, T.List[SelectOpt[T.Any]]]):  #704 (line in Coconut source)
    """
    limitOffsetOrder :: PersistEntity val => [SelectOpt val] -> (Int, Int, [SelectOpt val])
    -- the first of each (0 if there's none), and the rest
    """  #708 (line in Coconut source)
    return (  #709 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, LimitTo)), 0),  #710 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, OffsetBy)), 0),  #711 (line in Coconut source)
        [opt for opt in opts if not (isinstance)(opt, (LimitTo, OffsetBy))])  #712 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitOffsetOrder)  #704 (line in Coconut source)


class PersistException(Exception):  #719 (line in Coconut source)
    """
    data PersistException
    -- something that shouldn't be in the database, or should be, but isn't
    """  #723 (line in Coconut source)


class PersistError(PersistException):  #726 (line in Coconut source)
    """PersistError Text -- a general error"""  #727 (line in Coconut source)


class PersistMarshalError(PersistException):  #730 (line in Coconut source)
    """PersistMarshalError Text -- a value that isn't of the type of its field"""  #731 (line in Coconut source)


class PersistInvalidField(PersistException):  #734 (line in Coconut source)
    """PersistInvalidField Text"""  #735 (line in Coconut source)


class PersistForeignConstraintUnmet(PersistException):  #738 (line in Coconut source)
    """PersistForeignConstraintUnmet Text -- a key with no row, given to getJust or belongsToJust"""  #739 (line in Coconut source)


class OnlyUniqueException(PersistException):  #742 (line in Coconut source)
    """
    data OnlyUniqueException = OnlyUniqueException String
    -- the type should have exactly one unique key
    """  #746 (line in Coconut source)


class UpdateException(PersistException):  #749 (line in Coconut source)
    """
    data UpdateException = KeyNotFound String | UpsertError String
    """  #752 (line in Coconut source)


class KeyNotFound(UpdateException):  #755 (line in Coconut source)
    """KeyNotFound String -- updateGet's row isn't there"""  #756 (line in Coconut source)


class UpsertError(UpdateException):  #759 (line in Coconut source)
    """UpsertError String"""  #760 (line in Coconut source)


__all__ = [  #763 (line in Coconut source)
    "Key",  #764 (line in Coconut source)
    "toSqlKey",  #765 (line in Coconut source)
    "fromSqlKey",  #766 (line in Coconut source)
    "keyToValues",  #767 (line in Coconut source)
    "keyFromValues",  #768 (line in Coconut source)
    "Entity",  #769 (line in Coconut source)
    "EntityField",  #770 (line in Coconut source)
    "EntityFields",  #771 (line in Coconut source)
    "entityFields",  #772 (line in Coconut source)
    "persistIdField",  #773 (line in Coconut source)
    "CascadeAction",  #774 (line in Coconut source)
    "FieldDef",  #775 (line in Coconut source)
    "UniqueDef",  #776 (line in Coconut source)
    "EntityDef",  #777 (line in Coconut source)
    "entity",  #778 (line in Coconut source)
    "toDatabaseName",  #779 (line in Coconut source)
    "entityDef",  #780 (line in Coconut source)
    "getEntityKeyFields",  #781 (line in Coconut source)
    "keyAndEntityFields",  #782 (line in Coconut source)
    "persistFieldDef",  #783 (line in Coconut source)
    "toPersistFields",  #784 (line in Coconut source)
    "fromPersistValues",  #785 (line in Coconut source)
    "fromEntityValues",  #786 (line in Coconut source)
    "Unique",  #787 (line in Coconut source)
    "unique",  #788 (line in Coconut source)
    "persistUniqueKeys",  #789 (line in Coconut source)
    "persistUniqueToFieldNames",  #790 (line in Coconut source)
    "persistUniqueToValues",  #791 (line in Coconut source)
    "PersistFilter",  #792 (line in Coconut source)
    "Filter",  #793 (line in Coconut source)
    "PersistUpdate",  #794 (line in Coconut source)
    "Update",  #795 (line in Coconut source)
    "SelectOpt",  #796 (line in Coconut source)
    "limitOffsetOrder",  #797 (line in Coconut source)
    "PersistException",  #798 (line in Coconut source)
    "PersistError",  #799 (line in Coconut source)
    "PersistMarshalError",  #800 (line in Coconut source)
    "PersistInvalidField",  #801 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #802 (line in Coconut source)
    "OnlyUniqueException",  #803 (line in Coconut source)
    "UpdateException",  #804 (line in Coconut source)
    "KeyNotFound",  #805 (line in Coconut source)
    "UpsertError",  #806 (line in Coconut source)
    "Cascade",  #807 (line in Coconut source)
    "Restrict",  #808 (line in Coconut source)
    "SetNull",  #809 (line in Coconut source)
    "SetDefault",  #810 (line in Coconut source)
    "Eq",  #811 (line in Coconut source)
    "Ne",  #812 (line in Coconut source)
    "Gt",  #813 (line in Coconut source)
    "Lt",  #814 (line in Coconut source)
    "Ge",  #815 (line in Coconut source)
    "Le",  #816 (line in Coconut source)
    "In",  #817 (line in Coconut source)
    "NotIn",  #818 (line in Coconut source)
    "BackendSpecificFilter",  #819 (line in Coconut source)
    "FieldFilter",  #820 (line in Coconut source)
    "FilterAnd",  #821 (line in Coconut source)
    "FilterOr",  #822 (line in Coconut source)
    "Assign",  #823 (line in Coconut source)
    "Add",  #824 (line in Coconut source)
    "Subtract",  #825 (line in Coconut source)
    "Multiply",  #826 (line in Coconut source)
    "Divide",  #827 (line in Coconut source)
    "Asc",  #828 (line in Coconut source)
    "Desc",  #829 (line in Coconut source)
    "OffsetBy",  #830 (line in Coconut source)
    "LimitTo"]  #831 (line in Coconut source)
