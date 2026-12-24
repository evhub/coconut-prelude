#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5b9cbfd

# Compiled with Coconut version 3.4.0-post_dev39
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

@_coconut_tco  #125 (line in Coconut source)
def keyFromValues(entity: type[_coconut_typevar_R_2], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, Key[_coconut_typevar_R_2]]:  #125 (line in Coconut source)
    """
    keyFromValues :: PersistEntity record => [PersistValue] -> Either Text (Key record)
    """  #128 (line in Coconut source)
    _coconut_where_key_types_1 = _key_types(entity)  #133 (line in Coconut source)
    _coconut_where_made_0 = (  #134 (line in Coconut source)
        fromPersistValue(_coconut_where_key_types_1[0], values[0])  #135 (line in Coconut source)
        if len(_coconut_where_key_types_1) == 1 == len(values)  #136 (line in Coconut source)
        else fromPersistValue(  #137 (line in Coconut source)
            T.cast(T.Any, T.Tuple[tuple(_coconut_where_key_types_1)]), PersistList(tuple(values))))  #138 (line in Coconut source)


    if len(_coconut_where_key_types_1) != len(values):  #131 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"a key of {entity.__name__} has {len(_coconut_where_key_types_1)} columns, not {len(values)}")  #130 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, lambda key: Right(Key(entity, key)), _coconut_where_made_0)  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyFromValues)  #125 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #143 (line in Coconut source)
if TYPE_CHECKING:  #143 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.Tuple['Key[_coconut_typevar_R_3]', '_coconut_typevar_R_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_3]):  #143 (line in Coconut source)
        __match_args__ = ('entityKey', 'entityVal')  #143 (line in Coconut source)
        def __new__(cls, entityKey: 'Key[_coconut_typevar_R_3]', entityVal: '_coconut_typevar_R_3'):  #143 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #143 (line in Coconut source)
        @_coconut.property  #143 (line in Coconut source)
        def entityKey(self) -> 'Key[_coconut_typevar_R_3]':  #143 (line in Coconut source)
            raise _coconut.NotImplementedError()  #143 (line in Coconut source)
        @_coconut.property  #143 (line in Coconut source)
        def entityVal(self) -> '_coconut_typevar_R_3':  #143 (line in Coconut source)
            raise _coconut.NotImplementedError()  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.NamedTuple("Entity", [("entityKey", 'Key[_coconut_typevar_R_3]'), ("entityVal", '_coconut_typevar_R_3')]), _coconut.typing.Generic[_coconut_typevar_R_3]):  #143 (line in Coconut source)
        __slots__ = ()  #143 (line in Coconut source)
class Entity(_coconut_data_fields_Entity[_coconut_typevar_R_3], _coconut.typing.Generic[_coconut_typevar_R_3]):  #143 (line in Coconut source)
    """
    data Entity record = Entity { entityKey :: Key record, entityVal :: record }
    -- a row of a table: which one, and what's in it
    """  #147 (line in Coconut source)

    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('entityKey', 'entityVal')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        entityKey: Key[_coconut_typevar_R_3]  #143 (line in Coconut source)
        entityVal: _coconut_typevar_R_3  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityKey, entityVal,) = _coconut.data_field_getters(2)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)

    @_coconut_tco  #149 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #149 (line in Coconut source)
        from prelude.Data.Aeson import Object  #150 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #150 (line in Coconut source)
        return _coconut_tail_call_of(Object)(  #151 (line in Coconut source)
            frozendict({"id": toJSON(self.entityKey)})  #152 (line in Coconut source)
            | T.cast(T.Any, toJSON(self.entityVal)).items)  #153 (line in Coconut source)


    @staticmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __parseJSON__(value: T.Any, record: T.Any) -> Either[str, Entity[T.Any]]:  #157 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #158 (line in Coconut source)
        from prelude.Data.Aeson import withObject  #158 (line in Coconut source)

        @_coconut_tco  #160 (line in Coconut source)
        def parse(items: T.Mapping[str, T.Any]) -> Either[str, Entity[T.Any]]:  #160 (line in Coconut source)
            if "id" not in items:  #161 (line in Coconut source)
                return _coconut_tail_call_of(Left)("key \"id\" not found")  #161 (line in Coconut source)
            return _coconut_tail_call_of((_and_then))(parseJSON(T.cast(T.Any, Key[record]), items["id"]),  #162 (line in Coconut source)
                    (lambda key: either(Left, _coconut_base_compose(_coconut_partial(Entity, key), (Right, 0, False)), parseJSON(record, value))))  #163 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either, "Entity": lambda: Entity})  #160 (line in Coconut source)


        return _coconut_tail_call_of(withObject)("Entity", parse, value)  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityKey', 'entityVal'))  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _and_then(  #170 (line in Coconut source)
    result: Either[T.Any, T.Any],  #171 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]  #172 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, func, result)  #173 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #170 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #179 (line in Coconut source)
if TYPE_CHECKING:  #179 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.Tuple['type[_coconut_typevar_R_4]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #179 (line in Coconut source)
        __match_args__ = ('entity', 'name')  #179 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_4]', name: 'str') -> 'EntityField[_coconut_typevar_R_4, _coconut.typing.Any]':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
        @_coconut.property  #179 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_4]':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
        @_coconut.property  #179 (line in Coconut source)
        def name(self) -> 'str':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.NamedTuple("EntityField", [("entity", 'type[_coconut_typevar_R_4]'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #179 (line in Coconut source)
        __slots__ = ()  #179 (line in Coconut source)
class EntityField(_coconut_data_fields_EntityField[_coconut_typevar_R_4, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #179 (line in Coconut source)
    """
    data EntityField record typ -- PersonAge is entityFields(Person).age
    -- a field of an entity, for filters and updates
    """  #183 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('entity', 'name')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        entity: type[_coconut_typevar_R_4]  #179 (line in Coconut source)
        name: str  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, name,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #184 (line in Coconut source)
        def _coconut_lambda_0(rest: str) -> str:  #185 (line in Coconut source)
            return repr(self) + rest  #185 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #184 (line in Coconut source)
            lambda: {"str": lambda: str})  #185 (line in Coconut source)



        return (_coconut_lambda_0)  #184 (line in Coconut source)


    def __repr__(self) -> str:  #188 (line in Coconut source)
        return (self.entity.__name__ + self.name[:1].upper() + self.name[1:])  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'name'))  #188 (line in Coconut source)

_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #193 (line in Coconut source)
class EntityFields(_coconut.typing.Generic[_coconut_typevar_R_5]):  #193 (line in Coconut source)
    """
    -- the fields of an entity, as attributes: with P = entityFields(Person),
    --  P.age is Haskell's PersonAge, and P.Id is PersonId
    """  #197 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_5]):  #199 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #200 (line in Coconut source)


    def __getattr__(self, name: str) -> EntityField[_coconut_typevar_R_5, T.Any]:  #202 (line in Coconut source)
        return EntityField(  #202 (line in Coconut source)
            self._entity, _checked_field(self._entity, name))  #203 (line in Coconut source)


    def __repr__(self) -> str:  #206 (line in Coconut source)
        return f"entityFields({self._entity.__name__})"  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #206 (line in Coconut source)

def _checked_field(entity: T.Any, name: str) -> str:  #209 (line in Coconut source)
    """A field's name, or an AttributeError if the entity has none with it."""  #210 (line in Coconut source)
    if name != "Id" and name not in entity._fields:  #211 (line in Coconut source)
        raise AttributeError(f"{entity.__name__} has no field {name!r}")  #212 (line in Coconut source)
    return name  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_field)  #209 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #216 (line in Coconut source)

def entityFields(entity: type[_coconut_typevar_R_6]) -> EntityFields[_coconut_typevar_R_6]:  #216 (line in Coconut source)
    """
    entityFields -- (not in Haskell, where each field has a constructor)
    -- entityFields(Person).age is Haskell's PersonAge
    """  #220 (line in Coconut source)
    return EntityFields(entity)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityFields)  #216 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #224 (line in Coconut source)

def persistIdField(entity: type[_coconut_typevar_R_7]) -> EntityField[_coconut_typevar_R_7, Key[_coconut_typevar_R_7]]:  #224 (line in Coconut source)
    """
    persistIdField :: EntityField record (Key record)
    """  #227 (line in Coconut source)
    return EntityField(entity, "Id")  #228 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistIdField)  #224 (line in Coconut source)


class _coconut_union_CascadeAction(_coconut.union_base):  #234 (line in Coconut source)
    """
    data CascadeAction = Cascade | Restrict | SetNull | SetDefault
    -- what happens to the rows that refer to one that's deleted, or whose key changes
    """  #238 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cascade], _coconut.typing.Type[Restrict], _coconut.typing.Type[SetNull], _coconut.typing.Type[SetDefault]], ...]]'  #234 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CascadeAction]]'  #234 (line in Coconut source)
    else:  #234 (line in Coconut source)
        _coconut_union_variants = ('Cascade', 'Restrict', 'SetNull', 'SetDefault')  #234 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CascadeAction'))(_coconut_union_CascadeAction)  #234 (line in Coconut source)
class Cascade(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Cascade", ()), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ()  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)

class Restrict(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Restrict", ()), _coconut.union_variant):  #240 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ()  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)

class SetNull(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetNull", ()), _coconut.union_variant):  #241 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ()  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)

class SetDefault(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetDefault", ()), _coconut.union_variant):  #242 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ()  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)



if TYPE_CHECKING:  #234 (line in Coconut source)
    CascadeAction = Cascade | Restrict | SetNull | SetDefault  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    _coconut_union_CascadeAction.__union_variants__ = (Cascade, Restrict, SetNull, SetDefault)  #234 (line in Coconut source)
    _coconut_union_CascadeAction.__union__ = _coconut_union_CascadeAction  #234 (line in Coconut source)
    CascadeAction = _coconut_union_CascadeAction  #234 (line in Coconut source)

class FieldDef(_coconut.typing.NamedTuple("FieldDef", [("fieldHaskell", 'str'), ("fieldDB", 'str'), ("fieldType", 'T.Any'), ("fieldSqlType", 'SqlType'), ("fieldNullable", 'bool'), ("fieldDefault", 'Maybe[str]'), ("fieldReference", 'Maybe[T.Any]'), ("fieldOnDelete", 'Maybe[CascadeAction]'), ("fieldOnUpdate", 'Maybe[CascadeAction]')])):  #245 (line in Coconut source)
    """
    data FieldDef
    -- a column: its name here and in the database, its type, its default (as
    --  SQL), and the entity that it's a key of
    """  #260 (line in Coconut source)


    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        fieldHaskell: str  #245 (line in Coconut source)
        fieldDB: str  #245 (line in Coconut source)
        fieldType: T.Any  #245 (line in Coconut source)
        fieldSqlType: SqlType  #245 (line in Coconut source)
        fieldNullable: bool  #245 (line in Coconut source)
        fieldDefault: Maybe[str]  #245 (line in Coconut source)
        fieldReference: Maybe[T.Any]  #245 (line in Coconut source)
        fieldOnDelete: Maybe[CascadeAction]  #245 (line in Coconut source)
        fieldOnUpdate: Maybe[CascadeAction]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldHaskell, fieldDB, fieldType, fieldSqlType, fieldNullable, fieldDefault, fieldReference, fieldOnDelete, fieldOnUpdate,) = _coconut.data_field_getters(9)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate'))  #245 (line in Coconut source)

class UniqueDef(_coconut.typing.NamedTuple("UniqueDef", [("uniqueHaskell", 'str'), ("uniqueDBName", 'str'), ("uniqueFields", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #263 (line in Coconut source)
    """
    data UniqueDef = UniqueDef
      { uniqueHaskell :: ConstraintNameHS, uniqueDBName :: ConstraintNameDB
      , uniqueFields :: NonEmpty (FieldNameHS, FieldNameDB), .. }
    """  #268 (line in Coconut source)


    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('uniqueHaskell', 'uniqueDBName', 'uniqueFields')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        uniqueHaskell: str  #263 (line in Coconut source)
        uniqueDBName: str  #263 (line in Coconut source)
        uniqueFields: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uniqueHaskell, uniqueDBName, uniqueFields,) = _coconut.data_field_getters(3)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uniqueHaskell', 'uniqueDBName', 'uniqueFields'))  #263 (line in Coconut source)

class EntityDef(_coconut.typing.NamedTuple("EntityDef", [("entityHaskell", 'T.Any'), ("entityDB", 'str'), ("entityId", 'Maybe[FieldDef]'), ("entityPrimary", 'T.Tuple[FieldDef, ...]'), ("entityFields", 'T.Tuple[FieldDef, ...]'), ("entityUniques", 'T.Tuple[UniqueDef, ...]'), ("entitySafeToRemove", 'T.Tuple[str, ...]')])):  #271 (line in Coconut source)
    """
    data EntityDef
    -- a table. Its key is either a column of its own, entityId, or the fields
    --  in entityPrimary
    """  #284 (line in Coconut source)


    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        entityHaskell: T.Any  #271 (line in Coconut source)
        entityDB: str  #271 (line in Coconut source)
        entityId: Maybe[FieldDef]  #271 (line in Coconut source)
        entityPrimary: T.Tuple[FieldDef, ...]  #271 (line in Coconut source)
        entityFields: T.Tuple[FieldDef, ...]  #271 (line in Coconut source)
        entityUniques: T.Tuple[UniqueDef, ...]  #271 (line in Coconut source)
        entitySafeToRemove: T.Tuple[str, ...]  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityHaskell, entityDB, entityId, entityPrimary, entityFields, entityUniques, entitySafeToRemove,) = _coconut.data_field_getters(7)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove'))  #271 (line in Coconut source)

_NONE: T.Mapping[str, T.Any] = frozendict()  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #287 (line in Coconut source)


class _Settings(_coconut.typing.NamedTuple("_Settings", [("table", '_coconut.typing.Optional[str]'), ("columns", 'T.Mapping[str, str]'), ("unique", 'T.Any'), ("primary", '_coconut.typing.Sequence[str]'), ("idType", 'T.Any'), ("idColumn", 'str'), ("defaults", 'T.Mapping[str, str]'), ("sqlTypes", 'T.Mapping[str, SqlType]'), ("onDelete", 'T.Mapping[str, CascadeAction]'), ("onUpdate", 'T.Mapping[str, CascadeAction]'), ("noReference", '_coconut.typing.Sequence[str]'), ("safeToRemove", '_coconut.typing.Sequence[str]')])):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove')  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        table: _coconut.typing.Optional[str]  #290 (line in Coconut source)
        columns: T.Mapping[str, str]  #290 (line in Coconut source)
        unique: T.Any  #290 (line in Coconut source)
        primary: _coconut.typing.Sequence[str]  #290 (line in Coconut source)
        idType: T.Any  #290 (line in Coconut source)
        idColumn: str  #290 (line in Coconut source)
        defaults: T.Mapping[str, str]  #290 (line in Coconut source)
        sqlTypes: T.Mapping[str, SqlType]  #290 (line in Coconut source)
        onDelete: T.Mapping[str, CascadeAction]  #290 (line in Coconut source)
        onUpdate: T.Mapping[str, CascadeAction]  #290 (line in Coconut source)
        noReference: _coconut.typing.Sequence[str]  #290 (line in Coconut source)
        safeToRemove: _coconut.typing.Sequence[str]  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, columns, unique, primary, idType, idColumn, defaults, sqlTypes, onDelete, onUpdate, noReference, safeToRemove,) = _coconut.data_field_getters(12)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove'))  #290 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #306 (line in Coconut source)

def entity(*,  #306 (line in Coconut source)
    table: _coconut.typing.Optional[str]=None,  #308 (line in Coconut source)
    columns: T.Mapping[str, str]=_NONE,  #309 (line in Coconut source)
    unique: T.Any=(),  #310 (line in Coconut source)
    primary: _coconut.typing.Sequence[str]=(),  #311 (line in Coconut source)
    idType: T.Any=int,  #312 (line in Coconut source)
    idColumn: str="id",  #313 (line in Coconut source)
    defaults: T.Mapping[str, str]=_NONE,  #314 (line in Coconut source)
    sqlTypes: T.Mapping[str, SqlType]=_NONE,  #315 (line in Coconut source)
    onDelete: T.Mapping[str, CascadeAction]=_NONE,  #316 (line in Coconut source)
    onUpdate: T.Mapping[str, CascadeAction]=_NONE,  #317 (line in Coconut source)
    noReference: _coconut.typing.Sequence[str]=(),  #318 (line in Coconut source)
    safeToRemove: _coconut.typing.Sequence[str]=()) -> (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]):  #319 (line in Coconut source)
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
    """  #338 (line in Coconut source)
    given = _Settings(  #339 (line in Coconut source)
        table,  #340 (line in Coconut source)
        columns,  #341 (line in Coconut source)
        unique,  #342 (line in Coconut source)
        primary,  #343 (line in Coconut source)
        idType,  #344 (line in Coconut source)
        idColumn,  #345 (line in Coconut source)
        defaults,  #346 (line in Coconut source)
        sqlTypes,  #347 (line in Coconut source)
        onDelete,  #348 (line in Coconut source)
        onUpdate,  #349 (line in Coconut source)
        noReference,  #350 (line in Coconut source)
        safeToRemove)  #351 (line in Coconut source)

    def set_on(tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #354 (line in Coconut source)
        cls: T.Any = tp  #355 (line in Coconut source)
        used = [*columns, *primary, *defaults, *sqlTypes, *onDelete, *onUpdate, *noReference] + (  #356 (line in Coconut source)
            (list)(  #360 (line in Coconut source)
            (flatten)(  #359 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((1)),  #358 (line in Coconut source)
            _unique_fields(unique)))))  #357 (line in Coconut source)
        unknown = sorted(  #362 (line in Coconut source)
            {name for name in used if name not in cls._fields and name != "Id"})  #363 (line in Coconut source)
        if unknown:  #365 (line in Coconut source)
            raise TypeError(f"{cls.__name__} has no field {unknown[0]!r}")  #366 (line in Coconut source)
        cls.__persistSettings__ = given  # NOQA (setting the class's attribute)  #367 (line in Coconut source)
        return tp  #368 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_on, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #354 (line in Coconut source)


    return set_on  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #306 (line in Coconut source)


def _unique_fields(unique: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Tuple[str, ...]])]:  #373 (line in Coconut source)
    return [(name, tuple(names)) for name, names in unique.items()] if (isinstance)(unique, T.Mapping) else ([(  #374 (line in Coconut source)
                "Unique" + "".join((name[:1].upper() + name[1:] for name in names)),  #377 (line in Coconut source)
                tuple(names))  #378 (line in Coconut source)
            for names in unique])  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_fields)  #373 (line in Coconut source)


_DEFAULT_SETTINGS = _Settings(None, {}, (), (), int, "id", {}, {}, {}, {}, (), ())  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def toDatabaseName(name: str) -> str:  #388 (line in Coconut source)
    """
    psToDBName lowerCaseSettings :: Text -> Text
    -- toDatabaseName("BlogPost") == "blog_post"
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of("".join(("_" + c.lower() if c.isupper() else c for c in name)).lstrip)("_")  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDatabaseName)  #388 (line in Coconut source)


@memoize(None)  #396 (line in Coconut source)
def entityDef(entity: T.Any) -> EntityDef:  #397 (line in Coconut source)
    """
    entityDef :: PersistEntity record => proxy record -> EntityDef
    """  #400 (line in Coconut source)
    _coconut_where_given_0 = getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS)  #415 (line in Coconut source)
    _coconut_where_fields_0 = tuple(  #416 (line in Coconut source)
        (_field_def(_coconut_where_given_0, name, tp) for name, tp in field_types(entity).items()))  #417 (line in Coconut source)
    @_coconut_tco  #419 (line in Coconut source)
    def _coconut_lambda_1(name: str):  #419 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := _coconut_where_given_0.columns.get(name)) is None:  #419 (line in Coconut source)
            return _coconut_tail_call_of(toDatabaseName)(name)  #419 (line in Coconut source)
        return __coconut_none_coalesce_0__  #419 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #419 (line in Coconut source)



    _coconut_where_column_0 = (_coconut_lambda_1)  #419 (line in Coconut source)


    return EntityDef(  #401 (line in Coconut source)
        entity,  #402 (line in Coconut source)
        (toDatabaseName(entity.__name__) if (__coconut_none_coalesce_1__ := _coconut_where_given_0.table) is None else __coconut_none_coalesce_1__),  #403 (line in Coconut source)
        nothing if _coconut_where_given_0.primary else Just(  #404 (line in Coconut source)
            _field_def(_coconut_where_given_0, "Id", _coconut_where_given_0.idType)._replace(fieldDB=_coconut_where_given_0.idColumn)),  #405 (line in Coconut source)
        tuple((field for name in _coconut_where_given_0.primary for field in _coconut_where_fields_0 if field.fieldHaskell == name)),  #407 (line in Coconut source)
        _coconut_where_fields_0,  #408 (line in Coconut source)
        tuple(  #409 (line in Coconut source)
            (UniqueDef(name, toDatabaseName(name), tuple(((field, _coconut_where_column_0(field)) for field in names)))  #410 (line in Coconut source)
            for name, names in _unique_fields(_coconut_where_given_0.unique))),  #411 (line in Coconut source)
        tuple(_coconut_where_given_0.safeToRemove))  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityDef)  #396 (line in Coconut source)


def _field_def(given: _Settings, name: str, tp: T.Any) -> FieldDef:  #422 (line in Coconut source)
    _coconut_where_inner_0 = _not_null(tp)  #434 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_where_inner_0)  #435 (line in Coconut source)


    return FieldDef(  #423 (line in Coconut source)
        name,  #424 (line in Coconut source)
        (toDatabaseName(name) if (__coconut_none_coalesce_2__ := given.columns.get(name)) is None else __coconut_none_coalesce_2__),  #425 (line in Coconut source)
        tp,  #426 (line in Coconut source)
        (sqlType(tp) if (__coconut_none_coalesce_3__ := given.sqlTypes.get(name)) is None else __coconut_none_coalesce_3__),  #427 (line in Coconut source)
        _coconut_where_inner_0 is not tp,  #428 (line in Coconut source)
        _maybe(given.defaults.get(name)),  #429 (line in Coconut source)
        Just(_coconut_where_args_0[0]) if _coconut_where_origin_0 is Key and name not in given.noReference and not _is_composite(_coconut_where_args_0[0]) else nothing,  #430 (line in Coconut source)
        _maybe(given.onDelete.get(name)),  #431 (line in Coconut source)
        _maybe(given.onUpdate.get(name)))  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_def)  #422 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[T.Any]) -> Maybe[T.Any]:  #438 (line in Coconut source)
    if x is None:  #438 (line in Coconut source)
        return nothing  #438 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #438 (line in Coconut source)


def _is_composite(entity: T.Any) -> bool:  #441 (line in Coconut source)
    return (len(getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS).primary) > 1)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_composite)  #441 (line in Coconut source)


def _not_null(tp: T.Any) -> T.Any:  #446 (line in Coconut source)
    """What a type that can be null is otherwise, or the type itself."""  #447 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #453 (line in Coconut source)


    return (  #448 (line in Coconut source)
        _coconut_where_args_1[0] if (_coconut_where_origin_1 is Maybe or _coconut_where_origin_1 is Just) and  #449 (line in Coconut source)
        _coconut_where_args_1 else T.Union[tuple((arg for arg in _coconut_where_args_1 if arg is not type(None)))] if _coconut_where_origin_1 is T.Union and type(None) in  #450 (line in Coconut source)
        _coconut_where_args_1 else tp)  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_null)  #446 (line in Coconut source)


def getEntityKeyFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #456 (line in Coconut source)
    """
    getEntityKeyFields :: EntityDef -> NonEmpty FieldDef
    -- the columns that are its key
    """  #460 (line in Coconut source)
    _coconut_case_match_to_0 = definition.entityId  #461 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #462 (line in Coconut source)
    if TYPE_CHECKING:  #462 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #462 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #462 (line in Coconut source)
        field = _coconut_sentinel  #462 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #462 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #462 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_0[0]  #462 (line in Coconut source)
            _coconut_case_match_check_0 = True  #462 (line in Coconut source)
    if _coconut_case_match_check_0:  #462 (line in Coconut source)
        field = _coconut_match_set_name_field  #462 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #462 (line in Coconut source)
        return (field,)  #462 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #463 (line in Coconut source)
        if TYPE_CHECKING:  #463 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #463 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #463 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #463 (line in Coconut source)
                _coconut_case_match_check_0 = True  #463 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #463 (line in Coconut source)
            return definition.entityPrimary  #463 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #461 (line in Coconut source)
        if TYPE_CHECKING:  #461 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #461 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #461 (line in Coconut source)
                _coconut.match_already_handled()  #461 (line in Coconut source)
            else:  #461 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #461 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #461 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #461 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntityKeyFields)  #456 (line in Coconut source)


def keyAndEntityFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #466 (line in Coconut source)
    """
    keyAndEntityFields :: EntityDef -> NonEmpty FieldDef
    -- all of the columns of a table, without those of a key that's some of its fields twice
    """  #470 (line in Coconut source)
    _coconut_case_match_to_1 = definition.entityId  #471 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #472 (line in Coconut source)
    if TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #472 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #472 (line in Coconut source)
        field = _coconut_sentinel  #472 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #472 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #472 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_2[0]  #472 (line in Coconut source)
            _coconut_case_match_check_1 = True  #472 (line in Coconut source)
    if _coconut_case_match_check_1:  #472 (line in Coconut source)
        field = _coconut_match_set_name_field  #472 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #472 (line in Coconut source)
        return (field, *definition.entityFields)  #472 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #473 (line in Coconut source)
        if TYPE_CHECKING:  #473 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #473 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #473 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #473 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #473 (line in Coconut source)
                _coconut_case_match_check_1 = True  #473 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #473 (line in Coconut source)
            return definition.entityFields  #473 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #471 (line in Coconut source)
        if TYPE_CHECKING:  #471 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #471 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #471 (line in Coconut source)
                _coconut.match_already_handled()  #471 (line in Coconut source)
            else:  #471 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #471 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #471 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_1)  #471 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyAndEntityFields)  #466 (line in Coconut source)


def persistFieldDef(field: EntityField[T.Any, T.Any]) -> FieldDef:  #476 (line in Coconut source)
    """
    persistFieldDef :: PersistEntity record => EntityField record typ -> FieldDef
    """  #479 (line in Coconut source)
    _coconut_where_columns_0 = keyAndEntityFields(entityDef(field.entity))  #481 (line in Coconut source)


    return next((found for found in _coconut_where_columns_0 if found.fieldHaskell == field.name))  #480 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFieldDef)  #476 (line in Coconut source)


def toPersistFields(record: T.Any) -> T.List[PersistValue]:  #484 (line in Coconut source)
    """
    toPersistFields :: PersistEntity record => record -> [PersistValue]
    """  #487 (line in Coconut source)
    return [toPersistValue(getattr(record, name)) for name in type(record)._fields]  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPersistFields)  #484 (line in Coconut source)


@memoize(None)  #491 (line in Coconut source)
def _record_parsers(entity: T.Any) -> T.List[T.Any]:  #492 (line in Coconut source)
    return [persistParser(field.fieldType) for field in entityDef(entity).entityFields]  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_parsers)  #491 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #497 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def fromPersistValues(entity: type[_coconut_typevar_R_8], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, _coconut_typevar_R_8]:  #497 (line in Coconut source)
    """
    fromPersistValues :: PersistEntity record => [PersistValue] -> Either Text record
    """  #500 (line in Coconut source)
    tp: T.Any = entity  #501 (line in Coconut source)
    parsers = _record_parsers(entity)  #502 (line in Coconut source)
    if len(parsers) != len(values):  #503 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{tp.__name__}: expected {len(parsers)} columns, not {len(values)}")  #504 (line in Coconut source)
    parsed = [parser(value) for parser, value in zip(parsers, values)]  #505 (line in Coconut source)
    _coconut_case_match_to_2 = [(name, x.x) for name, x in zip(tp._fields, parsed) if (isinstance)(x, Left)]  #506 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #507 (line in Coconut source)
    if TYPE_CHECKING:  #507 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #507 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #507 (line in Coconut source)
        name = _coconut_sentinel  #507 (line in Coconut source)
        err = _coconut_sentinel  #507 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #507 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2[0]  #507 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #507 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #507 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[1]  #507 (line in Coconut source)
            _coconut_case_match_check_2 = True  #507 (line in Coconut source)
    if _coconut_case_match_check_2:  #507 (line in Coconut source)
        name = _coconut_match_set_name_name  #507 (line in Coconut source)
        err = _coconut_match_set_name_err  #507 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #507 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, err)] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #507 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #507 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"field {toDatabaseName(name)}: {err}")  #508 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #509 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tp(*[x.x for x in parsed]))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPersistValues)  #497 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #513 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def fromEntityValues(  #513 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #514 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #515 (line in Coconut source)
    ) -> Either[str, Entity[_coconut_typevar_R_9]]:  #516 (line in Coconut source)
    """
    parseEntityValues :: PersistEntity record => EntityDef -> [PersistValue] -> Either Text (Entity record)
    -- from the columns of keyAndEntityFields
    """  #520 (line in Coconut source)
    _coconut_where_definition_0 = entityDef(entity)  #522 (line in Coconut source)
    _coconut_where_in_record_0 = list(values) if _coconut_where_definition_0.entityPrimary else list(values[1:])  #523 (line in Coconut source)
    _coconut_where_record_0 = fromPersistValues(entity, _coconut_where_in_record_0)  #524 (line in Coconut source)
    _coconut_where_names_0 = [field.fieldHaskell for field in _coconut_where_definition_0.entityFields]  #525 (line in Coconut source)
    _coconut_where_key_values_0 = (  #526 (line in Coconut source)
            [_coconut_where_in_record_0[_coconut_where_names_0.index(field.fieldHaskell)]  #528 (line in Coconut source)
            for field in _coconut_where_definition_0.entityPrimary]  #529 (line in Coconut source)
        or list(values[:1]))  #531 (line in Coconut source)
    _coconut_where_parsed_key_0 = keyFromValues(entity, _coconut_where_key_values_0)  #533 (line in Coconut source)


# Unique keys:


    return _coconut_tail_call_of(either)(Left, lambda key: either(Left, lambda x: Right(Entity(key, x)), _coconut_where_record_0), _coconut_where_parsed_key_0)  #521 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntityValues)  #513 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #539 (line in Coconut source)
if TYPE_CHECKING:  #539 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.Tuple['type[_coconut_typevar_R_10]', 'str', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_10]):  #539 (line in Coconut source)
        __match_args__ = ('entity', 'constraint', 'values')  #539 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_10]', constraint: 'str', values: 'T.Tuple[T.Any, ...]'):  #539 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #539 (line in Coconut source)
        @_coconut.property  #539 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_10]':  #539 (line in Coconut source)
            raise _coconut.NotImplementedError()  #539 (line in Coconut source)
        @_coconut.property  #539 (line in Coconut source)
        def constraint(self) -> 'str':  #539 (line in Coconut source)
            raise _coconut.NotImplementedError()  #539 (line in Coconut source)
        @_coconut.property  #539 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #539 (line in Coconut source)
            raise _coconut.NotImplementedError()  #539 (line in Coconut source)
else:  #539 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.NamedTuple("Unique", [("entity", 'type[_coconut_typevar_R_10]'), ("constraint", 'str'), ("values", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_R_10]):  #539 (line in Coconut source)
        __slots__ = ()  #539 (line in Coconut source)
class Unique(_coconut_data_fields_Unique[_coconut_typevar_R_10], _coconut.typing.Generic[_coconut_typevar_R_10]):  #539 (line in Coconut source)
    """
    data Unique record -- UniqueName "ann" is unique(Person, name="ann")
    -- the values of fields that only one row of a table can have
    """  #543 (line in Coconut source)

    __slots__ = ()  #539 (line in Coconut source)
    _coconut_is_data = True  #539 (line in Coconut source)
    __match_args__ = ('entity', 'constraint', 'values')  #539 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #539 (line in Coconut source)
    def __eq__(self, other):  #539 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #539 (line in Coconut source)
    def __hash__(self):  #539 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #539 (line in Coconut source)
    if not TYPE_CHECKING:  #539 (line in Coconut source)
        entity: type[_coconut_typevar_R_10]  #539 (line in Coconut source)
        constraint: str  #539 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #539 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #539 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #539 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #539 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #539 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, constraint, values,) = _coconut.data_field_getters(3)  #539 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #539 (line in Coconut source)

    def __repr__(self) -> str:  #545 (line in Coconut source)
        _coconut_where_fields_1 = ", ".join(  #546 (line in Coconut source)
            (f"{name}={x!r}"  #547 (line in Coconut source)
            for (name, _), x in zip(_unique_def(self).uniqueFields, self.values)))  #548 (line in Coconut source)

        return f"unique({self.entity.__name__}, {_coconut_where_fields_1})"  #545 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #551 (line in Coconut source)
        text = " ".join([self.constraint, *(showsPrec(11, x)("") for x in self.values)])  #552 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #553 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'constraint', 'values'))  #553 (line in Coconut source)

_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #556 (line in Coconut source)

def unique(entity: type[_coconut_typevar_R_11], **values: T.Any) -> Unique[_coconut_typevar_R_11]:  #556 (line in Coconut source)
    """
    unique -- (not in Haskell, where each unique key has a constructor)
    -- the unique key with these fields: unique(Person, name="ann")
    """  #560 (line in Coconut source)
    _coconut_case_match_to_3 = [found for found in entityDef(entity).entityUniques if {name for name, _ in found.uniqueFields} == set(values)]  #561 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #562 (line in Coconut source)
    if TYPE_CHECKING:  #562 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #562 (line in Coconut source)
        found = _coconut_sentinel  #562 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #562 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_case_match_to_3[0]  #562 (line in Coconut source)
        _coconut_case_match_check_3 = True  #562 (line in Coconut source)
    if _coconut_case_match_check_3:  #562 (line in Coconut source)
        found = _coconut_match_set_name_found  #562 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #562 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [found] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #562 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #562 (line in Coconut source)
        return Unique(  #563 (line in Coconut source)
            entity,  #564 (line in Coconut source)
            found.uniqueHaskell,  #565 (line in Coconut source)
            tuple((values[name] for name, _ in found.uniqueFields)))  #566 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #568 (line in Coconut source)
        raise TypeError(  #569 (line in Coconut source)
            f"{entity.__name__} has no unique key of {', '.join(values) or 'nothing'}")  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique)  #556 (line in Coconut source)


def _unique_def(key: Unique[T.Any]) -> UniqueDef:  #574 (line in Coconut source)
    return next(  #575 (line in Coconut source)
        (found  #576 (line in Coconut source)
        for found in entityDef(key.entity).entityUniques  #577 (line in Coconut source)
        if found.uniqueHaskell == key.constraint))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_def)  #574 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #582 (line in Coconut source)

def persistUniqueKeys(record: _coconut_typevar_R_12) -> T.List[Unique[_coconut_typevar_R_12]]:  #582 (line in Coconut source)
    """
    persistUniqueKeys :: PersistEntity record => record -> [Unique record]
    """  #585 (line in Coconut source)
    return [  #586 (line in Coconut source)
        Unique(  #587 (line in Coconut source)
            type(record),  #588 (line in Coconut source)
            found.uniqueHaskell,  #589 (line in Coconut source)
            tuple((getattr(record, name) for name, _ in found.uniqueFields)))  #590 (line in Coconut source)
        for found in entityDef(type(record)).entityUniques]  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueKeys)  #582 (line in Coconut source)


def persistUniqueToFieldNames(key: Unique[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #596 (line in Coconut source)
    """
    persistUniqueToFieldNames :: Unique record -> NonEmpty (FieldNameHS, FieldNameDB)
    """  #599 (line in Coconut source)
    return list(_unique_def(key).uniqueFields)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToFieldNames)  #596 (line in Coconut source)


def persistUniqueToValues(key: Unique[T.Any]) -> T.List[PersistValue]:  #603 (line in Coconut source)
    """
    persistUniqueToValues :: Unique record -> [PersistValue]
    """  #606 (line in Coconut source)
    return list(map(toPersistValue, key.values))  #607 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToValues)  #603 (line in Coconut source)


class _coconut_union_PersistFilter(_coconut.union_base):  #613 (line in Coconut source)
    """
    data PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter Text
    """  #616 (line in Coconut source)
    __slots__ = ()  #613 (line in Coconut source)
    if TYPE_CHECKING:  #613 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eq], _coconut.typing.Type[Ne], _coconut.typing.Type[Gt], _coconut.typing.Type[Lt], _coconut.typing.Type[Ge], _coconut.typing.Type[Le], _coconut.typing.Type[In], _coconut.typing.Type[NotIn], _coconut.typing.Type[BackendSpecificFilter]], ...]]'  #613 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistFilter]]'  #613 (line in Coconut source)
    else:  #613 (line in Coconut source)
        _coconut_union_variants = ('Eq', 'Ne', 'Gt', 'Lt', 'Ge', 'Le', 'In', 'NotIn', 'BackendSpecificFilter')  #613 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistFilter'))(_coconut_union_PersistFilter)  #613 (line in Coconut source)
class Eq(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Eq", ()), _coconut.union_variant):  #617 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ()  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)

class Ne(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ne", ()), _coconut.union_variant):  #618 (line in Coconut source)
    __slots__ = ()  #618 (line in Coconut source)
    _coconut_is_data = True  #618 (line in Coconut source)
    __match_args__ = ()  #618 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #618 (line in Coconut source)
    def __eq__(self, other):  #618 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #618 (line in Coconut source)
    def __hash__(self):  #618 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #618 (line in Coconut source)
    if not TYPE_CHECKING:  #618 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #618 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #618 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #618 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #618 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #618 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #618 (line in Coconut source)

class Gt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Gt", ()), _coconut.union_variant):  #619 (line in Coconut source)
    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ()  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)

class Lt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Lt", ()), _coconut.union_variant):  #620 (line in Coconut source)
    __slots__ = ()  #620 (line in Coconut source)
    _coconut_is_data = True  #620 (line in Coconut source)
    __match_args__ = ()  #620 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #620 (line in Coconut source)
    def __eq__(self, other):  #620 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #620 (line in Coconut source)
    def __hash__(self):  #620 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #620 (line in Coconut source)
    if not TYPE_CHECKING:  #620 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #620 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #620 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #620 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #620 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #620 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #620 (line in Coconut source)

class Ge(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ge", ()), _coconut.union_variant):  #621 (line in Coconut source)
    __slots__ = ()  #621 (line in Coconut source)
    _coconut_is_data = True  #621 (line in Coconut source)
    __match_args__ = ()  #621 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #621 (line in Coconut source)
    def __eq__(self, other):  #621 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #621 (line in Coconut source)
    def __hash__(self):  #621 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #621 (line in Coconut source)
    if not TYPE_CHECKING:  #621 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #621 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #621 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #621 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #621 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #621 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #621 (line in Coconut source)

class Le(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Le", ()), _coconut.union_variant):  #622 (line in Coconut source)
    __slots__ = ()  #622 (line in Coconut source)
    _coconut_is_data = True  #622 (line in Coconut source)
    __match_args__ = ()  #622 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #622 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #622 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #622 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #622 (line in Coconut source)
    def __eq__(self, other):  #622 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #622 (line in Coconut source)
    def __hash__(self):  #622 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #622 (line in Coconut source)
    if not TYPE_CHECKING:  #622 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #622 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #622 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #622 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #622 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #622 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #622 (line in Coconut source)

class In(_coconut_union_PersistFilter, _coconut.collections.namedtuple("In", ()), _coconut.union_variant):  #623 (line in Coconut source)
    __slots__ = ()  #623 (line in Coconut source)
    _coconut_is_data = True  #623 (line in Coconut source)
    __match_args__ = ()  #623 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #623 (line in Coconut source)
    def __eq__(self, other):  #623 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #623 (line in Coconut source)
    def __hash__(self):  #623 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #623 (line in Coconut source)
    if not TYPE_CHECKING:  #623 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #623 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #623 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #623 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #623 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #623 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #623 (line in Coconut source)

class NotIn(_coconut_union_PersistFilter, _coconut.collections.namedtuple("NotIn", ()), _coconut.union_variant):  #624 (line in Coconut source)
    __slots__ = ()  #624 (line in Coconut source)
    _coconut_is_data = True  #624 (line in Coconut source)
    __match_args__ = ()  #624 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #624 (line in Coconut source)
    def __eq__(self, other):  #624 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #624 (line in Coconut source)
    def __hash__(self):  #624 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #624 (line in Coconut source)
    if not TYPE_CHECKING:  #624 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #624 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #624 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #624 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #624 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #624 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #624 (line in Coconut source)

class BackendSpecificFilter(_coconut_union_PersistFilter, _coconut.typing.NamedTuple("BackendSpecificFilter", [("operator_", 'str')]), _coconut.union_variant):  #625 (line in Coconut source)
    __slots__ = ()  #625 (line in Coconut source)
    _coconut_is_data = True  #625 (line in Coconut source)
    __match_args__ = ('operator_',)  #625 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #625 (line in Coconut source)
    def __eq__(self, other):  #625 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #625 (line in Coconut source)
    def __hash__(self):  #625 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #625 (line in Coconut source)
    if not TYPE_CHECKING:  #625 (line in Coconut source)
        operator_: str  #625 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #625 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #625 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #625 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #625 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #625 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operator_,) = _coconut.data_field_getters(1)  #625 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #625 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operator_',))  #625 (line in Coconut source)


if TYPE_CHECKING:  #613 (line in Coconut source)
    PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter  #613 (line in Coconut source)
else:  #613 (line in Coconut source)
    _coconut_union_PersistFilter.__union_variants__ = (Eq, Ne, Gt, Lt, Ge, Le, In, NotIn, BackendSpecificFilter)  #613 (line in Coconut source)
    _coconut_union_PersistFilter.__union__ = _coconut_union_PersistFilter  #613 (line in Coconut source)
    PersistFilter = _coconut_union_PersistFilter  #613 (line in Coconut source)

_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #628 (line in Coconut source)
class _coconut_union_Filter(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_13]):  #628 (line in Coconut source)
    """
    data Filter record
      = Filter { filterField :: EntityField record typ, filterValue :: FilterValue typ, filterFilter :: PersistFilter }
      | FilterAnd [Filter record]
      | FilterOr [Filter record]
    -- which rows a query is about. In and NotIn have a list of values
    """  #635 (line in Coconut source)
    __slots__ = ()  #628 (line in Coconut source)
    if TYPE_CHECKING:  #628 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]], ...]]'  #628 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]]]'  #628 (line in Coconut source)
    else:  #628 (line in Coconut source)
        _coconut_union_variants = ('FieldFilter', 'FilterAnd', 'FilterOr')  #628 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Filter'))(_coconut_union_Filter)  #628 (line in Coconut source)
if TYPE_CHECKING:  #636 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_13, T.Any]', 'T.Any', 'PersistFilter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #636 (line in Coconut source)
        __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #636 (line in Coconut source)
        def __new__(cls,  #636 (line in Coconut source)
            filterField: 'EntityField[_coconut_typevar_R_13, T.Any]',  #637 (line in Coconut source)
            filterValue: 'T.Any',  #638 (line in Coconut source)
            filterFilter: 'PersistFilter'):  #639 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #636 (line in Coconut source)
        @_coconut.property  #636 (line in Coconut source)
        def filterField(self) -> 'EntityField[_coconut_typevar_R_13, T.Any]':  #636 (line in Coconut source)
            raise _coconut.NotImplementedError()  #636 (line in Coconut source)
        @_coconut.property  #636 (line in Coconut source)
        def filterValue(self) -> 'T.Any':  #636 (line in Coconut source)
            raise _coconut.NotImplementedError()  #636 (line in Coconut source)
        @_coconut.property  #636 (line in Coconut source)
        def filterFilter(self) -> 'PersistFilter':  #636 (line in Coconut source)
            raise _coconut.NotImplementedError()  #636 (line in Coconut source)
else:  #636 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.NamedTuple("FieldFilter", [("filterField", 'EntityField[_coconut_typevar_R_13, T.Any]'), ("filterValue", 'T.Any'), ("filterFilter", 'PersistFilter')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #636 (line in Coconut source)
        __slots__ = ()  #636 (line in Coconut source)
class FieldFilter(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FieldFilter[_coconut_typevar_R_13], _coconut.union_variant):  #636 (line in Coconut source)
    __slots__ = ()  #636 (line in Coconut source)
    _coconut_is_data = True  #636 (line in Coconut source)
    __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #636 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #636 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #636 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #636 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #636 (line in Coconut source)
    def __eq__(self, other):  #636 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #636 (line in Coconut source)
    def __hash__(self):  #636 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #636 (line in Coconut source)
    if not TYPE_CHECKING:  #636 (line in Coconut source)
        filterField: EntityField[_coconut_typevar_R_13, T.Any]  #636 (line in Coconut source)
        filterValue: T.Any  #636 (line in Coconut source)
        filterFilter: PersistFilter  #636 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #636 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #636 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #636 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #636 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #636 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filterField, filterValue, filterFilter,) = _coconut.data_field_getters(3)  #636 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #636 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filterField', 'filterValue', 'filterFilter'))  #636 (line in Coconut source)
if TYPE_CHECKING:  #641 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #641 (line in Coconut source)
        __match_args__ = ('filters',)  #641 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterAnd[_coconut.typing.Any]':  #641 (line in Coconut source)
            raise _coconut.NotImplementedError()  #641 (line in Coconut source)
        @_coconut.property  #641 (line in Coconut source)
        def filters(self) -> 'T.Any':  #641 (line in Coconut source)
            raise _coconut.NotImplementedError()  #641 (line in Coconut source)
else:  #641 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.NamedTuple("FilterAnd", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #641 (line in Coconut source)
        __slots__ = ()  #641 (line in Coconut source)
class FilterAnd(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterAnd[_coconut_typevar_R_13], _coconut.union_variant):  #641 (line in Coconut source)
    __slots__ = ()  #641 (line in Coconut source)
    _coconut_is_data = True  #641 (line in Coconut source)
    __match_args__ = ('filters',)  #641 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #641 (line in Coconut source)
    def __eq__(self, other):  #641 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #641 (line in Coconut source)
    def __hash__(self):  #641 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #641 (line in Coconut source)
    if not TYPE_CHECKING:  #641 (line in Coconut source)
        filters: T.Any  #641 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #641 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #641 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #641 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #641 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #641 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #641 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #641 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #641 (line in Coconut source)
if TYPE_CHECKING:  #642 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #642 (line in Coconut source)
        __match_args__ = ('filters',)  #642 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterOr[_coconut.typing.Any]':  #642 (line in Coconut source)
            raise _coconut.NotImplementedError()  #642 (line in Coconut source)
        @_coconut.property  #642 (line in Coconut source)
        def filters(self) -> 'T.Any':  #642 (line in Coconut source)
            raise _coconut.NotImplementedError()  #642 (line in Coconut source)
else:  #642 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.NamedTuple("FilterOr", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #642 (line in Coconut source)
        __slots__ = ()  #642 (line in Coconut source)
class FilterOr(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterOr[_coconut_typevar_R_13], _coconut.union_variant):  #642 (line in Coconut source)
    __slots__ = ()  #642 (line in Coconut source)
    _coconut_is_data = True  #642 (line in Coconut source)
    __match_args__ = ('filters',)  #642 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #642 (line in Coconut source)
    def __eq__(self, other):  #642 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #642 (line in Coconut source)
    def __hash__(self):  #642 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #642 (line in Coconut source)
    if not TYPE_CHECKING:  #642 (line in Coconut source)
        filters: T.Any  #642 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #642 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #642 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #642 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #642 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #642 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #642 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #642 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #642 (line in Coconut source)


if TYPE_CHECKING:  #628 (line in Coconut source)
    Filter = _coconut.typing.Union[FieldFilter[_coconut_typevar_R_13], FilterAnd[_coconut_typevar_R_13], FilterOr[_coconut_typevar_R_13]]  #628 (line in Coconut source)
else:  #628 (line in Coconut source)
    _coconut_union_Filter.__union_variants__ = (FieldFilter, FilterAnd, FilterOr)  #628 (line in Coconut source)
    _coconut_union_Filter.__union__ = _coconut_union_Filter  #628 (line in Coconut source)
    Filter = _coconut_union_Filter  #628 (line in Coconut source)

class _coconut_union_PersistUpdate(_coconut.union_base):  #645 (line in Coconut source)
    """
    data PersistUpdate = Assign | Add | Subtract | Multiply | Divide | BackendSpecificUpdate Text
    """  #648 (line in Coconut source)
    __slots__ = ()  #645 (line in Coconut source)
    if TYPE_CHECKING:  #645 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Add], _coconut.typing.Type[Subtract], _coconut.typing.Type[Multiply], _coconut.typing.Type[Divide]], ...]]'  #645 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistUpdate]]'  #645 (line in Coconut source)
    else:  #645 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Add', 'Subtract', 'Multiply', 'Divide')  #645 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistUpdate'))(_coconut_union_PersistUpdate)  #645 (line in Coconut source)
class Assign(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Assign", ()), _coconut.union_variant):  #649 (line in Coconut source)
    __slots__ = ()  #649 (line in Coconut source)
    _coconut_is_data = True  #649 (line in Coconut source)
    __match_args__ = ()  #649 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #649 (line in Coconut source)
    def __eq__(self, other):  #649 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #649 (line in Coconut source)
    def __hash__(self):  #649 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #649 (line in Coconut source)
    if not TYPE_CHECKING:  #649 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #649 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #649 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #649 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #649 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #649 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #649 (line in Coconut source)

class Add(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Add", ()), _coconut.union_variant):  #650 (line in Coconut source)
    __slots__ = ()  #650 (line in Coconut source)
    _coconut_is_data = True  #650 (line in Coconut source)
    __match_args__ = ()  #650 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #650 (line in Coconut source)
    def __eq__(self, other):  #650 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #650 (line in Coconut source)
    def __hash__(self):  #650 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #650 (line in Coconut source)
    if not TYPE_CHECKING:  #650 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #650 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #650 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #650 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #650 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #650 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #650 (line in Coconut source)

class Subtract(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Subtract", ()), _coconut.union_variant):  #651 (line in Coconut source)
    __slots__ = ()  #651 (line in Coconut source)
    _coconut_is_data = True  #651 (line in Coconut source)
    __match_args__ = ()  #651 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #651 (line in Coconut source)
    def __eq__(self, other):  #651 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #651 (line in Coconut source)
    def __hash__(self):  #651 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #651 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #651 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #651 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #651 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #651 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #651 (line in Coconut source)

class Multiply(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Multiply", ()), _coconut.union_variant):  #652 (line in Coconut source)
    __slots__ = ()  #652 (line in Coconut source)
    _coconut_is_data = True  #652 (line in Coconut source)
    __match_args__ = ()  #652 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #652 (line in Coconut source)
    def __eq__(self, other):  #652 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #652 (line in Coconut source)
    def __hash__(self):  #652 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #652 (line in Coconut source)
    if not TYPE_CHECKING:  #652 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #652 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #652 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #652 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #652 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #652 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #652 (line in Coconut source)

class Divide(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Divide", ()), _coconut.union_variant):  #653 (line in Coconut source)
    __slots__ = ()  #653 (line in Coconut source)
    _coconut_is_data = True  #653 (line in Coconut source)
    __match_args__ = ()  #653 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #653 (line in Coconut source)
    def __eq__(self, other):  #653 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #653 (line in Coconut source)
    def __hash__(self):  #653 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #653 (line in Coconut source)
    if not TYPE_CHECKING:  #653 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #653 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #653 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #653 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #653 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #653 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #653 (line in Coconut source)



if TYPE_CHECKING:  #645 (line in Coconut source)
    PersistUpdate = Assign | Add | Subtract | Multiply | Divide  #645 (line in Coconut source)
else:  #645 (line in Coconut source)
    _coconut_union_PersistUpdate.__union_variants__ = (Assign, Add, Subtract, Multiply, Divide)  #645 (line in Coconut source)
    _coconut_union_PersistUpdate.__union__ = _coconut_union_PersistUpdate  #645 (line in Coconut source)
    PersistUpdate = _coconut_union_PersistUpdate  #645 (line in Coconut source)

_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #656 (line in Coconut source)
if TYPE_CHECKING:  #656 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_14, T.Any]', 'T.Any', 'PersistUpdate'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_14]):  #656 (line in Coconut source)
        __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #656 (line in Coconut source)
        def __new__(cls,  #656 (line in Coconut source)
            updateField: 'EntityField[_coconut_typevar_R_14, T.Any]',  #657 (line in Coconut source)
            updateValue: 'T.Any',  #658 (line in Coconut source)
            updateUpdate: 'PersistUpdate'):  #659 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #656 (line in Coconut source)
        @_coconut.property  #656 (line in Coconut source)
        def updateField(self) -> 'EntityField[_coconut_typevar_R_14, T.Any]':  #656 (line in Coconut source)
            raise _coconut.NotImplementedError()  #656 (line in Coconut source)
        @_coconut.property  #656 (line in Coconut source)
        def updateValue(self) -> 'T.Any':  #656 (line in Coconut source)
            raise _coconut.NotImplementedError()  #656 (line in Coconut source)
        @_coconut.property  #656 (line in Coconut source)
        def updateUpdate(self) -> 'PersistUpdate':  #656 (line in Coconut source)
            raise _coconut.NotImplementedError()  #656 (line in Coconut source)
else:  #656 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.NamedTuple("Update", [("updateField", 'EntityField[_coconut_typevar_R_14, T.Any]'), ("updateValue", 'T.Any'), ("updateUpdate", 'PersistUpdate')]), _coconut.typing.Generic[_coconut_typevar_R_14]):  #656 (line in Coconut source)
        __slots__ = ()  #656 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_R_14], _coconut.typing.Generic[_coconut_typevar_R_14]):  #656 (line in Coconut source)
    """
    data Update record = Update
      { updateField :: EntityField record typ, updateValue :: typ, updateUpdate :: PersistUpdate }
    -- a change to a field of some rows
    """  #665 (line in Coconut source)


    __slots__ = ()  #656 (line in Coconut source)
    _coconut_is_data = True  #656 (line in Coconut source)
    __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #656 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #656 (line in Coconut source)
    def __eq__(self, other):  #656 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #656 (line in Coconut source)
    def __hash__(self):  #656 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #656 (line in Coconut source)
    if not TYPE_CHECKING:  #656 (line in Coconut source)
        updateField: EntityField[_coconut_typevar_R_14, T.Any]  #656 (line in Coconut source)
        updateValue: T.Any  #656 (line in Coconut source)
        updateUpdate: PersistUpdate  #656 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #656 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #656 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #656 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #656 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #656 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateField, updateValue, updateUpdate,) = _coconut.data_field_getters(3)  #656 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #656 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateField', 'updateValue', 'updateUpdate'))  #656 (line in Coconut source)

_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #668 (line in Coconut source)
class _coconut_union_SelectOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_15]):  #668 (line in Coconut source)
    """
    data SelectOpt record
      = Asc (EntityField record typ) | Desc (EntityField record typ) | OffsetBy Int | LimitTo Int
    -- the order of a query's results, and which of them there are
    """  #673 (line in Coconut source)
    __slots__ = ()  #668 (line in Coconut source)
    if TYPE_CHECKING:  #668 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]], ...]]'  #668 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]]]'  #668 (line in Coconut source)
    else:  #668 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc', 'OffsetBy', 'LimitTo')  #668 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SelectOpt'))(_coconut_union_SelectOpt)  #668 (line in Coconut source)
if TYPE_CHECKING:  #674 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #674 (line in Coconut source)
        __match_args__ = ('field',)  #674 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #674 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #674 (line in Coconut source)
        @_coconut.property  #674 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #674 (line in Coconut source)
            raise _coconut.NotImplementedError()  #674 (line in Coconut source)
else:  #674 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.NamedTuple("Asc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #674 (line in Coconut source)
        __slots__ = ()  #674 (line in Coconut source)
class Asc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Asc[_coconut_typevar_R_15], _coconut.union_variant):  #674 (line in Coconut source)
    __slots__ = ()  #674 (line in Coconut source)
    _coconut_is_data = True  #674 (line in Coconut source)
    __match_args__ = ('field',)  #674 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #674 (line in Coconut source)
    def __eq__(self, other):  #674 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #674 (line in Coconut source)
    def __hash__(self):  #674 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #674 (line in Coconut source)
    if not TYPE_CHECKING:  #674 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #674 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #674 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #674 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #674 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #674 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #674 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #674 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #674 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #674 (line in Coconut source)
if TYPE_CHECKING:  #675 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #675 (line in Coconut source)
        __match_args__ = ('field',)  #675 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #675 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #675 (line in Coconut source)
        @_coconut.property  #675 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #675 (line in Coconut source)
            raise _coconut.NotImplementedError()  #675 (line in Coconut source)
else:  #675 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.NamedTuple("Desc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #675 (line in Coconut source)
        __slots__ = ()  #675 (line in Coconut source)
class Desc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Desc[_coconut_typevar_R_15], _coconut.union_variant):  #675 (line in Coconut source)
    __slots__ = ()  #675 (line in Coconut source)
    _coconut_is_data = True  #675 (line in Coconut source)
    __match_args__ = ('field',)  #675 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #675 (line in Coconut source)
    def __eq__(self, other):  #675 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #675 (line in Coconut source)
    def __hash__(self):  #675 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #675 (line in Coconut source)
    if not TYPE_CHECKING:  #675 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #675 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #675 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #675 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #675 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #675 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #675 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #675 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #675 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #675 (line in Coconut source)
if TYPE_CHECKING:  #676 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #676 (line in Coconut source)
        __match_args__ = ('n',)  #676 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'OffsetBy[_coconut.typing.Any]':  #676 (line in Coconut source)
            raise _coconut.NotImplementedError()  #676 (line in Coconut source)
        @_coconut.property  #676 (line in Coconut source)
        def n(self) -> 'int':  #676 (line in Coconut source)
            raise _coconut.NotImplementedError()  #676 (line in Coconut source)
else:  #676 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.NamedTuple("OffsetBy", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #676 (line in Coconut source)
        __slots__ = ()  #676 (line in Coconut source)
class OffsetBy(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_OffsetBy[_coconut_typevar_R_15], _coconut.union_variant):  #676 (line in Coconut source)
    __slots__ = ()  #676 (line in Coconut source)
    _coconut_is_data = True  #676 (line in Coconut source)
    __match_args__ = ('n',)  #676 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #676 (line in Coconut source)
    def __eq__(self, other):  #676 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #676 (line in Coconut source)
    def __hash__(self):  #676 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #676 (line in Coconut source)
    if not TYPE_CHECKING:  #676 (line in Coconut source)
        n: int  #676 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #676 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #676 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #676 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #676 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #676 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #676 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #676 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #676 (line in Coconut source)
if TYPE_CHECKING:  #677 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #677 (line in Coconut source)
        __match_args__ = ('n',)  #677 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'LimitTo[_coconut.typing.Any]':  #677 (line in Coconut source)
            raise _coconut.NotImplementedError()  #677 (line in Coconut source)
        @_coconut.property  #677 (line in Coconut source)
        def n(self) -> 'int':  #677 (line in Coconut source)
            raise _coconut.NotImplementedError()  #677 (line in Coconut source)
else:  #677 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.NamedTuple("LimitTo", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #677 (line in Coconut source)
        __slots__ = ()  #677 (line in Coconut source)
class LimitTo(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_LimitTo[_coconut_typevar_R_15], _coconut.union_variant):  #677 (line in Coconut source)
    __slots__ = ()  #677 (line in Coconut source)
    _coconut_is_data = True  #677 (line in Coconut source)
    __match_args__ = ('n',)  #677 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #677 (line in Coconut source)
    def __eq__(self, other):  #677 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #677 (line in Coconut source)
    def __hash__(self):  #677 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #677 (line in Coconut source)
    if not TYPE_CHECKING:  #677 (line in Coconut source)
        n: int  #677 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #677 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #677 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #677 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #677 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #677 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #677 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #677 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #677 (line in Coconut source)


if TYPE_CHECKING:  #668 (line in Coconut source)
    SelectOpt = _coconut.typing.Union[Asc[_coconut_typevar_R_15], Desc[_coconut_typevar_R_15], OffsetBy[_coconut_typevar_R_15], LimitTo[_coconut_typevar_R_15]]  #668 (line in Coconut source)
else:  #668 (line in Coconut source)
    _coconut_union_SelectOpt.__union_variants__ = (Asc, Desc, OffsetBy, LimitTo)  #668 (line in Coconut source)
    _coconut_union_SelectOpt.__union__ = _coconut_union_SelectOpt  #668 (line in Coconut source)
    SelectOpt = _coconut_union_SelectOpt  #668 (line in Coconut source)

def limitOffsetOrder(opts: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> (_coconut.typing.Tuple[int, int, T.List[SelectOpt[T.Any]]]):  #680 (line in Coconut source)
    """
    limitOffsetOrder :: PersistEntity val => [SelectOpt val] -> (Int, Int, [SelectOpt val])
    -- the first of each (0 if there's none), and the rest
    """  #684 (line in Coconut source)
    return (  #685 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, LimitTo)), 0),  #686 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, OffsetBy)), 0),  #687 (line in Coconut source)
        [opt for opt in opts if not (isinstance)(opt, (LimitTo, OffsetBy))])  #688 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitOffsetOrder)  #680 (line in Coconut source)


class PersistException(Exception):  #695 (line in Coconut source)
    """
    data PersistException
    -- something that shouldn't be in the database, or should be, but isn't
    """  #699 (line in Coconut source)


class PersistError(PersistException):  #702 (line in Coconut source)
    """PersistError Text -- a general error"""  #703 (line in Coconut source)


class PersistMarshalError(PersistException):  #706 (line in Coconut source)
    """PersistMarshalError Text -- a value that isn't of the type of its field"""  #707 (line in Coconut source)


class PersistInvalidField(PersistException):  #710 (line in Coconut source)
    """PersistInvalidField Text"""  #711 (line in Coconut source)


class PersistForeignConstraintUnmet(PersistException):  #714 (line in Coconut source)
    """PersistForeignConstraintUnmet Text -- a key with no row, given to getJust or belongsToJust"""  #715 (line in Coconut source)


class OnlyUniqueException(PersistException):  #718 (line in Coconut source)
    """
    data OnlyUniqueException = OnlyUniqueException String
    -- the type should have exactly one unique key
    """  #722 (line in Coconut source)


class UpdateException(PersistException):  #725 (line in Coconut source)
    """
    data UpdateException = KeyNotFound String | UpsertError String
    """  #728 (line in Coconut source)


class KeyNotFound(UpdateException):  #731 (line in Coconut source)
    """KeyNotFound String -- updateGet's row isn't there"""  #732 (line in Coconut source)


class UpsertError(UpdateException):  #735 (line in Coconut source)
    """UpsertError String"""  #736 (line in Coconut source)


__all__ = [  #739 (line in Coconut source)
    "Key",  #740 (line in Coconut source)
    "toSqlKey",  #741 (line in Coconut source)
    "fromSqlKey",  #742 (line in Coconut source)
    "keyToValues",  #743 (line in Coconut source)
    "keyFromValues",  #744 (line in Coconut source)
    "Entity",  #745 (line in Coconut source)
    "EntityField",  #746 (line in Coconut source)
    "EntityFields",  #747 (line in Coconut source)
    "entityFields",  #748 (line in Coconut source)
    "persistIdField",  #749 (line in Coconut source)
    "CascadeAction",  #750 (line in Coconut source)
    "FieldDef",  #751 (line in Coconut source)
    "UniqueDef",  #752 (line in Coconut source)
    "EntityDef",  #753 (line in Coconut source)
    "entity",  #754 (line in Coconut source)
    "toDatabaseName",  #755 (line in Coconut source)
    "entityDef",  #756 (line in Coconut source)
    "getEntityKeyFields",  #757 (line in Coconut source)
    "keyAndEntityFields",  #758 (line in Coconut source)
    "persistFieldDef",  #759 (line in Coconut source)
    "toPersistFields",  #760 (line in Coconut source)
    "fromPersistValues",  #761 (line in Coconut source)
    "fromEntityValues",  #762 (line in Coconut source)
    "Unique",  #763 (line in Coconut source)
    "unique",  #764 (line in Coconut source)
    "persistUniqueKeys",  #765 (line in Coconut source)
    "persistUniqueToFieldNames",  #766 (line in Coconut source)
    "persistUniqueToValues",  #767 (line in Coconut source)
    "PersistFilter",  #768 (line in Coconut source)
    "Filter",  #769 (line in Coconut source)
    "PersistUpdate",  #770 (line in Coconut source)
    "Update",  #771 (line in Coconut source)
    "SelectOpt",  #772 (line in Coconut source)
    "limitOffsetOrder",  #773 (line in Coconut source)
    "PersistException",  #774 (line in Coconut source)
    "PersistError",  #775 (line in Coconut source)
    "PersistMarshalError",  #776 (line in Coconut source)
    "PersistInvalidField",  #777 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #778 (line in Coconut source)
    "OnlyUniqueException",  #779 (line in Coconut source)
    "UpdateException",  #780 (line in Coconut source)
    "KeyNotFound",  #781 (line in Coconut source)
    "UpsertError",  #782 (line in Coconut source)
    "Cascade",  #783 (line in Coconut source)
    "Restrict",  #784 (line in Coconut source)
    "SetNull",  #785 (line in Coconut source)
    "SetDefault",  #786 (line in Coconut source)
    "Eq",  #787 (line in Coconut source)
    "Ne",  #788 (line in Coconut source)
    "Gt",  #789 (line in Coconut source)
    "Lt",  #790 (line in Coconut source)
    "Ge",  #791 (line in Coconut source)
    "Le",  #792 (line in Coconut source)
    "In",  #793 (line in Coconut source)
    "NotIn",  #794 (line in Coconut source)
    "BackendSpecificFilter",  #795 (line in Coconut source)
    "FieldFilter",  #796 (line in Coconut source)
    "FilterAnd",  #797 (line in Coconut source)
    "FilterOr",  #798 (line in Coconut source)
    "Assign",  #799 (line in Coconut source)
    "Add",  #800 (line in Coconut source)
    "Subtract",  #801 (line in Coconut source)
    "Multiply",  #802 (line in Coconut source)
    "Divide",  #803 (line in Coconut source)
    "Asc",  #804 (line in Coconut source)
    "Desc",  #805 (line in Coconut source)
    "OffsetBy",  #806 (line in Coconut source)
    "LimitTo"]  #807 (line in Coconut source)
