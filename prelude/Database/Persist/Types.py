#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a53f512

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
    def __fromPersistValue__(value: PersistValue, entity: T.Any) -> Either[str, Key[T.Any]]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(keyFromValues)(entity, list(value.values) if (isinstance)(value, PersistList) else [value,])  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __sqlType__(entity: T.Any) -> SqlType:  #63 (line in Coconut source)
        _coconut_where_key_types_0 = _key_types(entity)  #65 (line in Coconut source)

        return _coconut_tail_call_of(sqlType)(_coconut_where_key_types_0[0] if len(_coconut_where_key_types_0) == 1 else list)  #64 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #67 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #68 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.unKey)  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __parseJSON__(value: T.Any, entity: T.Any) -> Either[str, Key[T.Any]]:  #72 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #73 (line in Coconut source)
        key_types = _key_types(entity)  #74 (line in Coconut source)
        tp: T.Any = key_types[0] if len(key_types) == 1 else T.Tuple[tuple(key_types)]  #75 (line in Coconut source)
        return _coconut_tail_call_of(either)(Left, lambda key: Right(Key(entity, key)), parseJSON(tp, value))  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'unKey'))  #76 (line in Coconut source)

class _KeyShown():  #79 (line in Coconut source)
    """PersonKey 1, for show."""  #80 (line in Coconut source)

    def __init__(self, key: Key[T.Any]):  #82 (line in Coconut source)
        self.key = key  # NOQA (setting a new object's fields)  #83 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #85 (line in Coconut source)
        text = f"{self.key.entity.__name__}Key {showsPrec(11, self.key.unKey)('')}"  #86 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #90 (line in Coconut source)

def toSqlKey(entity: type[_coconut_typevar_R_1], n: int) -> Key[_coconut_typevar_R_1]:  #90 (line in Coconut source)
    """
    toSqlKey :: ToBackendKey SqlBackend record => Int64 -> Key record
    """  #93 (line in Coconut source)
    return Key(entity, n)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSqlKey)  #90 (line in Coconut source)


def fromSqlKey(key: Key[T.Any]) -> int:  #97 (line in Coconut source)
    """
    fromSqlKey :: ToBackendKey SqlBackend record => Key record -> Int64
    """  #100 (line in Coconut source)
    return key.unKey  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSqlKey)  #97 (line in Coconut source)


def _key_types(entity: T.Any) -> T.List[T.Any]:  #104 (line in Coconut source)
    return [field.fieldType for field in getEntityKeyFields(entityDef(entity))]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_types)  #104 (line in Coconut source)


def keyToValues(key: Key[T.Any]) -> T.List[PersistValue]:  #108 (line in Coconut source)
    """
    keyToValues :: PersistEntity record => Key record -> [PersistValue]
    """  #111 (line in Coconut source)
    return list(map(toPersistValue, key.unKey if len(_key_types(key.entity)) > 1 else (key.unKey,)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyToValues)  #108 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def keyFromValues(entity: type[_coconut_typevar_R_2], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, Key[_coconut_typevar_R_2]]:  #115 (line in Coconut source)
    """
    keyFromValues :: PersistEntity record => [PersistValue] -> Either Text (Key record)
    """  #118 (line in Coconut source)
    _coconut_where_key_types_1 = _key_types(entity)  #123 (line in Coconut source)
    _coconut_where_made_0 = (  #124 (line in Coconut source)
        fromPersistValue(_coconut_where_key_types_1[0], values[0]) if len(_coconut_where_key_types_1) == 1 == len(values)  #125 (line in Coconut source)
        else fromPersistValue(T.cast(T.Any, T.Tuple[tuple(_coconut_where_key_types_1)]), PersistList(tuple(values))))  #126 (line in Coconut source)


    if len(_coconut_where_key_types_1) != len(values):  #121 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"a key of {entity.__name__} has {len(_coconut_where_key_types_1)} columns, not {len(values)}")  #120 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, lambda key: Right(Key(entity, key)), _coconut_where_made_0)  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyFromValues)  #115 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #130 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.Tuple['Key[_coconut_typevar_R_3]', '_coconut_typevar_R_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_3]):  #130 (line in Coconut source)
        __match_args__ = ('entityKey', 'entityVal')  #130 (line in Coconut source)
        def __new__(cls, entityKey: 'Key[_coconut_typevar_R_3]', entityVal: '_coconut_typevar_R_3'):  #130 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def entityKey(self) -> 'Key[_coconut_typevar_R_3]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def entityVal(self) -> '_coconut_typevar_R_3':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.NamedTuple("Entity", [("entityKey", 'Key[_coconut_typevar_R_3]'), ("entityVal", '_coconut_typevar_R_3')]), _coconut.typing.Generic[_coconut_typevar_R_3]):  #130 (line in Coconut source)
        __slots__ = ()  #130 (line in Coconut source)
class Entity(_coconut_data_fields_Entity[_coconut_typevar_R_3], _coconut.typing.Generic[_coconut_typevar_R_3]):  #130 (line in Coconut source)
    """
    data Entity record = Entity { entityKey :: Key record, entityVal :: record }
    -- a row of a table: which one, and what's in it
    """  #134 (line in Coconut source)

    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('entityKey', 'entityVal')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        entityKey: Key[_coconut_typevar_R_3]  #130 (line in Coconut source)
        entityVal: _coconut_typevar_R_3  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityKey, entityVal,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

    @_coconut_tco  #136 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #136 (line in Coconut source)
        from prelude.Data.Aeson import Object  #137 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #137 (line in Coconut source)
        return _coconut_tail_call_of(Object)(frozendict({"id": toJSON(self.entityKey)}) | T.cast(T.Any, toJSON(self.entityVal)).items)  #138 (line in Coconut source)


    @staticmethod  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __parseJSON__(value: T.Any, record: T.Any) -> Either[str, Entity[T.Any]]:  #141 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #142 (line in Coconut source)
        from prelude.Data.Aeson import withObject  #142 (line in Coconut source)

        @_coconut_tco  #144 (line in Coconut source)
        def parse(items: T.Mapping[str, T.Any]) -> Either[str, Entity[T.Any]]:  #144 (line in Coconut source)
            if "id" not in items:  #145 (line in Coconut source)
                return _coconut_tail_call_of(Left)("key \"id\" not found")  #145 (line in Coconut source)
            return _coconut_tail_call_of((_and_then))(parseJSON(T.cast(T.Any, Key[record]), items["id"]),  #146 (line in Coconut source)
                    (lambda key: either(Left, _coconut_base_compose(_coconut_partial(Entity, key), (Right, 0, False)), parseJSON(record, value))))  #147 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either, "Entity": lambda: Entity})  #144 (line in Coconut source)


        return _coconut_tail_call_of(withObject)("Entity", parse, value)  #151 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityKey', 'entityVal'))  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def _and_then(  #154 (line in Coconut source)
    result: Either[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]  #155 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #156 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, func, result)  #156 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #154 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #162 (line in Coconut source)
if TYPE_CHECKING:  #162 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.Tuple['type[_coconut_typevar_R_4]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #162 (line in Coconut source)
        __match_args__ = ('entity', 'name')  #162 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_4]', name: 'str') -> 'EntityField[_coconut_typevar_R_4, _coconut.typing.Any]':  #162 (line in Coconut source)
            raise _coconut.NotImplementedError()  #162 (line in Coconut source)
        @_coconut.property  #162 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_4]':  #162 (line in Coconut source)
            raise _coconut.NotImplementedError()  #162 (line in Coconut source)
        @_coconut.property  #162 (line in Coconut source)
        def name(self) -> 'str':  #162 (line in Coconut source)
            raise _coconut.NotImplementedError()  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.NamedTuple("EntityField", [("entity", 'type[_coconut_typevar_R_4]'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #162 (line in Coconut source)
        __slots__ = ()  #162 (line in Coconut source)
class EntityField(_coconut_data_fields_EntityField[_coconut_typevar_R_4, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #162 (line in Coconut source)
    """
    data EntityField record typ -- PersonAge is entityFields(Person).age
    -- a field of an entity, for filters and updates
    """  #166 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('entity', 'name')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        entity: type[_coconut_typevar_R_4]  #162 (line in Coconut source)
        name: str  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, name,) = _coconut.data_field_getters(2)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #167 (line in Coconut source)
        def _coconut_lambda_0(rest: str) -> str:  #167 (line in Coconut source)
            return repr(self) + rest  #167 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #167 (line in Coconut source)



        return (_coconut_lambda_0)  #167 (line in Coconut source)


    def __repr__(self) -> str:  #169 (line in Coconut source)
        return self.entity.__name__ + self.name[:1].upper() + self.name[1:]  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'name'))  #169 (line in Coconut source)

_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #172 (line in Coconut source)
class EntityFields(_coconut.typing.Generic[_coconut_typevar_R_5]):  #172 (line in Coconut source)
    """
    -- the fields of an entity, as attributes: with P = entityFields(Person),
    --  P.age is Haskell's PersonAge, and P.Id is PersonId
    """  #176 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_5]):  #178 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #179 (line in Coconut source)


    def __getattr__(self, name: str) -> EntityField[_coconut_typevar_R_5, T.Any]:  #181 (line in Coconut source)
        return EntityField(  #181 (line in Coconut source)
            self._entity, _checked_field(self._entity, name))  #182 (line in Coconut source)


    def __repr__(self) -> str:  #185 (line in Coconut source)
        return f"entityFields({self._entity.__name__})"  #185 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #185 (line in Coconut source)

def _checked_field(entity: T.Any, name: str) -> str:  #188 (line in Coconut source)
    """A field's name, or an AttributeError if the entity has none with it."""  #189 (line in Coconut source)
    if name != "Id" and name not in entity._fields:  #190 (line in Coconut source)
        raise AttributeError(f"{entity.__name__} has no field {name!r}")  #191 (line in Coconut source)
    return name  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_field)  #188 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #195 (line in Coconut source)

def entityFields(entity: type[_coconut_typevar_R_6]) -> EntityFields[_coconut_typevar_R_6]:  #195 (line in Coconut source)
    """
    entityFields -- (not in Haskell, where each field has a constructor)
    -- entityFields(Person).age is Haskell's PersonAge
    """  #199 (line in Coconut source)
    return EntityFields(entity)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityFields)  #195 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #203 (line in Coconut source)

def persistIdField(entity: type[_coconut_typevar_R_7]) -> EntityField[_coconut_typevar_R_7, Key[_coconut_typevar_R_7]]:  #203 (line in Coconut source)
    """
    persistIdField :: EntityField record (Key record)
    """  #206 (line in Coconut source)
    return EntityField(entity, "Id")  #207 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistIdField)  #203 (line in Coconut source)


class _coconut_union_CascadeAction(_coconut.union_base):  #213 (line in Coconut source)
    """
    data CascadeAction = Cascade | Restrict | SetNull | SetDefault
    -- what happens to the rows that refer to one that's deleted, or whose key changes
    """  #217 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cascade], _coconut.typing.Type[Restrict], _coconut.typing.Type[SetNull], _coconut.typing.Type[SetDefault]], ...]]'  #213 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CascadeAction]]'  #213 (line in Coconut source)
    else:  #213 (line in Coconut source)
        _coconut_union_variants = ('Cascade', 'Restrict', 'SetNull', 'SetDefault')  #213 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CascadeAction'))(_coconut_union_CascadeAction)  #213 (line in Coconut source)
class Cascade(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Cascade", ()), _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ()  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

class Restrict(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Restrict", ()), _coconut.union_variant):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ()  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)

class SetNull(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetNull", ()), _coconut.union_variant):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ()  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)

class SetDefault(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetDefault", ()), _coconut.union_variant):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ()  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)



if TYPE_CHECKING:  #213 (line in Coconut source)
    CascadeAction = Cascade | Restrict | SetNull | SetDefault  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    _coconut_union_CascadeAction.__union_variants__ = (Cascade, Restrict, SetNull, SetDefault)  #213 (line in Coconut source)
    _coconut_union_CascadeAction.__union__ = _coconut_union_CascadeAction  #213 (line in Coconut source)
    CascadeAction = _coconut_union_CascadeAction  #213 (line in Coconut source)

class FieldDef(_coconut.typing.NamedTuple("FieldDef", [("fieldHaskell", 'str'), ("fieldDB", 'str'), ("fieldType", 'T.Any'), ("fieldSqlType", 'SqlType'), ("fieldNullable", 'bool'), ("fieldDefault", 'Maybe[str]'), ("fieldReference", 'Maybe[T.Any]'), ("fieldOnDelete", 'Maybe[CascadeAction]'), ("fieldOnUpdate", 'Maybe[CascadeAction]')])):  #224 (line in Coconut source)
    """
    data FieldDef
    -- a column: its name here and in the database, its type, its default (as
    --  SQL), and the entity that it's a key of
    """  #239 (line in Coconut source)


    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        fieldHaskell: str  #224 (line in Coconut source)
        fieldDB: str  #224 (line in Coconut source)
        fieldType: T.Any  #224 (line in Coconut source)
        fieldSqlType: SqlType  #224 (line in Coconut source)
        fieldNullable: bool  #224 (line in Coconut source)
        fieldDefault: Maybe[str]  #224 (line in Coconut source)
        fieldReference: Maybe[T.Any]  #224 (line in Coconut source)
        fieldOnDelete: Maybe[CascadeAction]  #224 (line in Coconut source)
        fieldOnUpdate: Maybe[CascadeAction]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldHaskell, fieldDB, fieldType, fieldSqlType, fieldNullable, fieldDefault, fieldReference, fieldOnDelete, fieldOnUpdate,) = _coconut.data_field_getters(9)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate'))  #224 (line in Coconut source)

class UniqueDef(_coconut.typing.NamedTuple("UniqueDef", [("uniqueHaskell", 'str'), ("uniqueDBName", 'str'), ("uniqueFields", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #242 (line in Coconut source)
    """
    data UniqueDef = UniqueDef
      { uniqueHaskell :: ConstraintNameHS, uniqueDBName :: ConstraintNameDB
      , uniqueFields :: NonEmpty (FieldNameHS, FieldNameDB), .. }
    """  #247 (line in Coconut source)


    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('uniqueHaskell', 'uniqueDBName', 'uniqueFields')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        uniqueHaskell: str  #242 (line in Coconut source)
        uniqueDBName: str  #242 (line in Coconut source)
        uniqueFields: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uniqueHaskell, uniqueDBName, uniqueFields,) = _coconut.data_field_getters(3)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uniqueHaskell', 'uniqueDBName', 'uniqueFields'))  #242 (line in Coconut source)

class EntityDef(_coconut.typing.NamedTuple("EntityDef", [("entityHaskell", 'T.Any'), ("entityDB", 'str'), ("entityId", 'Maybe[FieldDef]'), ("entityPrimary", 'T.Tuple[FieldDef, ...]'), ("entityFields", 'T.Tuple[FieldDef, ...]'), ("entityUniques", 'T.Tuple[UniqueDef, ...]'), ("entitySafeToRemove", 'T.Tuple[str, ...]')])):  #250 (line in Coconut source)
    """
    data EntityDef
    -- a table. Its key is either a column of its own, entityId, or the fields
    --  in entityPrimary
    """  #263 (line in Coconut source)


    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove')  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        entityHaskell: T.Any  #250 (line in Coconut source)
        entityDB: str  #250 (line in Coconut source)
        entityId: Maybe[FieldDef]  #250 (line in Coconut source)
        entityPrimary: T.Tuple[FieldDef, ...]  #250 (line in Coconut source)
        entityFields: T.Tuple[FieldDef, ...]  #250 (line in Coconut source)
        entityUniques: T.Tuple[UniqueDef, ...]  #250 (line in Coconut source)
        entitySafeToRemove: T.Tuple[str, ...]  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityHaskell, entityDB, entityId, entityPrimary, entityFields, entityUniques, entitySafeToRemove,) = _coconut.data_field_getters(7)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove'))  #250 (line in Coconut source)

_NONE: T.Mapping[str, T.Any] = frozendict()  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)


class _Settings(_coconut.typing.NamedTuple("_Settings", [("table", '_coconut.typing.Optional[str]'), ("columns", 'T.Mapping[str, str]'), ("unique", 'T.Any'), ("primary", '_coconut.typing.Sequence[str]'), ("idType", 'T.Any'), ("idColumn", 'str'), ("defaults", 'T.Mapping[str, str]'), ("sqlTypes", 'T.Mapping[str, SqlType]'), ("onDelete", 'T.Mapping[str, CascadeAction]'), ("onUpdate", 'T.Mapping[str, CascadeAction]'), ("noReference", '_coconut.typing.Sequence[str]'), ("safeToRemove", '_coconut.typing.Sequence[str]')])):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        table: _coconut.typing.Optional[str]  #269 (line in Coconut source)
        columns: T.Mapping[str, str]  #269 (line in Coconut source)
        unique: T.Any  #269 (line in Coconut source)
        primary: _coconut.typing.Sequence[str]  #269 (line in Coconut source)
        idType: T.Any  #269 (line in Coconut source)
        idColumn: str  #269 (line in Coconut source)
        defaults: T.Mapping[str, str]  #269 (line in Coconut source)
        sqlTypes: T.Mapping[str, SqlType]  #269 (line in Coconut source)
        onDelete: T.Mapping[str, CascadeAction]  #269 (line in Coconut source)
        onUpdate: T.Mapping[str, CascadeAction]  #269 (line in Coconut source)
        noReference: _coconut.typing.Sequence[str]  #269 (line in Coconut source)
        safeToRemove: _coconut.typing.Sequence[str]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, columns, unique, primary, idType, idColumn, defaults, sqlTypes, onDelete, onUpdate, noReference, safeToRemove,) = _coconut.data_field_getters(12)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove'))  #269 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #285 (line in Coconut source)

def entity(*,  #285 (line in Coconut source)
    table: _coconut.typing.Optional[str]=None,  #287 (line in Coconut source)
    columns: T.Mapping[str, str]=_NONE,  #288 (line in Coconut source)
    unique: T.Any=(),  #289 (line in Coconut source)
    primary: _coconut.typing.Sequence[str]=(),  #290 (line in Coconut source)
    idType: T.Any=int,  #291 (line in Coconut source)
    idColumn: str="id",  #292 (line in Coconut source)
    defaults: T.Mapping[str, str]=_NONE,  #293 (line in Coconut source)
    sqlTypes: T.Mapping[str, SqlType]=_NONE,  #294 (line in Coconut source)
    onDelete: T.Mapping[str, CascadeAction]=_NONE,  #295 (line in Coconut source)
    onUpdate: T.Mapping[str, CascadeAction]=_NONE,  #296 (line in Coconut source)
    noReference: _coconut.typing.Sequence[str]=(),  #297 (line in Coconut source)
    safeToRemove: _coconut.typing.Sequence[str]=(),  #298 (line in Coconut source)
    ) -> (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]):  #299 (line in Coconut source)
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
    """  #317 (line in Coconut source)
    given = _Settings(  #318 (line in Coconut source)
        table,  #319 (line in Coconut source)
        columns,  #320 (line in Coconut source)
        unique,  #321 (line in Coconut source)
        primary,  #322 (line in Coconut source)
        idType,  #323 (line in Coconut source)
        idColumn,  #324 (line in Coconut source)
        defaults,  #325 (line in Coconut source)
        sqlTypes,  #326 (line in Coconut source)
        onDelete,  #327 (line in Coconut source)
        onUpdate,  #328 (line in Coconut source)
        noReference,  #329 (line in Coconut source)
        safeToRemove)  #330 (line in Coconut source)

    def set_on(tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #333 (line in Coconut source)
        cls: T.Any = tp  #334 (line in Coconut source)
        used = [*columns, *primary, *defaults, *sqlTypes, *onDelete, *onUpdate, *noReference] + (  #335 (line in Coconut source)
            (list)(  #339 (line in Coconut source)
            (flatten)(  #338 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((1)),  #337 (line in Coconut source)
            _unique_fields(unique)))))  #336 (line in Coconut source)
        unknown = sorted({name for name in used if name not in cls._fields and name != "Id"})  #341 (line in Coconut source)
        if unknown:  #342 (line in Coconut source)
            raise TypeError(f"{cls.__name__} has no field {unknown[0]!r}")  #343 (line in Coconut source)
        cls.__persistSettings__ = given  # NOQA (setting the class's attribute)  #344 (line in Coconut source)
        return tp  #345 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_on, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #333 (line in Coconut source)


    return set_on  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #285 (line in Coconut source)


def _unique_fields(unique: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Tuple[str, ...]])]:  #350 (line in Coconut source)
    return [(name, tuple(names)) for name, names in unique.items()] if (isinstance)(unique, T.Mapping) else (  #351 (line in Coconut source)
        [("Unique" + "".join((name[:1].upper() + name[1:] for name in names)), tuple(names)) for names in unique])  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_fields)  #350 (line in Coconut source)


_DEFAULT_SETTINGS = _Settings(None, {}, (), (), int, "id", {}, {}, {}, {}, (), ())  #356 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def toDatabaseName(name: str) -> str:  #359 (line in Coconut source)
    """
    psToDBName lowerCaseSettings :: Text -> Text
    -- toDatabaseName("BlogPost") == "blog_post"
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of("".join(("_" + c.lower() if c.isupper() else c for c in name)).lstrip)("_")  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDatabaseName)  #359 (line in Coconut source)


@memoize(None)  #367 (line in Coconut source)
def entityDef(entity: T.Any) -> EntityDef:  #368 (line in Coconut source)
    """
    entityDef :: PersistEntity record => proxy record -> EntityDef
    """  #371 (line in Coconut source)
    _coconut_where_given_0 = getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS)  #386 (line in Coconut source)
    _coconut_where_fields_0 = tuple((_field_def(_coconut_where_given_0, name, tp) for name, tp in field_types(entity).items()))  #387 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def _coconut_lambda_1(name: str):  #388 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := _coconut_where_given_0.columns.get(name)) is None:  #388 (line in Coconut source)
            return _coconut_tail_call_of(toDatabaseName)(name)  #388 (line in Coconut source)
        return __coconut_none_coalesce_0__  #388 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #388 (line in Coconut source)



    _coconut_where_column_0 = (_coconut_lambda_1)  #388 (line in Coconut source)


    return EntityDef(  #372 (line in Coconut source)
        entity,  #373 (line in Coconut source)
        (toDatabaseName(entity.__name__) if (__coconut_none_coalesce_1__ := _coconut_where_given_0.table) is None else __coconut_none_coalesce_1__),  #374 (line in Coconut source)
        nothing if _coconut_where_given_0.primary else Just(  #375 (line in Coconut source)
            _field_def(_coconut_where_given_0, "Id", _coconut_where_given_0.idType)._replace(fieldDB=_coconut_where_given_0.idColumn)),  #376 (line in Coconut source)
        tuple((field for name in _coconut_where_given_0.primary for field in _coconut_where_fields_0 if field.fieldHaskell == name)),  #378 (line in Coconut source)
        _coconut_where_fields_0,  #379 (line in Coconut source)
        tuple(  #380 (line in Coconut source)
            (UniqueDef(name, toDatabaseName(name), tuple(((field, _coconut_where_column_0(field)) for field in names)))  #381 (line in Coconut source)
            for name, names in _unique_fields(_coconut_where_given_0.unique))),  #382 (line in Coconut source)
        tuple(_coconut_where_given_0.safeToRemove))  #384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityDef)  #367 (line in Coconut source)


def _field_def(given: _Settings, name: str, tp: T.Any) -> FieldDef:  #391 (line in Coconut source)
    _coconut_where_inner_0 = _not_null(tp)  #403 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_where_inner_0)  #404 (line in Coconut source)


    return FieldDef(  #392 (line in Coconut source)
        name,  #393 (line in Coconut source)
        (toDatabaseName(name) if (__coconut_none_coalesce_2__ := given.columns.get(name)) is None else __coconut_none_coalesce_2__),  #394 (line in Coconut source)
        tp,  #395 (line in Coconut source)
        (sqlType(tp) if (__coconut_none_coalesce_3__ := given.sqlTypes.get(name)) is None else __coconut_none_coalesce_3__),  #396 (line in Coconut source)
        _coconut_where_inner_0 is not tp,  #397 (line in Coconut source)
        _maybe(given.defaults.get(name)),  #398 (line in Coconut source)
        Just(_coconut_where_args_0[0]) if _coconut_where_origin_0 is Key and name not in given.noReference and not _is_composite(_coconut_where_args_0[0]) else nothing,  #399 (line in Coconut source)
        _maybe(given.onDelete.get(name)),  #400 (line in Coconut source)
        _maybe(given.onUpdate.get(name)))  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_def)  #391 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[T.Any]) -> Maybe[T.Any]:  #407 (line in Coconut source)
    if x is None:  #407 (line in Coconut source)
        return nothing  #407 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #407 (line in Coconut source)


def _is_composite(entity: T.Any) -> bool:  #410 (line in Coconut source)
    return len(getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS).primary) > 1  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_composite)  #410 (line in Coconut source)


def _not_null(tp: T.Any) -> T.Any:  #413 (line in Coconut source)
    """What a type that can be null is otherwise, or the type itself."""  #414 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #420 (line in Coconut source)


    return (  #415 (line in Coconut source)
        _coconut_where_args_1[0] if (_coconut_where_origin_1 is Maybe or _coconut_where_origin_1 is Just) and  #416 (line in Coconut source)
        _coconut_where_args_1 else T.Union[tuple((arg for arg in _coconut_where_args_1 if arg is not type(None)))] if _coconut_where_origin_1 is T.Union and type(None) in  #417 (line in Coconut source)
        _coconut_where_args_1 else tp)  #418 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_null)  #413 (line in Coconut source)


def getEntityKeyFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #423 (line in Coconut source)
    """
    getEntityKeyFields :: EntityDef -> NonEmpty FieldDef
    -- the columns that are its key
    """  #427 (line in Coconut source)
    _coconut_case_match_to_0 = definition.entityId  #428 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #429 (line in Coconut source)
    if TYPE_CHECKING:  #429 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #429 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #429 (line in Coconut source)
        field = _coconut_sentinel  #429 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #429 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #429 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_0[0]  #429 (line in Coconut source)
            _coconut_case_match_check_0 = True  #429 (line in Coconut source)
    if _coconut_case_match_check_0:  #429 (line in Coconut source)
        field = _coconut_match_set_name_field  #429 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #429 (line in Coconut source)
        return (field,)  #429 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #430 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #430 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #430 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #430 (line in Coconut source)
                _coconut_case_match_check_0 = True  #430 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #430 (line in Coconut source)
            return definition.entityPrimary  #430 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #428 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #428 (line in Coconut source)
                _coconut.match_already_handled()  #428 (line in Coconut source)
            else:  #428 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #428 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #428 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #428 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntityKeyFields)  #423 (line in Coconut source)


def keyAndEntityFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #433 (line in Coconut source)
    """
    keyAndEntityFields :: EntityDef -> NonEmpty FieldDef
    -- all of the columns of a table, without those of a key that's some of its fields twice
    """  #437 (line in Coconut source)
    _coconut_case_match_to_1 = definition.entityId  #438 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #439 (line in Coconut source)
    if TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #439 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #439 (line in Coconut source)
        field = _coconut_sentinel  #439 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #439 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #439 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_2[0]  #439 (line in Coconut source)
            _coconut_case_match_check_1 = True  #439 (line in Coconut source)
    if _coconut_case_match_check_1:  #439 (line in Coconut source)
        field = _coconut_match_set_name_field  #439 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #439 (line in Coconut source)
        return (field, *definition.entityFields)  #439 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #440 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #440 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #440 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #440 (line in Coconut source)
                _coconut_case_match_check_1 = True  #440 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #440 (line in Coconut source)
            return definition.entityFields  #440 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #438 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #438 (line in Coconut source)
                _coconut.match_already_handled()  #438 (line in Coconut source)
            else:  #438 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #438 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #438 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_1)  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyAndEntityFields)  #433 (line in Coconut source)


def persistFieldDef(field: EntityField[T.Any, T.Any]) -> FieldDef:  #443 (line in Coconut source)
    """
    persistFieldDef :: PersistEntity record => EntityField record typ -> FieldDef
    """  #446 (line in Coconut source)
    _coconut_where_columns_0 = keyAndEntityFields(entityDef(field.entity))  #448 (line in Coconut source)


    return next((found for found in _coconut_where_columns_0 if found.fieldHaskell == field.name))  #447 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFieldDef)  #443 (line in Coconut source)


def toPersistFields(record: T.Any) -> T.List[PersistValue]:  #451 (line in Coconut source)
    """
    toPersistFields :: PersistEntity record => record -> [PersistValue]
    """  #454 (line in Coconut source)
    return [toPersistValue(getattr(record, name)) for name in type(record)._fields]  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPersistFields)  #451 (line in Coconut source)


@memoize(None)  #458 (line in Coconut source)
def _record_parsers(entity: T.Any) -> T.List[T.Any]:  #459 (line in Coconut source)
    return [persistParser(field.fieldType) for field in entityDef(entity).entityFields]  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_parsers)  #458 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def fromPersistValues(entity: type[_coconut_typevar_R_8], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, _coconut_typevar_R_8]:  #464 (line in Coconut source)
    """
    fromPersistValues :: PersistEntity record => [PersistValue] -> Either Text record
    """  #467 (line in Coconut source)
    tp: T.Any = entity  #468 (line in Coconut source)
    parsers = _record_parsers(entity)  #469 (line in Coconut source)
    if len(parsers) != len(values):  #470 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{tp.__name__}: expected {len(parsers)} columns, not {len(values)}")  #471 (line in Coconut source)
    parsed = [parser(value) for parser, value in zip(parsers, values)]  #472 (line in Coconut source)
    _coconut_case_match_to_2 = [(name, x.x) for name, x in zip(tp._fields, parsed) if (isinstance)(x, Left)]  #473 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #474 (line in Coconut source)
    if TYPE_CHECKING:  #474 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #474 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #474 (line in Coconut source)
        name = _coconut_sentinel  #474 (line in Coconut source)
        err = _coconut_sentinel  #474 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #474 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2[0]  #474 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #474 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #474 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[1]  #474 (line in Coconut source)
            _coconut_case_match_check_2 = True  #474 (line in Coconut source)
    if _coconut_case_match_check_2:  #474 (line in Coconut source)
        name = _coconut_match_set_name_name  #474 (line in Coconut source)
        err = _coconut_match_set_name_err  #474 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #474 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, err)] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #474 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #474 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"field {toDatabaseName(name)}: {err}")  #475 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #476 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tp(*[x.x for x in parsed]))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPersistValues)  #464 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def fromEntityValues(entity: type[_coconut_typevar_R_9], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, Entity[_coconut_typevar_R_9]]:  #480 (line in Coconut source)
    """
    parseEntityValues :: PersistEntity record => EntityDef -> [PersistValue] -> Either Text (Entity record)
    -- from the columns of keyAndEntityFields
    """  #484 (line in Coconut source)
    _coconut_where_definition_0 = entityDef(entity)  #486 (line in Coconut source)
    _coconut_where_in_record_0 = list(values) if _coconut_where_definition_0.entityPrimary else list(values[1:])  #487 (line in Coconut source)
    _coconut_where_record_0 = fromPersistValues(entity, _coconut_where_in_record_0)  #488 (line in Coconut source)
    _coconut_where_names_0 = [field.fieldHaskell for field in _coconut_where_definition_0.entityFields]  #489 (line in Coconut source)
    _coconut_where_key_values_0 = (  #490 (line in Coconut source)
        [_coconut_where_in_record_0[_coconut_where_names_0.index(field.fieldHaskell)] for field in _coconut_where_definition_0.entityPrimary] or list(values[:1]))  #491 (line in Coconut source)
    _coconut_where_parsed_key_0 = keyFromValues(entity, _coconut_where_key_values_0)  #493 (line in Coconut source)


# Unique keys:


    return _coconut_tail_call_of(either)(Left, lambda key: either(Left, lambda x: Right(Entity(key, x)), _coconut_where_record_0), _coconut_where_parsed_key_0)  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntityValues)  #480 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #499 (line in Coconut source)
if TYPE_CHECKING:  #499 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.Tuple['type[_coconut_typevar_R_10]', 'str', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_10]):  #499 (line in Coconut source)
        __match_args__ = ('entity', 'constraint', 'values')  #499 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_10]', constraint: 'str', values: 'T.Tuple[T.Any, ...]'):  #499 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #499 (line in Coconut source)
        @_coconut.property  #499 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_10]':  #499 (line in Coconut source)
            raise _coconut.NotImplementedError()  #499 (line in Coconut source)
        @_coconut.property  #499 (line in Coconut source)
        def constraint(self) -> 'str':  #499 (line in Coconut source)
            raise _coconut.NotImplementedError()  #499 (line in Coconut source)
        @_coconut.property  #499 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #499 (line in Coconut source)
            raise _coconut.NotImplementedError()  #499 (line in Coconut source)
else:  #499 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.NamedTuple("Unique", [("entity", 'type[_coconut_typevar_R_10]'), ("constraint", 'str'), ("values", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_R_10]):  #499 (line in Coconut source)
        __slots__ = ()  #499 (line in Coconut source)
class Unique(_coconut_data_fields_Unique[_coconut_typevar_R_10], _coconut.typing.Generic[_coconut_typevar_R_10]):  #499 (line in Coconut source)
    """
    data Unique record -- UniqueName "ann" is unique(Person, name="ann")
    -- the values of fields that only one row of a table can have
    """  #503 (line in Coconut source)

    __slots__ = ()  #499 (line in Coconut source)
    _coconut_is_data = True  #499 (line in Coconut source)
    __match_args__ = ('entity', 'constraint', 'values')  #499 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #499 (line in Coconut source)
    def __eq__(self, other):  #499 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #499 (line in Coconut source)
    def __hash__(self):  #499 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        entity: type[_coconut_typevar_R_10]  #499 (line in Coconut source)
        constraint: str  #499 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #499 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #499 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #499 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #499 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #499 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, constraint, values,) = _coconut.data_field_getters(3)  #499 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #499 (line in Coconut source)

    def __repr__(self) -> str:  #505 (line in Coconut source)
        _coconut_where_fields_1 = ", ".join((f"{name}={x!r}" for (name, _), x in zip(_unique_def(self).uniqueFields, self.values)))  #506 (line in Coconut source)

        return f"unique({self.entity.__name__}, {_coconut_where_fields_1})"  #505 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #508 (line in Coconut source)
        text = " ".join([self.constraint, *(showsPrec(11, x)("") for x in self.values)])  #509 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #510 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'constraint', 'values'))  #510 (line in Coconut source)

_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #513 (line in Coconut source)

def unique(entity: type[_coconut_typevar_R_11], **values: T.Any) -> Unique[_coconut_typevar_R_11]:  #513 (line in Coconut source)
    """
    unique -- (not in Haskell, where each unique key has a constructor)
    -- the unique key with these fields: unique(Person, name="ann")
    """  #517 (line in Coconut source)
    _coconut_case_match_to_3 = [found for found in entityDef(entity).entityUniques if {name for name, _ in found.uniqueFields} == set(values)]  #518 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #519 (line in Coconut source)
    if TYPE_CHECKING:  #519 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #519 (line in Coconut source)
        found = _coconut_sentinel  #519 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #519 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_case_match_to_3[0]  #519 (line in Coconut source)
        _coconut_case_match_check_3 = True  #519 (line in Coconut source)
    if _coconut_case_match_check_3:  #519 (line in Coconut source)
        found = _coconut_match_set_name_found  #519 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #519 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [found] + _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #519 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #519 (line in Coconut source)
        return Unique(entity, found.uniqueHaskell, tuple((values[name] for name, _ in found.uniqueFields)))  #520 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #521 (line in Coconut source)
        raise TypeError(f"{entity.__name__} has no unique key of {', '.join(values) or 'nothing'}")  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique)  #513 (line in Coconut source)


def _unique_def(key: Unique[T.Any]) -> UniqueDef:  #525 (line in Coconut source)
    return next((found for found in entityDef(key.entity).entityUniques if found.uniqueHaskell == key.constraint))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_def)  #525 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #529 (line in Coconut source)

def persistUniqueKeys(record: _coconut_typevar_R_12) -> T.List[Unique[_coconut_typevar_R_12]]:  #529 (line in Coconut source)
    """
    persistUniqueKeys :: PersistEntity record => record -> [Unique record]
    """  #532 (line in Coconut source)
    return [  #533 (line in Coconut source)
        Unique(type(record), found.uniqueHaskell, tuple((getattr(record, name) for name, _ in found.uniqueFields)))  #534 (line in Coconut source)
        for found in entityDef(type(record)).entityUniques]  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueKeys)  #529 (line in Coconut source)


def persistUniqueToFieldNames(key: Unique[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #539 (line in Coconut source)
    """
    persistUniqueToFieldNames :: Unique record -> NonEmpty (FieldNameHS, FieldNameDB)
    """  #542 (line in Coconut source)
    return list(_unique_def(key).uniqueFields)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToFieldNames)  #539 (line in Coconut source)


def persistUniqueToValues(key: Unique[T.Any]) -> T.List[PersistValue]:  #546 (line in Coconut source)
    """
    persistUniqueToValues :: Unique record -> [PersistValue]
    """  #549 (line in Coconut source)
    return list(map(toPersistValue, key.values))  #550 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToValues)  #546 (line in Coconut source)


class _coconut_union_PersistFilter(_coconut.union_base):  #556 (line in Coconut source)
    """
    data PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter Text
    """  #559 (line in Coconut source)
    __slots__ = ()  #556 (line in Coconut source)
    if TYPE_CHECKING:  #556 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eq], _coconut.typing.Type[Ne], _coconut.typing.Type[Gt], _coconut.typing.Type[Lt], _coconut.typing.Type[Ge], _coconut.typing.Type[Le], _coconut.typing.Type[In], _coconut.typing.Type[NotIn], _coconut.typing.Type[BackendSpecificFilter]], ...]]'  #556 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistFilter]]'  #556 (line in Coconut source)
    else:  #556 (line in Coconut source)
        _coconut_union_variants = ('Eq', 'Ne', 'Gt', 'Lt', 'Ge', 'Le', 'In', 'NotIn', 'BackendSpecificFilter')  #556 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistFilter'))(_coconut_union_PersistFilter)  #556 (line in Coconut source)
class Eq(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Eq", ()), _coconut.union_variant):  #560 (line in Coconut source)
    __slots__ = ()  #560 (line in Coconut source)
    _coconut_is_data = True  #560 (line in Coconut source)
    __match_args__ = ()  #560 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #560 (line in Coconut source)
    def __eq__(self, other):  #560 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #560 (line in Coconut source)
    def __hash__(self):  #560 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #560 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #560 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #560 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #560 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #560 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #560 (line in Coconut source)

class Ne(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ne", ()), _coconut.union_variant):  #561 (line in Coconut source)
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ()  #561 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)

class Gt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Gt", ()), _coconut.union_variant):  #562 (line in Coconut source)
    __slots__ = ()  #562 (line in Coconut source)
    _coconut_is_data = True  #562 (line in Coconut source)
    __match_args__ = ()  #562 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #562 (line in Coconut source)
    def __eq__(self, other):  #562 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #562 (line in Coconut source)
    def __hash__(self):  #562 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #562 (line in Coconut source)
    if not TYPE_CHECKING:  #562 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #562 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #562 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #562 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #562 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #562 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #562 (line in Coconut source)

class Lt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Lt", ()), _coconut.union_variant):  #563 (line in Coconut source)
    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ()  #563 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)

class Ge(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ge", ()), _coconut.union_variant):  #564 (line in Coconut source)
    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ()  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)

class Le(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Le", ()), _coconut.union_variant):  #565 (line in Coconut source)
    __slots__ = ()  #565 (line in Coconut source)
    _coconut_is_data = True  #565 (line in Coconut source)
    __match_args__ = ()  #565 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #565 (line in Coconut source)
    def __eq__(self, other):  #565 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #565 (line in Coconut source)
    def __hash__(self):  #565 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #565 (line in Coconut source)
    if not TYPE_CHECKING:  #565 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #565 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #565 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #565 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #565 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #565 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #565 (line in Coconut source)

class In(_coconut_union_PersistFilter, _coconut.collections.namedtuple("In", ()), _coconut.union_variant):  #566 (line in Coconut source)
    __slots__ = ()  #566 (line in Coconut source)
    _coconut_is_data = True  #566 (line in Coconut source)
    __match_args__ = ()  #566 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #566 (line in Coconut source)
    def __eq__(self, other):  #566 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #566 (line in Coconut source)
    def __hash__(self):  #566 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #566 (line in Coconut source)
    if not TYPE_CHECKING:  #566 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #566 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #566 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #566 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #566 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #566 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #566 (line in Coconut source)

class NotIn(_coconut_union_PersistFilter, _coconut.collections.namedtuple("NotIn", ()), _coconut.union_variant):  #567 (line in Coconut source)
    __slots__ = ()  #567 (line in Coconut source)
    _coconut_is_data = True  #567 (line in Coconut source)
    __match_args__ = ()  #567 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #567 (line in Coconut source)
    def __eq__(self, other):  #567 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #567 (line in Coconut source)
    def __hash__(self):  #567 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #567 (line in Coconut source)
    if not TYPE_CHECKING:  #567 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #567 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #567 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #567 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #567 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #567 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #567 (line in Coconut source)

class BackendSpecificFilter(_coconut_union_PersistFilter, _coconut.typing.NamedTuple("BackendSpecificFilter", [("operator_", 'str')]), _coconut.union_variant):  #568 (line in Coconut source)
    __slots__ = ()  #568 (line in Coconut source)
    _coconut_is_data = True  #568 (line in Coconut source)
    __match_args__ = ('operator_',)  #568 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #568 (line in Coconut source)
    def __eq__(self, other):  #568 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #568 (line in Coconut source)
    def __hash__(self):  #568 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #568 (line in Coconut source)
    if not TYPE_CHECKING:  #568 (line in Coconut source)
        operator_: str  #568 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #568 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #568 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #568 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #568 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #568 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operator_,) = _coconut.data_field_getters(1)  #568 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #568 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operator_',))  #568 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    _coconut_union_PersistFilter.__union_variants__ = (Eq, Ne, Gt, Lt, Ge, Le, In, NotIn, BackendSpecificFilter)  #556 (line in Coconut source)
    _coconut_union_PersistFilter.__union__ = _coconut_union_PersistFilter  #556 (line in Coconut source)
    PersistFilter = _coconut_union_PersistFilter  #556 (line in Coconut source)

_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #571 (line in Coconut source)
class _coconut_union_Filter(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_13]):  #571 (line in Coconut source)
    """
    data Filter record
      = Filter { filterField :: EntityField record typ, filterValue :: FilterValue typ, filterFilter :: PersistFilter }
      | FilterAnd [Filter record]
      | FilterOr [Filter record]
    -- which rows a query is about. In and NotIn have a list of values
    """  #578 (line in Coconut source)
    __slots__ = ()  #571 (line in Coconut source)
    if TYPE_CHECKING:  #571 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]], ...]]'  #571 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]]]'  #571 (line in Coconut source)
    else:  #571 (line in Coconut source)
        _coconut_union_variants = ('FieldFilter', 'FilterAnd', 'FilterOr')  #571 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Filter'))(_coconut_union_Filter)  #571 (line in Coconut source)
if TYPE_CHECKING:  #579 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_13, T.Any]', 'T.Any', 'PersistFilter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #579 (line in Coconut source)
        __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #579 (line in Coconut source)
        def __new__(cls, filterField: 'EntityField[_coconut_typevar_R_13, T.Any]', filterValue: 'T.Any', filterFilter: 'PersistFilter'):  #579 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #579 (line in Coconut source)
        @_coconut.property  #579 (line in Coconut source)
        def filterField(self) -> 'EntityField[_coconut_typevar_R_13, T.Any]':  #579 (line in Coconut source)
            raise _coconut.NotImplementedError()  #579 (line in Coconut source)
        @_coconut.property  #579 (line in Coconut source)
        def filterValue(self) -> 'T.Any':  #579 (line in Coconut source)
            raise _coconut.NotImplementedError()  #579 (line in Coconut source)
        @_coconut.property  #579 (line in Coconut source)
        def filterFilter(self) -> 'PersistFilter':  #579 (line in Coconut source)
            raise _coconut.NotImplementedError()  #579 (line in Coconut source)
else:  #579 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.NamedTuple("FieldFilter", [("filterField", 'EntityField[_coconut_typevar_R_13, T.Any]'), ("filterValue", 'T.Any'), ("filterFilter", 'PersistFilter')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #579 (line in Coconut source)
        __slots__ = ()  #579 (line in Coconut source)
class FieldFilter(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FieldFilter[_coconut_typevar_R_13], _coconut.union_variant):  #579 (line in Coconut source)
    __slots__ = ()  #579 (line in Coconut source)
    _coconut_is_data = True  #579 (line in Coconut source)
    __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #579 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #579 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #579 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #579 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #579 (line in Coconut source)
    def __eq__(self, other):  #579 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #579 (line in Coconut source)
    def __hash__(self):  #579 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #579 (line in Coconut source)
    if not TYPE_CHECKING:  #579 (line in Coconut source)
        filterField: EntityField[_coconut_typevar_R_13, T.Any]  #579 (line in Coconut source)
        filterValue: T.Any  #579 (line in Coconut source)
        filterFilter: PersistFilter  #579 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #579 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #579 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #579 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #579 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #579 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filterField, filterValue, filterFilter,) = _coconut.data_field_getters(3)  #579 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #579 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filterField', 'filterValue', 'filterFilter'))  #579 (line in Coconut source)
if TYPE_CHECKING:  #580 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #580 (line in Coconut source)
        __match_args__ = ('filters',)  #580 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterAnd[_coconut.typing.Any]':  #580 (line in Coconut source)
            raise _coconut.NotImplementedError()  #580 (line in Coconut source)
        @_coconut.property  #580 (line in Coconut source)
        def filters(self) -> 'T.Any':  #580 (line in Coconut source)
            raise _coconut.NotImplementedError()  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.NamedTuple("FilterAnd", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #580 (line in Coconut source)
        __slots__ = ()  #580 (line in Coconut source)
class FilterAnd(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterAnd[_coconut_typevar_R_13], _coconut.union_variant):  #580 (line in Coconut source)
    __slots__ = ()  #580 (line in Coconut source)
    _coconut_is_data = True  #580 (line in Coconut source)
    __match_args__ = ('filters',)  #580 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #580 (line in Coconut source)
    def __eq__(self, other):  #580 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #580 (line in Coconut source)
    def __hash__(self):  #580 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #580 (line in Coconut source)
    if not TYPE_CHECKING:  #580 (line in Coconut source)
        filters: T.Any  #580 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #580 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #580 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #580 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #580 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #580 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #580 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #580 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #580 (line in Coconut source)
if TYPE_CHECKING:  #581 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #581 (line in Coconut source)
        __match_args__ = ('filters',)  #581 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterOr[_coconut.typing.Any]':  #581 (line in Coconut source)
            raise _coconut.NotImplementedError()  #581 (line in Coconut source)
        @_coconut.property  #581 (line in Coconut source)
        def filters(self) -> 'T.Any':  #581 (line in Coconut source)
            raise _coconut.NotImplementedError()  #581 (line in Coconut source)
else:  #581 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.NamedTuple("FilterOr", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #581 (line in Coconut source)
        __slots__ = ()  #581 (line in Coconut source)
class FilterOr(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterOr[_coconut_typevar_R_13], _coconut.union_variant):  #581 (line in Coconut source)
    __slots__ = ()  #581 (line in Coconut source)
    _coconut_is_data = True  #581 (line in Coconut source)
    __match_args__ = ('filters',)  #581 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #581 (line in Coconut source)
    def __eq__(self, other):  #581 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #581 (line in Coconut source)
    def __hash__(self):  #581 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #581 (line in Coconut source)
    if not TYPE_CHECKING:  #581 (line in Coconut source)
        filters: T.Any  #581 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #581 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #581 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #581 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #581 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #581 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #581 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #581 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #581 (line in Coconut source)


if TYPE_CHECKING:  #571 (line in Coconut source)
    Filter = _coconut.typing.Union[FieldFilter[_coconut_typevar_R_13], FilterAnd[_coconut_typevar_R_13], FilterOr[_coconut_typevar_R_13]]  #571 (line in Coconut source)
else:  #571 (line in Coconut source)
    _coconut_union_Filter.__union_variants__ = (FieldFilter, FilterAnd, FilterOr)  #571 (line in Coconut source)
    _coconut_union_Filter.__union__ = _coconut_union_Filter  #571 (line in Coconut source)
    Filter = _coconut_union_Filter  #571 (line in Coconut source)

class _coconut_union_PersistUpdate(_coconut.union_base):  #584 (line in Coconut source)
    """
    data PersistUpdate = Assign | Add | Subtract | Multiply | Divide | BackendSpecificUpdate Text
    """  #587 (line in Coconut source)
    __slots__ = ()  #584 (line in Coconut source)
    if TYPE_CHECKING:  #584 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Add], _coconut.typing.Type[Subtract], _coconut.typing.Type[Multiply], _coconut.typing.Type[Divide]], ...]]'  #584 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistUpdate]]'  #584 (line in Coconut source)
    else:  #584 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Add', 'Subtract', 'Multiply', 'Divide')  #584 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PersistUpdate'))(_coconut_union_PersistUpdate)  #584 (line in Coconut source)
class Assign(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Assign", ()), _coconut.union_variant):  #588 (line in Coconut source)
    __slots__ = ()  #588 (line in Coconut source)
    _coconut_is_data = True  #588 (line in Coconut source)
    __match_args__ = ()  #588 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #588 (line in Coconut source)
    def __eq__(self, other):  #588 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #588 (line in Coconut source)
    def __hash__(self):  #588 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #588 (line in Coconut source)
    if not TYPE_CHECKING:  #588 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #588 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #588 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #588 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #588 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #588 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #588 (line in Coconut source)

class Add(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Add", ()), _coconut.union_variant):  #589 (line in Coconut source)
    __slots__ = ()  #589 (line in Coconut source)
    _coconut_is_data = True  #589 (line in Coconut source)
    __match_args__ = ()  #589 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #589 (line in Coconut source)
    def __eq__(self, other):  #589 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #589 (line in Coconut source)
    def __hash__(self):  #589 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #589 (line in Coconut source)
    if not TYPE_CHECKING:  #589 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #589 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #589 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #589 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #589 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #589 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #589 (line in Coconut source)

class Subtract(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Subtract", ()), _coconut.union_variant):  #590 (line in Coconut source)
    __slots__ = ()  #590 (line in Coconut source)
    _coconut_is_data = True  #590 (line in Coconut source)
    __match_args__ = ()  #590 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #590 (line in Coconut source)
    def __eq__(self, other):  #590 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #590 (line in Coconut source)
    def __hash__(self):  #590 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #590 (line in Coconut source)
    if not TYPE_CHECKING:  #590 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #590 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #590 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #590 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #590 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #590 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #590 (line in Coconut source)

class Multiply(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Multiply", ()), _coconut.union_variant):  #591 (line in Coconut source)
    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ()  #591 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)

class Divide(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Divide", ()), _coconut.union_variant):  #592 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    _coconut_is_data = True  #592 (line in Coconut source)
    __match_args__ = ()  #592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #592 (line in Coconut source)
    def __eq__(self, other):  #592 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #592 (line in Coconut source)
    def __hash__(self):  #592 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #592 (line in Coconut source)
    if not TYPE_CHECKING:  #592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #592 (line in Coconut source)



if TYPE_CHECKING:  #584 (line in Coconut source)
    PersistUpdate = Assign | Add | Subtract | Multiply | Divide  #584 (line in Coconut source)
else:  #584 (line in Coconut source)
    _coconut_union_PersistUpdate.__union_variants__ = (Assign, Add, Subtract, Multiply, Divide)  #584 (line in Coconut source)
    _coconut_union_PersistUpdate.__union__ = _coconut_union_PersistUpdate  #584 (line in Coconut source)
    PersistUpdate = _coconut_union_PersistUpdate  #584 (line in Coconut source)

_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #595 (line in Coconut source)
if TYPE_CHECKING:  #595 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_14, T.Any]', 'T.Any', 'PersistUpdate'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_14]):  #595 (line in Coconut source)
        __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #595 (line in Coconut source)
        def __new__(cls, updateField: 'EntityField[_coconut_typevar_R_14, T.Any]', updateValue: 'T.Any', updateUpdate: 'PersistUpdate'):  #595 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #595 (line in Coconut source)
        @_coconut.property  #595 (line in Coconut source)
        def updateField(self) -> 'EntityField[_coconut_typevar_R_14, T.Any]':  #595 (line in Coconut source)
            raise _coconut.NotImplementedError()  #595 (line in Coconut source)
        @_coconut.property  #595 (line in Coconut source)
        def updateValue(self) -> 'T.Any':  #595 (line in Coconut source)
            raise _coconut.NotImplementedError()  #595 (line in Coconut source)
        @_coconut.property  #595 (line in Coconut source)
        def updateUpdate(self) -> 'PersistUpdate':  #595 (line in Coconut source)
            raise _coconut.NotImplementedError()  #595 (line in Coconut source)
else:  #595 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.NamedTuple("Update", [("updateField", 'EntityField[_coconut_typevar_R_14, T.Any]'), ("updateValue", 'T.Any'), ("updateUpdate", 'PersistUpdate')]), _coconut.typing.Generic[_coconut_typevar_R_14]):  #595 (line in Coconut source)
        __slots__ = ()  #595 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_R_14], _coconut.typing.Generic[_coconut_typevar_R_14]):  #595 (line in Coconut source)
    """
    data Update record = Update
      { updateField :: EntityField record typ, updateValue :: typ, updateUpdate :: PersistUpdate }
    -- a change to a field of some rows
    """  #600 (line in Coconut source)


    __slots__ = ()  #595 (line in Coconut source)
    _coconut_is_data = True  #595 (line in Coconut source)
    __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #595 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #595 (line in Coconut source)
    def __eq__(self, other):  #595 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #595 (line in Coconut source)
    def __hash__(self):  #595 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #595 (line in Coconut source)
    if not TYPE_CHECKING:  #595 (line in Coconut source)
        updateField: EntityField[_coconut_typevar_R_14, T.Any]  #595 (line in Coconut source)
        updateValue: T.Any  #595 (line in Coconut source)
        updateUpdate: PersistUpdate  #595 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #595 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #595 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #595 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #595 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #595 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateField, updateValue, updateUpdate,) = _coconut.data_field_getters(3)  #595 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #595 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateField', 'updateValue', 'updateUpdate'))  #595 (line in Coconut source)

_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #603 (line in Coconut source)
class _coconut_union_SelectOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_15]):  #603 (line in Coconut source)
    """
    data SelectOpt record
      = Asc (EntityField record typ) | Desc (EntityField record typ) | OffsetBy Int | LimitTo Int
    -- the order of a query's results, and which of them there are
    """  #608 (line in Coconut source)
    __slots__ = ()  #603 (line in Coconut source)
    if TYPE_CHECKING:  #603 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]], ...]]'  #603 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]]]'  #603 (line in Coconut source)
    else:  #603 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc', 'OffsetBy', 'LimitTo')  #603 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SelectOpt'))(_coconut_union_SelectOpt)  #603 (line in Coconut source)
if TYPE_CHECKING:  #609 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #609 (line in Coconut source)
        __match_args__ = ('field',)  #609 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #609 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #609 (line in Coconut source)
        @_coconut.property  #609 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #609 (line in Coconut source)
            raise _coconut.NotImplementedError()  #609 (line in Coconut source)
else:  #609 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.NamedTuple("Asc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #609 (line in Coconut source)
        __slots__ = ()  #609 (line in Coconut source)
class Asc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Asc[_coconut_typevar_R_15], _coconut.union_variant):  #609 (line in Coconut source)
    __slots__ = ()  #609 (line in Coconut source)
    _coconut_is_data = True  #609 (line in Coconut source)
    __match_args__ = ('field',)  #609 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #609 (line in Coconut source)
    def __eq__(self, other):  #609 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #609 (line in Coconut source)
    def __hash__(self):  #609 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #609 (line in Coconut source)
    if not TYPE_CHECKING:  #609 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #609 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #609 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #609 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #609 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #609 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #609 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #609 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #609 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #609 (line in Coconut source)
if TYPE_CHECKING:  #610 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #610 (line in Coconut source)
        __match_args__ = ('field',)  #610 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #610 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #610 (line in Coconut source)
        @_coconut.property  #610 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #610 (line in Coconut source)
            raise _coconut.NotImplementedError()  #610 (line in Coconut source)
else:  #610 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.NamedTuple("Desc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #610 (line in Coconut source)
        __slots__ = ()  #610 (line in Coconut source)
class Desc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Desc[_coconut_typevar_R_15], _coconut.union_variant):  #610 (line in Coconut source)
    __slots__ = ()  #610 (line in Coconut source)
    _coconut_is_data = True  #610 (line in Coconut source)
    __match_args__ = ('field',)  #610 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #610 (line in Coconut source)
    def __eq__(self, other):  #610 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #610 (line in Coconut source)
    def __hash__(self):  #610 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #610 (line in Coconut source)
    if not TYPE_CHECKING:  #610 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #610 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #610 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #610 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #610 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #610 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #610 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #610 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #610 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #610 (line in Coconut source)
if TYPE_CHECKING:  #611 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #611 (line in Coconut source)
        __match_args__ = ('n',)  #611 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'OffsetBy[_coconut.typing.Any]':  #611 (line in Coconut source)
            raise _coconut.NotImplementedError()  #611 (line in Coconut source)
        @_coconut.property  #611 (line in Coconut source)
        def n(self) -> 'int':  #611 (line in Coconut source)
            raise _coconut.NotImplementedError()  #611 (line in Coconut source)
else:  #611 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.NamedTuple("OffsetBy", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #611 (line in Coconut source)
        __slots__ = ()  #611 (line in Coconut source)
class OffsetBy(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_OffsetBy[_coconut_typevar_R_15], _coconut.union_variant):  #611 (line in Coconut source)
    __slots__ = ()  #611 (line in Coconut source)
    _coconut_is_data = True  #611 (line in Coconut source)
    __match_args__ = ('n',)  #611 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #611 (line in Coconut source)
    def __eq__(self, other):  #611 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #611 (line in Coconut source)
    def __hash__(self):  #611 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #611 (line in Coconut source)
    if not TYPE_CHECKING:  #611 (line in Coconut source)
        n: int  #611 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #611 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #611 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #611 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #611 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #611 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #611 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #611 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #611 (line in Coconut source)
if TYPE_CHECKING:  #612 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #612 (line in Coconut source)
        __match_args__ = ('n',)  #612 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'LimitTo[_coconut.typing.Any]':  #612 (line in Coconut source)
            raise _coconut.NotImplementedError()  #612 (line in Coconut source)
        @_coconut.property  #612 (line in Coconut source)
        def n(self) -> 'int':  #612 (line in Coconut source)
            raise _coconut.NotImplementedError()  #612 (line in Coconut source)
else:  #612 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.NamedTuple("LimitTo", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #612 (line in Coconut source)
        __slots__ = ()  #612 (line in Coconut source)
class LimitTo(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_LimitTo[_coconut_typevar_R_15], _coconut.union_variant):  #612 (line in Coconut source)
    __slots__ = ()  #612 (line in Coconut source)
    _coconut_is_data = True  #612 (line in Coconut source)
    __match_args__ = ('n',)  #612 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #612 (line in Coconut source)
    def __eq__(self, other):  #612 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #612 (line in Coconut source)
    def __hash__(self):  #612 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #612 (line in Coconut source)
    if not TYPE_CHECKING:  #612 (line in Coconut source)
        n: int  #612 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #612 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #612 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #612 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #612 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #612 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #612 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #612 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #612 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    SelectOpt = _coconut.typing.Union[Asc[_coconut_typevar_R_15], Desc[_coconut_typevar_R_15], OffsetBy[_coconut_typevar_R_15], LimitTo[_coconut_typevar_R_15]]  #603 (line in Coconut source)
else:  #603 (line in Coconut source)
    _coconut_union_SelectOpt.__union_variants__ = (Asc, Desc, OffsetBy, LimitTo)  #603 (line in Coconut source)
    _coconut_union_SelectOpt.__union__ = _coconut_union_SelectOpt  #603 (line in Coconut source)
    SelectOpt = _coconut_union_SelectOpt  #603 (line in Coconut source)

def limitOffsetOrder(opts: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> (_coconut.typing.Tuple[int, int, T.List[SelectOpt[T.Any]]]):  #615 (line in Coconut source)
    """
    limitOffsetOrder :: PersistEntity val => [SelectOpt val] -> (Int, Int, [SelectOpt val])
    -- the first of each (0 if there's none), and the rest
    """  #619 (line in Coconut source)
    return (  #620 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, LimitTo)), 0),  #621 (line in Coconut source)
        next((opt.n for opt in opts if (isinstance)(opt, OffsetBy)), 0),  #622 (line in Coconut source)
        [opt for opt in opts if not (isinstance)(opt, (LimitTo, OffsetBy))])  #623 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitOffsetOrder)  #615 (line in Coconut source)


class PersistException(Exception):  #630 (line in Coconut source)
    """
    data PersistException
    -- something that shouldn't be in the database, or should be, but isn't
    """  #634 (line in Coconut source)


class PersistError(PersistException):  #637 (line in Coconut source)
    """PersistError Text -- a general error"""  #638 (line in Coconut source)


class PersistMarshalError(PersistException):  #641 (line in Coconut source)
    """PersistMarshalError Text -- a value that isn't of the type of its field"""  #642 (line in Coconut source)


class PersistInvalidField(PersistException):  #645 (line in Coconut source)
    """PersistInvalidField Text"""  #646 (line in Coconut source)


class PersistForeignConstraintUnmet(PersistException):  #649 (line in Coconut source)
    """PersistForeignConstraintUnmet Text -- a key with no row, given to getJust or belongsToJust"""  #650 (line in Coconut source)


class OnlyUniqueException(PersistException):  #653 (line in Coconut source)
    """
    data OnlyUniqueException = OnlyUniqueException String
    -- the type should have exactly one unique key
    """  #657 (line in Coconut source)


class UpdateException(PersistException):  #660 (line in Coconut source)
    """
    data UpdateException = KeyNotFound String | UpsertError String
    """  #663 (line in Coconut source)


class KeyNotFound(UpdateException):  #666 (line in Coconut source)
    """KeyNotFound String -- updateGet's row isn't there"""  #667 (line in Coconut source)


class UpsertError(UpdateException):  #670 (line in Coconut source)
    """UpsertError String"""  #671 (line in Coconut source)


__all__ = [  #674 (line in Coconut source)
    "Key",  #675 (line in Coconut source)
    "toSqlKey",  #676 (line in Coconut source)
    "fromSqlKey",  #677 (line in Coconut source)
    "keyToValues",  #678 (line in Coconut source)
    "keyFromValues",  #679 (line in Coconut source)
    "Entity",  #680 (line in Coconut source)
    "EntityField",  #681 (line in Coconut source)
    "EntityFields",  #682 (line in Coconut source)
    "entityFields",  #683 (line in Coconut source)
    "persistIdField",  #684 (line in Coconut source)
    "CascadeAction",  #685 (line in Coconut source)
    "FieldDef",  #686 (line in Coconut source)
    "UniqueDef",  #687 (line in Coconut source)
    "EntityDef",  #688 (line in Coconut source)
    "entity",  #689 (line in Coconut source)
    "toDatabaseName",  #690 (line in Coconut source)
    "entityDef",  #691 (line in Coconut source)
    "getEntityKeyFields",  #692 (line in Coconut source)
    "keyAndEntityFields",  #693 (line in Coconut source)
    "persistFieldDef",  #694 (line in Coconut source)
    "toPersistFields",  #695 (line in Coconut source)
    "fromPersistValues",  #696 (line in Coconut source)
    "fromEntityValues",  #697 (line in Coconut source)
    "Unique",  #698 (line in Coconut source)
    "unique",  #699 (line in Coconut source)
    "persistUniqueKeys",  #700 (line in Coconut source)
    "persistUniqueToFieldNames",  #701 (line in Coconut source)
    "persistUniqueToValues",  #702 (line in Coconut source)
    "PersistFilter",  #703 (line in Coconut source)
    "Filter",  #704 (line in Coconut source)
    "PersistUpdate",  #705 (line in Coconut source)
    "Update",  #706 (line in Coconut source)
    "SelectOpt",  #707 (line in Coconut source)
    "limitOffsetOrder",  #708 (line in Coconut source)
    "PersistException",  #709 (line in Coconut source)
    "PersistError",  #710 (line in Coconut source)
    "PersistMarshalError",  #711 (line in Coconut source)
    "PersistInvalidField",  #712 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #713 (line in Coconut source)
    "OnlyUniqueException",  #714 (line in Coconut source)
    "UpdateException",  #715 (line in Coconut source)
    "KeyNotFound",  #716 (line in Coconut source)
    "UpsertError",  #717 (line in Coconut source)
    "Cascade",  #718 (line in Coconut source)
    "Restrict",  #719 (line in Coconut source)
    "SetNull",  #720 (line in Coconut source)
    "SetDefault",  #721 (line in Coconut source)
    "Eq",  #722 (line in Coconut source)
    "Ne",  #723 (line in Coconut source)
    "Gt",  #724 (line in Coconut source)
    "Lt",  #725 (line in Coconut source)
    "Ge",  #726 (line in Coconut source)
    "Le",  #727 (line in Coconut source)
    "In",  #728 (line in Coconut source)
    "NotIn",  #729 (line in Coconut source)
    "BackendSpecificFilter",  #730 (line in Coconut source)
    "FieldFilter",  #731 (line in Coconut source)
    "FilterAnd",  #732 (line in Coconut source)
    "FilterOr",  #733 (line in Coconut source)
    "Assign",  #734 (line in Coconut source)
    "Add",  #735 (line in Coconut source)
    "Subtract",  #736 (line in Coconut source)
    "Multiply",  #737 (line in Coconut source)
    "Divide",  #738 (line in Coconut source)
    "Asc",  #739 (line in Coconut source)
    "Desc",  #740 (line in Coconut source)
    "OffsetBy",  #741 (line in Coconut source)
    "LimitTo"]  #742 (line in Coconut source)
