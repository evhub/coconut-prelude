#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafe868df

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.instances import noInstance  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlType  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValue  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import sqlType  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #20 (line in Coconut source)
from prelude.util import field_types  #29 (line in Coconut source)
from prelude.util import type_parts  #29 (line in Coconut source)


# Keys and entities:


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Key(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['type[_coconut_typevar_R_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #35 (line in Coconut source)
        __match_args__ = ('entity', 'unKey')  #35 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_0]', unKey: 'T.Any'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_0]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def unKey(self) -> 'T.Any':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Key(_coconut.NamedTuple("Key", [("entity", 'type[_coconut_typevar_R_0]'), ("unKey", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Key(_coconut_data_fields_Key[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_R_0]):  #35 (line in Coconut source)
    """
    data Key record -- PersonId, and its constructor PersonKey, are Key[Person] and Key(Person, 1)
    -- which row of an entity's table something is. Of an entity whose primary
    --  key is several of its fields, it has a tuple of them
    """  #40 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('entity', 'unKey')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        entity: type[_coconut_typevar_R_0]  #35 (line in Coconut source)
        unKey: T.Any  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, unKey,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, _KeyShown(self))  #41 (line in Coconut source)


    def __repr__(self) -> str:  #43 (line in Coconut source)
        return f"Key({self.entity.__name__}, {self.unKey!r})"  #43 (line in Coconut source)


    def __str__(self) -> str:  #45 (line in Coconut source)
        return str(self.unKey)  #45 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #47 (line in Coconut source)
        return self.unKey < other.unKey  #47 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #49 (line in Coconut source)
        return self.unKey <= other.unKey  #49 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #51 (line in Coconut source)
        return self.unKey > other.unKey  #51 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #53 (line in Coconut source)
        return self.unKey >= other.unKey  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #55 (line in Coconut source)
        _coconut_where_values_0 = keyToValues(self)  #57 (line in Coconut source)

        if len(_coconut_where_values_0) == 1:  #56 (line in Coconut source)
            return _coconut_where_values_0[0]  #56 (line in Coconut source)
        return _coconut_tail_call_of(PersistList)(tuple(_coconut_where_values_0))  #56 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __fromPersistValue__(  #60 (line in Coconut source)
        value: PersistValue,  #61 (line in Coconut source)
        entity: T.Any  #62 (line in Coconut source)
        ) -> Either[str, Key[T.Any]]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(keyFromValues)(  #64 (line in Coconut source)
            entity, list(value.values) if (isinstance)(value, PersistList) else [value,])  #65 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __sqlType__(entity: T.Any) -> SqlType:  #69 (line in Coconut source)
        _coconut_where_key_types_0 = _key_types(entity)  #71 (line in Coconut source)

        return _coconut_tail_call_of(sqlType)(_coconut_where_key_types_0[0] if len(_coconut_where_key_types_0) == 1 else list)  #70 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #73 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #74 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.unKey)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __parseJSON__(value: T.Any, entity: T.Any) -> Either[str, Key[T.Any]]:  #78 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #79 (line in Coconut source)
        key_types = _key_types(entity)  #80 (line in Coconut source)
        tp: T.Any = key_types[0] if len(key_types) == 1 else T.Tuple[tuple(key_types)]  #81 (line in Coconut source)
        return _coconut_tail_call_of(either)(Left, lambda key: Right(Key(entity, key)), parseJSON(tp, value))  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __toPathPiece__(self) -> str:  #84 (line in Coconut source)
        from prelude.Web.PathPieces import toPathPiece  #85 (line in Coconut source)
        return _coconut_tail_call_of(toPathPiece)(self.unKey)  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __fromPathPiece__(s: str, entity: T.Any) -> Maybe[Key[T.Any]]:  #89 (line in Coconut source)
        from prelude.Web.PathPieces import fromPathPiece  #90 (line in Coconut source)
        _coconut_case_match_to_0 = _key_types(entity)  #91 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #92 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut.unmatched  #92 (line in Coconut source)
            tp = _coconut.unmatched  #92 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #92 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_case_match_to_0[0]  #92 (line in Coconut source)
            _coconut_case_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_0:  #92 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #92 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #92 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [tp]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
            return _coconut_tail_call_of(fromPathPiece(tp, s).__fmap__)(_coconut_partial(T.cast(T.Any, Key), entity))  #92 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("PathPiece", entity)  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'unKey'))  #93 (line in Coconut source)

class _KeyShown():  #96 (line in Coconut source)
    """PersonKey 1, for show."""  #97 (line in Coconut source)

    def __init__(self, key: Key[T.Any]):  #99 (line in Coconut source)
        self.key = key  # NOQA (setting a new object's fields)  #100 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #102 (line in Coconut source)
        text = f"{self.key.entity.__name__}Key {showsPrec(11, self.key.unKey)('')}"  #103 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #107 (line in Coconut source)

def toSqlKey(entity: type[_coconut_typevar_R_1], n: int) -> Key[_coconut_typevar_R_1]:  #107 (line in Coconut source)
    """
    toSqlKey :: ToBackendKey SqlBackend record => Int64 -> Key record
    """  #110 (line in Coconut source)
    return Key(entity, n)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSqlKey)  #107 (line in Coconut source)


def fromSqlKey(key: Key[T.Any]) -> int:  #114 (line in Coconut source)
    """
    fromSqlKey :: ToBackendKey SqlBackend record => Key record -> Int64
    """  #117 (line in Coconut source)
    return key.unKey  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSqlKey)  #114 (line in Coconut source)


def _key_types(entity: T.Any) -> T.List[T.Any]:  #121 (line in Coconut source)
    return [field.fieldType for field in getEntityKeyFields(entityDef(entity))]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_types)  #121 (line in Coconut source)


def keyToValues(key: Key[T.Any]) -> T.List[PersistValue]:  #125 (line in Coconut source)
    """
    keyToValues :: PersistEntity record => Key record -> [PersistValue]
    """  #128 (line in Coconut source)
    return list(  #129 (line in Coconut source)
        map(  #130 (line in Coconut source)
            toPersistValue,  #131 (line in Coconut source)
            key.unKey if len(_key_types(key.entity)) > 1 else (key.unKey,)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyToValues)  #125 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def keyFromValues(entity: type[_coconut_typevar_R_2], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, Key[_coconut_typevar_R_2]]:  #137 (line in Coconut source)
    """
    keyFromValues :: PersistEntity record => [PersistValue] -> Either Text (Key record)
    """  #140 (line in Coconut source)
    _coconut_where_key_types_1 = _key_types(entity)  #149 (line in Coconut source)
    _coconut_where_made_0 = (  #150 (line in Coconut source)
        fromPersistValue(_coconut_where_key_types_1[0], values[0])  #151 (line in Coconut source)
        if len(_coconut_where_key_types_1) == 1 == len(values)  #152 (line in Coconut source)
        else fromPersistValue(  #153 (line in Coconut source)
            T.cast(T.Any, T.Tuple[tuple(_coconut_where_key_types_1)]), PersistList(tuple(values))))  #154 (line in Coconut source)


    if len(_coconut_where_key_types_1) != len(values):  #145 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #142 (line in Coconut source)
                f"a key of {entity.__name__} has {len(_coconut_where_key_types_1)} columns, not {len(values)}")  #143 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #145 (line in Coconut source)
            Left, lambda key: Right(Key(entity, key)), _coconut_where_made_0)  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyFromValues)  #137 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.typing.Tuple['Key[_coconut_typevar_R_3]', '_coconut_typevar_R_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_3]):  #159 (line in Coconut source)
        __match_args__ = ('entityKey', 'entityVal')  #159 (line in Coconut source)
        def __new__(cls, entityKey: 'Key[_coconut_typevar_R_3]', entityVal: '_coconut_typevar_R_3'):  #159 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def entityKey(self) -> 'Key[_coconut_typevar_R_3]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def entityVal(self) -> '_coconut_typevar_R_3':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    class _coconut_data_fields_Entity(_coconut.NamedTuple("Entity", [("entityKey", 'Key[_coconut_typevar_R_3]'), ("entityVal", '_coconut_typevar_R_3')]), _coconut.typing.Generic[_coconut_typevar_R_3]):  #159 (line in Coconut source)
        __slots__ = ()  #159 (line in Coconut source)
class Entity(_coconut_data_fields_Entity[_coconut_typevar_R_3], _coconut.typing.Generic[_coconut_typevar_R_3]):  #159 (line in Coconut source)
    """
    data Entity record = Entity { entityKey :: Key record, entityVal :: record }
    -- a row of a table: which one, and what's in it
    """  #163 (line in Coconut source)

    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('entityKey', 'entityVal')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        entityKey: Key[_coconut_typevar_R_3]  #159 (line in Coconut source)
        entityVal: _coconut_typevar_R_3  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityKey, entityVal,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

    @_coconut_tco  #165 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #165 (line in Coconut source)
        from prelude.Data.Aeson import Object  #166 (line in Coconut source)
        from prelude.Data.Aeson import toJSON  #166 (line in Coconut source)
        return _coconut_tail_call_of(Object)(  #167 (line in Coconut source)
            frozendict({"id": toJSON(self.entityKey)})  #168 (line in Coconut source)
            | T.cast(T.Any, toJSON(self.entityVal)).items)  #169 (line in Coconut source)


    @staticmethod  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def __parseJSON__(value: T.Any, record: T.Any) -> Either[str, Entity[T.Any]]:  #173 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #174 (line in Coconut source)
        from prelude.Data.Aeson import withObject  #174 (line in Coconut source)

        @_coconut_tco  #176 (line in Coconut source)
        def parse(items: T.Mapping[str, T.Any]) -> Either[str, Entity[T.Any]]:  #176 (line in Coconut source)
            if "id" not in items:  #177 (line in Coconut source)
                return _coconut_tail_call_of(Left)("key \"id\" not found")  #177 (line in Coconut source)
            return _coconut_tail_call_of((_and_then))(parseJSON(T.cast(T.Any, Key[record]), items["id"]),  #178 (line in Coconut source)
                    (lambda key: either(Left, _coconut_base_compose(_coconut_partial(Entity, key), (Right, 0, False)), parseJSON(record, value))))  #179 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either, "Entity": lambda: Entity})  #176 (line in Coconut source)


        return _coconut_tail_call_of(withObject)("Entity", parse, value)  #183 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityKey', 'entityVal'))  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def _and_then(  #186 (line in Coconut source)
    result: Either[T.Any, T.Any],  #187 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]  #188 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #189 (line in Coconut source)
    return _coconut_tail_call_of(either)(Left, func, result)  #189 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #186 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #195 (line in Coconut source)
if TYPE_CHECKING:  #195 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.typing.Tuple['type[_coconut_typevar_R_4]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #195 (line in Coconut source)
        __match_args__ = ('entity', 'name')  #195 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_4]', name: 'str') -> 'EntityField[_coconut_typevar_R_4, _coconut.typing.Any]':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
        @_coconut.property  #195 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_4]':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
        @_coconut.property  #195 (line in Coconut source)
        def name(self) -> 'str':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    class _coconut_data_fields_EntityField(_coconut.NamedTuple("EntityField", [("entity", 'type[_coconut_typevar_R_4]'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #195 (line in Coconut source)
        __slots__ = ()  #195 (line in Coconut source)
class EntityField(_coconut_data_fields_EntityField[_coconut_typevar_R_4, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_4, _coconut_typevar_A_0]):  #195 (line in Coconut source)
    """
    data EntityField record typ -- PersonAge is entityFields(Person).age
    -- a field of an entity, for filters and updates
    """  #199 (line in Coconut source)

    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('entity', 'name')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        entity: type[_coconut_typevar_R_4]  #195 (line in Coconut source)
        name: str  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, name,) = _coconut.data_field_getters(2)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #201 (line in Coconut source)
        def _coconut_lambda_0(rest: str) -> str:  #202 (line in Coconut source)
            return repr(self) + rest  #202 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #201 (line in Coconut source)
            lambda: {"str": lambda: str})  #202 (line in Coconut source)



        return (_coconut_lambda_0)  #201 (line in Coconut source)


    def __repr__(self) -> str:  #205 (line in Coconut source)
        return (self.entity.__name__ + self.name[:1].upper() + self.name[1:])  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'name'))  #205 (line in Coconut source)

_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #210 (line in Coconut source)
class EntityFields(_coconut.typing.Generic[_coconut_typevar_R_5]):  #210 (line in Coconut source)
    """
    -- the fields of an entity, as attributes: with P = entityFields(Person),
    --  P.age is Haskell's PersonAge, and P.Id is PersonId
    """  #214 (line in Coconut source)

    def __init__(self, entity: type[_coconut_typevar_R_5]):  #216 (line in Coconut source)
        self._entity = entity  # NOQA (setting a new object's fields)  #217 (line in Coconut source)


    def __getattr__(self, name: str) -> EntityField[_coconut_typevar_R_5, T.Any]:  #219 (line in Coconut source)
        return EntityField(  #219 (line in Coconut source)
            self._entity, _checked_field(self._entity, name))  #220 (line in Coconut source)


    def __repr__(self) -> str:  #223 (line in Coconut source)
        return f"entityFields({self._entity.__name__})"  #223 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

def _checked_field(entity: T.Any, name: str) -> str:  #226 (line in Coconut source)
    """A field's name, or an AttributeError if the entity has none with it."""  #227 (line in Coconut source)
    if name != "Id" and name not in entity._fields:  #228 (line in Coconut source)
        raise AttributeError(f"{entity.__name__} has no field {name!r}")  #229 (line in Coconut source)
    return name  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_field)  #226 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #233 (line in Coconut source)

def entityFields(entity: type[_coconut_typevar_R_6]) -> EntityFields[_coconut_typevar_R_6]:  #233 (line in Coconut source)
    """
    entityFields -- (not in Haskell, where each field has a constructor)
    -- entityFields(Person).age is Haskell's PersonAge
    """  #237 (line in Coconut source)
    return EntityFields(entity)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityFields)  #233 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #241 (line in Coconut source)

def persistIdField(entity: type[_coconut_typevar_R_7]) -> EntityField[_coconut_typevar_R_7, Key[_coconut_typevar_R_7]]:  #241 (line in Coconut source)
    """
    persistIdField :: EntityField record (Key record)
    """  #244 (line in Coconut source)
    return EntityField(entity, "Id")  #245 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistIdField)  #241 (line in Coconut source)


class _coconut_union_CascadeAction(_coconut.union_base):  #251 (line in Coconut source)
    """
    data CascadeAction = Cascade | Restrict | SetNull | SetDefault
    -- what happens to the rows that refer to one that's deleted, or whose key changes
    """  #255 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cascade], _coconut.typing.Type[Restrict], _coconut.typing.Type[SetNull], _coconut.typing.Type[SetDefault]], ...]]'  #251 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CascadeAction]]'  #251 (line in Coconut source)
    else:  #251 (line in Coconut source)
        _coconut_union_variants = ('Cascade', 'Restrict', 'SetNull', 'SetDefault')  #251 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CascadeAction = _coconut.class_named(_coconut_py_str('CascadeAction'))(_coconut_union_CascadeAction)  #251 (line in Coconut source)
class Cascade(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Cascade", ()), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ()  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)

class Restrict(_coconut_union_CascadeAction, _coconut.collections.namedtuple("Restrict", ()), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ()  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)

class SetNull(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetNull", ()), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ()  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)

class SetDefault(_coconut_union_CascadeAction, _coconut.collections.namedtuple("SetDefault", ()), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ()  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)



if TYPE_CHECKING:  #251 (line in Coconut source)
    CascadeAction: _coconut.typing.TypeAlias = Cascade | Restrict | SetNull | SetDefault  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    _coconut_union_CascadeAction.__union_variants__ = (Cascade, Restrict, SetNull, SetDefault)  #251 (line in Coconut source)
    _coconut_union_CascadeAction.__union__ = _coconut_union_CascadeAction  #251 (line in Coconut source)
    CascadeAction = _coconut_union_CascadeAction  #251 (line in Coconut source)

class FieldDef(_coconut.NamedTuple("FieldDef", [("fieldHaskell", 'str'), ("fieldDB", 'str'), ("fieldType", 'T.Any'), ("fieldSqlType", 'SqlType'), ("fieldNullable", 'bool'), ("fieldDefault", 'Maybe[str]'), ("fieldReference", 'Maybe[T.Any]'), ("fieldOnDelete", 'Maybe[CascadeAction]'), ("fieldOnUpdate", 'Maybe[CascadeAction]')])):  #262 (line in Coconut source)
    """
    data FieldDef
    -- a column: its name here and in the database, its type, its default (as
    --  SQL), and the entity that it's a key of
    """  #277 (line in Coconut source)


    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate')  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        fieldHaskell: str  #262 (line in Coconut source)
        fieldDB: str  #262 (line in Coconut source)
        fieldType: T.Any  #262 (line in Coconut source)
        fieldSqlType: SqlType  #262 (line in Coconut source)
        fieldNullable: bool  #262 (line in Coconut source)
        fieldDefault: Maybe[str]  #262 (line in Coconut source)
        fieldReference: Maybe[T.Any]  #262 (line in Coconut source)
        fieldOnDelete: Maybe[CascadeAction]  #262 (line in Coconut source)
        fieldOnUpdate: Maybe[CascadeAction]  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldHaskell, fieldDB, fieldType, fieldSqlType, fieldNullable, fieldDefault, fieldReference, fieldOnDelete, fieldOnUpdate,) = _coconut.data_field_getters(9)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldHaskell', 'fieldDB', 'fieldType', 'fieldSqlType', 'fieldNullable', 'fieldDefault', 'fieldReference', 'fieldOnDelete', 'fieldOnUpdate'))  #262 (line in Coconut source)

class UniqueDef(_coconut.NamedTuple("UniqueDef", [("uniqueHaskell", 'str'), ("uniqueDBName", 'str'), ("uniqueFields", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #280 (line in Coconut source)
    """
    data UniqueDef = UniqueDef
      { uniqueHaskell :: ConstraintNameHS, uniqueDBName :: ConstraintNameDB
      , uniqueFields :: NonEmpty (FieldNameHS, FieldNameDB), .. }
    """  #289 (line in Coconut source)


    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('uniqueHaskell', 'uniqueDBName', 'uniqueFields')  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        uniqueHaskell: str  #280 (line in Coconut source)
        uniqueDBName: str  #280 (line in Coconut source)
        uniqueFields: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uniqueHaskell, uniqueDBName, uniqueFields,) = _coconut.data_field_getters(3)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uniqueHaskell', 'uniqueDBName', 'uniqueFields'))  #280 (line in Coconut source)

class EntityDef(_coconut.NamedTuple("EntityDef", [("entityHaskell", 'T.Any'), ("entityDB", 'str'), ("entityId", 'Maybe[FieldDef]'), ("entityPrimary", 'T.Tuple[FieldDef, ...]'), ("entityFields", 'T.Tuple[FieldDef, ...]'), ("entityUniques", 'T.Tuple[UniqueDef, ...]'), ("entitySafeToRemove", 'T.Tuple[str, ...]')])):  #292 (line in Coconut source)
    """
    data EntityDef
    -- a table. Its key is either a column of its own, entityId, or the fields
    --  in entityPrimary
    """  #305 (line in Coconut source)


    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        entityHaskell: T.Any  #292 (line in Coconut source)
        entityDB: str  #292 (line in Coconut source)
        entityId: Maybe[FieldDef]  #292 (line in Coconut source)
        entityPrimary: T.Tuple[FieldDef, ...]  #292 (line in Coconut source)
        entityFields: T.Tuple[FieldDef, ...]  #292 (line in Coconut source)
        entityUniques: T.Tuple[UniqueDef, ...]  #292 (line in Coconut source)
        entitySafeToRemove: T.Tuple[str, ...]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entityHaskell, entityDB, entityId, entityPrimary, entityFields, entityUniques, entitySafeToRemove,) = _coconut.data_field_getters(7)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entityHaskell', 'entityDB', 'entityId', 'entityPrimary', 'entityFields', 'entityUniques', 'entitySafeToRemove'))  #292 (line in Coconut source)

_NONE: T.Mapping[str, T.Any] = frozendict()  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)


class _Settings(_coconut.NamedTuple("_Settings", [("table", '_coconut.typing.Optional[str]'), ("columns", 'T.Mapping[str, str]'), ("unique", 'T.Any'), ("primary", '_coconut.typing.Sequence[str]'), ("idType", 'T.Any'), ("idColumn", 'str'), ("defaults", 'T.Mapping[str, str]'), ("sqlTypes", 'T.Mapping[str, SqlType]'), ("onDelete", 'T.Mapping[str, CascadeAction]'), ("onUpdate", 'T.Mapping[str, CascadeAction]'), ("noReference", '_coconut.typing.Sequence[str]'), ("safeToRemove", '_coconut.typing.Sequence[str]')])):  #311 (line in Coconut source)
    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        table: _coconut.typing.Optional[str]  #311 (line in Coconut source)
        columns: T.Mapping[str, str]  #311 (line in Coconut source)
        unique: T.Any  #311 (line in Coconut source)
        primary: _coconut.typing.Sequence[str]  #311 (line in Coconut source)
        idType: T.Any  #311 (line in Coconut source)
        idColumn: str  #311 (line in Coconut source)
        defaults: T.Mapping[str, str]  #311 (line in Coconut source)
        sqlTypes: T.Mapping[str, SqlType]  #311 (line in Coconut source)
        onDelete: T.Mapping[str, CascadeAction]  #311 (line in Coconut source)
        onUpdate: T.Mapping[str, CascadeAction]  #311 (line in Coconut source)
        noReference: _coconut.typing.Sequence[str]  #311 (line in Coconut source)
        safeToRemove: _coconut.typing.Sequence[str]  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, columns, unique, primary, idType, idColumn, defaults, sqlTypes, onDelete, onUpdate, noReference, safeToRemove,) = _coconut.data_field_getters(12)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'columns', 'unique', 'primary', 'idType', 'idColumn', 'defaults', 'sqlTypes', 'onDelete', 'onUpdate', 'noReference', 'safeToRemove'))  #311 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #327 (line in Coconut source)

def entity(*,  #327 (line in Coconut source)
    table: _coconut.typing.Optional[str]=None,  #329 (line in Coconut source)
    columns: T.Mapping[str, str]=_NONE,  #330 (line in Coconut source)
    unique: T.Any=(),  #331 (line in Coconut source)
    primary: _coconut.typing.Sequence[str]=(),  #332 (line in Coconut source)
    idType: T.Any=int,  #333 (line in Coconut source)
    idColumn: str="id",  #334 (line in Coconut source)
    defaults: T.Mapping[str, str]=_NONE,  #335 (line in Coconut source)
    sqlTypes: T.Mapping[str, SqlType]=_NONE,  #336 (line in Coconut source)
    onDelete: T.Mapping[str, CascadeAction]=_NONE,  #337 (line in Coconut source)
    onUpdate: T.Mapping[str, CascadeAction]=_NONE,  #338 (line in Coconut source)
    noReference: _coconut.typing.Sequence[str]=(),  #339 (line in Coconut source)
    safeToRemove: _coconut.typing.Sequence[str]=()) -> (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]):  #340 (line in Coconut source)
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
    """  #359 (line in Coconut source)
    given = _Settings(  #360 (line in Coconut source)
        table,  #361 (line in Coconut source)
        columns,  #362 (line in Coconut source)
        unique,  #363 (line in Coconut source)
        primary,  #364 (line in Coconut source)
        idType,  #365 (line in Coconut source)
        idColumn,  #366 (line in Coconut source)
        defaults,  #367 (line in Coconut source)
        sqlTypes,  #368 (line in Coconut source)
        onDelete,  #369 (line in Coconut source)
        onUpdate,  #370 (line in Coconut source)
        noReference,  #371 (line in Coconut source)
        safeToRemove)  #372 (line in Coconut source)

    def set_on(tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #375 (line in Coconut source)
        cls: T.Any = tp  #376 (line in Coconut source)
        used = [*columns, *primary, *defaults, *sqlTypes, *onDelete, *onUpdate, *noReference] + (  #377 (line in Coconut source)
            (list)(  #381 (line in Coconut source)
            (flatten)(  #380 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((1)),  #379 (line in Coconut source)
            _unique_fields(unique)))))  #378 (line in Coconut source)
        unknown = sorted(  #383 (line in Coconut source)
            {name for name in used if name not in cls._fields and name != "Id"})  #384 (line in Coconut source)
        if unknown:  #386 (line in Coconut source)
            raise TypeError(f"{cls.__name__} has no field {unknown[0]!r}")  #387 (line in Coconut source)
        cls.__persistSettings__ = given  # NOQA (setting the class's attribute)  #388 (line in Coconut source)
        return tp  #389 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_on, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #375 (line in Coconut source)


    return set_on  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #327 (line in Coconut source)


def _unique_fields(unique: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Tuple[str, ...]])]:  #394 (line in Coconut source)
    return [(name, tuple(names)) for name, names in unique.items()] if (isinstance)(unique, T.Mapping) else ([(  #395 (line in Coconut source)
                "Unique" + "".join([_coconut_comp_name[:1].upper() + _coconut_comp_name[1:] for _coconut_comp_name in names]),  #398 (line in Coconut source)
                tuple(names))  #399 (line in Coconut source)
            for names in unique])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_fields)  #394 (line in Coconut source)


_DEFAULT_SETTINGS = _Settings(None, {}, (), (), int, "id", {}, {}, {}, {}, (), ())  #406 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def toDatabaseName(name: str) -> str:  #409 (line in Coconut source)
    """
    psToDBName lowerCaseSettings :: Text -> Text
    -- toDatabaseName("BlogPost") == "blog_post"
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of("".join(["_" + c.lower() if c.isupper() else c for c in name]).lstrip)("_")  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDatabaseName)  #409 (line in Coconut source)


@memoize(None)  #417 (line in Coconut source)
@_coconut_lazy_annotated  #418 (line in Coconut source)
def entityDef(entity: T.Any) -> EntityDef:  #418 (line in Coconut source)
    """
    entityDef :: PersistEntity record => proxy record -> EntityDef
    """  #421 (line in Coconut source)
    _coconut_where_given_0 = getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS)  #445 (line in Coconut source)
    _coconut_where_fields_0 = tuple(  #446 (line in Coconut source)
        (_field_def(_coconut_where_given_0, name, tp) for name, tp in field_types(entity).items()))  #447 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def _coconut_lambda_1(name: str):  #449 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := _coconut_where_given_0.columns.get(name)) is None:  #449 (line in Coconut source)
            return _coconut_tail_call_of(toDatabaseName)(name)  #449 (line in Coconut source)
        return __coconut_none_coalesce_0__  #449 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #449 (line in Coconut source)



    _coconut_where_column_0 = (_coconut_lambda_1)  #449 (line in Coconut source)


    return EntityDef(  #422 (line in Coconut source)
        entity,  #423 (line in Coconut source)
        (toDatabaseName(entity.__name__) if (__coconut_none_coalesce_1__ := _coconut_where_given_0.table) is None else __coconut_none_coalesce_1__),  #424 (line in Coconut source)
        nothing if _coconut_where_given_0.primary else Just(  #425 (line in Coconut source)
            _field_def(_coconut_where_given_0, "Id", _coconut_where_given_0.idType)._replace(fieldDB=_coconut_where_given_0.idColumn)),  #426 (line in Coconut source)
        tuple(  #428 (line in Coconut source)
            (field  #429 (line in Coconut source)
            for name in _coconut_where_given_0.primary  #430 (line in Coconut source)
            for field in  #431 (line in Coconut source)
            _coconut_where_fields_0 if field.fieldHaskell == name)),  #432 (line in Coconut source)
        _coconut_where_fields_0,  #434 (line in Coconut source)
        tuple(  #435 (line in Coconut source)
            (UniqueDef(  #436 (line in Coconut source)
                name,  #437 (line in Coconut source)
                toDatabaseName(name),  #438 (line in Coconut source)
                tuple(((field, _coconut_where_column_0(field)) for field in names)))  #439 (line in Coconut source)
            for name, names in _unique_fields(_coconut_where_given_0.unique))),  #441 (line in Coconut source)
        tuple(_coconut_where_given_0.safeToRemove))  #443 (line in Coconut source)


def _field_def(given: _Settings, name: str, tp: T.Any) -> FieldDef:  #452 (line in Coconut source)
    _coconut_where_inner_0 = _not_null(tp)  #467 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_where_inner_0)  #468 (line in Coconut source)


    return FieldDef(  #453 (line in Coconut source)
        name,  #454 (line in Coconut source)
        (toDatabaseName(name) if (__coconut_none_coalesce_2__ := given.columns.get(name)) is None else __coconut_none_coalesce_2__),  #455 (line in Coconut source)
        tp,  #456 (line in Coconut source)
        (sqlType(tp) if (__coconut_none_coalesce_3__ := given.sqlTypes.get(name)) is None else __coconut_none_coalesce_3__),  #457 (line in Coconut source)
        _coconut_where_inner_0 is not tp,  #458 (line in Coconut source)
        _maybe(given.defaults.get(name)),  #459 (line in Coconut source)
        Just(_coconut_where_args_0[0])  #460 (line in Coconut source)
        if _coconut_where_origin_0 is Key and name not in given.noReference and not _is_composite(  #461 (line in Coconut source)
            _coconut_where_args_0[0]  #462 (line in Coconut source)
        ) else nothing,  #463 (line in Coconut source)
        _maybe(given.onDelete.get(name)),  #464 (line in Coconut source)
        _maybe(given.onUpdate.get(name)))  #465 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_def)  #452 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[T.Any]) -> Maybe[T.Any]:  #471 (line in Coconut source)
    if x is None:  #471 (line in Coconut source)
        return nothing  #471 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #471 (line in Coconut source)


def _is_composite(entity: T.Any) -> bool:  #474 (line in Coconut source)
    return (len(getattr(entity, "__persistSettings__", _DEFAULT_SETTINGS).primary) > 1)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_composite)  #474 (line in Coconut source)


def _not_null(tp: T.Any) -> T.Any:  #479 (line in Coconut source)
    """What a type that can be null is otherwise, or the type itself."""  #480 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #488 (line in Coconut source)


    return (  #481 (line in Coconut source)
        _coconut_where_args_1[0] if (_coconut_where_origin_1 is Maybe or _coconut_where_origin_1 is Just) and  #482 (line in Coconut source)
        _coconut_where_args_1 else T.Union[  #483 (line in Coconut source)
            tuple((arg for arg in _coconut_where_args_1 if arg is not type(None)))] if  #484 (line in Coconut source)
        _coconut_where_origin_1 is T.Union and type(None) in  #485 (line in Coconut source)
        _coconut_where_args_1 else tp)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_null)  #479 (line in Coconut source)


def getEntityKeyFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #491 (line in Coconut source)
    """
    getEntityKeyFields :: EntityDef -> NonEmpty FieldDef
    -- the columns that are its key
    """  #495 (line in Coconut source)
    _coconut_case_match_to_1 = definition.entityId  #496 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #497 (line in Coconut source)
    if TYPE_CHECKING:  #497 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #497 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #497 (line in Coconut source)
        field = _coconut.unmatched  #497 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #497 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #497 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_0[0]  #497 (line in Coconut source)
            _coconut_case_match_check_1 = True  #497 (line in Coconut source)
    if _coconut_case_match_check_1:  #497 (line in Coconut source)
        field = _coconut_match_set_name_field  #497 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #497 (line in Coconut source)
        return (field,)  #497 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #498 (line in Coconut source)
        if TYPE_CHECKING:  #498 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #498 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #498 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #498 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #498 (line in Coconut source)
                _coconut_case_match_check_1 = True  #498 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #498 (line in Coconut source)
            return definition.entityPrimary  #498 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #496 (line in Coconut source)
                _coconut.match_already_handled()  #496 (line in Coconut source)
            else:  #496 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #496 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #496 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_1)  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEntityKeyFields)  #491 (line in Coconut source)


def keyAndEntityFields(definition: EntityDef) -> T.Tuple[FieldDef, ...]:  #501 (line in Coconut source)
    """
    keyAndEntityFields :: EntityDef -> NonEmpty FieldDef
    -- all of the columns of a table, without those of a key that's some of its fields twice
    """  #505 (line in Coconut source)
    _coconut_case_match_to_2 = definition.entityId  #506 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #507 (line in Coconut source)
    if TYPE_CHECKING:  #507 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #507 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #507 (line in Coconut source)
        field = _coconut.unmatched  #507 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #507 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #507 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_2[0]  #507 (line in Coconut source)
            _coconut_case_match_check_2 = True  #507 (line in Coconut source)
    if _coconut_case_match_check_2:  #507 (line in Coconut source)
        field = _coconut_match_set_name_field  #507 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #507 (line in Coconut source)
        return (field, *definition.entityFields)  #507 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #508 (line in Coconut source)
        if TYPE_CHECKING:  #508 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #508 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #508 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #508 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #508 (line in Coconut source)
                _coconut_case_match_check_2 = True  #508 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #508 (line in Coconut source)
            return definition.entityFields  #508 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #506 (line in Coconut source)
        if TYPE_CHECKING:  #506 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #506 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #506 (line in Coconut source)
                _coconut.match_already_handled()  #506 (line in Coconut source)
            else:  #506 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #506 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #506 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_2)  #506 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyAndEntityFields)  #501 (line in Coconut source)


def persistFieldDef(field: EntityField[T.Any, T.Any]) -> FieldDef:  #511 (line in Coconut source)
    """
    persistFieldDef :: PersistEntity record => EntityField record typ -> FieldDef
    """  #514 (line in Coconut source)
    _coconut_where_columns_0 = keyAndEntityFields(entityDef(field.entity))  #516 (line in Coconut source)


    return next((found for found in _coconut_where_columns_0 if found.fieldHaskell == field.name))  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFieldDef)  #511 (line in Coconut source)


def toPersistFields(record: T.Any) -> T.List[PersistValue]:  #519 (line in Coconut source)
    """
    toPersistFields :: PersistEntity record => record -> [PersistValue]
    """  #522 (line in Coconut source)
    return [toPersistValue(getattr(record, name)) for name in type(record)._fields]  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPersistFields)  #519 (line in Coconut source)


@memoize(None)  #526 (line in Coconut source)
@_coconut_lazy_annotated  #527 (line in Coconut source)
def _record_parsers(entity: T.Any) -> T.List[T.Any]:  #527 (line in Coconut source)
    return [persistParser(field.fieldType) for field in entityDef(entity).entityFields]  #528 (line in Coconut source)



_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def fromPersistValues(entity: type[_coconut_typevar_R_8], values: _coconut.typing.Sequence[PersistValue]) -> Either[str, _coconut_typevar_R_8]:  #532 (line in Coconut source)
    """
    fromPersistValues :: PersistEntity record => [PersistValue] -> Either Text record
    """  #535 (line in Coconut source)
    tp: T.Any = entity  #536 (line in Coconut source)
    parsers = _record_parsers(entity)  #537 (line in Coconut source)
    if len(parsers) != len(values):  #538 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{tp.__name__}: expected {len(parsers)} columns, not {len(values)}")  #539 (line in Coconut source)
    parsed = [parser(value) for parser, value in zip(parsers, values)]  #540 (line in Coconut source)
    _coconut_case_match_to_3 = [(name, x.x) for name, x in zip(tp._fields, parsed) if (isinstance)(x, Left)]  #541 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #542 (line in Coconut source)
    if TYPE_CHECKING:  #542 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #542 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #542 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #542 (line in Coconut source)
        name = _coconut.unmatched  #542 (line in Coconut source)
        err = _coconut.unmatched  #542 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #542 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_3[0]  #542 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #542 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #542 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[1]  #542 (line in Coconut source)
            _coconut_case_match_check_3 = True  #542 (line in Coconut source)
    if _coconut_case_match_check_3:  #542 (line in Coconut source)
        name = _coconut_match_set_name_name  #542 (line in Coconut source)
        err = _coconut_match_set_name_err  #542 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #542 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, err)] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #542 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #542 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"field {toDatabaseName(name)}: {err}")  #543 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #544 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tp(*[x.x for x in parsed]))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPersistValues)  #532 (line in Coconut source)


_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #548 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def fromEntityValues(  #548 (line in Coconut source)
    entity: type[_coconut_typevar_R_9],  #549 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #550 (line in Coconut source)
    ) -> Either[str, Entity[_coconut_typevar_R_9]]:  #551 (line in Coconut source)
    """
    parseEntityValues :: PersistEntity record => EntityDef -> [PersistValue] -> Either Text (Entity record)
    -- from the columns of keyAndEntityFields
    """  #555 (line in Coconut source)
    _coconut_where_definition_0 = entityDef(entity)  #559 (line in Coconut source)
    _coconut_where_in_record_0 = list(values) if _coconut_where_definition_0.entityPrimary else list(values[1:])  #560 (line in Coconut source)
    _coconut_where_record_0 = fromPersistValues(entity, _coconut_where_in_record_0)  #561 (line in Coconut source)
    _coconut_where_names_0 = [field.fieldHaskell for field in _coconut_where_definition_0.entityFields]  #562 (line in Coconut source)
    _coconut_where_key_values_0 = (  #563 (line in Coconut source)
            [_coconut_where_in_record_0[_coconut_where_names_0.index(field.fieldHaskell)]  #565 (line in Coconut source)
            for field in _coconut_where_definition_0.entityPrimary]  #566 (line in Coconut source)
        or list(values[:1]))  #568 (line in Coconut source)
    _coconut_where_parsed_key_0 = keyFromValues(entity, _coconut_where_key_values_0)  #570 (line in Coconut source)


    # Unique keys:


    return _coconut_tail_call_of(either)(  #556 (line in Coconut source)
        Left, lambda key: either(Left, lambda x: Right(Entity(key, x)), _coconut_where_record_0), _coconut_where_parsed_key_0)  #557 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntityValues)  #548 (line in Coconut source)


_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #576 (line in Coconut source)
if TYPE_CHECKING:  #576 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.typing.Tuple['type[_coconut_typevar_R_10]', 'str', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_10]):  #576 (line in Coconut source)
        __match_args__ = ('entity', 'constraint', 'values')  #576 (line in Coconut source)
        def __new__(cls, entity: 'type[_coconut_typevar_R_10]', constraint: 'str', values: 'T.Tuple[T.Any, ...]'):  #576 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #576 (line in Coconut source)
        @_coconut.property  #576 (line in Coconut source)
        def entity(self) -> 'type[_coconut_typevar_R_10]':  #576 (line in Coconut source)
            raise _coconut.NotImplementedError()  #576 (line in Coconut source)
        @_coconut.property  #576 (line in Coconut source)
        def constraint(self) -> 'str':  #576 (line in Coconut source)
            raise _coconut.NotImplementedError()  #576 (line in Coconut source)
        @_coconut.property  #576 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #576 (line in Coconut source)
            raise _coconut.NotImplementedError()  #576 (line in Coconut source)
else:  #576 (line in Coconut source)
    class _coconut_data_fields_Unique(_coconut.NamedTuple("Unique", [("entity", 'type[_coconut_typevar_R_10]'), ("constraint", 'str'), ("values", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_R_10]):  #576 (line in Coconut source)
        __slots__ = ()  #576 (line in Coconut source)
class Unique(_coconut_data_fields_Unique[_coconut_typevar_R_10], _coconut.typing.Generic[_coconut_typevar_R_10]):  #576 (line in Coconut source)
    """
    data Unique record -- UniqueName "ann" is unique(Person, name="ann")
    -- the values of fields that only one row of a table can have
    """  #580 (line in Coconut source)

    __slots__ = ()  #576 (line in Coconut source)
    _coconut_is_data = True  #576 (line in Coconut source)
    __match_args__ = ('entity', 'constraint', 'values')  #576 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #576 (line in Coconut source)
    def __eq__(self, other):  #576 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #576 (line in Coconut source)
    def __hash__(self):  #576 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #576 (line in Coconut source)
    if not TYPE_CHECKING:  #576 (line in Coconut source)
        entity: type[_coconut_typevar_R_10]  #576 (line in Coconut source)
        constraint: str  #576 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #576 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #576 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #576 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #576 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #576 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #576 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entity, constraint, values,) = _coconut.data_field_getters(3)  #576 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #576 (line in Coconut source)

    def __repr__(self) -> str:  #582 (line in Coconut source)
        _coconut_where_fields_1 = ", ".join(  #583 (line in Coconut source)
            [f"{name}={x!r}"  #584 (line in Coconut source)
            for (name, _), x in zip(_unique_def(self).uniqueFields, self.values)])  #585 (line in Coconut source)

        return f"unique({self.entity.__name__}, {_coconut_where_fields_1})"  #582 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #588 (line in Coconut source)
        text = " ".join([self.constraint, *(showsPrec(11, x)("") for x in self.values)])  #589 (line in Coconut source)
        return lambda rest: (f"({text})" if d > 10 else text) + rest  #590 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entity', 'constraint', 'values'))  #590 (line in Coconut source)

_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #593 (line in Coconut source)

def unique(entity: type[_coconut_typevar_R_11], **values: T.Any) -> Unique[_coconut_typevar_R_11]:  #593 (line in Coconut source)
    """
    unique -- (not in Haskell, where each unique key has a constructor)
    -- the unique key with these fields: unique(Person, name="ann")
    """  #597 (line in Coconut source)
    _coconut_case_match_to_4 = [  #598 (line in Coconut source)
        found  #599 (line in Coconut source)
        for found in entityDef(entity).entityUniques  #600 (line in Coconut source)
        if {name for name, _ in found.uniqueFields} == set(values)]  #601 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #603 (line in Coconut source)
    if TYPE_CHECKING:  #603 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #603 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #603 (line in Coconut source)
        found = _coconut.unmatched  #603 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #603 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_case_match_to_4[0]  #603 (line in Coconut source)
        _coconut_case_match_check_4 = True  #603 (line in Coconut source)
    if _coconut_case_match_check_4:  #603 (line in Coconut source)
        found = _coconut_match_set_name_found  #603 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #603 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [found] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #603 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #603 (line in Coconut source)
        return Unique(  #604 (line in Coconut source)
            entity,  #605 (line in Coconut source)
            found.uniqueHaskell,  #606 (line in Coconut source)
            tuple((values[name] for name, _ in found.uniqueFields)))  #607 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #609 (line in Coconut source)
        raise TypeError(  #610 (line in Coconut source)
            f"{entity.__name__} has no unique key of {', '.join(values) or 'nothing'}")  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique)  #593 (line in Coconut source)


def _unique_def(key: Unique[T.Any]) -> UniqueDef:  #615 (line in Coconut source)
    return next(  #616 (line in Coconut source)
        (found  #617 (line in Coconut source)
        for found in entityDef(key.entity).entityUniques  #618 (line in Coconut source)
        if found.uniqueHaskell == key.constraint))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_def)  #615 (line in Coconut source)


_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #623 (line in Coconut source)

def persistUniqueKeys(record: _coconut_typevar_R_12) -> T.List[Unique[_coconut_typevar_R_12]]:  #623 (line in Coconut source)
    """
    persistUniqueKeys :: PersistEntity record => record -> [Unique record]
    """  #626 (line in Coconut source)
    return [  #627 (line in Coconut source)
        Unique(  #628 (line in Coconut source)
            type(record),  #629 (line in Coconut source)
            found.uniqueHaskell,  #630 (line in Coconut source)
            tuple((getattr(record, name) for name, _ in found.uniqueFields)))  #631 (line in Coconut source)
        for found in entityDef(type(record)).entityUniques]  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueKeys)  #623 (line in Coconut source)


def persistUniqueToFieldNames(key: Unique[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #637 (line in Coconut source)
    """
    persistUniqueToFieldNames :: Unique record -> NonEmpty (FieldNameHS, FieldNameDB)
    """  #640 (line in Coconut source)
    return list(_unique_def(key).uniqueFields)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToFieldNames)  #637 (line in Coconut source)


def persistUniqueToValues(key: Unique[T.Any]) -> T.List[PersistValue]:  #644 (line in Coconut source)
    """
    persistUniqueToValues :: Unique record -> [PersistValue]
    """  #647 (line in Coconut source)
    return list(map(toPersistValue, key.values))  #648 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistUniqueToValues)  #644 (line in Coconut source)


class _coconut_union_PersistFilter(_coconut.union_base):  #654 (line in Coconut source)
    """
    data PersistFilter = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter Text
    """  #657 (line in Coconut source)
    __slots__ = ()  #654 (line in Coconut source)
    if TYPE_CHECKING:  #654 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eq], _coconut.typing.Type[Ne], _coconut.typing.Type[Gt], _coconut.typing.Type[Lt], _coconut.typing.Type[Ge], _coconut.typing.Type[Le], _coconut.typing.Type[In], _coconut.typing.Type[NotIn], _coconut.typing.Type[BackendSpecificFilter]], ...]]'  #654 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistFilter]]'  #654 (line in Coconut source)
    else:  #654 (line in Coconut source)
        _coconut_union_variants = ('Eq', 'Ne', 'Gt', 'Lt', 'Ge', 'Le', 'In', 'NotIn', 'BackendSpecificFilter')  #654 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PersistFilter = _coconut.class_named(_coconut_py_str('PersistFilter'))(_coconut_union_PersistFilter)  #654 (line in Coconut source)
class Eq(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Eq", ()), _coconut.union_variant):  #658 (line in Coconut source)
    __slots__ = ()  #658 (line in Coconut source)
    _coconut_is_data = True  #658 (line in Coconut source)
    __match_args__ = ()  #658 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #658 (line in Coconut source)
    def __eq__(self, other):  #658 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #658 (line in Coconut source)
    def __hash__(self):  #658 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #658 (line in Coconut source)
    if not TYPE_CHECKING:  #658 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #658 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #658 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #658 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #658 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #658 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #658 (line in Coconut source)

class Ne(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ne", ()), _coconut.union_variant):  #659 (line in Coconut source)
    __slots__ = ()  #659 (line in Coconut source)
    _coconut_is_data = True  #659 (line in Coconut source)
    __match_args__ = ()  #659 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #659 (line in Coconut source)
    def __eq__(self, other):  #659 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #659 (line in Coconut source)
    def __hash__(self):  #659 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #659 (line in Coconut source)
    if not TYPE_CHECKING:  #659 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #659 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #659 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #659 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #659 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #659 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #659 (line in Coconut source)

class Gt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Gt", ()), _coconut.union_variant):  #660 (line in Coconut source)
    __slots__ = ()  #660 (line in Coconut source)
    _coconut_is_data = True  #660 (line in Coconut source)
    __match_args__ = ()  #660 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #660 (line in Coconut source)
    def __eq__(self, other):  #660 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #660 (line in Coconut source)
    def __hash__(self):  #660 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #660 (line in Coconut source)
    if not TYPE_CHECKING:  #660 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #660 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #660 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #660 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #660 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #660 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #660 (line in Coconut source)

class Lt(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Lt", ()), _coconut.union_variant):  #661 (line in Coconut source)
    __slots__ = ()  #661 (line in Coconut source)
    _coconut_is_data = True  #661 (line in Coconut source)
    __match_args__ = ()  #661 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #661 (line in Coconut source)
    def __eq__(self, other):  #661 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #661 (line in Coconut source)
    def __hash__(self):  #661 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #661 (line in Coconut source)
    if not TYPE_CHECKING:  #661 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #661 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #661 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #661 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #661 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #661 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #661 (line in Coconut source)

class Ge(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Ge", ()), _coconut.union_variant):  #662 (line in Coconut source)
    __slots__ = ()  #662 (line in Coconut source)
    _coconut_is_data = True  #662 (line in Coconut source)
    __match_args__ = ()  #662 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #662 (line in Coconut source)
    def __eq__(self, other):  #662 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #662 (line in Coconut source)
    def __hash__(self):  #662 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #662 (line in Coconut source)
    if not TYPE_CHECKING:  #662 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #662 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #662 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #662 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #662 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #662 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #662 (line in Coconut source)

class Le(_coconut_union_PersistFilter, _coconut.collections.namedtuple("Le", ()), _coconut.union_variant):  #663 (line in Coconut source)
    __slots__ = ()  #663 (line in Coconut source)
    _coconut_is_data = True  #663 (line in Coconut source)
    __match_args__ = ()  #663 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #663 (line in Coconut source)
    def __eq__(self, other):  #663 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #663 (line in Coconut source)
    def __hash__(self):  #663 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #663 (line in Coconut source)
    if not TYPE_CHECKING:  #663 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #663 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #663 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #663 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #663 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #663 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #663 (line in Coconut source)

class In(_coconut_union_PersistFilter, _coconut.collections.namedtuple("In", ()), _coconut.union_variant):  #664 (line in Coconut source)
    __slots__ = ()  #664 (line in Coconut source)
    _coconut_is_data = True  #664 (line in Coconut source)
    __match_args__ = ()  #664 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #664 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #664 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #664 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #664 (line in Coconut source)
    def __eq__(self, other):  #664 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #664 (line in Coconut source)
    def __hash__(self):  #664 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #664 (line in Coconut source)
    if not TYPE_CHECKING:  #664 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #664 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #664 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #664 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #664 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #664 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #664 (line in Coconut source)

class NotIn(_coconut_union_PersistFilter, _coconut.collections.namedtuple("NotIn", ()), _coconut.union_variant):  #665 (line in Coconut source)
    __slots__ = ()  #665 (line in Coconut source)
    _coconut_is_data = True  #665 (line in Coconut source)
    __match_args__ = ()  #665 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #665 (line in Coconut source)
    def __eq__(self, other):  #665 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #665 (line in Coconut source)
    def __hash__(self):  #665 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #665 (line in Coconut source)
    if not TYPE_CHECKING:  #665 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #665 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #665 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #665 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #665 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #665 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #665 (line in Coconut source)

class BackendSpecificFilter(_coconut_union_PersistFilter, _coconut.NamedTuple("BackendSpecificFilter", [("operator_", 'str')]), _coconut.union_variant):  #666 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('operator_',)  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        operator_: str  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operator_,) = _coconut.data_field_getters(1)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operator_',))  #666 (line in Coconut source)


if TYPE_CHECKING:  #654 (line in Coconut source)
    PersistFilter: _coconut.typing.TypeAlias = Eq | Ne | Gt | Lt | Ge | Le | In | NotIn | BackendSpecificFilter  #654 (line in Coconut source)
else:  #654 (line in Coconut source)
    _coconut_union_PersistFilter.__union_variants__ = (Eq, Ne, Gt, Lt, Ge, Le, In, NotIn, BackendSpecificFilter)  #654 (line in Coconut source)
    _coconut_union_PersistFilter.__union__ = _coconut_union_PersistFilter  #654 (line in Coconut source)
    PersistFilter = _coconut_union_PersistFilter  #654 (line in Coconut source)

_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #669 (line in Coconut source)
class _coconut_union_Filter(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_13]):  #669 (line in Coconut source)
    """
    data Filter record
      = Filter { filterField :: EntityField record typ, filterValue :: FilterValue typ, filterFilter :: PersistFilter }
      | FilterAnd [Filter record]
      | FilterOr [Filter record]
    -- which rows a query is about. In and NotIn have a list of values
    """  #676 (line in Coconut source)

    __slots__ = ()  #669 (line in Coconut source)
    if TYPE_CHECKING:  #669 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]], ...]]'  #669 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Filter[_coconut.typing.Any]]]'  #669 (line in Coconut source)
    else:  #669 (line in Coconut source)
        _coconut_union_variants = ('FieldFilter', 'FilterAnd', 'FilterOr')  #669 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Filter = _coconut.class_named(_coconut_py_str('Filter'))(_coconut_union_Filter)  #669 (line in Coconut source)
if TYPE_CHECKING:  #678 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_13, T.Any]', 'T.Any', 'PersistFilter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #678 (line in Coconut source)
        __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #678 (line in Coconut source)
        def __new__(cls,  #678 (line in Coconut source)
            filterField: 'EntityField[_coconut_typevar_R_13, T.Any]',  #679 (line in Coconut source)
            filterValue: 'T.Any',  #680 (line in Coconut source)
            filterFilter: 'PersistFilter'):  #681 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #678 (line in Coconut source)
        @_coconut.property  #678 (line in Coconut source)
        def filterField(self) -> 'EntityField[_coconut_typevar_R_13, T.Any]':  #678 (line in Coconut source)
            raise _coconut.NotImplementedError()  #678 (line in Coconut source)
        @_coconut.property  #678 (line in Coconut source)
        def filterValue(self) -> 'T.Any':  #678 (line in Coconut source)
            raise _coconut.NotImplementedError()  #678 (line in Coconut source)
        @_coconut.property  #678 (line in Coconut source)
        def filterFilter(self) -> 'PersistFilter':  #678 (line in Coconut source)
            raise _coconut.NotImplementedError()  #678 (line in Coconut source)
else:  #678 (line in Coconut source)
    class _coconut_data_fields_FieldFilter(_coconut.NamedTuple("FieldFilter", [("filterField", 'EntityField[_coconut_typevar_R_13, T.Any]'), ("filterValue", 'T.Any'), ("filterFilter", 'PersistFilter')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #678 (line in Coconut source)
        __slots__ = ()  #678 (line in Coconut source)
class FieldFilter(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FieldFilter[_coconut_typevar_R_13], _coconut.union_variant):  #678 (line in Coconut source)
    __slots__ = ()  #678 (line in Coconut source)
    _coconut_is_data = True  #678 (line in Coconut source)
    __match_args__ = ('filterField', 'filterValue', 'filterFilter')  #678 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #678 (line in Coconut source)
    def __eq__(self, other):  #678 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #678 (line in Coconut source)
    def __hash__(self):  #678 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #678 (line in Coconut source)
    if not TYPE_CHECKING:  #678 (line in Coconut source)
        filterField: EntityField[_coconut_typevar_R_13, T.Any]  #678 (line in Coconut source)
        filterValue: T.Any  #678 (line in Coconut source)
        filterFilter: PersistFilter  #678 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #678 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #678 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #678 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #678 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #678 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #678 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filterField, filterValue, filterFilter,) = _coconut.data_field_getters(3)  #678 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #678 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filterField', 'filterValue', 'filterFilter'))  #678 (line in Coconut source)

if TYPE_CHECKING:  #684 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #684 (line in Coconut source)
        __match_args__ = ('filters',)  #684 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterAnd[_coconut.typing.Any]':  #684 (line in Coconut source)
            raise _coconut.NotImplementedError()  #684 (line in Coconut source)
        @_coconut.property  #684 (line in Coconut source)
        def filters(self) -> 'T.Any':  #684 (line in Coconut source)
            raise _coconut.NotImplementedError()  #684 (line in Coconut source)
else:  #684 (line in Coconut source)
    class _coconut_data_fields_FilterAnd(_coconut.NamedTuple("FilterAnd", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #684 (line in Coconut source)
        __slots__ = ()  #684 (line in Coconut source)
class FilterAnd(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterAnd[_coconut_typevar_R_13], _coconut.union_variant):  #684 (line in Coconut source)
    __slots__ = ()  #684 (line in Coconut source)
    _coconut_is_data = True  #684 (line in Coconut source)
    __match_args__ = ('filters',)  #684 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #684 (line in Coconut source)
    def __eq__(self, other):  #684 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #684 (line in Coconut source)
    def __hash__(self):  #684 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #684 (line in Coconut source)
    if not TYPE_CHECKING:  #684 (line in Coconut source)
        filters: T.Any  #684 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #684 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #684 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #684 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #684 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #684 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #684 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #684 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #684 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #684 (line in Coconut source)
if TYPE_CHECKING:  #685 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_13]):  #685 (line in Coconut source)
        __match_args__ = ('filters',)  #685 (line in Coconut source)
        def __new__(cls, filters: 'T.Any') -> 'FilterOr[_coconut.typing.Any]':  #685 (line in Coconut source)
            raise _coconut.NotImplementedError()  #685 (line in Coconut source)
        @_coconut.property  #685 (line in Coconut source)
        def filters(self) -> 'T.Any':  #685 (line in Coconut source)
            raise _coconut.NotImplementedError()  #685 (line in Coconut source)
else:  #685 (line in Coconut source)
    class _coconut_data_fields_FilterOr(_coconut.NamedTuple("FilterOr", [("filters", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_13]):  #685 (line in Coconut source)
        __slots__ = ()  #685 (line in Coconut source)
class FilterOr(_coconut_union_Filter[_coconut_typevar_R_13], _coconut_data_fields_FilterOr[_coconut_typevar_R_13], _coconut.union_variant):  #685 (line in Coconut source)
    __slots__ = ()  #685 (line in Coconut source)
    _coconut_is_data = True  #685 (line in Coconut source)
    __match_args__ = ('filters',)  #685 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #685 (line in Coconut source)
    def __eq__(self, other):  #685 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #685 (line in Coconut source)
    def __hash__(self):  #685 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #685 (line in Coconut source)
    if not TYPE_CHECKING:  #685 (line in Coconut source)
        filters: T.Any  #685 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #685 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #685 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #685 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #685 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #685 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #685 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filters,) = _coconut.data_field_getters(1)  #685 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #685 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filters',))  #685 (line in Coconut source)


if TYPE_CHECKING:  #669 (line in Coconut source)
    Filter: _coconut.typing.TypeAlias = _coconut.typing.Union[FieldFilter[_coconut_typevar_R_13], FilterAnd[_coconut_typevar_R_13], FilterOr[_coconut_typevar_R_13]]  #669 (line in Coconut source)
else:  #669 (line in Coconut source)
    _coconut_union_Filter.__union_variants__ = (FieldFilter, FilterAnd, FilterOr)  #669 (line in Coconut source)
    _coconut_union_Filter.__union__ = _coconut_union_Filter  #669 (line in Coconut source)
    Filter = _coconut_union_Filter  #669 (line in Coconut source)

class _coconut_union_PersistUpdate(_coconut.union_base):  #688 (line in Coconut source)
    """
    data PersistUpdate = Assign | Add | Subtract | Multiply | Divide | BackendSpecificUpdate Text
    """  #691 (line in Coconut source)
    __slots__ = ()  #688 (line in Coconut source)
    if TYPE_CHECKING:  #688 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Add], _coconut.typing.Type[Subtract], _coconut.typing.Type[Multiply], _coconut.typing.Type[Divide]], ...]]'  #688 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PersistUpdate]]'  #688 (line in Coconut source)
    else:  #688 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Add', 'Subtract', 'Multiply', 'Divide')  #688 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PersistUpdate = _coconut.class_named(_coconut_py_str('PersistUpdate'))(_coconut_union_PersistUpdate)  #688 (line in Coconut source)
class Assign(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Assign", ()), _coconut.union_variant):  #692 (line in Coconut source)
    __slots__ = ()  #692 (line in Coconut source)
    _coconut_is_data = True  #692 (line in Coconut source)
    __match_args__ = ()  #692 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #692 (line in Coconut source)
    def __eq__(self, other):  #692 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #692 (line in Coconut source)
    def __hash__(self):  #692 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #692 (line in Coconut source)
    if not TYPE_CHECKING:  #692 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #692 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #692 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #692 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #692 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #692 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #692 (line in Coconut source)

class Add(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Add", ()), _coconut.union_variant):  #693 (line in Coconut source)
    __slots__ = ()  #693 (line in Coconut source)
    _coconut_is_data = True  #693 (line in Coconut source)
    __match_args__ = ()  #693 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #693 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #693 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #693 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #693 (line in Coconut source)
    def __eq__(self, other):  #693 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #693 (line in Coconut source)
    def __hash__(self):  #693 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #693 (line in Coconut source)
    if not TYPE_CHECKING:  #693 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #693 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #693 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #693 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #693 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #693 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #693 (line in Coconut source)

class Subtract(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Subtract", ()), _coconut.union_variant):  #694 (line in Coconut source)
    __slots__ = ()  #694 (line in Coconut source)
    _coconut_is_data = True  #694 (line in Coconut source)
    __match_args__ = ()  #694 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #694 (line in Coconut source)
    def __eq__(self, other):  #694 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #694 (line in Coconut source)
    def __hash__(self):  #694 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #694 (line in Coconut source)
    if not TYPE_CHECKING:  #694 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #694 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #694 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #694 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #694 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #694 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #694 (line in Coconut source)

class Multiply(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Multiply", ()), _coconut.union_variant):  #695 (line in Coconut source)
    __slots__ = ()  #695 (line in Coconut source)
    _coconut_is_data = True  #695 (line in Coconut source)
    __match_args__ = ()  #695 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #695 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #695 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #695 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #695 (line in Coconut source)
    def __eq__(self, other):  #695 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #695 (line in Coconut source)
    def __hash__(self):  #695 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #695 (line in Coconut source)
    if not TYPE_CHECKING:  #695 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #695 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #695 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #695 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #695 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #695 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #695 (line in Coconut source)

class Divide(_coconut_union_PersistUpdate, _coconut.collections.namedtuple("Divide", ()), _coconut.union_variant):  #696 (line in Coconut source)
    __slots__ = ()  #696 (line in Coconut source)
    _coconut_is_data = True  #696 (line in Coconut source)
    __match_args__ = ()  #696 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #696 (line in Coconut source)
    def __eq__(self, other):  #696 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #696 (line in Coconut source)
    def __hash__(self):  #696 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #696 (line in Coconut source)
    if not TYPE_CHECKING:  #696 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #696 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #696 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #696 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #696 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #696 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #696 (line in Coconut source)



if TYPE_CHECKING:  #688 (line in Coconut source)
    PersistUpdate: _coconut.typing.TypeAlias = Assign | Add | Subtract | Multiply | Divide  #688 (line in Coconut source)
else:  #688 (line in Coconut source)
    _coconut_union_PersistUpdate.__union_variants__ = (Assign, Add, Subtract, Multiply, Divide)  #688 (line in Coconut source)
    _coconut_union_PersistUpdate.__union__ = _coconut_union_PersistUpdate  #688 (line in Coconut source)
    PersistUpdate = _coconut_union_PersistUpdate  #688 (line in Coconut source)

_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #699 (line in Coconut source)
if TYPE_CHECKING:  #699 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_14, T.Any]', 'T.Any', 'PersistUpdate'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_14]):  #699 (line in Coconut source)
        __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #699 (line in Coconut source)
        def __new__(cls,  #699 (line in Coconut source)
            updateField: 'EntityField[_coconut_typevar_R_14, T.Any]',  #700 (line in Coconut source)
            updateValue: 'T.Any',  #701 (line in Coconut source)
            updateUpdate: 'PersistUpdate'):  #702 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #699 (line in Coconut source)
        @_coconut.property  #699 (line in Coconut source)
        def updateField(self) -> 'EntityField[_coconut_typevar_R_14, T.Any]':  #699 (line in Coconut source)
            raise _coconut.NotImplementedError()  #699 (line in Coconut source)
        @_coconut.property  #699 (line in Coconut source)
        def updateValue(self) -> 'T.Any':  #699 (line in Coconut source)
            raise _coconut.NotImplementedError()  #699 (line in Coconut source)
        @_coconut.property  #699 (line in Coconut source)
        def updateUpdate(self) -> 'PersistUpdate':  #699 (line in Coconut source)
            raise _coconut.NotImplementedError()  #699 (line in Coconut source)
else:  #699 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.NamedTuple("Update", [("updateField", 'EntityField[_coconut_typevar_R_14, T.Any]'), ("updateValue", 'T.Any'), ("updateUpdate", 'PersistUpdate')]), _coconut.typing.Generic[_coconut_typevar_R_14]):  #699 (line in Coconut source)
        __slots__ = ()  #699 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_R_14], _coconut.typing.Generic[_coconut_typevar_R_14]):  #699 (line in Coconut source)
    """
    data Update record = Update
      { updateField :: EntityField record typ, updateValue :: typ, updateUpdate :: PersistUpdate }
    -- a change to a field of some rows
    """  #708 (line in Coconut source)


    __slots__ = ()  #699 (line in Coconut source)
    _coconut_is_data = True  #699 (line in Coconut source)
    __match_args__ = ('updateField', 'updateValue', 'updateUpdate')  #699 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #699 (line in Coconut source)
    def __eq__(self, other):  #699 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #699 (line in Coconut source)
    def __hash__(self):  #699 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #699 (line in Coconut source)
    if not TYPE_CHECKING:  #699 (line in Coconut source)
        updateField: EntityField[_coconut_typevar_R_14, T.Any]  #699 (line in Coconut source)
        updateValue: T.Any  #699 (line in Coconut source)
        updateUpdate: PersistUpdate  #699 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #699 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #699 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #699 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #699 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #699 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #699 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateField, updateValue, updateUpdate,) = _coconut.data_field_getters(3)  #699 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #699 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateField', 'updateValue', 'updateUpdate'))  #699 (line in Coconut source)

_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #711 (line in Coconut source)
class _coconut_union_SelectOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_15]):  #711 (line in Coconut source)
    """
    data SelectOpt record
      = Asc (EntityField record typ) | Desc (EntityField record typ) | OffsetBy Int | LimitTo Int
    -- the order of a query's results, and which of them there are
    """  #716 (line in Coconut source)
    __slots__ = ()  #711 (line in Coconut source)
    if TYPE_CHECKING:  #711 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]], ...]]'  #711 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectOpt[_coconut.typing.Any]]]'  #711 (line in Coconut source)
    else:  #711 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc', 'OffsetBy', 'LimitTo')  #711 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SelectOpt = _coconut.class_named(_coconut_py_str('SelectOpt'))(_coconut_union_SelectOpt)  #711 (line in Coconut source)
if TYPE_CHECKING:  #717 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #717 (line in Coconut source)
        __match_args__ = ('field',)  #717 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #717 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #717 (line in Coconut source)
        @_coconut.property  #717 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #717 (line in Coconut source)
            raise _coconut.NotImplementedError()  #717 (line in Coconut source)
else:  #717 (line in Coconut source)
    class _coconut_data_fields_Asc(_coconut.NamedTuple("Asc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #717 (line in Coconut source)
        __slots__ = ()  #717 (line in Coconut source)
class Asc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Asc[_coconut_typevar_R_15], _coconut.union_variant):  #717 (line in Coconut source)
    __slots__ = ()  #717 (line in Coconut source)
    _coconut_is_data = True  #717 (line in Coconut source)
    __match_args__ = ('field',)  #717 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #717 (line in Coconut source)
    def __eq__(self, other):  #717 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #717 (line in Coconut source)
    def __hash__(self):  #717 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #717 (line in Coconut source)
    if not TYPE_CHECKING:  #717 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #717 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #717 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #717 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #717 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #717 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #717 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #717 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #717 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #717 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #717 (line in Coconut source)
if TYPE_CHECKING:  #718 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_15, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #718 (line in Coconut source)
        __match_args__ = ('field',)  #718 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_15, T.Any]'):  #718 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #718 (line in Coconut source)
        @_coconut.property  #718 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_15, T.Any]':  #718 (line in Coconut source)
            raise _coconut.NotImplementedError()  #718 (line in Coconut source)
else:  #718 (line in Coconut source)
    class _coconut_data_fields_Desc(_coconut.NamedTuple("Desc", [("field", 'EntityField[_coconut_typevar_R_15, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #718 (line in Coconut source)
        __slots__ = ()  #718 (line in Coconut source)
class Desc(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_Desc[_coconut_typevar_R_15], _coconut.union_variant):  #718 (line in Coconut source)
    __slots__ = ()  #718 (line in Coconut source)
    _coconut_is_data = True  #718 (line in Coconut source)
    __match_args__ = ('field',)  #718 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #718 (line in Coconut source)
    def __eq__(self, other):  #718 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #718 (line in Coconut source)
    def __hash__(self):  #718 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #718 (line in Coconut source)
    if not TYPE_CHECKING:  #718 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_15, T.Any]  #718 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #718 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #718 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #718 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #718 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #718 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #718 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #718 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #718 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #718 (line in Coconut source)
if TYPE_CHECKING:  #719 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #719 (line in Coconut source)
        __match_args__ = ('n',)  #719 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'OffsetBy[_coconut.typing.Any]':  #719 (line in Coconut source)
            raise _coconut.NotImplementedError()  #719 (line in Coconut source)
        @_coconut.property  #719 (line in Coconut source)
        def n(self) -> 'int':  #719 (line in Coconut source)
            raise _coconut.NotImplementedError()  #719 (line in Coconut source)
else:  #719 (line in Coconut source)
    class _coconut_data_fields_OffsetBy(_coconut.NamedTuple("OffsetBy", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #719 (line in Coconut source)
        __slots__ = ()  #719 (line in Coconut source)
class OffsetBy(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_OffsetBy[_coconut_typevar_R_15], _coconut.union_variant):  #719 (line in Coconut source)
    __slots__ = ()  #719 (line in Coconut source)
    _coconut_is_data = True  #719 (line in Coconut source)
    __match_args__ = ('n',)  #719 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #719 (line in Coconut source)
    def __eq__(self, other):  #719 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #719 (line in Coconut source)
    def __hash__(self):  #719 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #719 (line in Coconut source)
    if not TYPE_CHECKING:  #719 (line in Coconut source)
        n: int  #719 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #719 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #719 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #719 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #719 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #719 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #719 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #719 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #719 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #719 (line in Coconut source)
if TYPE_CHECKING:  #720 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_15]):  #720 (line in Coconut source)
        __match_args__ = ('n',)  #720 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'LimitTo[_coconut.typing.Any]':  #720 (line in Coconut source)
            raise _coconut.NotImplementedError()  #720 (line in Coconut source)
        @_coconut.property  #720 (line in Coconut source)
        def n(self) -> 'int':  #720 (line in Coconut source)
            raise _coconut.NotImplementedError()  #720 (line in Coconut source)
else:  #720 (line in Coconut source)
    class _coconut_data_fields_LimitTo(_coconut.NamedTuple("LimitTo", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_R_15]):  #720 (line in Coconut source)
        __slots__ = ()  #720 (line in Coconut source)
class LimitTo(_coconut_union_SelectOpt[_coconut_typevar_R_15], _coconut_data_fields_LimitTo[_coconut_typevar_R_15], _coconut.union_variant):  #720 (line in Coconut source)
    __slots__ = ()  #720 (line in Coconut source)
    _coconut_is_data = True  #720 (line in Coconut source)
    __match_args__ = ('n',)  #720 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #720 (line in Coconut source)
    def __eq__(self, other):  #720 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #720 (line in Coconut source)
    def __hash__(self):  #720 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #720 (line in Coconut source)
    if not TYPE_CHECKING:  #720 (line in Coconut source)
        n: int  #720 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #720 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #720 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #720 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #720 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #720 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #720 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #720 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #720 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #720 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    SelectOpt: _coconut.typing.TypeAlias = _coconut.typing.Union[Asc[_coconut_typevar_R_15], Desc[_coconut_typevar_R_15], OffsetBy[_coconut_typevar_R_15], LimitTo[_coconut_typevar_R_15]]  #711 (line in Coconut source)
else:  #711 (line in Coconut source)
    _coconut_union_SelectOpt.__union_variants__ = (Asc, Desc, OffsetBy, LimitTo)  #711 (line in Coconut source)
    _coconut_union_SelectOpt.__union__ = _coconut_union_SelectOpt  #711 (line in Coconut source)
    SelectOpt = _coconut_union_SelectOpt  #711 (line in Coconut source)

def limitOffsetOrder(opts: _coconut.typing.Sequence[SelectOpt[T.Any]]) -> (_coconut.typing.Tuple[int, int, T.List[SelectOpt[T.Any]]]):  #723 (line in Coconut source)
    """
    limitOffsetOrder :: PersistEntity val => [SelectOpt val] -> (Int, Int, [SelectOpt val])
    -- the first of each (0 if there's none), and the rest
    """  #727 (line in Coconut source)
    return (  #728 (line in Coconut source)
        next((opt.n for opt in opts if (_coconut.isinstance)(opt, LimitTo)), 0),  #729 (line in Coconut source)
        next((opt.n for opt in opts if (_coconut.isinstance)(opt, OffsetBy)), 0),  #730 (line in Coconut source)
        [opt for opt in opts if not (_coconut.isinstance)(opt, (LimitTo, OffsetBy))])  #731 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitOffsetOrder)  #723 (line in Coconut source)


class PersistException(Exception):  #738 (line in Coconut source)
    """
    data PersistException
    -- something that shouldn't be in the database, or should be, but isn't
    """  #742 (line in Coconut source)


class PersistError(PersistException):  #745 (line in Coconut source)
    """PersistError Text -- a general error"""  #746 (line in Coconut source)


class PersistMarshalError(PersistException):  #749 (line in Coconut source)
    """PersistMarshalError Text -- a value that isn't of the type of its field"""  #750 (line in Coconut source)


class PersistInvalidField(PersistException):  #753 (line in Coconut source)
    """PersistInvalidField Text"""  #754 (line in Coconut source)


class PersistForeignConstraintUnmet(PersistException):  #757 (line in Coconut source)
    """PersistForeignConstraintUnmet Text -- a key with no row, given to getJust or belongsToJust"""  #758 (line in Coconut source)


class OnlyUniqueException(PersistException):  #761 (line in Coconut source)
    """
    data OnlyUniqueException = OnlyUniqueException String
    -- the type should have exactly one unique key
    """  #765 (line in Coconut source)


class UpdateException(PersistException):  #768 (line in Coconut source)
    """
    data UpdateException = KeyNotFound String | UpsertError String
    """  #771 (line in Coconut source)


class KeyNotFound(UpdateException):  #774 (line in Coconut source)
    """KeyNotFound String -- updateGet's row isn't there"""  #775 (line in Coconut source)


class UpsertError(UpdateException):  #778 (line in Coconut source)
    """UpsertError String"""  #779 (line in Coconut source)


__all__ = [  #782 (line in Coconut source)
    "Key",  #783 (line in Coconut source)
    "toSqlKey",  #784 (line in Coconut source)
    "fromSqlKey",  #785 (line in Coconut source)
    "keyToValues",  #786 (line in Coconut source)
    "keyFromValues",  #787 (line in Coconut source)
    "Entity",  #788 (line in Coconut source)
    "EntityField",  #789 (line in Coconut source)
    "EntityFields",  #790 (line in Coconut source)
    "entityFields",  #791 (line in Coconut source)
    "persistIdField",  #792 (line in Coconut source)
    "CascadeAction",  #793 (line in Coconut source)
    "FieldDef",  #794 (line in Coconut source)
    "UniqueDef",  #795 (line in Coconut source)
    "EntityDef",  #796 (line in Coconut source)
    "entity",  #797 (line in Coconut source)
    "toDatabaseName",  #798 (line in Coconut source)
    "entityDef",  #799 (line in Coconut source)
    "getEntityKeyFields",  #800 (line in Coconut source)
    "keyAndEntityFields",  #801 (line in Coconut source)
    "persistFieldDef",  #802 (line in Coconut source)
    "toPersistFields",  #803 (line in Coconut source)
    "fromPersistValues",  #804 (line in Coconut source)
    "fromEntityValues",  #805 (line in Coconut source)
    "Unique",  #806 (line in Coconut source)
    "unique",  #807 (line in Coconut source)
    "persistUniqueKeys",  #808 (line in Coconut source)
    "persistUniqueToFieldNames",  #809 (line in Coconut source)
    "persistUniqueToValues",  #810 (line in Coconut source)
    "PersistFilter",  #811 (line in Coconut source)
    "Filter",  #812 (line in Coconut source)
    "PersistUpdate",  #813 (line in Coconut source)
    "Update",  #814 (line in Coconut source)
    "SelectOpt",  #815 (line in Coconut source)
    "limitOffsetOrder",  #816 (line in Coconut source)
    "PersistException",  #817 (line in Coconut source)
    "PersistError",  #818 (line in Coconut source)
    "PersistMarshalError",  #819 (line in Coconut source)
    "PersistInvalidField",  #820 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #821 (line in Coconut source)
    "OnlyUniqueException",  #822 (line in Coconut source)
    "UpdateException",  #823 (line in Coconut source)
    "KeyNotFound",  #824 (line in Coconut source)
    "UpsertError",  #825 (line in Coconut source)
    "Cascade",  #826 (line in Coconut source)
    "Restrict",  #827 (line in Coconut source)
    "SetNull",  #828 (line in Coconut source)
    "SetDefault",  #829 (line in Coconut source)
    "Eq",  #830 (line in Coconut source)
    "Ne",  #831 (line in Coconut source)
    "Gt",  #832 (line in Coconut source)
    "Lt",  #833 (line in Coconut source)
    "Ge",  #834 (line in Coconut source)
    "Le",  #835 (line in Coconut source)
    "In",  #836 (line in Coconut source)
    "NotIn",  #837 (line in Coconut source)
    "BackendSpecificFilter",  #838 (line in Coconut source)
    "FieldFilter",  #839 (line in Coconut source)
    "FilterAnd",  #840 (line in Coconut source)
    "FilterOr",  #841 (line in Coconut source)
    "Assign",  #842 (line in Coconut source)
    "Add",  #843 (line in Coconut source)
    "Subtract",  #844 (line in Coconut source)
    "Multiply",  #845 (line in Coconut source)
    "Divide",  #846 (line in Coconut source)
    "Asc",  #847 (line in Coconut source)
    "Desc",  #848 (line in Coconut source)
    "OffsetBy",  #849 (line in Coconut source)
    "LimitTo"]  #850 (line in Coconut source)
