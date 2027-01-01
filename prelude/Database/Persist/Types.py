#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f1e276f

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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
    class _coconut_data_fields_Key(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['type[_coconut_typevar_R_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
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
    class _coconut_data_fields_Key(_coconut.NamedTuple("Key", [("entity", 'type[_coconut_typevar_R_0]'), ("unKey", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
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
    class _coconut_data_fields_Entity(_coconut.NamedTuple("Entity", [("entityKey", 'Key[_coconut_typevar_R_3]'), ("entityVal", '_coconut_typevar_R_3')]), _coconut.typing.Generic[_coconut_typevar_R_3]):  #147 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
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
    class _coconut_data_fields_EntityField(_coconut.NamedTuple("EntityField", [("entity", 'type[_coconut_typevar_R_4]'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #183 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        entity: type[_coconut_typevar_R_4]  #183 (line in Coconut source)
        name: str  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, name,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #189 (line in Coconut source)
        def _coconut_lambda_0(rest: str) -> str:  #190 (line in Coconut source)
            return repr(self) + rest  #190 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #189 (line in Coconut source)
            lambda: {"str": lambda: str})  #190 (line in Coconut source)



        return (_coconut_lambda_0)  #189 (line in Coconut source)


    def __repr__(self) -> str:  #193 (line in Coconut source)
        return (self.entity.__name__ + self.name[:1].upper() + self.name[1:])  #194 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'name'))  #193 (line in Coconut source)

_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #198 (line in Coconut source)
class EntityFields(_coconut.typing.Generic[_coconut_typevar_R_5]):  #198 (line in Coconut source)
    """
    -- the fields of an entity, as attributes: with P = entityFields(Person),
    --  P.age is Haskell's PersonAge, and P.Id is PersonId
    """  #202 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_5]):  #204 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #205 (line in Coconut source)


    def __getattr__(self, name: str) -> EntityField[_coconut_typevar_R_5, T.Any]:  #207 (line in Coconut source)
        return EntityField(  #207 (line in Coconut source)
            self._entity, _checked_field(self._entity, name))  #208 (line in Coconut source)


    def __repr__(self) -> str:  #211 (line in Coconut source)
        return f"entityFields({self._entity.__name__})"  #211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #211 (line in Coconut source)

def _checked_field(entity: T.Any, name: str) -> str:  #214 (line in Coconut source)
    """A field's name, or an AttributeError if the entity has none with it."""  #215 (line in Coconut source)
    if name != "Id" and name not in entity._fields:  #216 (line in Coconut source)
        raise AttributeError(f"{entity.__name__} has no field {name!r}")  #217 (line in Coconut source)
    return name  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_field)  #214 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #221 (line in Coconut source)

def entityFields(entity: type[_coconut_typevar_R_6]) -> EntityFields[_coconut_typevar_R_6]:  #221 (line in Coconut source)
    """
    entityFields -- (not in Haskell, where each field has a constructor)
    -- entityFields(Person).age is Haskell's PersonAge
    """  #225 (line in Coconut source)
    return EntityFields(entity)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityFields)  #221 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #229 (line in Coconut source)

def persistIdField(entity: type[_coconut_typevar_R_7]) -> EntityField[_coconut_typevar_R_7, Key[_coconut_typevar_R_7]]:  #229 (line in Coconut source)
    """
    persistIdField :: EntityField record (Key record)
    """  #232 (line in Coconut source)
    return EntityField(entity, "Id")  #233 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistIdField)  #229 (line in Coconut source)


class _coconut_union_CascadeAction(_coconut.union_base):  #239 (line in Coconut source)
    """
    data CascadeAction = Cascade | Restrict | SetNull | SetDefault
    -- what happens to the rows that refer to one that's deleted, or whose key changes
    """  #243 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cascade], _coconut.typing.Type[Restrict], _coconut.typing.Type[SetNull], _coconut.typing.Type[SetDefault]], ...]]'  #239 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CascadeAction]]'  #239 (line in Coconut source)
    else:  #239 (line in Coconut source)
        _coconut_union_variants = ('Cascade', 'Restrict', 'SetNull', 'SetDefault')  #239 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CascadeAction = _coconut.class_named(_coconut_py_str('CascadeAction'))(_coconut_union_CascadeAction)  #239 (line in Coconut source)
class Cascade(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Cascade", ()), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ()  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)

class Restrict(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Restrict", ()), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ()  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

class SetNull(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetNull", ()), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ()  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

class SetDefault(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetDefault", ()), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ()  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)



if TYPE_CHECKING:  #239 (line in Coconut source)
    CascadeAction: _coconut.typing.TypeAlias = Cascade | Restrict | SetNull | SetDefault  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    _coconut_union_CascadeAction.__union_variants__ = (Cascade, Restrict, SetNull, SetDefault)  #239 (line in Coconut source)
    _coconut_union_CascadeAction.__union__ = _coconut_union_CascadeAction  #239 (line in Coconut source)
    CascadeAction = _coconut_union_CascadeAction  #239 (line in Coconut source)

class FieldDef(_coconut.NamedTuple("FieldDef", [("fieldHaskell", 'str'), ("fieldDB", 'str'), ("fieldType", 'T.Any'), ("fieldSqlType", 'SqlType'), ("fieldNullable", 'bool'), ("fieldDefault", 'Maybe[str]'), ("fieldReference", 'Maybe[T.Any]'), ("fieldOnDelete", 'Maybe[CascadeAction]'), ("fieldOnUpdate", 'Maybe[CascadeAction]')])):  #250 (line in Coconut source)
    """
    data FieldDef
    -- a column: its name here and in the database, its type, its default (as
    --  SQL), and the entity that it's a key of
    """  #265 (line in Coconut source)


    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate')  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        fieldHaskell: str  #250 (line in Coconut source)
        fieldDB: str  #250 (line in Coconut source)
        fieldType: T.Any  #250 (line in Coconut source)
        fieldSqlType: SqlType  #250 (line in Coconut source)
        fieldNullable: bool  #250 (line in Coconut source)
        fieldDefault: Maybe[str]  #250 (line in Coconut source)
        fieldReference: Maybe[T.Any]  #250 (line in Coconut source)
        fieldOnDelete: Maybe[CascadeAction]  #250 (line in Coconut source)
        fieldOnUpdate: Maybe[CascadeAction]  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldHaskell, fieldDB, fieldType, fieldSqlType, fieldNullable, fieldDefault, fieldReference, fieldOnDelete, fieldOnUpdate,) = _coconut.data_field_getters(9)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate'))  #250 (line in Coconut source)

class UniqueDef(_coconut.NamedTuple("UniqueDef", [("uniqueHaskell", 'str'), ("uniqueDBName", 'str'), ("uniqueFields", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #268 (line in Coconut source)
    """
    data UniqueDef = UniqueDef
      { uniqueHaskell :: ConstraintNameHS, uniqueDBName :: ConstraintNameDB
      , uniqueFields :: NonEmpty (FieldNameHS, FieldNameDB), .. }
    """  #277 (line in Coconut source)


    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('uniqueHaskell', 'uniqueDBName', 'uniqueFields')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        uniqueHaskell: str  #268 (line in Coconut source)
        uniqueDBName: str  #268 (line in Coconut source)
        uniqueFields: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uniqueHaskell, uniqueDBName, uniqueFields,) = _coconut.data_field_getters(3)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uniqueHaskell', 'uniqueDBName', 'uniqueFields'))  #268 (line in Coconut source)

class EntityDef(_coconut.NamedTuple("EntityDef", [("entityHaskell", 'T.Any'), ("entityDB", 'str'), ("entityId", 'Maybe[FieldDef]'), ("entityPrimary", 'T.Tuple[FieldDef, ...]'), ("entityFields", 'T.Tuple[FieldDef, ...]'), ("entityUniques", 'T.Tuple[UniqueDef, ...]'), ("entitySafeToRemove", 'T.Tuple[str, ...]')])):  #280 (line in Coconut source)
    """
    data EntityDef
    -- a table. Its key is either a column of its own, entityId, or the fields
    --  in entityPrimary
    """  #293 (line in Coconut source)


    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove')  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        entityHaskell: T.Any  #280 (line in Coconut source)
        entityDB: str  #280 (line in Coconut source)
        entityId: Maybe[FieldDef]  #280 (line in Coconut source)
        entityPrimary: T.Tuple[FieldDef, ...]  #280 (line in Coconut source)
        entityFields: T.Tuple[FieldDef, ...]  #280 (line in Coconut source)
        entityUniques: T.Tuple[UniqueDef, ...]  #280 (line in Coconut source)
        entitySafeToRemove: T.Tuple[str, ...]  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityHaskell, entityDB, entityId, entityPrimary, entityFields, entityUniques, entitySafeToRemove,) = _coconut.data_field_getters(7)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove'))  #280 (line in Coconut source)

_NONE: T.Mapping[str, T.Any] = frozendict()  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)


class _Settings(_coconut.NamedTuple("_Settings", [("table", '_coconut.typing.Optional[str]'), ("columns", 'T.Mapping[str, str]'), ("unique", 'T.Any'), ("primary", '_coconut.typing.Sequence[str]'), ("idType", 'T.Any'), ("idColumn", 'str'), ("defaults", 'T.Mapping[str, str]'), ("sqlTypes", 'T.Mapping[str, SqlType]'), ("onDelete", 'T.Mapping[str, CascadeAction]'), ("onUpdate", 'T.Mapping[str, CascadeAction]'), ("noReference", '_coconut.typing.Sequence[str]'), ("safeToRemove", '_coconut.typing.Sequence[str]')])):  #299 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove')  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        table: _coconut.typing.Optional[str]  #299 (line in Coconut source)
        columns: T.Mapping[str, str]  #299 (line in Coconut source)
        unique: T.Any  #299 (line in Coconut source)
        primary: _coconut.typing.Sequence[str]  #299 (line in Coconut source)
        idType: T.Any  #299 (line in Coconut source)
        idColumn: str  #299 (line in Coconut source)
        defaults: T.Mapping[str, str]  #299 (line in Coconut source)
        sqlTypes: T.Mapping[str, SqlType]  #299 (line in Coconut source)
        onDelete: T.Mapping[str, CascadeAction]  #299 (line in Coconut source)
        onUpdate: T.Mapping[str, CascadeAction]  #299 (line in Coconut source)
        noReference: _coconut.typing.Sequence[str]  #299 (line in Coconut source)
        safeToRemove: _coconut.typing.Sequence[str]  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, columns, unique, primary, idType, idColumn, defaults, sqlTypes, onDelete, onUpdate, noReference, safeToRemove,) = _coconut.data_field_getters(12)  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove'))  #299 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #315 (line in Coconut source)

def entity(*,  #315 (line in Coconut source)
    table: _coconut.typing.Optional[str]=None,  #317 (line in Coconut source)
    columns: T.Mapping[str, str]=_NONE,  #318 (line in Coconut source)
    unique: T.Any=(),  #319 (line in Coconut source)
    primary: _coconut.typing.Sequence[str]=(),  #320 (line in Coconut source)
    idType: T.Any=int,  #321 (line in Coconut source)
    idColumn: str="id",  #322 (line in Coconut source)
    defaults: T.Mapping[str, str]=_NONE,  #323 (line in Coconut source)
    sqlTypes: T.Mapping[str, SqlType]=_NONE,  #324 (line in Coconut source)
    onDelete: T.Mapping[str, CascadeAction]=_NONE,  #325 (line in Coconut source)
    onUpdate: T.Mapping[str, CascadeAction]=_NONE,  #326 (line in Coconut source)
    noReference: _coconut.typing.Sequence[str]=(),  #327 (line in Coconut source)
    safeToRemove: _coconut.typing.Sequence[str]=()) -> (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]):  #328 (line in Coconut source)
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
    """  #347 (line in Coconut source)
    given = _Settings(  #348 (line in Coconut source)
        table,  #349 (line in Coconut source)
        columns,  #350 (line in Coconut source)
        unique,  #351 (line in Coconut source)
        primary,  #352 (line in Coconut source)
        idType,  #353 (line in Coconut source)
        idColumn,  #354 (line in Coconut source)
        defaults,  #355 (line in Coconut source)
        sqlTypes,  #356 (line in Coconut source)
        onDelete,  #357 (line in Coconut source)
        onUpdate,  #358 (line in Coconut source)
        noReference,  #359 (line in Coconut source)
        safeToRemove)  #360 (line in Coconut source)

    def set_on(tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #363 (line in Coconut source)
        cls: T.Any = tp  #364 (line in Coconut source)
        used = [*columns, *primary, *defaults, *sqlTypes, *onDelete, *onUpdate, *noReference] + (  #365 (line in Coconut source)
            (list)(  #369 (line in Coconut source)
            (flatten)(  #368 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((1)),  #367 (line in Coconut source)
            _unique_fields(unique)))))  #366 (line in Coconut source)
        unknown = sorted(  #371 (line in Coconut source)
            {name for name in used if name not in cls._fields and name != "Id"})  #372 (line in Coconut source)
        if unknown:  #374 (line in Coconut source)
            raise TypeError(f"{cls.__name__} has no field {unknown[0]!r}")  #375 (line in Coconut source)
        cls.__persistSettings__ = given  # NOQA (setting the class's attribute)  #376 (line in Coconut source)
        return tp  #377 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_on, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #363 (line in Coconut source)


    return set_on  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #315 (line in Coconut source)


def _unique_fields(unique: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Tuple[str, ...]])]:  #382 (line in Coconut source)
    return [(name, tuple(names)) for name, names in unique.items()] if (isinstance)(unique, T.Mapping) else ([(  #383 (line in Coconut source)
                "Unique" + "".join([_coconut_comp_name[:1].upper() + _coconut_comp_name[1:] for _coconut_comp_name in names]),  #386 (line in Coconut source)
                tuple(names))  #387 (line in Coconut source)
            for names in unique])  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_fields)  #382 (line in Coconut source)


_DEFAULT_SETTINGS = _Settings(None, {}, (), (), int, "id", {}, {}, {}, {}, (), ())  #394 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def toDatabaseName(name: str) -> str:  #397 (line in Coconut source)
    """
    psToDBName lowerCaseSettings :: Text -> Text
    -- toDatabaseName("BlogPost") == "blog_post"
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of("".join(["_" + c.lower() if c.isupper() else c for c in name]).lstrip)("_")  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDatabaseName)  #397 (line in Coconut source)


@memoize(None)  #405 (line in Coconut source)
@_coconut_lazy_annotated  #406 (line in Coconut source)
def entityDef(entity: T.Any) -> EntityDef:  #406 (line in Coconut source)
    """
    entityDef :: PersistEntity record => proxy record -> EntityDef
    """  #409 (line in Coconut source)
    _coconut_where_given_0 = getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS)  #433 (line in Coconut source)
    _coconut_where_fields_0 = tuple(  #434 (line in Coconut source)
        (_field_def(_coconut_where_given_0, name, tp) for name, tp in field_types(entity).items()))  #435 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def _coconut_lambda_1(name: str):  #437 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := _coconut_where_given_0.columns.get(name)) is None:  #437 (line in Coconut source)
            return _coconut_tail_call_of(toDatabaseName)(name)  #437 (line in Coconut source)
        return __coconut_none_coalesce_0__  #437 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #437 (line in Coconut source)



    _coconut_where_column_0 = (_coconut_lambda_1)  #437 (line in Coconut source)


    return EntityDef(  #410 (line in Coconut source)
        entity,  #411 (line in Coconut source)
        (toDatabaseName(entity.__name__) if (__coconut_none_coalesce_1__ := _coconut_where_given_0.table) is None else __coconut_none_coalesce_1__),  #412 (line in Coconut source)
        nothing if _coconut_where_given_0.primary else Just(  #413 (line in Coconut source)
            _field_def(_coconut_where_given_0, "Id", _coconut_where_given_0.idType)._replace(fieldDB=_coconut_where_given_0.idColumn)),  #414 (line in Coconut source)
        tuple(  #416 (line in Coconut source)
            (field  #417 (line in Coconut source)
            for name in _coconut_where_given_0.primary  #418 (line in Coconut source)
            for field in  #419 (line in Coconut source)
            _coconut_where_fields_0 if field.fieldHaskell == name)),  #420 (line in Coconut source)
        _coconut_where_fields_0,  #422 (line in Coconut source)
        tuple(  #423 (line in Coconut source)
            (UniqueDef(  #424 (line in Coconut source)
                name,  #425 (line in Coconut source)
                toDatabaseName(name),  #426 (line in Coconut source)
                tuple(((field, _coconut_where_column_0(field)) for field in names)))  #427 (line in Coconut source)
            for name, names in _unique_fields(_coconut_where_given_0.unique))),  #429 (line in Coconut source)
        tuple(_coconut_where_given_0.safeToRemove))  #431 (line in Coconut source)


def _field_def(given: _Settings, name: str, tp: T.Any) -> FieldDef:  #440 (line in Coconut source)
    _coconut_where_inner_0 = _not_null(tp)  #455 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_where_inner_0)  #456 (line in Coconut source)


    return FieldDef(  #441 (line in Coconut source)
        name,  #442 (line in Coconut source)
        (toDatabaseName(name) if (__coconut_none_coalesce_2__ := given.columns.get(name)) is None else __coconut_none_coalesce_2__),  #443 (line in Coconut source)
        tp,  #444 (line in Coconut source)
        (sqlType(tp) if (__coconut_none_coalesce_3__ := given.sqlTypes.get(name)) is None else __coconut_none_coalesce_3__),  #445 (line in Coconut source)
        _coconut_where_inner_0 is not tp,  #446 (line in Coconut source)
        _maybe(given.defaults.get(name)),  #447 (line in Coconut source)
        Just(_coconut_where_args_0[0])  #448 (line in Coconut source)
        if _coconut_where_origin_0 is Key and name not in given.noReference and not _is_composite(  #449 (line in Coconut source)
            _coconut_where_args_0[0]  #450 (line in Coconut source)
        ) else nothing,  #451 (line in Coconut source)
        _maybe(given.onDelete.get(name)),  #452 (line in Coconut source)
        _maybe(given.onUpdate.get(name)))  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_def)  #440 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[T.Any]) -> Maybe[T.Any]:  #459 (line in Coconut source)
    if x is None:  #459 (line in Coconut source)
        return nothing  #459 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #459 (line in Coconut source)


def _is_composite(entity: T.Any) -> bool:  #462 (line in Coconut source)
    return (len(getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS).primary) > 1)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_composite)  #462 (line in Coconut source)


def _not_null(tp: T.Any) -> T.Any:  #467 (line in Coconut source)
    """What a type that can be null is otherwise, or the type itself."""  #468 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #476 (line in Coconut source)


    return (  #469 (line in Coconut source)
        _coconut_where_args_1[0] if (_coconut_where_origin_1 is Maybe or _coconut_where_origin_1 is Just) and  #470 (line in Coconut source)
        _coconut_where_args_1 else T.Union[  #471 (line in Coconut source)
            tuple((arg for arg in _coconut_where_args_1 if arg is not type(None)))] if  #472 (line in Coconut source)
        _coconut_where_origin_1 is T.Union and type(None) in  #473 (line in Coconut source)
        _coconut_where_args_1 else tp)  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_null)  #467 (line in Coconut source)


def getEntityKeyFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #479 (line in Coconut source)
    """
    getEntityKeyFields :: EntityDef -> NonEmpty FieldDef
    -- the columns that are its key
    """  #483 (line in Coconut source)
    _coconut_case_match_to_0 = definition.entityId  #484 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #485 (line in Coconut source)
    if TYPE_CHECKING:  #485 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #485 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #485 (line in Coconut source)
        field = _coconut_sentinel  #485 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #485 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #485 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_0[0]  #485 (line in Coconut source)
            _coconut_case_match_check_0 = True  #485 (line in Coconut source)
    if _coconut_case_match_check_0:  #485 (line in Coconut source)
        field = _coconut_match_set_name_field  #485 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #485 (line in Coconut source)
        return (field,)  #485 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #486 (line in Coconut source)
        if TYPE_CHECKING:  #486 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #486 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #486 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #486 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #486 (line in Coconut source)
                _coconut_case_match_check_0 = True  #486 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #486 (line in Coconut source)
            return definition.entityPrimary  #486 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #484 (line in Coconut source)
        if TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #484 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #484 (line in Coconut source)
                _coconut.match_already_handled()  #484 (line in Coconut source)
            else:  #484 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #484 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #484 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntityKeyFields)  #479 (line in Coconut source)


def keyAndEntityFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #489 (line in Coconut source)
    """
    keyAndEntityFields :: EntityDef -> NonEmpty FieldDef
    -- all of the columns of a table, without those of a key that's some of its fields twice
    """  #493 (line in Coconut source)
    _coconut_case_match_to_1 = definition.entityId  #494 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #495 (line in Coconut source)
    if TYPE_CHECKING:  #495 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #495 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #495 (line in Coconut source)
        field = _coconut_sentinel  #495 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #495 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #495 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_2[0]  #495 (line in Coconut source)
            _coconut_case_match_check_1 = True  #495 (line in Coconut source)
    if _coconut_case_match_check_1:  #495 (line in Coconut source)
        field = _coconut_match_set_name_field  #495 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #495 (line in Coconut source)
        return (field, *definition.entityFields)  #495 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #496 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #496 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #496 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #496 (line in Coconut source)
                _coconut_case_match_check_1 = True  #496 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #496 (line in Coconut source)
            return definition.entityFields  #496 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #494 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #494 (line in Coconut source)
                _coconut.match_already_handled()  #494 (line in Coconut source)
            else:  #494 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #494 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #494 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_1)  #494 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyAndEntityFields)  #489 (line in Coconut source)


def persistFieldDef(field: EntityField[T.Any, T.Any]) -> FieldDef:  #499 (line in Coconut source)
    """
    persistFieldDef :: PersistEntity record => EntityField record typ -> FieldDef
    """  #502 (line in Coconut source)
    _coconut_where_columns_0 = keyAndEntityFields(entityDef(field.entity))  #504 (line in Coconut source)


    return next((found for found in _coconut_where_columns_0 if found.fieldHaskell == field.name))  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFieldDef)  #499 (line in Coconut source)


def toPersistFields(record: T.Any) -> T.List[PersistValue]:  #507 (line in Coconut source)
    """
    toPersistFields :: PersistEntity record => record -> [PersistValue]
    """  #510 (line in Coconut source)
    return [toPersistValue(getattr(record, name)) for name in type(record)._fields]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPersistFields)  #507 (line in Coconut source)


@memoize(None)  #514 (line in Coconut source)
@_coconut_lazy_annotated  #515 (line in Coconut source)
def _record_parsers(entity: T.Any) -> T.List[T.Any]:  #515 (line in Coconut source)
    return [persistParser(field.fieldType) for field in entityDef(entity).entityFields]  #516 (line in Coconut source)



_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def fromPersistValues(entity: type[_coconut_typevar_R_8], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, _coconut_typevar_R_8]:  #520 (line in Coconut source)
    """
    fromPersistValues :: PersistEntity record => [PersistValue] -> Either Text record
    """  #523 (line in Coconut source)
    tp: T.Any = entity  #524 (line in Coconut source)
    parsers = _record_parsers(entity)  #525 (line in Coconut source)
    if len(parsers) != len(values):  #526 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{tp.__name__}: expected {len(parsers)} columns, not {len(values)}")  #527 (line in Coconut source)
    parsed = [parser(value) for parser, value in zip(parsers, values)]  #528 (line in Coconut source)
    _coconut_case_match_to_2 = [(name, x.x) for name, x in zip(tp._fields, parsed) if (isinstance)(x, Left)]  #529 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #530 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #530 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #530 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #530 (line in Coconut source)
        name = _coconut_sentinel  #530 (line in Coconut source)
        err = _coconut_sentinel  #530 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #530 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2[0]  #530 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #530 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #530 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[1]  #530 (line in Coconut source)
            _coconut_case_match_check_2 = True  #530 (line in Coconut source)
    if _coconut_case_match_check_2:  #530 (line in Coconut source)
        name = _coconut_match_set_name_name  #530 (line in Coconut source)
        err = _coconut_match_set_name_err  #530 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #530 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, err)] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #530 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"field {toDatabaseName(name)}: {err}")  #531 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #532 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tp(*[x.x for x in parsed]))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPersistValues)  #520 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #536 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def fromEntityValues(  #536 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #537 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #538 (line in Coconut source)
    ) -> Either[str, Entity[_coconut_typevar_R_9]]:  #539 (line in Coconut source)
    """
    parseEntityValues :: PersistEntity record => EntityDef -> [PersistValue] -> Either Text (Entity record)
    -- from the columns of keyAndEntityFields
    """  #543 (line in Coconut source)
    _coconut_where_definition_0 = entityDef(entity)  #547 (line in Coconut source)
    _coconut_where_in_record_0 = list(values) if _coconut_where_definition_0.entityPrimary else list(values[1:])  #548 (line in Coconut source)
    _coconut_where_record_0 = fromPersistValues(entity, _coconut_where_in_record_0)  #549 (line in Coconut source)
    _coconut_where_names_0 = [field.fieldHaskell for field in _coconut_where_definition_0.entityFields]  #550 (line in Coconut source)
    _coconut_where_key_values_0 = (  #551 (line in Coconut source)
            [_coconut_where_in_record_0[_coconut_where_names_0.index(field.fieldHaskell)]  #553 (line in Coconut source)
            for field in _coconut_where_definition_0.entityPrimary]  #554 (line in Coconut source)
        or list(values[:1]))  #556 (line in Coconut source)
    _coconut_where_parsed_key_0 = keyFromValues(entity, _coconut_where_key_values_0)  #558 (line in Coconut source)


    # Unique keys:


    return _coconut_tail_call_of(either)(  #544 (line in Coconut source)
        Left, lambda key: either(Left, lambda x: Right(Entity(key, x)), _coconut_where_record_0), _coconut_where_parsed_key_0)  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntityValues)  #536 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #564 (line in Coconut source)
if TYPE_CHECKING:  #564 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.Tuple['type[_coconut_typevar_R_10]', 'str', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_10]):  #564 (line in Coconut source)
        __match_args__ = ('entity', 'constraint', 'values')  #564 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_10]', constraint: 'str', values: 'T.Tuple[T.Any, ...]'):  #564 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #564 (line in Coconut source)
        @_coconut.property  #564 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_10]':  #564 (line in Coconut source)
            raise _coconut.NotImplementedError()  #564 (line in Coconut source)
        @_coconut.property  #564 (line in Coconut source)
        def constraint(self) -> 'str':  #564 (line in Coconut source)
            raise _coconut.NotImplementedError()  #564 (line in Coconut source)
        @_coconut.property  #564 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #564 (line in Coconut source)
            raise _coconut.NotImplementedError()  #564 (line in Coconut source)
else:  #564 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.NamedTuple("Unique", [("entity", 'type[_coconut_typevar_R_10]'), ("constraint", 'str'), ("values", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_R_10]):  #564 (line in Coconut source)
        __slots__ = ()  #564 (line in Coconut source)
class Unique(_coconut_data_fields_Unique[_coconut_typevar_R_10], _coconut.typing.Generic[_coconut_typevar_R_10]):  #564 (line in Coconut source)
    """
    data Unique record -- UniqueName "ann" is unique(Person, name="ann")
    -- the values of fields that only one row of a table can have
    """  #568 (line in Coconut source)

    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('entity', 'constraint', 'values')  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        entity: type[_coconut_typevar_R_10]  #564 (line in Coconut source)
        constraint: str  #564 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, constraint, values,) = _coconut.data_field_getters(3)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)

    def __repr__(self) -> str:  #570 (line in Coconut source)
        _coconut_where_fields_1 = ", ".join(  #571 (line in Coconut source)
            [f"{name}={x!r}"  #572 (line in Coconut source)
            for (name, _), x in zip(_unique_def(self).uniqueFields, self.values)])  #573 (line in Coconut source)

        return f"unique({self.entity.__name__}, {_coconut_where_fields_1})"  #570 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #576 (line in Coconut source)
        text = " ".join([self.constraint, *(showsPrec(11, x)("") for x in self.values)])  #577 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #578 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'constraint', 'values'))  #578 (line in Coconut source)

_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #581 (line in Coconut source)

def unique(entity: type[_coconut_typevar_R_11], **values: T.Any) -> Unique[_coconut_typevar_R_11]:  #581 (line in Coconut source)
    """
    unique -- (not in Haskell, where each unique key has a constructor)
    -- the unique key with these fields: unique(Person, name="ann")
    """  #585 (line in Coconut source)
    _coconut_case_match_to_3 = [  #586 (line in Coconut source)
        found  #587 (line in Coconut source)
        for found in entityDef(entity).entityUniques  #588 (line in Coconut source)
        if {name for name, _ in found.uniqueFields} == set(values)]  #589 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #591 (line in Coconut source)
    if TYPE_CHECKING:  #591 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #591 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #591 (line in Coconut source)
        found = _coconut_sentinel  #591 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #591 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_case_match_to_3[0]  #591 (line in Coconut source)
        _coconut_case_match_check_3 = True  #591 (line in Coconut source)
    if _coconut_case_match_check_3:  #591 (line in Coconut source)
        found = _coconut_match_set_name_found  #591 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #591 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [found] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #591 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #591 (line in Coconut source)
        return Unique(  #592 (line in Coconut source)
            entity,  #593 (line in Coconut source)
            found.uniqueHaskell,  #594 (line in Coconut source)
            tuple((values[name] for name, _ in found.uniqueFields)))  #595 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #597 (line in Coconut source)
        raise TypeError(  #598 (line in Coconut source)
            f"{entity.__name__} has no unique key of {', '.join(values) or 'nothing'}")  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique)  #581 (line in Coconut source)


def _unique_def(key: Unique[T.Any]) -> UniqueDef:  #603 (line in Coconut source)
    return next(  #604 (line in Coconut source)
        (found  #605 (line in Coconut source)
        for found in entityDef(key.entity).entityUniques  #606 (line in Coconut source)
        if found.uniqueHaskell == key.constraint))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_def)  #603 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #611 (line in Coconut source)

def persistUniqueKeys(record: _coconut_typevar_R_12) -> T.List[Unique[_coconut_typevar_R_12]]:  #611 (line in Coconut source)
    """
    persistUniqueKeys :: PersistEntity record => record -> [Unique record]
    """  #614 (line in Coconut source)
    return [  #615 (line in Coconut source)
        Unique(  #616 (line in Coconut source)
            type(record),  #617 (line in Coconut source)
            found.uniqueHaskell,  #618 (line in Coconut source)
            tuple((getattr(record, name) for name, _ in found.uniqueFields)))  #619 (line in Coconut source)
        for found in entityDef(type(record)).entityUniques]  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueKeys)  #611 (line in Coconut source)


def persistUniqueToFieldNames(key: Unique[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #625 (line in Coconut source)
    """
    persistUniqueToFieldNames :: Unique record -> NonEmpty (FieldNameHS, FieldNameDB)
    """  #628 (line in Coconut source)
    return list(_unique_def(key).uniqueFields)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToFieldNames)  #625 (line in Coconut source)


def persistUniqueToValues(key: Unique[T.Any]) -> T.List[PersistValue]:  #632 (line in Coconut source)
    """
    persistUniqueToValues :: Unique record -> [PersistValue]
    """  #635 (line in Coconut source)
    return list(map(toPersistValue, key.values))  #636 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToValues)  #632 (line in Coconut source)


class _coconut_union_PersistFilter(_coconut.union_base):  #642 (line in Coconut source)
    """
    data PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter Text
    """  #645 (line in Coconut source)
    __slots__ = ()  #642 (line in Coconut source)
    if TYPE_CHECKING:  #642 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eq], _coconut.typing.Type[Ne], _coconut.typing.Type[Gt], _coconut.typing.Type[Lt], _coconut.typing.Type[Ge], _coconut.typing.Type[Le], _coconut.typing.Type[In], _coconut.typing.Type[NotIn], _coconut.typing.Type[BackendSpecificFilter]], ...]]'  #642 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistFilter]]'  #642 (line in Coconut source)
    else:  #642 (line in Coconut source)
        _coconut_union_variants = ('Eq', 'Ne', 'Gt', 'Lt', 'Ge', 'Le', 'In', 'NotIn', 'BackendSpecificFilter')  #642 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PersistFilter = _coconut.class_named(_coconut_py_str('PersistFilter'))(_coconut_union_PersistFilter)  #642 (line in Coconut source)
class Eq(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Eq", ()), _coconut.union_variant):  #646 (line in Coconut source)
    __slots__ = ()  #646 (line in Coconut source)
    _coconut_is_data = True  #646 (line in Coconut source)
    __match_args__ = ()  #646 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #646 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #646 (line in Coconut source)
    def __eq__(self, other):  #646 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #646 (line in Coconut source)
    def __hash__(self):  #646 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #646 (line in Coconut source)
    if not TYPE_CHECKING:  #646 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #646 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #646 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #646 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #646 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #646 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #646 (line in Coconut source)

class Ne(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ne", ()), _coconut.union_variant):  #647 (line in Coconut source)
    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ()  #647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)

class Gt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Gt", ()), _coconut.union_variant):  #648 (line in Coconut source)
    __slots__ = ()  #648 (line in Coconut source)
    _coconut_is_data = True  #648 (line in Coconut source)
    __match_args__ = ()  #648 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #648 (line in Coconut source)
    def __eq__(self, other):  #648 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #648 (line in Coconut source)
    def __hash__(self):  #648 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #648 (line in Coconut source)
    if not TYPE_CHECKING:  #648 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #648 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #648 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #648 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #648 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #648 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #648 (line in Coconut source)

class Lt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Lt", ()), _coconut.union_variant):  #649 (line in Coconut source)
    __slots__ = ()  #649 (line in Coconut source)
    _coconut_is_data = True  #649 (line in Coconut source)
    __match_args__ = ()  #649 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #649 (line in Coconut source)
    def __eq__(self, other):  #649 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #649 (line in Coconut source)
    def __hash__(self):  #649 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #649 (line in Coconut source)
    if not TYPE_CHECKING:  #649 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #649 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #649 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #649 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #649 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #649 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #649 (line in Coconut source)

class Ge(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ge", ()), _coconut.union_variant):  #650 (line in Coconut source)
    __slots__ = ()  #650 (line in Coconut source)
    _coconut_is_data = True  #650 (line in Coconut source)
    __match_args__ = ()  #650 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #650 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #650 (line in Coconut source)
    def __eq__(self, other):  #650 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #650 (line in Coconut source)
    def __hash__(self):  #650 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #650 (line in Coconut source)
    if not TYPE_CHECKING:  #650 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #650 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #650 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #650 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #650 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #650 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #650 (line in Coconut source)

class Le(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Le", ()), _coconut.union_variant):  #651 (line in Coconut source)
    __slots__ = ()  #651 (line in Coconut source)
    _coconut_is_data = True  #651 (line in Coconut source)
    __match_args__ = ()  #651 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #651 (line in Coconut source)
    def __eq__(self, other):  #651 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #651 (line in Coconut source)
    def __hash__(self):  #651 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #651 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #651 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #651 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #651 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #651 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #651 (line in Coconut source)

class In(_coconut_union_PersistFilter, _coconut.collections.namedtuple("In", ()), _coconut.union_variant):  #652 (line in Coconut source)
    __slots__ = ()  #652 (line in Coconut source)
    _coconut_is_data = True  #652 (line in Coconut source)
    __match_args__ = ()  #652 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #652 (line in Coconut source)
    def __eq__(self, other):  #652 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #652 (line in Coconut source)
    def __hash__(self):  #652 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #652 (line in Coconut source)
    if not TYPE_CHECKING:  #652 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #652 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #652 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #652 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #652 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #652 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #652 (line in Coconut source)

class NotIn(_coconut_union_PersistFilter, _coconut.collections.namedtuple("NotIn", ()), _coconut.union_variant):  #653 (line in Coconut source)
    __slots__ = ()  #653 (line in Coconut source)
    _coconut_is_data = True  #653 (line in Coconut source)
    __match_args__ = ()  #653 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #653 (line in Coconut source)
    def __eq__(self, other):  #653 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #653 (line in Coconut source)
    def __hash__(self):  #653 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #653 (line in Coconut source)
    if not TYPE_CHECKING:  #653 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #653 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #653 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #653 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #653 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #653 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #653 (line in Coconut source)

class BackendSpecificFilter(_coconut_union_PersistFilter, _coconut.NamedTuple("BackendSpecificFilter", [("operator_", 'str')]), _coconut.union_variant):  #654 (line in Coconut source)
    __slots__ = ()  #654 (line in Coconut source)
    _coconut_is_data = True  #654 (line in Coconut source)
    __match_args__ = ('operator_',)  #654 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #654 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #654 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #654 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #654 (line in Coconut source)
    def __eq__(self, other):  #654 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #654 (line in Coconut source)
    def __hash__(self):  #654 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #654 (line in Coconut source)
    if not TYPE_CHECKING:  #654 (line in Coconut source)
        operator_: str  #654 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #654 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #654 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #654 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #654 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #654 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operator_,) = _coconut.data_field_getters(1)  #654 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #654 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operator_',))  #654 (line in Coconut source)


if TYPE_CHECKING:  #642 (line in Coconut source)
    PersistFilter: _coconut.typing.TypeAlias = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter  #642 (line in Coconut source)
else:  #642 (line in Coconut source)
    _coconut_union_PersistFilter.__union_variants__ = (Eq, Ne, Gt, Lt, Ge, Le, In, NotIn, BackendSpecificFilter)  #642 (line in Coconut source)
    _coconut_union_PersistFilter.__union__ = _coconut_union_PersistFilter  #642 (line in Coconut source)
    PersistFilter = _coconut_union_PersistFilter  #642 (line in Coconut source)

_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #657 (line in Coconut source)
class _coconut_union_Filter(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_13]):  #657 (line in Coconut source)
    """
    data Filter record
      = Filter { filterField :: EntityField record typ, filterValue :: FilterValue typ, filterFilter :: PersistFilter }
      | FilterAnd [Filter record]
      | FilterOr [Filter record]
    -- which rows a query is about. In and NotIn have a list of values
    """  #664 (line in Coconut source)

    __slots__ = ()  #657 (line in Coconut source)
    if TYPE_CHECKING:  #657 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]], ...]]'  #657 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]]]'  #657 (line in Coconut source)
    else:  #657 (line in Coconut source)
        _coconut_union_variants = ('FieldFilter', 'FilterAnd', 'FilterOr')  #657 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Filter = _coconut.class_named(_coconut_py_str('Filter'))(_coconut_union_Filter)  #657 (line in Coconut source)
if TYPE_CHECKING:  #666 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_13, T.Any]', 'T.Any', 'PersistFilter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #666 (line in Coconut source)
        __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #666 (line in Coconut source)
        def __new__(cls,  #666 (line in Coconut source)
            filterField: 'EntityField[_coconut_typevar_R_13, T.Any]',  #667 (line in Coconut source)
            filterValue: 'T.Any',  #668 (line in Coconut source)
            filterFilter: 'PersistFilter'):  #669 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def filterField(self) -> 'EntityField[_coconut_typevar_R_13, T.Any]':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def filterValue(self) -> 'T.Any':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def filterFilter(self) -> 'PersistFilter':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
else:  #666 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.NamedTuple("FieldFilter", [("filterField", 'EntityField[_coconut_typevar_R_13, T.Any]'), ("filterValue", 'T.Any'), ("filterFilter", 'PersistFilter')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #666 (line in Coconut source)
        __slots__ = ()  #666 (line in Coconut source)
class FieldFilter(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FieldFilter[_coconut_typevar_R_13], _coconut.union_variant):  #666 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        filterField: EntityField[_coconut_typevar_R_13, T.Any]  #666 (line in Coconut source)
        filterValue: T.Any  #666 (line in Coconut source)
        filterFilter: PersistFilter  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filterField, filterValue, filterFilter,) = _coconut.data_field_getters(3)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filterField', 'filterValue', 'filterFilter'))  #666 (line in Coconut source)

if TYPE_CHECKING:  #672 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #672 (line in Coconut source)
        __match_args__ = ('filters',)  #672 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterAnd[_coconut.typing.Any]':  #672 (line in Coconut source)
            raise _coconut.NotImplementedError()  #672 (line in Coconut source)
        @_coconut.property  #672 (line in Coconut source)
        def filters(self) -> 'T.Any':  #672 (line in Coconut source)
            raise _coconut.NotImplementedError()  #672 (line in Coconut source)
else:  #672 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.NamedTuple("FilterAnd", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #672 (line in Coconut source)
        __slots__ = ()  #672 (line in Coconut source)
class FilterAnd(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterAnd[_coconut_typevar_R_13], _coconut.union_variant):  #672 (line in Coconut source)
    __slots__ = ()  #672 (line in Coconut source)
    _coconut_is_data = True  #672 (line in Coconut source)
    __match_args__ = ('filters',)  #672 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #672 (line in Coconut source)
    def __eq__(self, other):  #672 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #672 (line in Coconut source)
    def __hash__(self):  #672 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #672 (line in Coconut source)
    if not TYPE_CHECKING:  #672 (line in Coconut source)
        filters: T.Any  #672 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #672 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #672 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #672 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #672 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #672 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #672 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #672 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #672 (line in Coconut source)
if TYPE_CHECKING:  #673 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #673 (line in Coconut source)
        __match_args__ = ('filters',)  #673 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterOr[_coconut.typing.Any]':  #673 (line in Coconut source)
            raise _coconut.NotImplementedError()  #673 (line in Coconut source)
        @_coconut.property  #673 (line in Coconut source)
        def filters(self) -> 'T.Any':  #673 (line in Coconut source)
            raise _coconut.NotImplementedError()  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.NamedTuple("FilterOr", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #673 (line in Coconut source)
        __slots__ = ()  #673 (line in Coconut source)
class FilterOr(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterOr[_coconut_typevar_R_13], _coconut.union_variant):  #673 (line in Coconut source)
    __slots__ = ()  #673 (line in Coconut source)
    _coconut_is_data = True  #673 (line in Coconut source)
    __match_args__ = ('filters',)  #673 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #673 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #673 (line in Coconut source)
    def __eq__(self, other):  #673 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #673 (line in Coconut source)
    def __hash__(self):  #673 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #673 (line in Coconut source)
    if not TYPE_CHECKING:  #673 (line in Coconut source)
        filters: T.Any  #673 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #673 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #673 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #673 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #673 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #673 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #673 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #673 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #673 (line in Coconut source)


if TYPE_CHECKING:  #657 (line in Coconut source)
    Filter: _coconut.typing.TypeAlias = _coconut.typing.Union[FieldFilter[_coconut_typevar_R_13], FilterAnd[_coconut_typevar_R_13], FilterOr[_coconut_typevar_R_13]]  #657 (line in Coconut source)
else:  #657 (line in Coconut source)
    _coconut_union_Filter.__union_variants__ = (FieldFilter, FilterAnd, FilterOr)  #657 (line in Coconut source)
    _coconut_union_Filter.__union__ = _coconut_union_Filter  #657 (line in Coconut source)
    Filter = _coconut_union_Filter  #657 (line in Coconut source)

class _coconut_union_PersistUpdate(_coconut.union_base):  #676 (line in Coconut source)
    """
    data PersistUpdate = Assign | Add | Subtract | Multiply | Divide | BackendSpecificUpdate Text
    """  #679 (line in Coconut source)
    __slots__ = ()  #676 (line in Coconut source)
    if TYPE_CHECKING:  #676 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Add], _coconut.typing.Type[Subtract], _coconut.typing.Type[Multiply], _coconut.typing.Type[Divide]], ...]]'  #676 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistUpdate]]'  #676 (line in Coconut source)
    else:  #676 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Add', 'Subtract', 'Multiply', 'Divide')  #676 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PersistUpdate = _coconut.class_named(_coconut_py_str('PersistUpdate'))(_coconut_union_PersistUpdate)  #676 (line in Coconut source)
class Assign(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Assign", ()), _coconut.union_variant):  #680 (line in Coconut source)
    __slots__ = ()  #680 (line in Coconut source)
    _coconut_is_data = True  #680 (line in Coconut source)
    __match_args__ = ()  #680 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #680 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #680 (line in Coconut source)
    def __eq__(self, other):  #680 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #680 (line in Coconut source)
    def __hash__(self):  #680 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #680 (line in Coconut source)
    if not TYPE_CHECKING:  #680 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #680 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #680 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #680 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #680 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #680 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #680 (line in Coconut source)

class Add(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Add", ()), _coconut.union_variant):  #681 (line in Coconut source)
    __slots__ = ()  #681 (line in Coconut source)
    _coconut_is_data = True  #681 (line in Coconut source)
    __match_args__ = ()  #681 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #681 (line in Coconut source)
    def __eq__(self, other):  #681 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #681 (line in Coconut source)
    def __hash__(self):  #681 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #681 (line in Coconut source)
    if not TYPE_CHECKING:  #681 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #681 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #681 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #681 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #681 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #681 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #681 (line in Coconut source)

class Subtract(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Subtract", ()), _coconut.union_variant):  #682 (line in Coconut source)
    __slots__ = ()  #682 (line in Coconut source)
    _coconut_is_data = True  #682 (line in Coconut source)
    __match_args__ = ()  #682 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #682 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #682 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #682 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #682 (line in Coconut source)
    def __eq__(self, other):  #682 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #682 (line in Coconut source)
    def __hash__(self):  #682 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #682 (line in Coconut source)
    if not TYPE_CHECKING:  #682 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #682 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #682 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #682 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #682 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #682 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #682 (line in Coconut source)

class Multiply(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Multiply", ()), _coconut.union_variant):  #683 (line in Coconut source)
    __slots__ = ()  #683 (line in Coconut source)
    _coconut_is_data = True  #683 (line in Coconut source)
    __match_args__ = ()  #683 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #683 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #683 (line in Coconut source)
    def __eq__(self, other):  #683 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #683 (line in Coconut source)
    def __hash__(self):  #683 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #683 (line in Coconut source)
    if not TYPE_CHECKING:  #683 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #683 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #683 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #683 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #683 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #683 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #683 (line in Coconut source)

class Divide(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Divide", ()), _coconut.union_variant):  #684 (line in Coconut source)
    __slots__ = ()  #684 (line in Coconut source)
    _coconut_is_data = True  #684 (line in Coconut source)
    __match_args__ = ()  #684 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #684 (line in Coconut source)
    def __eq__(self, other):  #684 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #684 (line in Coconut source)
    def __hash__(self):  #684 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #684 (line in Coconut source)
    if not TYPE_CHECKING:  #684 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #684 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #684 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #684 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #684 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #684 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #684 (line in Coconut source)



if TYPE_CHECKING:  #676 (line in Coconut source)
    PersistUpdate: _coconut.typing.TypeAlias = Assign | Add | Subtract | Multiply | Divide  #676 (line in Coconut source)
else:  #676 (line in Coconut source)
    _coconut_union_PersistUpdate.__union_variants__ = (Assign, Add, Subtract, Multiply, Divide)  #676 (line in Coconut source)
    _coconut_union_PersistUpdate.__union__ = _coconut_union_PersistUpdate  #676 (line in Coconut source)
    PersistUpdate = _coconut_union_PersistUpdate  #676 (line in Coconut source)

_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #687 (line in Coconut source)
if TYPE_CHECKING:  #687 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_14, T.Any]', 'T.Any', 'PersistUpdate'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_14]):  #687 (line in Coconut source)
        __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #687 (line in Coconut source)
        def __new__(cls,  #687 (line in Coconut source)
            updateField: 'EntityField[_coconut_typevar_R_14, T.Any]',  #688 (line in Coconut source)
            updateValue: 'T.Any',  #689 (line in Coconut source)
            updateUpdate: 'PersistUpdate'):  #690 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def updateField(self) -> 'EntityField[_coconut_typevar_R_14, T.Any]':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def updateValue(self) -> 'T.Any':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def updateUpdate(self) -> 'PersistUpdate':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
else:  #687 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.NamedTuple("Update", [("updateField", 'EntityField[_coconut_typevar_R_14, T.Any]'), ("updateValue", 'T.Any'), ("updateUpdate", 'PersistUpdate')]), _coconut.typing.Generic[_coconut_typevar_R_14]):  #687 (line in Coconut source)
        __slots__ = ()  #687 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_R_14], _coconut.typing.Generic[_coconut_typevar_R_14]):  #687 (line in Coconut source)
    """
    data Update record = Update
      { updateField :: EntityField record typ, updateValue :: typ, updateUpdate :: PersistUpdate }
    -- a change to a field of some rows
    """  #696 (line in Coconut source)


    __slots__ = ()  #687 (line in Coconut source)
    _coconut_is_data = True  #687 (line in Coconut source)
    __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #687 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #687 (line in Coconut source)
    def __eq__(self, other):  #687 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #687 (line in Coconut source)
    def __hash__(self):  #687 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #687 (line in Coconut source)
    if not TYPE_CHECKING:  #687 (line in Coconut source)
        updateField: EntityField[_coconut_typevar_R_14, T.Any]  #687 (line in Coconut source)
        updateValue: T.Any  #687 (line in Coconut source)
        updateUpdate: PersistUpdate  #687 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #687 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #687 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #687 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #687 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #687 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateField, updateValue, updateUpdate,) = _coconut.data_field_getters(3)  #687 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #687 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateField', 'updateValue', 'updateUpdate'))  #687 (line in Coconut source)

_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #699 (line in Coconut source)
class _coconut_union_SelectOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_15]):  #699 (line in Coconut source)
    """
    data SelectOpt record
      = Asc (EntityField record typ) | Desc (EntityField record typ) | OffsetBy Int | LimitTo Int
    -- the order of a query's results, and which of them there are
    """  #704 (line in Coconut source)
    __slots__ = ()  #699 (line in Coconut source)
    if TYPE_CHECKING:  #699 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]], ...]]'  #699 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]]]'  #699 (line in Coconut source)
    else:  #699 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc', 'OffsetBy', 'LimitTo')  #699 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SelectOpt = _coconut.class_named(_coconut_py_str('SelectOpt'))(_coconut_union_SelectOpt)  #699 (line in Coconut source)
if TYPE_CHECKING:  #705 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #705 (line in Coconut source)
        __match_args__ = ('field',)  #705 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #705 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #705 (line in Coconut source)
        @_coconut.property  #705 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #705 (line in Coconut source)
            raise _coconut.NotImplementedError()  #705 (line in Coconut source)
else:  #705 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.NamedTuple("Asc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #705 (line in Coconut source)
        __slots__ = ()  #705 (line in Coconut source)
class Asc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Asc[_coconut_typevar_R_15], _coconut.union_variant):  #705 (line in Coconut source)
    __slots__ = ()  #705 (line in Coconut source)
    _coconut_is_data = True  #705 (line in Coconut source)
    __match_args__ = ('field',)  #705 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #705 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #705 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #705 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #705 (line in Coconut source)
    def __eq__(self, other):  #705 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #705 (line in Coconut source)
    def __hash__(self):  #705 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #705 (line in Coconut source)
    if not TYPE_CHECKING:  #705 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #705 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #705 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #705 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #705 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #705 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #705 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #705 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #705 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #705 (line in Coconut source)
if TYPE_CHECKING:  #706 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #706 (line in Coconut source)
        __match_args__ = ('field',)  #706 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #706 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #706 (line in Coconut source)
        @_coconut.property  #706 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #706 (line in Coconut source)
            raise _coconut.NotImplementedError()  #706 (line in Coconut source)
else:  #706 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.NamedTuple("Desc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #706 (line in Coconut source)
        __slots__ = ()  #706 (line in Coconut source)
class Desc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Desc[_coconut_typevar_R_15], _coconut.union_variant):  #706 (line in Coconut source)
    __slots__ = ()  #706 (line in Coconut source)
    _coconut_is_data = True  #706 (line in Coconut source)
    __match_args__ = ('field',)  #706 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #706 (line in Coconut source)
    def __eq__(self, other):  #706 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #706 (line in Coconut source)
    def __hash__(self):  #706 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #706 (line in Coconut source)
    if not TYPE_CHECKING:  #706 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #706 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #706 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #706 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #706 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #706 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #706 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #706 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #706 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #706 (line in Coconut source)
if TYPE_CHECKING:  #707 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #707 (line in Coconut source)
        __match_args__ = ('n',)  #707 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'OffsetBy[_coconut.typing.Any]':  #707 (line in Coconut source)
            raise _coconut.NotImplementedError()  #707 (line in Coconut source)
        @_coconut.property  #707 (line in Coconut source)
        def n(self) -> 'int':  #707 (line in Coconut source)
            raise _coconut.NotImplementedError()  #707 (line in Coconut source)
else:  #707 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.NamedTuple("OffsetBy", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #707 (line in Coconut source)
        __slots__ = ()  #707 (line in Coconut source)
class OffsetBy(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_OffsetBy[_coconut_typevar_R_15], _coconut.union_variant):  #707 (line in Coconut source)
    __slots__ = ()  #707 (line in Coconut source)
    _coconut_is_data = True  #707 (line in Coconut source)
    __match_args__ = ('n',)  #707 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #707 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #707 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #707 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #707 (line in Coconut source)
    def __eq__(self, other):  #707 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #707 (line in Coconut source)
    def __hash__(self):  #707 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #707 (line in Coconut source)
    if not TYPE_CHECKING:  #707 (line in Coconut source)
        n: int  #707 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #707 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #707 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #707 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #707 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #707 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #707 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #707 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #707 (line in Coconut source)
if TYPE_CHECKING:  #708 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #708 (line in Coconut source)
        __match_args__ = ('n',)  #708 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'LimitTo[_coconut.typing.Any]':  #708 (line in Coconut source)
            raise _coconut.NotImplementedError()  #708 (line in Coconut source)
        @_coconut.property  #708 (line in Coconut source)
        def n(self) -> 'int':  #708 (line in Coconut source)
            raise _coconut.NotImplementedError()  #708 (line in Coconut source)
else:  #708 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.NamedTuple("LimitTo", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #708 (line in Coconut source)
        __slots__ = ()  #708 (line in Coconut source)
class LimitTo(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_LimitTo[_coconut_typevar_R_15], _coconut.union_variant):  #708 (line in Coconut source)
    __slots__ = ()  #708 (line in Coconut source)
    _coconut_is_data = True  #708 (line in Coconut source)
    __match_args__ = ('n',)  #708 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #708 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #708 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #708 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #708 (line in Coconut source)
    def __eq__(self, other):  #708 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #708 (line in Coconut source)
    def __hash__(self):  #708 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #708 (line in Coconut source)
    if not TYPE_CHECKING:  #708 (line in Coconut source)
        n: int  #708 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #708 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #708 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #708 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #708 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #708 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #708 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #708 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #708 (line in Coconut source)


if TYPE_CHECKING:  #699 (line in Coconut source)
    SelectOpt: _coconut.typing.TypeAlias = _coconut.typing.Union[Asc[_coconut_typevar_R_15], Desc[_coconut_typevar_R_15], OffsetBy[_coconut_typevar_R_15], LimitTo[_coconut_typevar_R_15]]  #699 (line in Coconut source)
else:  #699 (line in Coconut source)
    _coconut_union_SelectOpt.__union_variants__ = (Asc, Desc, OffsetBy, LimitTo)  #699 (line in Coconut source)
    _coconut_union_SelectOpt.__union__ = _coconut_union_SelectOpt  #699 (line in Coconut source)
    SelectOpt = _coconut_union_SelectOpt  #699 (line in Coconut source)

def limitOffsetOrder(opts: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> (_coconut.typing.Tuple[int, int, T.List[SelectOpt[T.Any]]]):  #711 (line in Coconut source)
    """
    limitOffsetOrder :: PersistEntity val => [SelectOpt val] -> (Int, Int, [SelectOpt val])
    -- the first of each (0 if there's none), and the rest
    """  #715 (line in Coconut source)
    return (  #716 (line in Coconut source)
        next((opt.n for opt in opts if (_coconut.isinstance)(opt, LimitTo)), 0),  #717 (line in Coconut source)
        next((opt.n for opt in opts if (_coconut.isinstance)(opt, OffsetBy)), 0),  #718 (line in Coconut source)
        [opt for opt in opts if not (_coconut.isinstance)(opt, (LimitTo, OffsetBy))])  #719 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitOffsetOrder)  #711 (line in Coconut source)


class PersistException(Exception):  #726 (line in Coconut source)
    """
    data PersistException
    -- something that shouldn't be in the database, or should be, but isn't
    """  #730 (line in Coconut source)


class PersistError(PersistException):  #733 (line in Coconut source)
    """PersistError Text -- a general error"""  #734 (line in Coconut source)


class PersistMarshalError(PersistException):  #737 (line in Coconut source)
    """PersistMarshalError Text -- a value that isn't of the type of its field"""  #738 (line in Coconut source)


class PersistInvalidField(PersistException):  #741 (line in Coconut source)
    """PersistInvalidField Text"""  #742 (line in Coconut source)


class PersistForeignConstraintUnmet(PersistException):  #745 (line in Coconut source)
    """PersistForeignConstraintUnmet Text -- a key with no row, given to getJust or belongsToJust"""  #746 (line in Coconut source)


class OnlyUniqueException(PersistException):  #749 (line in Coconut source)
    """
    data OnlyUniqueException = OnlyUniqueException String
    -- the type should have exactly one unique key
    """  #753 (line in Coconut source)


class UpdateException(PersistException):  #756 (line in Coconut source)
    """
    data UpdateException = KeyNotFound String | UpsertError String
    """  #759 (line in Coconut source)


class KeyNotFound(UpdateException):  #762 (line in Coconut source)
    """KeyNotFound String -- updateGet's row isn't there"""  #763 (line in Coconut source)


class UpsertError(UpdateException):  #766 (line in Coconut source)
    """UpsertError String"""  #767 (line in Coconut source)


__all__ = [  #770 (line in Coconut source)
    "Key",  #771 (line in Coconut source)
    "toSqlKey",  #772 (line in Coconut source)
    "fromSqlKey",  #773 (line in Coconut source)
    "keyToValues",  #774 (line in Coconut source)
    "keyFromValues",  #775 (line in Coconut source)
    "Entity",  #776 (line in Coconut source)
    "EntityField",  #777 (line in Coconut source)
    "EntityFields",  #778 (line in Coconut source)
    "entityFields",  #779 (line in Coconut source)
    "persistIdField",  #780 (line in Coconut source)
    "CascadeAction",  #781 (line in Coconut source)
    "FieldDef",  #782 (line in Coconut source)
    "UniqueDef",  #783 (line in Coconut source)
    "EntityDef",  #784 (line in Coconut source)
    "entity",  #785 (line in Coconut source)
    "toDatabaseName",  #786 (line in Coconut source)
    "entityDef",  #787 (line in Coconut source)
    "getEntityKeyFields",  #788 (line in Coconut source)
    "keyAndEntityFields",  #789 (line in Coconut source)
    "persistFieldDef",  #790 (line in Coconut source)
    "toPersistFields",  #791 (line in Coconut source)
    "fromPersistValues",  #792 (line in Coconut source)
    "fromEntityValues",  #793 (line in Coconut source)
    "Unique",  #794 (line in Coconut source)
    "unique",  #795 (line in Coconut source)
    "persistUniqueKeys",  #796 (line in Coconut source)
    "persistUniqueToFieldNames",  #797 (line in Coconut source)
    "persistUniqueToValues",  #798 (line in Coconut source)
    "PersistFilter",  #799 (line in Coconut source)
    "Filter",  #800 (line in Coconut source)
    "PersistUpdate",  #801 (line in Coconut source)
    "Update",  #802 (line in Coconut source)
    "SelectOpt",  #803 (line in Coconut source)
    "limitOffsetOrder",  #804 (line in Coconut source)
    "PersistException",  #805 (line in Coconut source)
    "PersistError",  #806 (line in Coconut source)
    "PersistMarshalError",  #807 (line in Coconut source)
    "PersistInvalidField",  #808 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #809 (line in Coconut source)
    "OnlyUniqueException",  #810 (line in Coconut source)
    "UpdateException",  #811 (line in Coconut source)
    "KeyNotFound",  #812 (line in Coconut source)
    "UpsertError",  #813 (line in Coconut source)
    "Cascade",  #814 (line in Coconut source)
    "Restrict",  #815 (line in Coconut source)
    "SetNull",  #816 (line in Coconut source)
    "SetDefault",  #817 (line in Coconut source)
    "Eq",  #818 (line in Coconut source)
    "Ne",  #819 (line in Coconut source)
    "Gt",  #820 (line in Coconut source)
    "Lt",  #821 (line in Coconut source)
    "Ge",  #822 (line in Coconut source)
    "Le",  #823 (line in Coconut source)
    "In",  #824 (line in Coconut source)
    "NotIn",  #825 (line in Coconut source)
    "BackendSpecificFilter",  #826 (line in Coconut source)
    "FieldFilter",  #827 (line in Coconut source)
    "FilterAnd",  #828 (line in Coconut source)
    "FilterOr",  #829 (line in Coconut source)
    "Assign",  #830 (line in Coconut source)
    "Add",  #831 (line in Coconut source)
    "Subtract",  #832 (line in Coconut source)
    "Multiply",  #833 (line in Coconut source)
    "Divide",  #834 (line in Coconut source)
    "Asc",  #835 (line in Coconut source)
    "Desc",  #836 (line in Coconut source)
    "OffsetBy",  #837 (line in Coconut source)
    "LimitTo"]  #838 (line in Coconut source)
